#!/usr/bin/env python3
"""Queue verified Daily Learning lessons and run Video Maker on this Mac."""

import argparse
import base64
from contextlib import closing, contextmanager
from datetime import datetime, time
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
from zoneinfo import ZoneInfo

REPO = "utkarsh-gupta-1606a3137/daily-learning-fde"
LEDGER = "learning-runtime/ledger.json"
LABEL = "com.utkarshgupta.video-jobs"
HOME = Path.home()
MAKER = HOME / "Projects/video-maker"
VIDEOS = MAKER / "videos"
REMOTION = HOME / "Projects/Remotion"
VAANI = HOME / "Projects/vaani"
STATE = HOME / "Library/Application Support/VideoJobs"
NOTIFIER = STATE / "Video Jobs Alerts.app"
GH = "/opt/homebrew/bin/gh"
CODEX = "/opt/homebrew/bin/codex"
FZF = "/opt/homebrew/bin/fzf"
TIMEZONE = ZoneInfo("Asia/Kolkata")
TOPIC = re.compile(r"[A-Z]{2,8}-[0-9]{3,6}")
SHA = re.compile(r"[a-f0-9]{40}")
MAX_ATTEMPTS = 2
SKILL = MAKER / ".agents/skills/video-maker-project"
RUN_STATE = SKILL / "scripts/run_state.py"
PUBLISHING_LEDGER = HOME / "Projects/youtube-publishing/work/queue.json"


def local_now():
    return datetime.now(TIMEZONE)


def in_window(now):
    wall_time = now.astimezone(TIMEZONE).time()
    return wall_time >= time(10) or wall_time < time(2)


def identifier(value):
    value = value.strip().upper()
    if not TOPIC.fullmatch(value):
        raise ValueError(f"Invalid lesson ID: {value}")
    return value


def run_json(command, *, timeout=90):
    result = subprocess.run(command, text=True, capture_output=True, check=False, timeout=timeout)
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or f"Command failed: {command[0]}")
    return json.loads(result.stdout)


def api(path):
    return run_json([GH, "api", f"repos/{REPO}/{path}"])


def git_blob(response, expected=None):
    if response["encoding"] != "base64":
        raise ValueError("GitHub did not return a base64 blob")
    content = base64.b64decode(response["content"])
    actual = hashlib.sha1(f"blob {len(content)}\0".encode() + content).hexdigest()
    if actual != response["sha"] or (expected is not None and actual != expected):
        raise ValueError("Git blob checksum did not match")
    return content


def lessons(commit="main"):
    if commit != "main" and not SHA.fullmatch(commit):
        raise ValueError("Use main or a complete Git commit SHA")
    return parse_ledger(api(f"contents/{LEDGER}?ref={commit}"))


def parse_ledger(packet):
    document = json.loads(git_blob(packet))
    if document["schema_version"] != "learning-runtime-ledger-v1":
        raise ValueError("Learning ledger format changed")
    rows = {}
    for lesson_id, row in document["topics"].items():
        if row["status"] != "generated":
            continue
        if not TOPIC.fullmatch(lesson_id):
            raise ValueError("Generated lesson has an invalid ID")
        path = row["artifact_ref"]
        sha = row.get("artifact_blob_sha") or row["artifact_sha"]
        if not SHA.fullmatch(sha) or not re.fullmatch(
            rf"outputs/daily-learning/\d{{4}}-\d{{2}}-\d{{2}}/(morning|midnight)/{lesson_id}\.md", path
        ):
            raise ValueError(f"{lesson_id} has an invalid source path or blob SHA")
        generated = datetime.fromisoformat(row["generated_at"].replace("Z", "+00:00"))
        if generated.utcoffset() is None:
            raise ValueError(f"{lesson_id} has no generation time zone")
        rows[lesson_id] = (lesson_id, path, sha, generated.astimezone(TIMEZONE).isoformat())
    return rows


@contextmanager
def database(state):
    state.mkdir(mode=0o700, parents=True, exist_ok=True)
    with closing(sqlite3.connect(state / "jobs.sqlite3", timeout=15)) as db:
        db.row_factory = sqlite3.Row
        db.executescript("""
            CREATE TABLE IF NOT EXISTS intake_cache (
                name TEXT PRIMARY KEY, value TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS jobs (
                id TEXT PRIMARY KEY, source TEXT NOT NULL, blob TEXT NOT NULL,
                generated TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'queued',
                attempts INTEGER NOT NULL DEFAULT 0, run_dir TEXT, thread_id TEXT,
                mp4 TEXT, detail TEXT
            );
        """)
        yield db


