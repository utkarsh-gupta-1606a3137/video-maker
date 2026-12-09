#!/usr/bin/env python3
"""Check a local Remotion production manifest and, optionally, its MP4."""

import argparse
import hashlib
import json
import math
import re
import shutil
import subprocess
import sys
import wave
from fractions import Fraction
from pathlib import Path

from shared_remotion import MANIFEST, app_media, load_binding, shared_sources


class CheckError(Exception):
    """A manifest or media check did not pass."""


def require(condition, message):
    if not condition:
        raise CheckError(message)


def record(value, label):
    require(isinstance(value, dict), f"{label} must be an object")
    return value


def items(value, label):
    require(isinstance(value, list), f"{label} must be an array")
    return value


def string(value, label):
    require(isinstance(value, str) and value.strip(), f"{label} must be a nonempty string")
    return value


def integer(entry, key, label, minimum=0):
    value = entry.get(key)
    require(type(value) is int and value >= minimum, f"{label}.{key} must be an integer >= {minimum}")
    return value


def local_file(root, value, label):
    relative = Path(string(value, label))
    require(not relative.is_absolute(), f"{label} must be relative to the project")
    path = (root / relative).resolve()
    try:
        path.relative_to(root)
    except ValueError as exc:
        raise CheckError(f"{label} escapes the project: {relative}") from exc
    require(path.is_file(), f"{label} is missing or not a file: {relative}")
    return path


def checked_file(root, entry, label, shared=None, narration=False):
    source_root = entry.get("root", "run")
    if source_root == "app" and shared:
        path = app_media(*shared, entry.get("path"), narration=narration)
        require(path.is_file(), f"{label} is missing or not a file: {path}")
    else:
        require(source_root == "run", f"{label}.root must name an available run or app root")
        require(not (shared and narration), f"{label}.root must be app for a shared composition")
        path = local_file(root, entry.get("path"), f"{label}.path")
    require(path.stat().st_size > 0, f"{label} is empty: {entry['path']}")
    expected = string(entry.get("sha256"), f"{label}.sha256")
    require(re.fullmatch(r"[0-9a-fA-F]{64}", expected), f"{label}.sha256 must be a SHA-256 hex digest")
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    require(digest.hexdigest() == expected.lower(), f"{label} SHA-256 mismatch: {entry['path']}")
    return path


def check_asset_source(asset, label):
    if "resource_id" in asset:
        string(asset["resource_id"], f"{label}.resource_id")
    if "source_sha256" in asset:
        digest = string(asset["source_sha256"], f"{label}.source_sha256")
        require(re.fullmatch(r"[0-9a-fA-F]{64}", digest), f"{label}.source_sha256 must be a SHA-256 hex digest")
    if "source_range_ms" in asset:
        source_range = record(asset["source_range_ms"], f"{label}.source_range_ms")
        start = integer(source_range, "start", f"{label}.source_range_ms")
        end = integer(source_range, "end", f"{label}.source_range_ms", 1)
        require(start < end, f"{label}.source_range_ms.end must be after start")


def unique_id(entry, label, seen):
    identifier = string(entry.get("id"), f"{label}.id")
    require(identifier not in seen, f"{label} repeats ID {identifier!r}")
    seen.add(identifier)
    return identifier


def check_scenes(scenes, assets, frame_count):
    cursor = event_count = 0
    seen_scenes = set()
    for index, value in enumerate(scenes):
        scene = record(value, f"scenes[{index}]")
        label = f"scene {unique_id(scene, f'scenes[{index}]', seen_scenes)!r}"
        start = integer(scene, "start", label)
        end = integer(scene, "end", label, 1)
        require(start == cursor and start < end <= frame_count,
                f"{label} starts at {start} and ends at {end}; expected a nonempty range starting at {cursor} within {frame_count} frames")
        for asset in items(scene.get("assets"), f"{label}.assets"):
            asset_id = string(asset, f"{label} asset ID")
            require(asset_id in assets, f"{label} references an undefined asset: {asset_id!r}")
        seen_events = set()
        for event_value in items(scene.get("events"), f"{label}.events"):
            event = record(event_value, f"{label} event")
            event_label = f"{label} event {unique_id(event, f'{label} event', seen_events)!r}"
            first = integer(event, "start", event_label)
            last = integer(event, "end", event_label, 1)
            require(start <= first < last <= end, f"{event_label} [{first}, {last}) is outside its scene [{start}, {end}) or empty")
            event_count += 1
        cursor = end
    require(cursor == frame_count, f"Scenes end at frame {cursor}, expected {frame_count}")
    return event_count


