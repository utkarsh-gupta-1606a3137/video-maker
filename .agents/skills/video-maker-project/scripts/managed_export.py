#!/usr/bin/env python3
"""Render a deliverable from a reviewed Video Maker candidate."""

import argparse
import fcntl
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from run_state import LOCK, load_state, stage_candidate, verify_candidate_review


def export(run_dir, specs, review, output, browser, composition):
    output = Path(os.path.abspath(run_dir / output))
    if (not output.is_relative_to(run_dir / "exports") or output.suffix != ".mp4"
            or output.resolve() != output):
        raise ValueError("output must be an MP4 inside the run's exports folder")
    with (run_dir / LOCK).open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        state = load_state(run_dir)
        inputs, artifacts = stage_candidate(run_dir, state, "production", specs, before_export=True)
        proof = verify_candidate_review(run_dir, "production", inputs, artifacts, review)
        editable = artifacts["project"]["path"]
        if editable == "remotion.json":
            from shared_remotion import load_binding

            app, target = load_binding(run_dir)
            if composition and composition != target:
                raise ValueError("composition must match the run binding")
        else:
            app, target = run_dir / editable, composition or "Video"
        if output.exists():
            raise ValueError("output exists; choose another file name")
        output.parent.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(prefix=".render-", dir=output.parent) as folder:
            staged = Path(folder) / "video.mp4"
            command = ["npm", "run", "render", "--", target, str(staged)]
            if browser:
                command += ["--browser-executable", str(browser)]
            subprocess.run(command, cwd=app, check=True)
            if not staged.is_file() or not staged.stat().st_size:
                raise ValueError("renderer did not produce an MP4")
            current = stage_candidate(run_dir, load_state(run_dir), "production", specs, before_export=True)
            if current != (inputs, artifacts):
                raise ValueError("reviewed inputs changed during render; recheck the new candidate")
            if verify_candidate_review(run_dir, "production", *current, review) != proof:
                raise ValueError("review changed during render; verify the new review")
            os.link(staged, output)
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_dir", type=Path)
    parser.add_argument("--artifact", action="append", required=True, metavar="ROLE=PATH")
    parser.add_argument("--review", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--browser-executable", type=Path)
    parser.add_argument("--composition", help="composition ID for a standalone project")
    args = parser.parse_args()
    try:
        print(export(args.run_dir.resolve(), args.artifact, args.review, args.output,
                     args.browser_executable, args.composition))
    except (OSError, ValueError, TypeError, KeyError, subprocess.CalledProcessError) as error:
        print(f"managed export: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
