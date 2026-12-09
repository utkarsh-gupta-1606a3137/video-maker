"""Resolve the app and inputs recorded for a shared Remotion composition."""

import json
from pathlib import Path
import re


BINDING = "remotion.json"
MANIFEST = "production.json"
APP_RUNTIME_FILES = ("package.json", "package-lock.json", "src/index.ts", "remotion.config.ts")
REGISTER_COMMAND = "scripts/register-video.mjs"


def composition_id(value):
    if not isinstance(value, str) or len(value) > 120 or not re.fullmatch(
        r"[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*", value
    ):
        raise ValueError("Use a composition ID of at most 120 letters, numbers, and single hyphens")
    return value


def check_app(app_dir):
    for path in (*APP_RUNTIME_FILES, REGISTER_COMMAND):
        if not (app_dir / path).is_file():
            raise ValueError(f"Shared Remotion app is missing {path}: {app_dir}")
    return app_dir


def load_binding(run_dir):
    path = run_dir / BINDING
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"Expected a run-local shared Remotion binding: {path}")
    binding = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(binding, dict) or binding.get("schema_version") != 1:
        raise ValueError(f"Unsupported shared Remotion binding: {path}")
    directory = binding.get("app_dir")
    if not isinstance(directory, str) or not Path(directory).is_absolute():
        raise ValueError(f"Expected an absolute app_dir in {path}")
    return check_app(Path(directory).resolve()), composition_id(binding.get("composition_id"))


def app_path(app_dir, value, *roots):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Expected a nonempty shared app path")
    relative = Path(value)
    if relative.is_absolute() or ".." in relative.parts or not any(
        relative.is_relative_to(root) for root in roots
    ):
        raise ValueError(f"Shared app path must be within {', '.join(roots)}: {value}")
    path = app_dir / relative
    if path.resolve() != path:
        raise ValueError(f"Shared app path must not traverse a symlink: {value}")
    return path


def app_media(app_dir, identifier, value, narration=False):
    run_public = f"public/videos/{identifier}"
    roots = (run_public,) if narration else (run_public, "public/library")
    return app_path(app_dir, value, *roots)


def shared_sources(app_dir, manifest):
    paths = manifest.get("shared_inputs", [])
    if not isinstance(paths, list):
        raise ValueError("production.json shared_inputs must be an array of app-relative paths")
    if any(not isinstance(path, str) for path in paths) or len(paths) != len(set(paths)):
        raise ValueError("production.json shared_inputs must contain unique paths")
    return [app_path(app_dir, path, "src/library", "resources/library/remocn") for path in paths]
