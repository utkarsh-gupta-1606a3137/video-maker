# Production preflight

Use preflight to verify a supplied storyboard can be built with the resources already available. Resolve missing creative choices with the visual director and prepare required assets before building scenes. A recipe is sufficient when the board specifies the visual form, layers and movement well enough to recreate them in code.

1. **Compare the inputs.** Read every scene and referenced visual. Confirm the named recording and reported identity. Check that copy, framing, important states, cue decisions, exits and audio treatment are specified. Resolve the appearance and motion of every required element with its file or recipe. Check that any media you rely on will play locally. Confirm the project dependencies, compatible local Remotion CLI, and the local probe/browser needed for the requested deliverable. Run this check against the actual project environment.
2. **Compile the frame plan.** Use the approved scene and action schedule. Resolve relative anchors to global times before converting to integer frames. Round each shared boundary once. Treat ranges as `[start, end)`, with the final frame count large enough to cover the single, unaltered narration and approved ending. An instant change occupies at least one frame. Enter explicit hold or transition coverage for the full timeline. Overlapping actions can share a range. A persistent action crossing a scene boundary can keep one continuous implementation, with its coverage noted in each owning scene.
3. **Lock inputs in `production.json`.** Write it beside the project’s package manifest. Include every required scene, event and asset, even if reused. Copy or reference local inputs within the project and record their SHA-256 digests. Compare the fresh plan to the complete storyboard once to catch omissions. Keep only unresolved production decisions in `blockers`, phrased as short notes for their owner. A resolved, wider timing anchor can support a planned action without claiming a more precise ASR boundary.

## Plan fields

| Field | Contents |
|---|---|
| `storyboard` | `path` relative to the project and `sha256` for the chosen board. |
| `narration` | `path`, `sha256` and integer `start_frame` for the full recording. |
| `video` | `width`, `height`, `fps` and total integer `frames` for the requested composition. |
| `assets` | List of records with stable `id`, `kind` (`file` or `recipe`), `path` and `sha256`. A recipe points to precise local build instructions. A director’s style reference that matters to implementation is also a tracked file. |
| `scenes` | In playback order, records with `id`, `start`, `end`, `assets` (IDs), and `events` (records with `id`, `start`, `end`, on the global frame clock). Top-level scene ranges cover the full composition. Use transition events or a named transition range for intentional overlaps of visible scene elements. |
| `blockers` | An empty list when ready, otherwise the remaining decisions. |

Keep the source board as the visual authority. Load the resolved frame data into the project or implement directly from it and check that the code uses the same boundaries. Use the locked project media for preview and export.

## Run the gates

From the project directory, call the validator from the skill’s installed `scripts` directory. Supply the actual path to the script. Add `--ffprobe /path/to/ffprobe` when a local probe is outside `PATH` and is needed for compressed audio or export checks.

```sh
python3 /path/to/check_production.py production.json
python3 /path/to/check_production.py production.json --check-export out/video.mp4
```

Run the first command before creating scenes and again before final export. Use the second after export with the actual local MP4. A nonzero exit identifies a blocker to fix. The checks can verify declared inputs, frame coverage, asset references and stream properties. A comparison with the storyboard, a view of the important states and a listening check when available establish visual fidelity and perceived sync. Record which of these were actually checked.
