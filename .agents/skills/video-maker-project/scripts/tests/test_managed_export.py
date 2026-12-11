import base64
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SCRIPTS = Path(os.environ.get("VIDEO_MAKER_TEST_SCRIPTS", Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(SCRIPTS))

from managed_export import export
from narration_fixtures import write_job, write_settings
from review_evidence import candidate_id
from run_state import OUTPUTS, accept, digest_file, stage_candidate


ONE_PIXEL = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+aRXcAAAAASUVORK5CYII="
)


class ManagedExportTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.run = Path(directory.name).resolve()
        self.state = {"schema_version": 1, "accepted": {}, "require_visual_evidence": True}
        for stage in ("brief", "script", "narration", "analysis"):
            roles = {role: self.write(f"{role}.txt", role) for role in OUTPUTS[stage]}
            if stage == "script":
                write_settings(self.run, roles["speech-settings"].name)
            if stage == "narration":
                self.write("timestamps.txt", json.dumps({
                    "schema_version": "vaani-word-timestamps/1",
                    "audio": {"sha256": digest_file(roles["audio"])},
                }))
                write_job(self.run, roles["vaani-job"].name)
            specs = [f"{role}={path.name}" for role, path in roles.items()]
            accept(self.run, self.state, stage, specs, "")
        self.write("board.md", "The record is opened.")
        self.board = ["board=board.md", "asset-visual-samples=checks/board"]
        self.write("checks/board/open.png", ONE_PIXEL)
        self.write("checks/board/closed.png", ONE_PIXEL)

    def write(self, relative, content):
        path = self.run / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, bytes):
            path.write_bytes(content)
        else:
            path.write_text(content)
        return path

    def review(self, stage, specs, **extra):
        inputs, outputs = stage_candidate(self.run, self.state, stage, specs, before_export=True)
        path = f"reviews/{stage}.json"
        self.write(path, json.dumps({
            "stage": stage, "candidate": candidate_id(stage, inputs, outputs),
            "verdict": "pass", "coverage": "Representative teaching beat.", "findings": [],
            **extra,
        }))
        return path

    def test_board_needs_real_frames_and_observations(self):
        with self.assertRaisesRegex(ValueError, "asset-visual-samples"):
            stage_candidate(self.run, self.state, "board", self.board[:1])
        self.write("checks/board/open.png", "placeholder")
        with self.assertRaisesRegex(ValueError, "invalid frame"):
            stage_candidate(self.run, self.state, "board", self.board)
        self.write("checks/board/open.png", ONE_PIXEL)
        proof = self.review("board", self.board)
        with self.assertRaisesRegex(ValueError, "visual observation"):
            accept(self.run, self.state, "board", self.board, "", proof)

    def story_review(self, stage, specs):
        return self.review(
            stage, specs, visual_evidence={"closed.png": "Closed record.", "open.png": "Opened record."},
            story_checks=[{"beat": "Open the record", "start": "closed.png", "result": "open.png",
                           "visible_change": "The record opens."}],
        )

    def test_optional_resource_review_must_pass_for_the_current_plan(self):
        plan = self.write("resource-plan.md", "Use the desk illustration.")
        report = {
            "stage": "resource-selection", "candidate": digest_file(plan),
            "verdict": "pass", "coverage": "Checked the desk and its usable layers.", "findings": [],
        }
        review_role = "asset-resource-review=reviews/resources.json"
        plan_role = "asset-resource-plan=resource-plan.md"
        self.write("reviews/resources.json", json.dumps(report))
        stage_candidate(self.run, self.state, "board", [*self.board, plan_role, review_role])
        self.write("resource-plan.md", "Use the desk and a separate phone layer.")
        with self.assertRaisesRegex(ValueError, "stage and candidate"):
            stage_candidate(self.run, self.state, "board", [*self.board, plan_role, review_role])
        with self.assertRaisesRegex(ValueError, "asset-resource-plan"):
            stage_candidate(self.run, self.state, "board", [*self.board, review_role])
        report.update(candidate=digest_file(plan), verdict="changes_needed")
        self.write("reviews/resources.json", json.dumps(report))
        with self.assertRaisesRegex(ValueError, "passing review"):
            stage_candidate(self.run, self.state, "board", [*self.board, plan_role, review_role])
        stage_candidate(self.run, self.state, "board", [*self.board, plan_role])

    def test_visual_review_rejects_still_only_pass(self):
        proof = self.review("board", self.board, visual_evidence={
            "closed.png": "Closed record.", "open.png": "Opened record.",
        })
        with self.assertRaisesRegex(ValueError, "start and result frames"):
            accept(self.run, self.state, "board", self.board, "", proof)

    def production(self):
        proof = self.story_review("board", self.board)
        accept(self.run, self.state, "board", self.board, "", proof)
        self.write("run-state.json", json.dumps(self.state))
        self.write("edit/package.json", "{}")
        self.write("edit/Video.jsx", "original")
        self.write("edit/production.json", json.dumps({
            label: {"sha256": digest_file(self.run / filename)}
            for label, filename in (("storyboard", "board.md"), ("narration", "audio.txt"))
        }))
        self.write("checks/build/open.png", ONE_PIXEL)
        self.write("checks/build/closed.png", ONE_PIXEL)
        specs = ["project=edit", "manifest=edit/production.json", "visual-evidence=checks/build"]
        return specs, self.story_review("production", specs)

    def test_export_rejects_missing_and_stale_reviews_before_renderer(self):
        specs, proof = self.production()
        with patch("managed_export.subprocess.run") as renderer:
            with self.assertRaisesRegex(ValueError, "missing or empty"):
                export(self.run, specs, "missing.json", "exports/final.mp4", None, None)
            self.write("edit/Video.jsx", "changed")
            with self.assertRaisesRegex(ValueError, "stage and candidate"):
                export(self.run, specs, proof, "exports/final.mp4", None, None)
            renderer.assert_not_called()

    def test_export_publishes_only_from_the_reviewed_build(self):
        specs, proof = self.production()

        def render(command, **kwargs):
            Path(command[5]).write_bytes(b"mock MP4")

        with patch("managed_export.subprocess.run", side_effect=render):
            output = export(self.run, specs, proof, "exports/final.mp4", None, None)
        self.assertEqual(output.read_bytes(), b"mock MP4")

    def test_failed_render_leaves_no_deliverable(self):
        specs, proof = self.production()

        def render(command, **kwargs):
            Path(command[5]).write_bytes(b"partial render")
            raise subprocess.CalledProcessError(1, command)

        with patch("managed_export.subprocess.run", side_effect=render):
            with self.assertRaises(subprocess.CalledProcessError):
                export(self.run, specs, proof, "exports/final.mp4", None, None)
        self.assertFalse((self.run / "exports/final.mp4").exists())

    def test_changed_source_during_render_leaves_no_deliverable(self):
        specs, proof = self.production()

        def render(command, **kwargs):
            Path(command[5]).write_bytes(b"mock MP4")
            self.write("edit/Video.jsx", "changed while rendering")

        with patch("managed_export.subprocess.run", side_effect=render):
            with self.assertRaisesRegex(ValueError, "reviewed inputs changed"):
                export(self.run, specs, proof, "exports/final.mp4", None, None)
        self.assertFalse((self.run / "exports/final.mp4").exists())
