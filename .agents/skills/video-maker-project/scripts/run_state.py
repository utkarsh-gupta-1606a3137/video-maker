#!/usr/bin/env python3
"""Record accepted video handoffs and verify which artifacts can be reused."""

import argparse
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile


STATE = "run-state.json"
LOCK = ".run-state.lock"
OUTPUTS = {
    "brief": ("brief", "source"),
    "script": ("master", "speech", "speech-settings"),
    "narration": ("audio", "timestamps"),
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


def fingerprint(run_dir, role, given_path):
    path = Path(os.path.abspath(run_dir / given_path))
    if (
        run_dir not in path.parents
        or path.name in {STATE, LOCK}
        or path.resolve() != path
    ):
        raise ValueError(f"{role} must point to a non-symlink artifact inside the run")
    if role == "project":
        if not (path / "package.json").is_file():
            raise ValueError("project must be a directory containing package.json")
        digest = digest_tree(path, project=True)
    elif role.startswith("asset-") and path.is_dir():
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
        if reason is None:
            for role, accepted in record["artifacts"].items():
                try:
                    actual = fingerprint(run_dir, role, accepted["path"])
                except (ValueError, OSError) as error:
                    reason = str(error)
                    break
                if accepted != actual:
                    reason = f"output changed: {role}"
                    break
        result = {"artifacts": record["artifacts"], "note": record["note"]}
        if reason is None:
            available.update(record["artifacts"])
            result["status"] = "accepted"
        else:
            result.update(status="stale", reason=reason)
        results[stage] = result
    return available, results


def accept(run_dir, state, stage, specifications, note):
    available, _ = inspect_run(run_dir, state)
    missing = set(DEPENDENCIES[stage]) - available.keys()
    if missing:
        raise ValueError(f"{stage} needs accepted inputs: {', '.join(sorted(missing))}")

    paths = {}
    for specification in specifications:
        role, separator, path = specification.partition("=")
        if not separator or not path or role in paths:
            raise ValueError(f"expected a unique ROLE=PATH argument: {specification}")
        is_asset = stage == "board" and re.fullmatch(r"asset-[a-z0-9][a-z0-9-]*", role)
        if role not in OUTPUTS[stage] and not is_asset:
            raise ValueError(f"{stage} does not produce the {role!r} artifact")
        paths[role] = path
    missing = set(OUTPUTS[stage]) - paths.keys()
    if missing:
        raise ValueError(f"{stage} needs outputs: {', '.join(sorted(missing))}")
    artifacts = {role: fingerprint(run_dir, role, path) for role, path in paths.items()}
    if stage == "narration":
        verify_narration(run_dir, artifacts)
    if stage == "production":
        verify_production(run_dir, artifacts, available)
    state["accepted"][stage] = {
        "inputs": upstream(stage, available),
        "artifacts": artifacts,
        "note": note,
    }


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
    if manifest != project / "production.json":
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
    for name in ("init", "status", "accept", "reopen"):
        command = commands.add_parser(name)
        command.add_argument("run_dir", type=Path)
        if name in {"accept", "reopen"}:
            command.add_argument("stage", choices=OUTPUTS)
        if name == "accept":
            command.add_argument("--artifact", action="append", required=True, metavar="ROLE=PATH")
            command.add_argument("--note", default="", help="short handoff check or decision")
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
                save_state(run_dir, {"schema_version": 1, "accepted": {}})
            state = load_state(run_dir)
            if args.command == "accept":
                accept(run_dir, state, args.stage, args.artifact, args.note.strip())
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
            print(json.dumps({"stages": stages, "next_stage": next_stage}, indent=2))
    except (OSError, ValueError, TypeError, KeyError) as error:
        print(f"run-state: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