def poll(db):
    cached = db.execute("SELECT value FROM intake_cache WHERE name = 'ledger-etag'").fetchone()
    command = [GH, "api", "--include", f"repos/{REPO}/contents/{LEDGER}?ref=main"]
    if cached:
        command += ["-H", f"If-None-Match: {cached['value']}"]
    result = subprocess.run(command, text=True, capture_output=True, check=False, timeout=45)
    header, separator, body = result.stdout.partition("\n\n")
    lines = header.splitlines()
    status = re.match(r"HTTP/[\d.]+ (\d{3})", lines[0]) if lines else None
    if status and status.group(1) == "304":
        return "Ledger unchanged."
    if result.returncode or not separator or not status or status.group(1) != "200":
        raise RuntimeError(result.stderr.strip() or "GitHub did not return the learning ledger")
    rows = parse_ledger(json.loads(body))
    sync(db, rows)
    for line in lines[1:]:
        name, _, value = line.partition(":")
        if name.lower() == "etag" and value.strip():
            with db:
                db.execute(
                    "INSERT OR REPLACE INTO intake_cache VALUES ('ledger-etag', ?)",
                    (value.strip(),),
                )
            break
    return f"Checked {len(rows)} generated lessons."


class SourceUnavailable(RuntimeError):
    """The verified blob could not be fetched at this time."""


def source_text(job):
    try:
        packet = api(f"git/blobs/{job['blob']}")
    except (OSError, RuntimeError, subprocess.SubprocessError) as error:
        raise SourceUnavailable(str(error)) from error
    blob = git_blob(packet, job["blob"])
    text = blob.decode("utf-8")
    parts = text.split("---", maxsplit=2)
    if (
        len(parts) != 3
        or parts[0].strip()
        or not re.search(rf"(?m)^id: {re.escape(job['id'])}\s*$", parts[1])
        or not parts[2].strip()
    ):
        raise ValueError("Lesson identity or content check failed")
    return blob


def digest_matches(file, expected):
    digest = hashlib.sha256()
    with file.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest() == expected


def accepted_export(folder, inspect=False):
    state_path = folder / "run-state.json"
    if not state_path.is_file():
        return None
    record = json.loads(state_path.read_text())["accepted"].get("production")
    if not record:
        return None
    artifact = record["artifacts"]["mp4"]
    mp4 = (folder / artifact["path"]).resolve()
    if not mp4.is_relative_to(folder.resolve()) or not mp4.is_file() or mp4.suffix != ".mp4":
        return None
    if not digest_matches(mp4, artifact["sha256"]):
        return None
    if inspect:
        validation = run_json([sys.executable, str(RUN_STATE), "status", str(folder)], timeout=180)
        if validation["next_stage"] is not None:
            return None
    return mp4


def existing_export(lesson_id):
    match = re.compile(rf"(?:^|-){lesson_id.lower()}(?:-|$)")
    for folder in sorted(VIDEOS.iterdir(), reverse=True):
        if folder.is_dir() and match.search(folder.name.lower()):
            mp4 = accepted_export(folder)
            if mp4 is not None:
                return mp4
    if PUBLISHING_LEDGER.is_file():
        row = json.loads(PUBLISHING_LEDGER.read_text()).get(lesson_id)
        if row:
            mp4 = Path(row["export"])
            if mp4.is_file() and mp4.suffix == ".mp4" and digest_matches(mp4, row["sha"]):
                return mp4
    return None


def sync(db, rows, only=None):
    selected = [rows[only]] if only else list(rows.values())
    fresh_exports = {}
    for lesson_id, *_ in selected:
        current = db.execute("SELECT status, attempts FROM jobs WHERE id = ?", (lesson_id,)).fetchone()
        if current is None or (current["status"] == "queued" and current["attempts"] == 0):
            mp4 = existing_export(lesson_id)
            if mp4 is not None:
                fresh_exports[lesson_id] = mp4
    with db:
        db.executemany(
            "INSERT OR IGNORE INTO jobs (id, source, blob, generated) VALUES (?, ?, ?, ?)", selected
        )
        for lesson_id, mp4 in fresh_exports.items():
            db.execute("""
                UPDATE jobs SET status = 'ready', mp4 = ?, detail = 'Existing verified export'
                WHERE id = ? AND status = 'queued' AND attempts = 0
            """, (str(mp4), lesson_id))


