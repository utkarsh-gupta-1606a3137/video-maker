#!/usr/bin/env python3
"""Record accepted video handoffs and verify which artifacts can be reused."""

import argparse
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from review_evidence import candidate_id, preview_frames, verify_review
from narration_provenance import verify_job, verify_settings

from shared_remotion import (
    APP_RUNTIME_FILES, BINDING, MANIFEST, REGISTER_COMMAND, app_media, app_path, load_binding, shared_sources,
)


STATE = "run-state.json"
LOCK = ".run-state.lock"
VISUAL_EVIDENCE = {"board": "asset-visual-samples", "production": "visual-evidence"}
OUTPUTS = {
    "brief": ("brief", "source"),
    "script": ("master", "speech", "speech-settings"),
    "narration": ("audio", "timestamps", "vaani-job"),
    "analysis": ("analysis",),
    "board": ("board",),
    "production": ("mp4", "project", "manifest"),
}
DEPENDENCIES = {
    "brief": (),
    "script": ("brief", "source"),
    "narration": ("speech", "speech-settings"),
    "analysis": ("master", "audio", "timestamps"),
    "board": ("brief", "source", "master", "audio", "analysis"),
    # Board assets share the lifetime of the board. All are captured below.
    "production": ("brief", "source", "board", "audio"),
}
PROJECT_RUNTIME = {"node_modules", ".git", ".cache", ".remotion", "build", "out"}


def digest_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def digest_tree(root, project):
    files = []
    for directory, dirs, names in os.walk(root, onerror=raise_error):
        folder = Path(directory)
        if project and folder == root:
            dirs[:] = [name for name in dirs if name not in PROJECT_RUNTIME]
        for name in dirs:
            if (folder / name).is_symlink():
                raise ValueError(f"directory contains a symlink: {folder / name}")
        for name in names:
            if name == ".DS_Store":
                continue
            path = folder / name
            if path.is_symlink() or not path.is_file():
                raise ValueError(f"directory contains a non-regular file: {path}")
            files.append((path.relative_to(root).as_posix(), digest_file(path)))
    if not files:
        raise ValueError(f"artifact directory is empty: {root}")
    # Include names as well as bytes so a moved import or media path invalidates reuse.
    return hashlib.sha256(json.dumps(sorted(files)).encode()).hexdigest()


def raise_error(error):
    raise error


def describe_registration(app, identifier):
    try:
        result = subprocess.run(
            ["node", REGISTER_COMMAND, "--describe", identifier], cwd=app,
            capture_output=True, text=True, timeout=15,
        )
    except subprocess.TimeoutExpired as error:
        raise ValueError(f"Shared Remotion registration lookup timed out: {identifier}") from error
    if result.returncode:
        message = result.stderr.strip() or f"exit status {result.returncode}"
        raise ValueError(f"Cannot find shared Remotion registration for {identifier}: {message}")
    description = json.loads(result.stdout)
    registration = description.get("registration") if isinstance(description, dict) else None
    if not isinstance(registration, str) or not registration.strip():
        raise ValueError(f"Invalid shared Remotion registration for {identifier}")
    return registration


def digest_required_file(path):
    if not path.is_file():
        raise ValueError(f"Shared Remotion input is missing: {path}")
    return digest_file(path)