def probe(path, executable):
    found = shutil.which(executable)
    require(found, f"Local ffprobe is unavailable: {executable}")
    binary = Path(found).resolve()
    command = [str(binary), "-v", "error", "-protocol_whitelist", "file",
               "-show_streams", "-show_format", "-of", "json", str(path)]
    try:
        # Bundled Remotion probes can resolve sibling libraries from this directory.
        result = subprocess.run(command, cwd=binary.parent, capture_output=True,
                                text=True, timeout=30, check=True)
    except subprocess.CalledProcessError as exc:
        detail = exc.stderr.strip()[:500] or f"exit status {exc.returncode}"
        raise CheckError(f"ffprobe could not inspect {path.name}: {detail}") from exc
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise CheckError(f"Could not run local ffprobe for {path.name}: {exc}") from exc
    media = record(json.loads(result.stdout), "ffprobe output")
    streams = items(media.get("streams"), "ffprobe streams")
    return [record(stream, "ffprobe stream") for stream in streams], record(media.get("format"), "ffprobe format")


def probe_number(entry, key):
    try:
        return Fraction(str(entry.get(key)))
    except (ValueError, ZeroDivisionError):
        return None


def audio_duration(path, executable):
    if path.suffix.lower() == ".wav":
        try:
            with wave.open(str(path), "rb") as wav:
                frames = wav.getnframes()
                require(frames > 0, f"Narration is empty: {path.name}")
                wav.setpos(frames - 1)
                sample_bytes = wav.getnchannels() * wav.getsampwidth()
                require(len(wav.readframes(1)) == sample_bytes, f"Narration WAV is truncated: {path.name}")
                return Fraction(frames, wav.getframerate())
        except (wave.Error, EOFError):
            # ffprobe also handles WAV encodings unsupported by the wave module.
            pass
    else:
        require(path.suffix.lower() == ".mp3", "Narration must be a local WAV or MP3")

    streams, container = probe(path, executable)
    audio = [stream for stream in streams if stream.get("codec_type") == "audio"]
    require(len(audio) == 1, f"Expected one narration audio stream in {path.name}")
    duration = probe_number(audio[0], "duration") or probe_number(container, "duration")
    require(duration is not None and duration > 0, f"Could not measure narration duration: {path.name}")
    return duration


def check_export(path, executable, width, height, fps, duration, narration_start, narration_end, frames=None):
    require(path.suffix.lower() == ".mp4", "Export path must name an MP4")
    streams, container = probe(path, executable)
    require("mp4" in container.get("format_name", "").split(","), "Export is not an MP4 container")
    video_tracks = [stream for stream in streams if stream.get("codec_type") == "video"
                    and not stream.get("disposition", {}).get("attached_pic")]
    audio_tracks = [stream for stream in streams if stream.get("codec_type") == "audio"]
    require(video_tracks and audio_tracks, "Export must contain a video track and an audio track")
    video = video_tracks[0]
    require((video.get("width"), video.get("height")) == (width, height),
            f"Export is {video.get('width')}×{video.get('height')}, expected {width}×{height}")
    actual_fps = probe_number(video, "avg_frame_rate") or probe_number(video, "r_frame_rate")
    require(actual_fps is not None and actual_fps > 0 and abs(actual_fps - fps) <= fps / 10000,
            f"Export frame rate is {actual_fps}, expected {float(fps):g} fps")
    reported_frames = probe_number(video, "nb_frames")
    require(frames is None or reported_frames is None or reported_frames == frames,
            f"Export reports {reported_frames} frames, expected {frames}")
    frame = 1 / fps
    container_tolerance = frame + Fraction(25, 1000)  # Allow for packet padding and rounding.
    container_duration = probe_number(container, "duration")
    video_duration = probe_number(video, "duration") or container_duration
    require(video_duration is not None and abs(video_duration - duration) <= frame + Fraction(1, 1000),
            f"Export video duration differs from the planned {float(duration):.3f} s")
    require(container_duration is not None and abs(container_duration - duration) <= container_tolerance,
            f"Export container duration differs from the planned {float(duration):.3f} s")
    for audio in audio_tracks:
        audio_start = probe_number(audio, "start_time") or Fraction(0)
        audio_length = probe_number(audio, "duration")
        if (audio_length is not None and audio_length > 0
                and audio_start <= narration_start + container_tolerance
                and audio_start + audio_length >= narration_end - container_tolerance):
            return
    raise CheckError("Export audio track does not cover the planned narration window")