def view(row):
    obj = dict(row)
    if row["thread_id"]:
        obj["chat"] = f"codex://threads/{row['thread_id']}"
    return obj


def open_chat(db, lesson_id=None, *, latest=False):
    rows = db.execute("""
        SELECT id, generated, status, thread_id FROM jobs
        WHERE thread_id != '' AND (? IS NULL OR id = ?)
        ORDER BY generated DESC, id DESC
    """, (lesson_id, lesson_id)).fetchall()
    if not rows:
        raise ValueError(f"No saved Codex chat for {lesson_id}" if lesson_id else "No saved video chats yet")

    row = rows[0]
    if not (latest or lesson_id):
        choices = {
            f"{row['id']:<12}{row['generated'][:16].replace('T', ' ')}  {row['status']}": row
            for row in rows
        }
        try:
            selected = subprocess.run(
                [FZF, "--height=~5", "--layout=reverse", "--no-input", "--info=hidden",
                 "--bind=left-click:accept"],
                input="\n".join(choices) + "\n", text=True, stdout=subprocess.PIPE,
                env={**os.environ, "FZF_DEFAULT_OPTS": "", "FZF_DEFAULT_OPTS_FILE": ""},
            )
        except FileNotFoundError as error:
            raise RuntimeError("Install fzf for the picker, or use open --latest or open ID") from error
        if selected.returncode in (1, 130):
            return
        selected.check_returncode()
        row = choices[selected.stdout.rstrip("\n")]
    subprocess.run(["/usr/bin/open", f"codex://threads/{row['thread_id']}"], check=True)


def change(db, lesson_id, **values):
    # Column names come from this module. Values come from SQLite and GitHub.
    with db:
        db.execute(
            "UPDATE jobs SET " + ", ".join(f"{key} = ?" for key in values) + " WHERE id = ?",
            (*values.values(), lesson_id),
        )


def lesson_snapshot(job, state):
    directory = state / "lessons"
    directory.mkdir(exist_ok=True)
    path = directory / f"{job['id']}-{job['blob']}.md"
    if not path.is_file():
        data = source_text(job)
        temporary = path.with_suffix(".part")
        temporary.write_bytes(data)
        temporary.replace(path)
    else:
        data = path.read_bytes()
        digest = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
        if digest != job["blob"]:
            raise ValueError("The saved lesson differs from the ledger's verified Git blob")
    return path


def video_prompt(job, folder, lesson):
    heading = f"{job['id']} {local_now():%H:%M} video job\n\n" if not job["thread_id"] else ""
    return heading + (
        f"Use the Video Maker (Project) skill at {SKILL / 'SKILL.md'} "
        f"to make the video for {job['id']} from {lesson}. "
        f"Use {folder} as the run folder. Create it if needed, or resume the recorded run. "
        "Stop at a verified local MP4 for review.\n\n"
        "If the user later asks to publish, use YouTube Publisher and make the video public "
        "unless they specify otherwise. Before uploading, check for a relevant existing playlist "
        "on the channel and add the video if one fits. If YouTube rejects the custom thumbnail, "
        "publish with the default thumbnail and schedule a follow-up after YouTube's cooldown "
        "to apply the custom artwork to the same upload. Include the YouTube video ID and the "
        "absolute thumbnail path in that follow-up. End the follow-up once the replacement is verified."
    )


