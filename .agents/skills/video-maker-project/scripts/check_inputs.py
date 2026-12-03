#!/usr/bin/env python3
"""Check the script export or Vaani timing evidence without printing the full input."""

import argparse
import json
import math
from pathlib import Path
import re
import sys
import wave

from run_state import digest_file


TABLE_CELL = re.compile(r"\s*\|((?:\\.|[^\\|])*)\|")
SPOKEN_HEADER = re.compile(r"narration\s*[—–-]\s*spoken\b", re.IGNORECASE)
SPAN_LABEL = re.compile(r"^\*\*(B\d+[a-z]*\.N\d+[a-z]*)\b[^*]*\*\*\s*:?\s*", re.IGNORECASE)
QUOTE_END = {'"': '"', '“': '”', '«': '»'}


def read_spoken_spans(master):
    spans = []
    in_table = False
    fence = None
    for number, line in enumerate(master.read_text(encoding="utf-8").splitlines(), 1):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if marker and (fence is None or marker[1].startswith(fence)):
            fence = marker[1] if fence is None else None
            in_table = False
            continue
        if fence:
            continue
        cell = TABLE_CELL.match(line)
        if cell is None:
            in_table = False
            continue
        value = cell[1].strip()
        if SPOKEN_HEADER.match(value):
            in_table = True
            continue
        if not in_table or re.fullmatch(r":?-{3,}:?", value):
            continue
        label = SPAN_LABEL.match(value)
        if label:
            value = value[label.end():]
        if value.casefold() == "no narration":
            continue
        if len(value) >= 2 and QUOTE_END.get(value[0]) == value[-1]:
            value = value[1:-1]
        words = value.replace(r"\|", "|").split()
        if not words:
            raise ValueError(f"empty spoken cell at line {number}")
        spans.append((label[1] if label else f"line {number}", words))
    if not spans:
        raise ValueError("no spoken rows found in the master; use its Narration — spoken table")
    return spans


def check_speech(master, export):
    spans = read_spoken_spans(master)
    actual = export.read_text(encoding="utf-8").split()
    offset = 0
    for label, words in spans:
        if actual[offset:offset + len(words)] != words:
            raise ValueError(f"spoken export first differs at {label}")
        offset += len(words)
    if len(actual) != offset:
        raise ValueError("spoken export contains extra text after the last span")
    print(f"Spoken export matches {len(spans)} spans in order ({offset} whitespace-separated words).")


def finite_number(value):
    return type(value) in (int, float) and math.isfinite(value)


def check_narration(audio, timestamps):
    data = json.loads(timestamps.read_text(encoding="utf-8"))
    if data.get("schema_version") != "vaani-word-timestamps/1":
        raise ValueError("expected Vaani word-timestamp schema vaani-word-timestamps/1")
    audio_info = data["audio"]
    if audio_info.get("sha256") != digest_file(audio):
        raise ValueError("timestamp sidecar audio digest does not match the recording")
    with wave.open(str(audio), "rb") as recording:
        seconds = recording.getnframes() / recording.getframerate()
    duration = audio_info.get("duration_seconds")
    if not finite_number(duration) or duration <= 0 or seconds <= 0 or abs(duration - seconds) > 0.001:
        raise ValueError("timestamp sidecar duration does not match the WAV")
    previous = 0
    count = 0
    for segment_index, segment in enumerate(data["segments"]):
        for word_index, word in enumerate(segment.get("words", [])):
            start, end = word.get("start"), word.get("end")
            if not (finite_number(start) and finite_number(end) and previous <= start <= end <= seconds + 0.001):
                raise ValueError(f"invalid word bounds or order at segment {segment_index}, word {word_index}")
            previous = start
            count += 1
    if not count:
        raise ValueError("timestamp sidecar has no word timings")
    print(f"Recording identity and {count} word timings verified ({seconds:.3f}s).")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    speech = commands.add_parser("speech")
    speech.add_argument("master", type=Path)
    speech.add_argument("export", type=Path)
    narration = commands.add_parser("narration")
    narration.add_argument("audio", type=Path)
    narration.add_argument("timestamps", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "speech":
            check_speech(args.master, args.export)
        else:
            check_narration(args.audio, args.timestamps)
    except (AttributeError, EOFError, KeyError, OSError, OverflowError, TypeError, ValueError, wave.Error) as error:
        print(f"input check: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
