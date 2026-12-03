#!/usr/bin/env python3
"""Record approved Vaani settings and check the exact narration job."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys


SCHEMA = "video-maker-speech-settings/1"
REQUEST_KEYS = ("voice_id", "language", "seed", "normalization", "input_format")


def read_object(path):
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"{path.name} must contain a JSON object") from exc
    if not isinstance(value, dict):
        raise ValueError(f"{path.name} must contain a JSON object")
    return value


def verify_settings(run_dir, settings, speech):
    packet = read_object(run_dir / settings["path"])
    if packet.get("schema_version") != SCHEMA:
        raise ValueError("Create approved speech settings with narration_provenance.py")
    if packet.get("speech_sha256") != speech["sha256"]:
        raise ValueError("Approved narration settings do not match the spoken export")
    for name in ("prepared_text_identity", "model_identity"):
        if not re.fullmatch(r"[a-f0-9]{64}", str(packet.get(name, ""))):
            raise ValueError(f"Approved narration settings need a valid {name}")
    request = packet.get("request")
    if not isinstance(request, dict) or set(request) != set(REQUEST_KEYS):
        raise ValueError("Approved narration settings need the effective Vaani request")
    if not isinstance(packet.get("voice_profile"), dict):
        raise ValueError("Approved narration settings need the effective Maya voice profile")
    return packet


def verify_job(run_dir, artifacts, approved):
    job = read_object(run_dir / artifacts["vaani-job"]["path"])
    if job.get("schema_version") != "vaani-job/1" or job.get("status") != "complete":
        raise ValueError("Narration needs a completed Vaani job manifest")
    for key in ("prepared_text_identity", "model_identity", "voice_profile"):
        if job.get(key) != approved[key]:
            raise ValueError(f"Vaani job does not match approved narration settings: {key}")
    request = job.get("request")
    if not isinstance(request, dict):
        raise ValueError("Vaani job manifest is missing its request")
    for key in REQUEST_KEYS:
        if request.get(key) != approved["request"][key]:
            raise ValueError(f"Vaani job does not match approved narration settings: {key}")
    if job.get("output_sha256") != artifacts["audio"]["sha256"]:
        raise ValueError("Vaani job audio digest does not match the recording")
    timings = job.get("word_timestamps")
    if not isinstance(timings, dict) or timings.get("sha256") != artifacts["timestamps"]["sha256"]:
        raise ValueError("Vaani job timestamp digest does not match the sidecar")


def snapshot(args):
    root = args.vaani_dir.expanduser().resolve()
    sys.path.insert(0, str(root / "src"))
    from vaani import config
    from vaani.input import read_source
    from vaani.types import SynthesisRequest, VaaniError

    narrator = args.voice or config.registry(root)["default_voice"]
    try:
        profile = config.voice(root, narrator)
    except VaaniError as exc:
        raise ValueError(str(exc)) from exc
    request_language = args.language
    if hasattr(config, "language_profile"):
        profile = config.language_profile(profile, request_language)
    elif "language" in SynthesisRequest.__dataclass_fields__:
        profile = {**profile, "settings": {**profile["settings"], "lang_code": request_language}}
    else:
        if profile.get("settings", {}).get("lang_code") != request_language:
            raise ValueError("This Vaani version requires a voice configured for the selected language")
        request_language = None  # This Vaani version stores language only in the profile.
    seed = args.seed if args.seed is not None else profile["default_seed"]
    if not 0 <= seed < 2**32:
        raise ValueError("Seed must be an unsigned 32-bit integer")
    raw = args.speech.read_bytes()
    _, prepared, mode = read_source(
        SynthesisRequest(output_path=Path("unused.wav"), text=raw.decode("utf-8-sig"), input_format="text")
    )
    if hasattr(config, "apply_pronunciations"):
        prepared = config.apply_pronunciations(root, prepared, args.language)
    try:
        model_identity = config.fingerprint(root, profile)
    except VaaniError as exc:
        raise ValueError(str(exc)) from exc
    return {
        "schema_version": SCHEMA,
        "speech_sha256": hashlib.sha256(raw).hexdigest(),
        "prepared_text_identity": config.identity(prepared),
        "model_identity": model_identity,
        "voice_profile": profile,
        "request": {
            "voice_id": narrator, "language": request_language, "seed": seed,
            "normalization": args.normalization, "input_format": mode,
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vaani-dir", type=Path, required=True)
    parser.add_argument("--speech", type=Path, required=True)
    parser.add_argument("--language", choices=("en", "hi"), required=True)
    parser.add_argument("--voice")
    parser.add_argument("--seed", type=int)
    parser.add_argument("--normalization", choices=("audition-rms-v1", "none"), default="audition-rms-v1")
    args = parser.parse_args()
    try:
        print(json.dumps(snapshot(args), ensure_ascii=False, indent=2))
    except (OSError, ImportError, KeyError, ValueError) as exc:
        parser.exit(1, f"narration settings: {exc}\n")


if __name__ == "__main__":
    main()