def manifest_input_digest(path, entry):
    expected = entry.get("sha256")
    if not isinstance(expected, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", expected):
        raise ValueError(f"Shared Remotion input needs a SHA-256 digest: {path}")
    digest = digest_required_file(path)
    if digest != expected.lower():
        raise ValueError(f"Shared Remotion input SHA-256 mismatch: {path}")
    return digest


def fingerprint_shared_project(run_dir, binding_path):
    app, identifier = load_binding(run_dir)
    manifest_path = run_dir / MANIFEST
    if not manifest_path.is_file() or manifest_path.is_symlink():
        raise ValueError(f"A shared Remotion run needs a run-local {MANIFEST}")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if not isinstance(manifest, dict):
        raise ValueError("production manifest must be a JSON object")
    source = app_path(app, f"src/videos/{identifier}", "src/videos")
    if not source.is_dir():
        raise ValueError(f"Shared Remotion source is missing: {source}")
    inputs = {
        name: digest_required_file(app_path(app, name, name))
        for name in APP_RUNTIME_FILES
    }
    inputs[source.relative_to(app).as_posix()] = digest_tree(source, project=False)
    for path in shared_sources(app, manifest):
        name = path.relative_to(app).as_posix()
        inputs[name] = digest_tree(path, project=False) if path.is_dir() else digest_required_file(path)

    narration = manifest.get("narration")
    storyboard = manifest.get("storyboard")
    assets = manifest.get("assets")
    if not isinstance(narration, dict) or narration.get("root") != "app":
        raise ValueError("Shared Remotion narration must declare root app")
    if not isinstance(storyboard, dict) or storyboard.get("root", "run") != "run":
        raise ValueError("Shared Remotion storyboard must use the run root")
    if not isinstance(assets, list) or any(not isinstance(asset, dict) for asset in assets):
        raise ValueError("Shared Remotion assets must be an array of objects")
    audio = app_media(app, identifier, narration.get("path"), narration=True)
    inputs[audio.relative_to(app).as_posix()] = manifest_input_digest(audio, narration)
    run_inputs = {}
    for entry in [storyboard, *assets]:
        root = entry.get("root", "run")
        if root == "app":
            path = app_media(app, identifier, entry.get("path"))
            inputs[path.relative_to(app).as_posix()] = manifest_input_digest(path, entry)
        elif root == "run":
            path = app_path(run_dir, entry.get("path"), ".")
            run_inputs[path.relative_to(run_dir).as_posix()] = manifest_input_digest(path, entry)
        else:
            raise ValueError(f"Unknown shared production input root: {root!r}")

    identity = {
        "binding": digest_file(binding_path),
        "registration": describe_registration(app, identifier),
        "inputs": inputs,
        "run_inputs": run_inputs,
    }
    return hashlib.sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest()


def fingerprint(run_dir, role, given_path):
    path = Path(os.path.abspath(run_dir / given_path))
    if (
        run_dir not in path.parents
        or path.name in {STATE, LOCK}
        or path.resolve() != path
    ):
        raise ValueError(f"{role} must point to a non-symlink artifact inside the run")
    if role == "project":
        if path == run_dir / BINDING:
            digest = fingerprint_shared_project(run_dir, path)
        elif (path / "package.json").is_file():
            digest = digest_tree(path, project=True)
        else:
            raise ValueError("project must be a directory containing package.json")
    elif (role.startswith("asset-") or role == "visual-evidence") and path.is_dir():
        digest = digest_tree(path, project=False)
    elif path.is_file() and path.stat().st_size:
        digest = digest_file(path)
    else:
        raise ValueError(f"{role} is missing or empty: {path.relative_to(run_dir)}")
    return {"path": path.relative_to(run_dir).as_posix(), "sha256": digest}


def upstream(stage, artifacts):
    roles = DEPENDENCIES[stage]
    if stage == "production":
        roles += tuple(role for role in artifacts if role.startswith("asset-"))
    return {role: artifacts[role] for role in roles if role in artifacts}


def inspect_run(run_dir, state):
    """Only accepted stages contribute verified artifacts to later stages."""
    available = {}
    results = {}
    for stage in OUTPUTS:
        record = state["accepted"].get(stage)
        if record is None:
            results[stage] = {"status": "pending"}
            continue
        reason = record.get("reopen_reason")
        if reason is None:
            inputs = upstream(stage, available)
            changed = [
                role
                for role in sorted(record["inputs"].keys() | inputs.keys())
                if record["inputs"].get(role) != inputs.get(role)
            ]
            if changed:
                reason = f"input missing or changed: {', '.join(changed)}"
        evidence = record.get("review")
        if reason is None and evidence is None and state.get("require_reviews"):
            reason = "review result is missing"
        if reason is None:
            checks = dict(record["artifacts"])
            if evidence is not None:
                checks["review"] = evidence
            for role, accepted in checks.items():
                try:
                    actual = fingerprint(run_dir, role, accepted["path"])
                except (ValueError, OSError) as error:
                    reason = str(error)
                    break
                if accepted != actual:
                    reason = f"output changed: {role}"
                    break
        result = {"artifacts": record["artifacts"], "note": record["note"]}
        if evidence is not None:
            result["review"] = evidence
        if "remotion" in record:
            result["remotion"] = record["remotion"]
        if reason is None:
            available.update(record["artifacts"])
            result["status"] = "accepted"
        else:
            result.update(status="stale", reason=reason)
        results[stage] = result
    return available, results


def stage_candidate(run_dir, state, stage, specifications, *, before_export=False):
    available, _ = inspect_run(run_dir, state)
    missing = set(DEPENDENCIES[stage]) - available.keys()
    if missing:
        raise ValueError(f"{stage} needs accepted inputs: {', '.join(sorted(missing))}")

    visual_role = VISUAL_EVIDENCE.get(stage)
    paths = {}
    for specification in specifications:
        role, separator, path = specification.partition("=")
        if not separator or not path or role in paths:
            raise ValueError(f"expected a unique ROLE=PATH argument: {specification}")
        is_asset = stage == "board" and re.fullmatch(r"asset-[a-z0-9][a-z0-9-]*", role)
        if role not in OUTPUTS[stage] and not is_asset and role != visual_role:
            raise ValueError(f"{stage} does not produce the {role!r} artifact")
        paths[role] = path
    required = set(OUTPUTS[stage])
    if visual_role and state.get("require_visual_evidence"):
        required.add(visual_role)
    if stage == "board" and (state.get("require_resource_plan") or "asset-resource-review" in paths):
        required.add("asset-resource-plan")
    if stage == "production" and before_export:
        required.remove("mp4")
        if "mp4" in paths:
            raise ValueError("omit mp4 from the production review candidate")
    missing = required - paths.keys()
    if missing:
        raise ValueError(f"{stage} needs outputs: {', '.join(sorted(missing))}")
    if stage == "production":
        mode = state.get("remotion_mode", {})
        project = (run_dir / paths["project"]).absolute()
        is_shared = project == run_dir / BINDING
        if mode.get("kind") == "shared" and not is_shared:
            raise ValueError("This run requires shared Remotion. Accept project=remotion.json.")
        if mode.get("kind") == "standalone" and is_shared:
            raise ValueError("This run requires a standalone Remotion project.")
        if mode.get("app_dir") and load_binding(run_dir)[0] != Path(mode["app_dir"]):
            raise ValueError("The Remotion binding does not match the app selected at run creation.")
    artifacts = {role: fingerprint(run_dir, role, path) for role, path in paths.items()}
    if "asset-resource-review" in artifacts:
        review = artifacts["asset-resource-review"]
        plan_digest = artifacts["asset-resource-plan"]["sha256"]
        verify_review(run_dir / review["path"], review, "resource-selection", plan_digest)
    if visual_role in paths:
        preview_frames(run_dir / artifacts[visual_role]["path"])
    if stage == "script":
        verify_settings(run_dir, artifacts["speech-settings"], artifacts["speech"])
    if stage == "narration":
        verify_narration(run_dir, artifacts)
        approved = verify_settings(run_dir, available["speech-settings"], available["speech"])
        verify_job(run_dir, artifacts, approved)
    if stage == "production":
        verify_production(run_dir, artifacts, available)

    return upstream(stage, available), artifacts


def verify_candidate_review(run_dir, stage, inputs, artifacts, review):
    evidence = fingerprint(run_dir, "review", review)
    visual = artifacts.get(VISUAL_EVIDENCE.get(stage))
    frames = preview_frames(run_dir / visual["path"]) if visual else ()
    verify_review(run_dir / evidence["path"], evidence, stage, candidate_id(stage, inputs, artifacts), frames)
    return evidence


def accept(run_dir, state, stage, specifications, note, review=None):
    if review is None and (state.get("require_reviews") or (
        stage in VISUAL_EVIDENCE and state.get("require_visual_evidence")
    )):
        raise ValueError("stage needs --review with a passing result for the exact candidate")
    inputs, artifacts = stage_candidate(run_dir, state, stage, specifications)
    accepted = {
        "inputs": inputs,
        "artifacts": artifacts,
        "note": note,
    }
    if review is not None:
        accepted["review"] = verify_candidate_review(run_dir, stage, inputs, artifacts, review)
    if stage == "production" and artifacts["project"]["path"] == BINDING:
        app, identifier = load_binding(run_dir)
        accepted["remotion"] = {
            "app_dir": str(app),
            "composition_id": identifier,
            "editable_source": f"src/videos/{identifier}",
            "lockfile_sha256": digest_file(app / "package-lock.json"),
        }
        try:
            revision = subprocess.run(
                ["git", "-C", str(app), "rev-parse", "--verify", "HEAD"],
                capture_output=True, text=True, timeout=5,
            )
        except (OSError, subprocess.TimeoutExpired):
            pass
        else:
            if revision.returncode == 0:
                accepted["remotion"]["app_revision"] = revision.stdout.strip()
    state["accepted"][stage] = accepted


def verify_narration(run_dir, artifacts):
    sidecar = json.loads((run_dir / artifacts["timestamps"]["path"]).read_text())
    if not isinstance(sidecar, dict) or sidecar.get("schema_version") != "vaani-word-timestamps/1":
        raise ValueError("expected Vaani word-timestamp schema vaani-word-timestamps/1")
    audio_info = sidecar.get("audio")
    if not isinstance(audio_info, dict) or audio_info.get("sha256") != artifacts["audio"]["sha256"]:
        raise ValueError("timestamp sidecar audio digest does not match the recording")


def verify_production(run_dir, artifacts, available):
    manifest = Path(artifacts["manifest"]["path"])
    project = Path(artifacts["project"]["path"])
    if project == Path(BINDING):
        if manifest != Path(MANIFEST):
            raise ValueError(f"manifest must be the shared run's {MANIFEST}")
    elif manifest != project / MANIFEST:
        raise ValueError("manifest must be the editable project's production.json")
    content = json.loads((run_dir / manifest).read_text())
    if not isinstance(content, dict):
        raise ValueError("production manifest must be a JSON object")
    for label, role in (("storyboard", "board"), ("narration", "audio")):
        entry = content.get(label)
        if not isinstance(entry, dict) or entry.get("sha256") != available[role]["sha256"]:
            raise ValueError(f"production manifest {label} digest does not match accepted {role}")


def load_state(run_dir):
    path = run_dir / STATE
    if not path.exists():
        raise ValueError(f"run is uninitialized: {run_dir}; use init")
    state = json.loads(path.read_text())
    if state["schema_version"] != 1 or not isinstance(state["accepted"], dict):
        raise ValueError("unsupported run record")
    return state


def save_state(run_dir, state):
    # Rename a complete file on the same volume. A failed write preserves prior state.
    with tempfile.NamedTemporaryFile(mode="w", dir=run_dir, delete=False) as stream:
        temporary = Path(stream.name)
        try:
            json.dump(state, stream, indent=2)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
            os.replace(temporary, run_dir / STATE)
        finally:
            temporary.unlink(missing_ok=True)


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("init", "status", "candidate", "accept", "reopen"):
        command = commands.add_parser(name)
        command.add_argument("run_dir", type=Path)
        if name == "init":
            mode = command.add_mutually_exclusive_group()
            mode.add_argument("--shared-app", type=Path)
            mode.add_argument("--standalone", action="store_true")
        if name in {"candidate", "accept", "reopen"}:
            command.add_argument("stage", choices=OUTPUTS)
        if name in {"candidate", "accept"}:
            command.add_argument("--artifact", action="append", required=True, metavar="ROLE=PATH")
        if name == "accept":
            command.add_argument("--note", default="", help="short handoff check or decision")
            command.add_argument("--review", required=True, type=Path, help="JSON result for the exact review candidate")
        if name == "reopen":
            command.add_argument("--reason", required=True)
    return parser.parse_args()


def main():
    args = arguments()
    try:
        run_dir = args.run_dir.resolve()
        if args.command == "init":
            run_dir.mkdir(parents=True, exist_ok=True)
        with (run_dir / LOCK).open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            if args.command == "init" and not (run_dir / STATE).exists():
                initial = {"schema_version": 1, "accepted": {}, "require_reviews": True}
                initial["require_resource_plan"] = True
                initial["require_visual_evidence"] = True
                if args.shared_app:
                    initial["remotion_mode"] = {"kind": "shared", "app_dir": str(args.shared_app.resolve())}
                elif args.standalone:
                    initial["remotion_mode"] = {"kind": "standalone"}
                save_state(run_dir, initial)
            state = load_state(run_dir)
            if args.command == "candidate":
                inputs, artifacts = stage_candidate(
                    run_dir, state, args.stage, args.artifact, before_export=True,
                )
                print(json.dumps({"stage": args.stage, "candidate": candidate_id(args.stage, inputs, artifacts)}))
                return 0
            if args.command == "accept":
                accept(run_dir, state, args.stage, args.artifact, args.note.strip(), args.review)
                save_state(run_dir, state)
            if args.command == "reopen":
                record = state["accepted"].get(args.stage)
                if record is None or not args.reason.strip():
                    raise ValueError("reopen requires a previously accepted stage and a reason")
                record["reopen_reason"] = args.reason.strip()
                save_state(run_dir, state)
            _, stages = inspect_run(run_dir, state)
            next_stage = next(
                (stage for stage, result in stages.items() if result["status"] != "accepted"),
                None,
            )
            result = {"stages": stages, "next_stage": next_stage}
            if "remotion_mode" in state:
                result["remotion_mode"] = state["remotion_mode"]
            print(json.dumps(result, indent=2))
    except (OSError, ValueError, TypeError, KeyError) as error:
        print(f"run-state: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
