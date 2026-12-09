import base64
from datetime import datetime
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import video_jobs as jobs


def blob(data):
    sha = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
    return {"encoding": "base64", "sha": sha, "content": base64.b64encode(data).decode()}


def lesson(lesson_id):
    return (lesson_id, f"outputs/daily-learning/2026-12-08/midnight/{lesson_id}.md",
            "c" * 40, "2026-12-08T01:00:00+05:30")


class WorkerTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.videos = self.root / "videos"
        self.videos.mkdir()
        self.addCleanup(patch.stopall)
        patch.object(jobs, "VIDEOS", self.videos).start()
        patch.object(jobs, "PUBLISHING_LEDGER", self.root / "publishing.json").start()
        context = jobs.database(self.root / "state")
        self.db = context.__enter__()
        self.addCleanup(context.__exit__, None, None, None)

    def get(self, lesson_id="AL-202"):
        return dict(self.db.execute("SELECT * FROM jobs WHERE id = ?", (lesson_id,)).fetchone())

    def test_start_times_cross_midnight(self):
        for hour, minute, allowed in [(1, 59, True), (2, 0, False), (9, 59, False), (10, 0, True), (23, 59, True)]:
            with self.subTest(hour=hour, minute=minute):
                timestamp = datetime(2026, 12, 8, hour, minute, tzinfo=jobs.TIMEZONE)
                self.assertEqual(jobs.in_window(timestamp), allowed)

    def test_ledger_ignores_in_progress_rows(self):
        lesson_id, path, sha, generated = lesson("AL-202")
        data = {"schema_version": "learning-runtime-ledger-v1", "topics": {
            lesson_id: {"status": "generated", "artifact_ref": path, "artifact_blob_sha": sha, "generated_at": generated},
            "DB-201": {"status": "in_progress"},
        }}
        with patch.object(jobs, "api", return_value=blob(json.dumps(data).encode())):
            self.assertEqual(jobs.lessons(), {lesson_id: lesson(lesson_id)})

    def test_unchanged_ledger_uses_the_cached_response_tag(self):
        with self.db:
            self.db.execute("INSERT INTO intake_cache VALUES ('ledger-etag', 'prior')")
        response = subprocess.CompletedProcess([], 1, "HTTP/2.0 304 Not Modified\\n\\n", "")
        with patch.object(jobs.subprocess, "run", return_value=response) as request:
            self.assertEqual(jobs.poll(self.db), "Ledger unchanged.")
        self.assertIn("If-None-Match: prior", request.call_args.args[0])

    def test_source_id_and_hash_must_match(self):
        packet = blob(b"---\nid: AL-202\n---\nLesson\n")
        with patch.object(jobs, "api", return_value=packet):
            self.assertIn(b"Lesson", jobs.source_text({"id": "AL-202", "blob": packet["sha"]}))
            with self.assertRaises(ValueError):
                jobs.source_text({"id": "DB-201", "blob": packet["sha"]})
            with self.assertRaises(ValueError):
                jobs.source_text({"id": "AL-202", "blob": "b" * 40})

    def test_sync_preserves_in_flight_revision_and_exactly_one_record(self):
        identifier, source, sha, generated = lesson("AL-202")
        jobs.sync(self.db, {identifier: (identifier, source, sha, generated)})
        jobs.change(self.db, identifier, status="running", attempts=1)
        jobs.sync(self.db, {identifier: (identifier, source, "d" * 40, generated)})
        row = self.get()
        self.assertEqual((row["blob"], row["status"], row["attempts"]), (sha, "running", 1))
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM jobs").fetchone()[0], 1)

    def test_seed_requires_matching_export_bytes(self):
        mp4 = self.root / "export.mp4"
        mp4.write_bytes(b"export")
        entry = {"export": str(mp4), "sha": hashlib.sha256(b"export").hexdigest(), "status": "uploading"}
        jobs.PUBLISHING_LEDGER.write_text(json.dumps({"AL-202": entry}))
        jobs.sync(self.db, {"AL-202": lesson("AL-202")})
        self.assertEqual(self.get()["status"], "ready")
        mp4.write_bytes(b"changed")
        self.assertIsNone(jobs.existing_export("AL-202"))

    def test_run_keeps_failed_attempt_for_next_check(self):
        jobs.sync(self.db, {"AL-202": lesson("AL-202")})
        with patch.object(jobs, "lesson_snapshot", side_effect=RuntimeError("test error")):
            jobs.drain(self.db, self.root / "state", "AL-202")
            self.assertEqual((self.get()["status"], self.get()["attempts"]), ("queued", 1))
            jobs.drain(self.db, self.root / "state", "AL-202")
        self.assertEqual((self.get()["status"], self.get()["attempts"]), ("blocked", 2))

    def test_offline_machine_does_not_spend_a_render_attempt(self):
        jobs.sync(self.db, {"AL-202": lesson("AL-202")})
        with patch.object(jobs, "api", side_effect=RuntimeError("No network")):
            jobs.drain(self.db, self.root / "state", "AL-202")
        self.assertEqual((self.get()["status"], self.get()["attempts"]), ("queued", 0))

    def test_ready_requires_an_accepted_export_after_cli_exit(self):
        jobs.sync(self.db, {"AL-202": lesson("AL-202")})
        with patch.object(jobs, "notify_ready") as notify:
            with patch.object(jobs, "lesson_snapshot"), patch.object(jobs, "execute_video", return_value=0):
                jobs.drain(self.db, self.root / "state", "AL-202")
            self.assertEqual(self.get()["status"], "queued")
            notify.assert_not_called()
            jobs.change(self.db, "AL-202", thread_id="saved-chat")
            with patch.object(jobs, "accepted_export", return_value=Path("/tmp/passed.mp4")):
                jobs.drain(self.db, self.root / "state", "AL-202")
            jobs.drain(self.db, self.root / "state", "AL-202")
            notify.assert_called_once_with("AL-202", "saved-chat")
        self.assertEqual(self.get()["status"], "ready")

    def test_notification_failure_keeps_verified_export_ready(self):
        jobs.sync(self.db, {"AL-202": lesson("AL-202")})
        with patch.object(jobs, "accepted_export", return_value=self.root / "passed.mp4"), \
                patch.object(jobs.subprocess, "run", side_effect=OSError("notification unavailable")):
            jobs.drain(self.db, self.root / "state", "AL-202")
        self.assertEqual(self.get()["status"], "ready")

    def test_notification_uses_exact_chat_and_falls_back_on_error(self):
        def post(command, **options):
            self.assertEqual(command[0], "/usr/bin/open")
            self.assertEqual(command[-4:-1], ["--post", "AL-202", "saved-chat"])
            Path(command[-1]).touch()

        with patch.object(jobs.subprocess, "run", side_effect=post) as command:
            jobs.notify_ready("AL-202", "saved-chat")
            self.assertEqual(command.call_count, 1)
        with patch.object(jobs.subprocess, "run", side_effect=[OSError("test error"), None]) as command:
            jobs.notify_ready("AL-202", "saved-chat")
            self.assertEqual(command.call_args.args[0][0], "/usr/bin/osascript")

    def test_open_latest_skips_jobs_without_a_chat(self):
        lessons = {lesson_id: lesson(lesson_id) for lesson_id in ("AL-202", "AL-203", "AL-204")}
        jobs.sync(self.db, lessons)
        jobs.change(self.db, "AL-202", thread_id="earlier-chat")
        jobs.change(self.db, "AL-203", thread_id="latest-chat", status="running")
        with patch.object(jobs.subprocess, "run") as command:
            jobs.open_chat(self.db, latest=True)
            command.assert_called_once_with(["/usr/bin/open", "codex://threads/latest-chat"], check=True)
            jobs.open_chat(self.db, "AL-202")
            command.assert_called_with(["/usr/bin/open", "codex://threads/earlier-chat"], check=True)
            with self.assertRaisesRegex(ValueError, "No saved Codex chat for AL-204"):
                jobs.open_chat(self.db, "AL-204")

    def test_picker_includes_older_chats_and_opens_selected_chat(self):
        lessons = {f"AL-{number}": lesson(f"AL-{number}") for number in range(201, 208)}
        jobs.sync(self.db, lessons)
        for lesson_id in lessons:
            jobs.change(self.db, lesson_id, thread_id=f"chat-{lesson_id}")

        def pick(command, **options):
            if command[0] == jobs.FZF:
                rows = options["input"].splitlines()
                self.assertEqual([row.split()[0] for row in rows], list(reversed(lessons)))
                return subprocess.CompletedProcess(command, 0, rows[5] + "\n")

        with patch.object(jobs.subprocess, "run", side_effect=pick) as command:
            jobs.open_chat(self.db)
            command.assert_called_with(["/usr/bin/open", "codex://threads/chat-AL-202"], check=True)

        with patch.object(jobs.subprocess, "run", return_value=subprocess.CompletedProcess([], 130)) as command:
            jobs.open_chat(self.db)
            self.assertEqual(command.call_count, 1)


if __name__ == "__main__":
    unittest.main()
