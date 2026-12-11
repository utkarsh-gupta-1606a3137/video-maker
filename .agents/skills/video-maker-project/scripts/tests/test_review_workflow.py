import contextlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import wave

SCRIPTS = Path(os.environ.get("VIDEO_MAKER_TEST_SCRIPTS", str(Path(__file__).resolve().parents[1])))
sys.path.insert(0, str(SCRIPTS))

from check_inputs import check_narration, check_speech
from run_state import OUTPUTS, accept, digest_file, inspect_run, stage_candidate
from review_evidence import candidate_id
from narration_fixtures import write_job, write_settings


class ReviewWorkflowTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.run = Path(temporary.name).resolve()
        self.state = {"schema_version": 1, "accepted": {}, "require_reviews": True}

    def put(self, relative, content):
        path = self.run / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return path

    def make_review(self, stage, artifacts, **overrides):
        inputs, outputs = stage_candidate(self.run, self.state, stage, artifacts, before_export=True)
        report = {
            "stage": stage,
            "candidate": candidate_id(stage, inputs, outputs),
            "verdict": "pass",
            "coverage": "Reviewed the scoped evidence.",
            "findings": [],
            **overrides,
        }
        return self.put(f"reviews/{stage}.json", json.dumps(report))

    def test_new_cli_run_rejects_acceptance_without_review(self):
        subprocess.run([sys.executable, "-B", SCRIPTS / "run_state.py", "init", self.run],
                       check=True, capture_output=True)
        state = json.loads((self.run / "run-state.json").read_text())
        self.assertTrue(state["require_reviews"])
        self.assertTrue(state["require_resource_plan"])

        self.put("brief.md", "Brief")
        self.put("lesson.md", "Lesson")
        result = subprocess.run([
            sys.executable, "-B", SCRIPTS / "run_state.py", "accept", self.run, "brief",
            "--artifact", "brief=brief.md", "--artifact", "source=lesson.md",
        ], text=True, capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("--review", result.stderr)
        self.assertEqual(json.loads((self.run / "run-state.json").read_text())["accepted"], {})

    def test_legacy_cli_keeps_accepted_work_and_requires_review_for_repair(self):
        self.state.pop("require_reviews")
        self.put("brief.md", "Brief")
        self.put("lesson.md", "Lesson")
        roles = ["source=lesson.md", "brief=brief.md"]
        inputs, outputs = stage_candidate(self.run, self.state, "brief", roles)
        self.state["accepted"]["brief"] = {"inputs": inputs, "artifacts": outputs, "note": "Earlier run"}
        record = self.put("run-state.json", json.dumps(self.state))
        cli = [sys.executable, "-B", str(SCRIPTS / "run_state.py")]
        status = subprocess.run([*cli, "status", self.run], capture_output=True, text=True, check=True)
        self.assertEqual(json.loads(status.stdout)["stages"]["brief"]["status"], "accepted")
        subprocess.run([*cli, "reopen", self.run, "brief", "--reason", "Revise the brief"],
                       capture_output=True, check=True)
        self.put("brief.md", "Revised brief")
        reopened = record.read_bytes()
        command = [*cli, "accept", self.run, "brief", "--artifact", roles[0], "--artifact", roles[1]]
        missing = subprocess.run(command, capture_output=True, text=True)
        self.assertNotEqual(missing.returncode, 0)
        self.assertIn("--review", missing.stderr)
        self.assertEqual(record.read_bytes(), reopened)
        proof = self.make_review("brief", roles)
        result = subprocess.run([*command, "--review", proof], capture_output=True, text=True, check=True)
        self.assertEqual(json.loads(result.stdout)["stages"]["brief"]["status"], "accepted")

    def test_acceptance_rejects_blocked_and_stale_review(self):
        self.put("brief.md", "Brief")
        self.put("lesson.md", "Lesson")
        artifacts = ["brief=brief.md", "source=lesson.md"]
        blocked = self.make_review("brief", artifacts, verdict="blocked")
        with self.assertRaisesRegex(ValueError, "passing review"):
            accept(self.run, self.state, "brief", artifacts, "", blocked)
        findings = self.make_review("brief", artifacts, findings=[{"location": "brief"}])
        with self.assertRaisesRegex(ValueError, "empty findings"):
            accept(self.run, self.state, "brief", artifacts, "", findings)

        approved = self.make_review("brief", artifacts)
        self.put("brief.md", "Changed brief")
        with self.assertRaisesRegex(ValueError, "stage and candidate"):
            accept(self.run, self.state, "brief", artifacts, "", approved)
        approved = self.make_review("brief", artifacts)
        accept(self.run, self.state, "brief", artifacts, "", approved)
        self.assertEqual(inspect_run(self.run, self.state)[1]["brief"]["status"], "accepted")
        self.put("reviews/brief.json", "{}")
        self.assertEqual(inspect_run(self.run, self.state)[1]["brief"]["reason"], "output changed: review")

    def test_production_review_covers_source_before_export_and_legacy_inputs_resume(self):
        self.state.pop("require_reviews")
        for stage, roles in OUTPUTS.items():
            if stage == "production":
                break
            files = {role: f"{role}.txt" for role in roles}
            for role, name in files.items():
                if role == "timestamps":
                    self.put(name, json.dumps({
                        "schema_version": "vaani-word-timestamps/1",
                        "audio": {"sha256": digest_file(self.run / files["audio"])},
                    }))
                elif role == "speech-settings":
                    write_settings(self.run, name)
                elif role == "vaani-job":
                    write_job(self.run, name)
                else:
                    self.put(name, role)
            accept(self.run, self.state, stage, [f"{r}={n}" for r, n in files.items()], "")

        self.put("remotion-project/package.json", "{}")
        self.put("remotion-project/src/Video.jsx", "const copy = 'Chapter title';")
        self.put("remotion-project/production.json", json.dumps({
            role: {"sha256": digest_file(self.run / f"{name}.txt")}
            for role, name in (("storyboard", "board"), ("narration", "audio"))
        }))
        source = ["project=remotion-project", "manifest=remotion-project/production.json"]
        approved = self.make_review("production", source)
        self.put("exports/lesson.mp4", "export fixture")
        video = source + ["mp4=exports/lesson.mp4"]
        self.put("remotion-project/src/Video.jsx", "const copy = 'Debug ID';")
        with self.assertRaisesRegex(ValueError, "stage and candidate"):
            accept(self.run, self.state, "production", video, "", approved)
        self.put("remotion-project/src/Video.jsx", "const copy = 'Chapter title';")
        accept(self.run, self.state, "production", video, "", approved)
        self.assertEqual(inspect_run(self.run, self.state)[1]["production"]["status"], "accepted")

    def test_board_resource_plan_is_required_and_fingerprinted(self):
        self.state.pop("require_reviews")
        self.state["require_resource_plan"] = True
        for stage, roles in OUTPUTS.items():
            if stage == "board":
                break
            files = {role: f"{role}.txt" for role in roles}
            for role, name in files.items():
                if role == "timestamps":
                    self.put(name, json.dumps({
                        "schema_version": "vaani-word-timestamps/1",
                        "audio": {"sha256": digest_file(self.run / files["audio"])},
                    }))
                elif role == "speech-settings":
                    write_settings(self.run, name)
                elif role == "vaani-job":
                    write_job(self.run, name)
                else:
                    self.put(name, role)
            accept(self.run, self.state, stage, [f"{role}={name}" for role, name in files.items()], "")

        self.put("board.md", "Use the existing desk scene.")
        artifacts = ["board=board.md"]
        with self.assertRaisesRegex(ValueError, "asset-resource-plan"):
            stage_candidate(self.run, self.state, "board", artifacts)
        self.put("resource-plan.md", "Reuse the catalog's desk layout.")
        artifacts.append("asset-resource-plan=resource-plan.md")
        accept(self.run, self.state, "board", artifacts, "")
        self.assertEqual(inspect_run(self.run, self.state)[1]["board"]["status"], "accepted")
        self.put("resource-plan.md", "Adapt the desk layout with a phone prop.")
        self.assertEqual(inspect_run(self.run, self.state)[1]["board"]["status"], "stale")

    def test_input_checks_report_first_spoken_mismatch(self):
        master = self.put("master.md", """```md
| Narration — spoken | Visual intent |
|---|---|
| example only | Example |
```

| Narration — spoken | Visual intent |
|---|---|
| **B01.N01 — ID only:** “Say hello.” | Show a card |
| No narration | Hold |
| **B01.N02** “Keep ticket #0482.” | Hold the relevant label |
""")
        export = self.put("speech.txt", "Say hello.\n\nKeep ticket #0482.")
        with contextlib.redirect_stdout(io.StringIO()):
            check_speech(master, export)
        self.put("speech.txt", "Say hello. Keep the ticket.")
        with self.assertRaisesRegex(ValueError, "B01.N02"):
            check_speech(master, export)

    def test_reopen_rejects_old_narration_for_changed_voice_or_reference(self):
        self.state.pop("require_reviews")
        for name in ("brief", "source", "master", "speech", "audio"):
            self.put(f"{name}.txt", name)
        def accept_inputs():
            accept(self.run, self.state, "script",
                   ["master=master.txt", "speech=speech.txt", "speech-settings=speech-settings.txt"], "")

        accept(self.run, self.state, "brief", ["brief=brief.txt", "source=source.txt"], "")
        write_settings(self.run, "speech-settings.txt")
        accept_inputs()
        self.put("timestamps.txt", json.dumps({
            "schema_version": "vaani-word-timestamps/1",
            "audio": {"sha256": digest_file(self.run / "audio.txt")},
        }))
        write_job(self.run, "vaani-job.txt")
        artifacts = ["audio=audio.txt", "timestamps=timestamps.txt", "vaani-job=vaani-job.txt"]
        accept(self.run, self.state, "narration", artifacts, "")
        for key in ("voice_id", "model_identity", "prepared_text_identity"):
            with self.subTest(key=key):
                write_settings(self.run, "speech-settings.txt")
                data = json.loads((self.run / "speech-settings.txt").read_text())
                if key == "voice_id":
                    data["request"][key] = "abhay"
                else:
                    data[key] = "c" * 64
                self.put("speech-settings.txt", json.dumps(data))
                accept_inputs()
                self.assertEqual(inspect_run(self.run, self.state)[1]["narration"]["status"], "stale")
                with self.assertRaisesRegex(ValueError, key):
                    accept(self.run, self.state, "narration", artifacts, "")
        write_job(self.run, "vaani-job.txt")
        timings = json.loads((self.run / "timestamps.txt").read_text())
        self.put("timestamps.txt", json.dumps({**timings, "warnings": ["other timestamp export"]}))
        with self.assertRaisesRegex(ValueError, "timestamp digest"):
            accept(self.run, self.state, "narration", artifacts, "")
        write_job(self.run, "vaani-job.txt")
        accept(self.run, self.state, "narration", artifacts, "")
        self.assertEqual(inspect_run(self.run, self.state)[1]["narration"]["status"], "accepted")

    def test_narration_check_rejects_unordered_anchors(self):
        audio = self.run / "narration.wav"
        with wave.open(str(audio), "wb") as recording:
            recording.setparams((1, 2, 8000, 0, "NONE", "not compressed"))
            recording.writeframes(b"\0\0" * 8000)
        data = {
            "schema_version": "vaani-word-timestamps/1",
            "audio": {"sha256": digest_file(audio), "duration_seconds": 1.0},
            "segments": [{"words": [{"start": 0.1, "end": 0.4}, {"start": 0.3, "end": 0.9}]}],
        }
        timings = self.put("timings.json", json.dumps(data))
        with contextlib.redirect_stdout(io.StringIO()):
            check_narration(audio, timings)
        data["segments"][0]["words"][1]["start"] = 0.01
        self.put("timings.json", json.dumps(data))
        with self.assertRaisesRegex(ValueError, "segment 0, word 1"):
            check_narration(audio, timings)


if __name__ == "__main__":
    unittest.main()