def check_production(manifest, executable, export, shared_mode=False, export_root=None):
    manifest = manifest.absolute()
    root = manifest.resolve().parent
    shared = None
    if shared_mode:
        require(manifest.name == MANIFEST and not manifest.is_symlink(),
                f"A shared composition requires a run-local {MANIFEST}")
        shared = load_binding(root)
    with manifest.open(encoding="utf-8") as handle:
        data = record(json.load(handle), "Production manifest")
    if shared:
        for path in shared_sources(shared[0], data):
            require(path.is_file() or path.is_dir(), f"Shared source is missing: {path}")
    blockers = items(data.get("blockers"), "blockers")
    require(not blockers, f"Manifest has {len(blockers)} unresolved blocker(s)")
    video = record(data.get("video"), "video")
    width = integer(video, "width", "video", 1)
    height = integer(video, "height", "video", 1)
    frames = integer(video, "frames", "video", 1)
    fps_value = video.get("fps")
    require(type(fps_value) in (int, float) and math.isfinite(fps_value) and fps_value > 0,
            "video.fps must be a positive finite number")
    fps = Fraction(str(fps_value))
    duration = frames / fps

    checked_file(root, record(data.get("storyboard"), "storyboard"), "storyboard")
    narration = record(data.get("narration"), "narration")
    audio = checked_file(root, narration, "narration", shared, narration=True)
    narration_start = integer(narration, "start_frame", "narration") / fps
    narration_length = audio_duration(audio, executable)
    narration_end = narration_start + narration_length
    require(narration_end <= duration,
            f"Narration ends at {float(narration_end):.3f} s, beyond the planned {float(duration):.3f} s")

    asset_ids = set()
    for index, value in enumerate(items(data.get("assets"), "assets")):
        asset = record(value, f"assets[{index}]")
        label = f"asset {unique_id(asset, f'assets[{index}]', asset_ids)!r}"
        require(asset.get("kind") in ("file", "recipe"), f"{label}.kind must be file or recipe")
        check_asset_source(asset, label)
        checked_file(root, asset, label, shared)
    scenes = items(data.get("scenes"), "scenes")
    event_count = check_scenes(scenes, asset_ids, frames)

    if export is not None:
        output = local_file(export_root.resolve() if export_root else root, export, "--check-export")
        check_export(output, executable, width, height, fps, duration, narration_start, narration_end,
                     frames=frames if shared else None)
        print(f"Verified export: {export}")
    print(f"Production check passed: {len(scenes)} scenes, {len(asset_ids)} assets, {event_count} events, "
          f"{frames} frames at {float(fps):g} fps ({float(duration):.3f} s), "
          f"narration {float(narration_length):.3f} s")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="Local production.json")
    parser.add_argument("--ffprobe", default="ffprobe", help="Path to a local ffprobe executable")
    parser.add_argument("--shared", action="store_true", help="resolve app inputs from the run's remotion.json")
    parser.add_argument("--check-export", metavar="RELATIVE_MP4", help="also verify this run- or project-relative MP4")
    parser.add_argument("--export-root", type=Path, help="root for an MP4 stored in a managed run")
    args = parser.parse_args()
    try:
        check_production(args.manifest, args.ffprobe, args.check_export, shared_mode=args.shared, export_root=args.export_root)
    except (CheckError, OSError, ValueError, RuntimeError, OverflowError) as exc:
        print(f"Production check failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
