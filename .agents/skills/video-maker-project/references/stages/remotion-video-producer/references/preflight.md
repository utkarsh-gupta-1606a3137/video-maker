# Production preflight

Use preflight to verify a supplied storyboard can be built with the resources already available. Resolve missing creative choices with the visual director and prepare required assets before building scenes. A recipe is sufficient when the board specifies the visual form, layers and movement well enough to recreate them in code.

1. **Compare the inputs.** Read the written scenes and check their asset references. Confirm the named recording and reported identity. Check that copy, framing, important states, cue decisions, exits and audio treatment are specified. Resolve the appearance and motion of every required element with its file or recipe. List the needed media formats, project dependencies, Remotion CLI, probe, and browser. Check media metadata and runtime availability in the actual project environment before the build proceeds.
2. **Compile the frame plan.** Use the approved scene and action schedule. Resolve relative anchors to global times before converting to integer frames. Round each shared boundary once. Treat ranges as `[start, end)`, with the final frame count large enough to cover the single, unaltered narration and approved ending. An instant change occupies at least one frame. Enter explicit hold or transition coverage for the full timeline. Overlapping actions can share a range. A persistent action crossing a scene boundary can keep one continuous implementation, with its coverage noted in each owning scene.
3. **Lock inputs in `production.json`.** Put it in the run folder for a shared app or beside the package manifest for a standalone project. Include every required scene, event and asset, even if reused. Record the SHA-256 digest for each input file. Compare the plan to the complete storyboard once to catch omissions. Keep only unresolved production decisions in `blockers`, phrased as short notes for their owner. A resolved, wider timing anchor can support a planned action without claiming a more precise ASR boundary.

## Plan fields

| Field | Contents |
|---|---|
| `storyboard` | The chosen board's `path` and `sha256`. The path is relative to the run folder for a shared app or the project for a standalone run. |
| `narration` | `path`, `sha256` and integer `start_frame` for the full recording. |
| `video` | `width`, `height`, `fps` and total integer `frames` for the requested composition. |
| `assets` | List of records with stable `id`, `kind` (`file` or `recipe`), `path` and `sha256`. A recipe points to precise local build instructions. A director’s style reference that matters to implementation is also a tracked file. |
| `scenes` | In playback order, records with `id`, `start`, `end`, `assets` (IDs), and `events` (records with `id`, `start`, `end`, on the global frame clock). Top-level scene ranges cover the full composition. Use transition events or a named transition range for intentional overlaps of visible scene elements. |
| `blockers` | An empty list when ready, otherwise the remaining decisions. |

Keep the source board as the visual authority. Load the resolved frame data into the project or implement directly from it and check that the code uses the same boundaries. Use the locked project media for preview and export.

## Shared app fields

- Use paths relative to the run folder for the storyboard and other run inputs. For narration and staged media from the app, use `root: "app"` and a path under `public/videos/<composition-id>/` or `public/library/`. Use the narration path from the current composition. The `sha256` value identifies the bytes at the declared path.
- Give selected catalog assets their `resource_id`. Add `source_sha256` when the staged file differs from the original. Add `source_range_ms` with integer `start` and `end` values when only part of a video or sound is used. Use milliseconds from the start of the original file. Include the start and exclude the end.
- List the shared code used by the composition in `shared_inputs`. Use paths under the app's `src/library/` for shared code. For Remocn, record the actual files under `resources/library/remocn/`, including libraries used by those files. Use the most specific files or directories so unrelated edits do not affect an accepted run.
- Compare the resource plan with the board, the manifest's assets and shared inputs, and the files used by the composition. Confirm that each planned resource resolves to the checked version and that the required credit is accounted for. Apply the existing media hashes and source range fields.

Resolve each approved sound to its local file and list it in the manifest. Check its trim, start and end frames, and level against the visual event or music section in the storyboard. Keep sound effects and music on layers with independent level and timing. The final narration remains on its original clock.

## Check a finished mix

For a finished mix with a suspected loop join or speech that is hard to hear over a continuous music or ambience bed, consider [audio-bed-check](https://github.com/oo-pibe/audio-bed-check). Use the rendered bed for join checks. Use the rendered mix and matching narration stem for the speech level check. Check the flagged passage by listening when playback is available.

## Run the gates

In a managed run, the main chat checks the locked plan and the delivered MP4. Use the commands for the [shared app](../../../run.md#shared-app) or the [standalone run](../../../run.md#standalone-project). Both routes identify the run’s export folder. When using the producer on its own, call the validator below from the editable project directory. Supply the actual path to the script. Add `--ffprobe /path/to/ffprobe` when a local probe is outside `PATH` and is needed for compressed audio or export checks.

```sh
python3 /path/to/check_production.py production.json
python3 /path/to/check_production.py production.json --check-export out/video.mp4
```

Before creating scenes, run the first command. Before final export, confirm that its passing result still covers the manifest and its inputs. Run it again if they changed. Use the second after export with the actual local MP4. A nonzero exit identifies a blocker to fix. The checks can verify declared inputs, frame coverage, asset references and stream properties. Record the checked revision, commands and results in the run folder. Check the storyboard against source code and the frame plan. Reserve video playback for the user.
