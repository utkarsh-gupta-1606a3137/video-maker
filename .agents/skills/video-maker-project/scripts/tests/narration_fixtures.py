import json

from narration_provenance import SCHEMA
from run_state import digest_file


def write_settings(run, name):
    data = {
        "schema_version": SCHEMA,
        "speech_sha256": digest_file(run / "speech.txt"),
        "prepared_text_identity": "a" * 64,
        "model_identity": "b" * 64,
        "voice_profile": {"backend": "maya", "settings": {"lang_code": "hi", "voice_name": "Nivedita"}},
        "request": {"voice_id": "nivedita", "language": "hi", "seed": 7,
                    "normalization": "audition-rms-v1", "input_format": "text"},
    }
    (run / name).write_text(json.dumps(data))


def write_job(run, name, audio="audio.txt", timestamps="timestamps.txt"):
    approved = json.loads((run / "speech-settings.txt").read_text())
    (run / name).write_text(json.dumps({
        **approved, "schema_version": "vaani-job/1", "status": "complete",
        "output_sha256": digest_file(run / audio),
        "word_timestamps": {"sha256": digest_file(run / timestamps)},
    }))