def execute_video(db, job, folder, lesson, log, guard):
    command = [
        CODEX, "exec", "--approve-for-me", "--cd", str(REMOTION / "src/videos"),
        "--model", "gpt-6.2-astra", "-c", 'model_reasoning_effort="high"',
        "--add-dir", str(folder),
        "--add-dir", str(MAKER / ".runtime/npm"), "--json", "--color", "never",
    ]
    for directory in ("cache", "outputs", "runs", "tmp"):
        command += ["--add-dir", str(VAANI / directory)]
    if job["thread_id"]:
        command += ["resume", job["thread_id"]]
    environment = {key: value for key, value in os.environ.items()
                   if key not in {"GH_TOKEN", "GITHUB_TOKEN", "OPENAI_API_KEY", "CODEX_API_KEY"}}
    with log.open("a", buffering=1) as stream:
        with subprocess.Popen(
            [*command, video_prompt(job, folder, lesson)], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
            stderr=stream, text=True, env=environment, pass_fds=(guard.fileno(),),
        ) as process:
            for line in process.stdout:
                stream.write(line)
                try:
                    event = json.loads(line)
                except ValueError:
                    continue
                if event.get("type") == "thread.started":
                    change(db, job["id"], thread_id=event["thread_id"])
            return process.wait()


def notify_ready(lesson_id, thread_id):
    if thread_id:
        try:
            with TemporaryDirectory(prefix="video-jobs-notify-") as temporary:
                receipt = Path(temporary) / "posted"
                subprocess.run([
                    "/usr/bin/open", "-W", "-n", "-g", "-a", str(NOTIFIER), "--args",
                    "--post", lesson_id, thread_id, str(receipt),
                ], timeout=10, check=True)
                if not receipt.is_file():
                    raise OSError("Video Jobs did not confirm delivery")
            return
        except (OSError, subprocess.SubprocessError) as error:
            print(f"{lesson_id} clickable notification failed: {error}", file=sys.stderr)

    try:
        subprocess.run([
            "/usr/bin/osascript", "-e", "on run argv", "-e", "set lessonID to item 1 of argv",
            "-e", 'display notification ("Open Terminal and run video-jobs open " & lessonID) '
                  'with title ("Video ready: " & lessonID)',
            "-e", "end run", lesson_id,
        ], timeout=10, check=True)
    except (OSError, subprocess.SubprocessError) as error:
        print(f"{lesson_id} notification failed: {error}", file=sys.stderr)


def render(db, job, state, guard):
    lesson_id = job["id"]
    folder = Path(job["run_dir"]) if job["run_dir"] else VIDEOS / f"{job['generated'][:10]}-{lesson_id.lower()}-automatic"
    try:
        change(db, lesson_id, run_dir=str(folder))
        ready = accepted_export(folder, inspect=True)
        if ready is None:
            lesson = lesson_snapshot(job, state)
            log = state / f"{lesson_id}.log"
            result = execute_video(db, job, folder, lesson, log, guard)
            ready = accepted_export(folder, inspect=True)
            if ready is None:
                raise RuntimeError(f"No accepted MP4 after Codex exited with status {result}. See {log}.")
        change(db, lesson_id, status="ready", mp4=str(ready), detail=None)
    except SourceUnavailable as error:
        change(db, lesson_id, status="queued", attempts=job["attempts"] - 1, detail=str(error))
        print(f"{lesson_id} waiting for GitHub: {error}", file=sys.stderr)
    except (OSError, ValueError, RuntimeError, KeyError, subprocess.SubprocessError) as error:
        status = "queued" if job["attempts"] < MAX_ATTEMPTS else "blocked"
        change(db, lesson_id, status=status, detail=str(error))
        print(f"{lesson_id} {status}: {error}", file=sys.stderr)
    else:
        thread_id = db.execute("SELECT thread_id FROM jobs WHERE id = ?", (lesson_id,)).fetchone()[0]
        notify_ready(lesson_id, thread_id)


