import contextlib
import io
import json
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest
import wave


SCRIPTS = Path(__file__).resolve().parents[1]
ROOT = SCRIPTS.parents[3]
sys.path.insert(0, str(SCRIPTS))

from check_production import CheckError, check_production
from review_evidence import candidate_id
from narration_fixtures import write_job, write_settings
from run_state import OUTPUTS, accept, digest_file, inspect_run, stage_candidate
from shared_remotion import APP_RUNTIME_FILES, BINDING, REGISTER_COMMAND


REGISTER = """
import fs from "node:fs";
const [flag, requested] = process.argv.slice(2);
const id = requested ?? flag;
if (flag === "--describe") {
  const registry = JSON.parse(fs.readFileSync("src/Root.tsx", "utf8"));
  console.log(JSON.stringify({registration: registry[id]}));
} else {
  fs.mkdirSync(`src/videos/${id}`, {recursive: true});
}
"""


def put(root, name, content):
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def put_json(root, name, value):
    return put(root, name, json.dumps(value))


def make_app(app):
    for name in APP_RUNTIME_FILES:
        put(app, name, name)
    put(app, REGISTER_COMMAND, REGISTER)
    put_json(app, "src/Root.tsx", {"Alpha": "Alpha-0", "Beta": "Beta-0"})
    put(app, "src/library/common.jsx", "export const shared = true;")
    for identifier in ("Alpha", "Beta"):
        put(app, f"src/videos/{identifier}/Video.jsx", f"export const id = '{identifier}';")
    return app


def write_wav(root, name):
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as audio:
        audio.setparams((1, 2, 8000, 160, "NONE", ""))
        audio.writeframes(bytes(320))
    return path


def entry(root, path):
    return {"path": path.relative_to(root).as_posix(), "sha256": digest_file(path)}


def upstream(run):
    state = {"schema_version": 1, "accepted": {}}
    for stage, roles in OUTPUTS.items():
        if stage == "production":
            break
        fields = []
        for role in roles:
            name = f"{role}.txt"
            if role == "audio":
                name = write_wav(run, "audio.wav").name
            elif role == "timestamps":
                name = put_json(run, "timestamps.json", {
                    "schema_version": "vaani-word-timestamps/1",
                    "audio": {"sha256": digest_file(run / "audio.wav")},
                }).name
            elif role == "speech-settings":
                write_settings(run, name)
            elif role == "vaani-job":
                write_job(run, name, audio="audio.wav", timestamps="timestamps.json")
            else:
                put(run, name, role)
            fields.append(f"{role}={name}")
        accept(run, state, stage, fields, "test")
    return state


def plan(run, narration):
    return {
        "blockers": [],
        "storyboard": entry(run, run / "board.txt"),
        "narration": {**narration, "start_frame": 0},
        "video": {"width": 640, "height": 360, "fps": 30, "frames": 1},
        "assets": [],
        "scenes": [{"id": "intro", "start": 0, "end": 1, "assets": [], "events": []}],
    }


class SharedRemotionTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.base = Path(directory.name).resolve()
        self.app = make_app(self.base / "Remotion")

    def shared_run(self, identifier):
        run = self.base / identifier
        state = upstream(run)
        put_json(run, BINDING, {"schema_version": 1, "app_dir": str(self.app), "composition_id": identifier})
        narration = write_wav(self.app, f"public/videos/{identifier}/narration.wav")
        manifest = plan(run, {**entry(self.app, narration), "root": "app"})
        manifest["shared_inputs"] = ["src/library/common.jsx"]
        asset = put(run, "example.txt", identifier)
        manifest["assets"].append({**entry(run, asset), "kind": "recipe", "id": "example"})
        put_json(run, "production.json", manifest)
        put(run, "exports/video.mp4", "test-only export identity")
        accept(run, state, "production", [
            "project=remotion.json", "manifest=production.json", "mp4=exports/video.mp4",
        ], "test")
        return run, state, manifest

    def test_resource_search_forwards_and_records_external_media_type(self):
        run = self.base / "sound-run"
        put_json(run, BINDING, {"schema_version": 1, "app_dir": str(self.app), "composition_id": "Alpha"})
        put(self.app, "scripts/resources.mjs", """
import assert from "node:assert/strict";
assert.deepEqual(process.argv.slice(2), ["find", "ambient music", "--type", "media-source"]);
console.log(JSON.stringify({id: "ambient-source", type: "media-source"}));
""")
        result = subprocess.run(
            [sys.executable, str(ROOT / "setup"), "resources", str(run), "--type", "media-source", "ambient music"],
            capture_output=True, text=True, check=True,
        )
        self.assertEqual(json.loads(result.stdout)["id"], "ambient-source")
        self.assertEqual(json.loads((run / "resource-search.jsonl").read_text()), {
            "terms": ["ambient music"], "type": "media-source", "matches": ["ambient-source"],
        })

    def test_shared_review_covers_the_imported_screen_source(self):
        run, state, _ = self.shared_run("Alpha")
        source = ["project=remotion.json", "manifest=production.json"]
        inputs, artifacts = stage_candidate(run, state, "production", source, before_export=True)
        report = put_json(run, "reviews/production.json", {
            "stage": "production",
            "candidate": candidate_id("production", inputs, artifacts),
            "verdict": "pass",
            "coverage": "Shared layout and scenes",
            "findings": [],
        })
        outputs = [*source, "mp4=exports/video.mp4"]
        accept(run, state, "production", outputs, "", report)
        self.assertEqual(inspect_run(run, state)[1]["production"]["status"], "accepted")

        put(self.app, "src/library/common.jsx", "export const label = 'Internal report';")
        with self.assertRaisesRegex(ValueError, "stage and candidate"):
            accept(run, state, "production", outputs, "", report)

    def test_registry_and_render_inputs_are_checked_per_run(self):
        alpha, alpha_state, _ = self.shared_run("Alpha")
        beta, beta_state, _ = self.shared_run("Beta")

        def status(run, state):
            return inspect_run(run, state)[1]["production"]["status"]

        self.assertEqual(status(alpha, alpha_state), "accepted")
        self.assertEqual(status(beta, beta_state), "accepted")
        put_json(self.app, "src/Root.tsx", {"Alpha": "Alpha-0", "Beta": "Beta-1"})
        self.assertEqual(status(alpha, alpha_state), "accepted")
        self.assertEqual(status(beta, beta_state), "stale")
        put_json(self.app, "src/Root.tsx", {"Alpha": "Alpha-0", "Beta": "Beta-0"})
        put(self.app, "src/videos/Beta/Video.jsx", "export const updated = true;")
        self.assertEqual(status(alpha, alpha_state), "accepted")
        self.assertEqual(status(beta, beta_state), "stale")
        put(self.app, "src/library/common.jsx", "export const shared = false;")
        self.assertEqual(status(alpha, alpha_state), "stale")
        self.assertEqual(status(beta, beta_state), "stale")

    def test_remocn_source_is_validated_and_tracked(self):
        run, state, manifest = self.shared_run("Alpha")
        source = "resources/library/remocn/components/remocn/example.tsx"
        component = put(self.app, source, "export const label = 'First';")
        manifest["shared_inputs"].append(source)
        manifest_path = put_json(run, "production.json", manifest)
        with contextlib.redirect_stdout(io.StringIO()):
            check_production(manifest_path, "unused", None, shared_mode=True)

        fields = ["project=remotion.json", "manifest=production.json"]
        original = stage_candidate(run, state, "production", fields, before_export=True)
        component.write_text("export const label = 'Second';", encoding="utf-8")
        updated = stage_candidate(run, state, "production", fields, before_export=True)
        self.assertNotEqual(original, updated)

        alias = self.app / "src/library/remocn"
        alias.symlink_to(self.app / "resources/library/remocn", target_is_directory=True)
        manifest["shared_inputs"][-1] = "src/library/remocn/components/remocn/example.tsx"
        put_json(run, "production.json", manifest)
        with self.assertRaisesRegex(ValueError, "must not traverse a symlink"):
            check_production(manifest_path, "unused", None, shared_mode=True)

    def test_shared_validator_checks_paths_and_source_ranges(self):
        run, _, manifest = self.shared_run("Alpha")
        path = run / "production.json"
        with contextlib.redirect_stdout(io.StringIO()):
            check_production(path, "unused", None, shared_mode=True)
        manifest["assets"][0]["source_range_ms"] = {"start": 80, "end": 50}
        put_json(run, "production.json", manifest)
        with self.assertRaisesRegex(CheckError, "must be after start"):
            check_production(path, "unused", None, shared_mode=True)
        manifest["assets"][0]["source_range_ms"] = {"start": 10, "end": 20}
        beta = write_wav(self.app, "public/videos/Beta/narration.wav")
        manifest["narration"].update(entry(self.app, beta))
        put_json(run, "production.json", manifest)
        with self.assertRaisesRegex(ValueError, "public/videos/Alpha"):
            check_production(path, "unused", None, shared_mode=True)

    def test_standalone_manifest_keeps_existing_acceptance_path(self):
        run = self.base / "standalone"
        state = upstream(run)
        state["remotion_mode"] = {"kind": "standalone"}
        project = run / "remotion-project"
        put(project, "package.json", "{}")
        audio = write_wav(project, "public/narration.wav")
        put(project, "board.txt", "board")
        manifest = plan(project, entry(project, audio))
        path = put_json(project, "production.json", manifest)
        put(run, "exports/video.mp4", "test-only export identity")
        with contextlib.redirect_stdout(io.StringIO()):
            check_production(path, "unused", None)
        accept(run, state, "production", [
            "project=remotion-project", "manifest=remotion-project/production.json", "mp4=exports/video.mp4",
        ], "test")
        self.assertEqual(inspect_run(run, state)[1]["production"]["status"], "accepted")
        state["remotion_mode"] = {"kind": "shared", "app_dir": str(self.app)}
        with self.assertRaisesRegex(ValueError, "requires shared Remotion"):
            accept(run, state, "production", [
                "project=remotion-project", "manifest=remotion-project/production.json",
                "mp4=exports/video.mp4",
            ], "test")

    def test_new_external_run_pins_app_and_records_catalog_search(self):
        local = self.base / "video-maker"
        scripts = local / SCRIPTS.relative_to(ROOT)
        scripts.mkdir(parents=True)
        for name in ("shared_remotion.py", "run_state.py", "review_evidence.py", "narration_provenance.py"):
            shutil.copy2(SCRIPTS / name, scripts)
        shutil.copy2(ROOT / "setup", local)
        shutil.copy2(ROOT / "config.example.json", local)
        put_json(local, "config.local.json", {"remotion_dir": str(self.app)})
        put(self.app, "scripts/resources.mjs", 'console.log(JSON.stringify({id: "example"}));')
        run = self.base / "external-run"

        def setup(*args):
            return subprocess.run([sys.executable, "-B", str(local / "setup"), *map(str, args)],
                                  check=True, text=True, capture_output=True)

        setup("new", "--directory", run)
        state = json.loads((run / "run-state.json").read_text())
        self.assertEqual(state["remotion_mode"], {"kind": "shared", "app_dir": str(self.app)})
        self.assertTrue(state["require_reviews"])
        put_json(local, "config.local.json", {"remotion_dir": None})
        setup("composition", run, "--id", "Alpha")
        setup("resources", run, "--type", "image", "macro")
        self.assertEqual(json.loads((run / "resource-search.jsonl").read_text()),
                         {"terms": ["macro"], "type": "image", "matches": ["example"]})
        def rejected(*args):
            return subprocess.run([sys.executable, "-B", str(local / "setup"), *map(str, args)],
                                  text=True, capture_output=True)

        missing = self.base / "missing-app-run"
        result = rejected("new", "--directory", missing)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Set remotion_dir", result.stderr)
        self.assertFalse(missing.exists())

        put_json(local, "config.local.json", {"remotion_dir": str(self.base / "missing-app")})
        result = rejected("new", "--directory", missing)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Shared Remotion app is missing", result.stderr)
        self.assertFalse(missing.exists())

        put_json(local, "config.local.json", {"remotion_dir": str(self.app)})
        result = rejected("new", "--directory", missing, "--standalone")
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(missing.exists())
        old_run = self.base / "legacy"
        put_json(old_run, "run-state.json", {
            "schema_version": 1, "accepted": {}, "remotion_mode": {"kind": "standalone"},
        })
        self.assertNotEqual(rejected("scaffold", old_run).returncode, 0)
        self.assertFalse((old_run / "remotion-project").exists())
        result = rejected("new", "--directory", old_run)
        self.assertIn("This run already exists", result.stderr)
        self.assertFalse((old_run / "exports").exists())

    def test_doctor_resolves_existing_project_and_rejects_missing_legacy_source(self):
        paths = runpy.run_path(str(ROOT / "setup"))
        select = paths["doctor_project"]
        settings = {"remotion_dir": str(self.app)}
        run = self.base / "older-run"
        state = {"schema_version": 1, "accepted": {}}
        put_json(run, "run-state.json", state)
        self.assertEqual(select(settings, run), (self.app, True))

        put_json(run, "remotion-project/package.json", {})
        self.assertEqual(select(settings, run), (run / "remotion-project", False))

        state["remotion_mode"] = {"kind": "standalone"}
        state["accepted"]["production"] = {"artifacts": {"project": {"path": "original"}}}
        put_json(run, "run-state.json", state)
        with self.assertRaisesRegex(ValueError, "Restore the editable Remotion project"):
            select(settings, run)
        put_json(run, "original/package.json", {})
        self.assertEqual(select(settings, run), (run / "original", False))

    def test_setup_preserves_binding_and_rejects_duplicate_owner(self):
        local = self.base / "video-maker"
        scripts = local / SCRIPTS.relative_to(ROOT)
        scripts.mkdir(parents=True)
        shutil.copy2(SCRIPTS / "shared_remotion.py", scripts)
        shutil.copy2(ROOT / "setup", local)
        shutil.copy2(ROOT / "config.example.json", local)
        put_json(local, "config.local.json", {"remotion_dir": str(self.app)})
        first = self.base / "first"
        second = self.base / "second"
        for run in (first, second):
            put_json(run, "run-state.json", {"schema_version": 1, "accepted": {}})

        def setup(run, *flags):
            return subprocess.run(
                [sys.executable, "-B", str(local / "setup"), "composition", str(run), *flags],
                text=True, capture_output=True, check=False,
            )

        self.assertEqual(setup(first, "--id", "Alpha").returncode, 0)
        put_json(local, "config.local.json", {"remotion_dir": None})
        resumed = setup(first)
        self.assertEqual(resumed.returncode, 0, resumed.stderr)
        self.assertEqual(resumed.stdout.strip(), str(self.app / "src/videos/Alpha"))
        put_json(local, "config.local.json", {"remotion_dir": str(self.app)})
        duplicate = setup(second, "--id", "alpha")
        self.assertNotEqual(duplicate.returncode, 0)
        self.assertIn("assigned to a different run", duplicate.stderr)
        self.assertFalse((second / BINDING).exists())


if __name__ == "__main__":
    unittest.main()
