"""Identify a review candidate and validate the recorded reviewer result."""

import hashlib
import json


def candidate_id(stage, inputs, artifacts):
    reviewed = {role: entry for role, entry in artifacts.items() if role != "mp4"}
    payload = {"stage": stage, "inputs": inputs, "artifacts": reviewed}
    return hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()


def preview_frames(directory):
    if not directory.is_dir():
        raise ValueError("visual evidence must be a folder of rendered PNG frames")
    images = sorted(directory.glob("*.png"))
    if not images:
        raise ValueError("visual evidence needs at least one rendered PNG frame")
    for path in images:
        with path.open("rb") as stream:
            header = stream.read(24)
        if (len(header) != 24 or not header.startswith(b"\x89PNG\r\n\x1a\n")
                or header[12:16] != b"IHDR" or not all(
                    int.from_bytes(header[i:i + 4], "big") for i in (16, 20)
                )):
            raise ValueError(f"invalid frame in visual evidence: {path.name}")
    return tuple(path.name for path in images)


def verify_review(path, fingerprint, stage, candidate, frames=()):
    content = path.read_bytes()
    if hashlib.sha256(content).hexdigest() != fingerprint["sha256"]:
        raise ValueError("review result changed during acceptance")
    result = json.loads(content)
    if not isinstance(result, dict) or result.get("stage") != stage or result.get("candidate") != candidate:
        raise ValueError("review result does not match the stage and candidate")
    if result.get("verdict") != "pass":
        raise ValueError("stage needs a passing review")
    coverage = result.get("coverage")
    if not isinstance(coverage, str) or not coverage.strip() or result.get("findings") != []:
        raise ValueError("a passing review needs coverage and an empty findings list")

    if frames:
        observations = result.get("visual_evidence")
        if (not isinstance(observations, dict) or set(observations) != set(frames)
                or any(not isinstance(value, str) or not value.strip() for value in observations.values())):
            raise ValueError("review needs a visual observation for each supplied frame")
        checks = result.get("story_checks")
        if not isinstance(checks, list) or not checks:
            raise ValueError("visual review needs story checks with start and result frames")
        for check in checks:
            if (not isinstance(check, dict)
                    or any(not isinstance(check.get(key), str) or not check[key].strip()
                           for key in ("beat", "start", "result", "visible_change"))
                    or check["start"] == check["result"]
                    or check["start"] not in observations or check["result"] not in observations):
                raise ValueError("each story check needs a beat, two reviewed frames, and a visible change")
