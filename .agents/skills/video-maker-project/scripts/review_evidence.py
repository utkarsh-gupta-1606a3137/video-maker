"""Identify a review candidate and validate the recorded reviewer result."""

import hashlib
import json


def candidate_id(stage, inputs, artifacts):
    reviewed = {role: entry for role, entry in artifacts.items() if role != "mp4"}
    payload = {"stage": stage, "inputs": inputs, "artifacts": reviewed}
    return hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()


def verify_review(path, fingerprint, stage, candidate):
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