def drain(db, state, only=None):
    with (state / "render.lock").open("a") as guard:
        try:
            fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            print("A video worker is already running.")
            return
        with db:
            # A previous worker may have exited before it recorded the outcome.
            db.execute("""
                UPDATE jobs SET status = CASE WHEN attempts < ? THEN 'queued' ELSE 'blocked' END,
                                detail = 'The previous worker stopped before recording an outcome'
                WHERE status = 'running'
            """, (MAX_ATTEMPTS,))
        while only or in_window(local_now()):
            if not only and not (state / "enabled").exists():
                return
            job = db.execute("""
                SELECT * FROM jobs WHERE status = 'queued' AND (? IS NULL OR id = ?)
                ORDER BY generated, id LIMIT 1
            """, (only, only)).fetchone()
            if not job:
                return
            change(db, job["id"], status="running", attempts=job["attempts"] + 1)
            render(db, db.execute("SELECT * FROM jobs WHERE id = ?", (job["id"],)).fetchone(), state, guard)
            status = db.execute("SELECT status FROM jobs WHERE id = ?", (job["id"],)).fetchone()[0]
            if only or status == "queued":  # Leave retries for the next trigger.
                return


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state", type=Path, default=STATE, help="Use a separate state directory")
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("add", "show", "retry", "run"):
        commands.add_parser(name).add_argument("id", type=identifier)
    open_command = commands.add_parser("open", help="Open a video chat in Codex")
    target = open_command.add_mutually_exclusive_group()
    target.add_argument("id", type=identifier, nargs="?", help="Open this lesson's chat")
    target.add_argument("--latest", action="store_true", help="Open the newest saved chat")
    commands.add_parser("list").add_argument("--ready", action="store_true")
    check = commands.add_parser("sync")
    check.add_argument("--commit", default="main")
    check.add_argument("--dry-run", action="store_true")
    commands.add_parser("poll")
    commands.add_parser("tick")
    commands.add_parser("kick")
    commands.add_parser("enable")
    commands.add_parser("pause")
    args = parser.parse_args()
    state = args.state
    with database(state) as db:
        if args.command in {"enable", "pause"}:
            if args.command == "enable":
                (state / "enabled").touch(mode=0o600)
            else:
                (state / "enabled").unlink(missing_ok=True)
            print(f"Automatic renders {'enabled' if args.command == 'enable' else 'paused'}.")
        elif args.command in {"list", "show"}:
            rows = db.execute(
                "SELECT * FROM jobs WHERE (? IS NULL OR id = ?) AND (? = 0 OR status = 'ready') ORDER BY generated, id",
                (getattr(args, "id", None), getattr(args, "id", None), getattr(args, "ready", False)),
            ).fetchall()
            if args.command == "show" and not rows:
                raise ValueError(f"No job for {args.id}")
            print(json.dumps([view(row) for row in rows], indent=2))
        elif args.command == "open":
            open_chat(db, args.id, latest=args.latest)
        elif args.command == "sync":
            rows = lessons(args.commit)
            if args.dry_run:
                for lesson_id in rows:
                    if not db.execute("SELECT 1 FROM jobs WHERE id = ?", (lesson_id,)).fetchone():
                        print(lesson_id, "already rendered" if existing_export(lesson_id) else "would queue")
            else:
                sync(db, rows)
                print(f"Checked {len(rows)} generated lessons.")
        elif args.command == "kick":
            subprocess.run(
                ["/bin/launchctl", "kickstart", f"gui/{os.getuid()}/{LABEL}"],
                timeout=20, check=True,
            )
        elif args.command == "poll":
            print(poll(db))
        elif args.command == "tick":
            if not in_window(local_now()):
                return
            try:
                outcome = poll(db)
                if outcome != "Ledger unchanged.":
                    print(f"{local_now().isoformat()} {outcome}", flush=True)
            except (OSError, ValueError, RuntimeError, KeyError, subprocess.SubprocessError) as error:
                print(f"GitHub catch-up check failed: {error}", file=sys.stderr)
            if (state / "enabled").exists():
                drain(db, state)
        elif args.command == "add":
            sync(db, lessons(), only=args.id)
            print(json.dumps(view(db.execute("SELECT * FROM jobs WHERE id = ?", (args.id,)).fetchone()), indent=2))
        elif args.command == "retry":
            with db:
                cursor = db.execute("""
                    UPDATE jobs SET status = 'queued', attempts = 0, detail = NULL
                    WHERE id = ? AND status = 'blocked'
                """, (args.id,))
            if not cursor.rowcount:
                raise ValueError("Only a blocked job can be retried")
        elif args.command == "run":
            status = db.execute("SELECT status FROM jobs WHERE id = ?", (args.id,)).fetchone()
            if status is None or status[0] not in {"queued", "running"}:
                raise ValueError("Manually run a queued or interrupted job")
            drain(db, state, args.id)
            status = db.execute("SELECT status FROM jobs WHERE id = ?", (args.id,)).fetchone()[0]
            return 0 if status == "ready" else 1
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, KeyError, sqlite3.Error, subprocess.SubprocessError) as error:
        sys.exit(f"video-jobs: {error}")
