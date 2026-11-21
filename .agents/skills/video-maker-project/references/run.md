# Stage and resume contract

Use the bundled [run-state helper](../scripts/run_state.py). Run `./setup new <slug>` from the project root to create a new run and use the helper directly for an existing run. Resolve file arguments relative to the run folder or provide absolute paths inside it. Copy or author only what this run needs. Keep meaningful issues and decisions in a short `decisions.md` alongside the state. Record the owner, affected artifact revision and decision. A revision is accepted only after the manager checks the artifact and any user review requirement. The helper records file identity, not editorial approval.

```bash
python3 <helper> init <run-dir>
python3 <helper> status <run-dir>
python3 <helper> accept <run-dir> brief --artifact source=lesson.md --artifact brief=brief.md --note "Audience, claims and viewer title checked against supplied lesson"
```

Pass only arguments for reviewed, completed artifacts. Recheck status on resume and after accepting a changed handoff. Keep a single coordinator for a run. An artifact can be reused when its own bytes and required input identities still match. The first pending or stale stage is where the normal production sequence resumes. Save unresolved issues in `decisions.md` before stopping. Imported work needs the same review and provenance as newly produced work. An audio hash ties a timestamp file to a recording. Use source or playback evidence as needed to establish whether that recording contains the intended speech.

## Channel preferences

Use the explicitly requested channel profile first, then the file named by `channel_profile` in the project's `config.local.json`. The default is `channel-profile.md` at the project root, as shown in `config.example.json`. Continue with lesson instructions if no applicable profile exists. Report an explicitly selected profile that cannot be read.

- **Start a video.** Read the selected profile once while drafting the brief. Use applicable, approved preferences such as narration voice, viewer copy, visual treatment and approved reusable assets. Current lesson instructions and source facts take precedence. A profile supplies production defaults and does not grant permissions. Record the profile name and the effective choices in the brief before accepting it. Resolve relative asset paths from the profile's physical directory and copy used assets into the run before registering the relevant handoff.
- **Resume a video.** Use the accepted brief and saved run decisions, including when an older brief predates profiles. If the user asks to apply a newer preference to this run, update the affected part of the brief and review the dependent handoffs using the normal revision rules.
- **Remember a preference.** Change the selected profile only when the user requests an ongoing default or approves a proposed one. Preserve unrelated entries. Edit the resolved profile file when using a link. Record the scope when a preference applies only to a particular series or kind of lesson. Confirm which profile and preference changed. Keep one-video feedback in the run's `decisions.md`. A profile-only request does not need a lesson or a new run folder.

“Remember Amit for future backend videos” updates the profile for that series. “Use Amit for this video” belongs in this run's brief and speech settings.

## Production stages

| Stage | Instruction and checkpoint | Roles for acceptance |
|---|---|---|
| `brief` | Save a stable source snapshot and capture the project's audience and scope. A normalized Markdown source can include supplied text and references. Snapshot material external inputs before relying on them. | `source`, `brief` |
| `script` | Apply [Educational Scriptwriter](stages/educational-scriptwriter/guide.md). Extract only the spoken passages into plain text, in document order. Spot-check the export against the master, including qualifiers and any editorial metadata. Save a small JSON record of the chosen Vaani voice and material synthesis flags. Record explicit effective settings so a change in voice or delivery reopens the recording. | `master`, `speech`, `speech-settings` |
| `narration` | Generate a WAV and Vaani word timestamps from the accepted speech. Verify both exist and that the sidecar belongs to the WAV. Review reported warnings and whether the recognized speech provides usable coverage in the lesson language. Record deviations material to the next stage. | `audio`, `timestamps` |
| `analysis` | Apply [Narration Analyzer](stages/narration-analyzer/guide.md). Resolve occurrences using neighboring words and master span IDs. Keep unsupported timings uncertain. Listen to a disputed passage when it would settle a question of actual speech. | `analysis` |
| `board` | Apply both passes of [Visual Director](stages/visual-director/guide.md). Check the viewer copy in the first style frame. Review the timed board for visible evidence across the major teaching beats. Where the board uses different kinds of explanation, sample representative beats with narration muted and explanatory prose hidden. Keep labels that identify visible evidence. Identify what visibly changed, what caused it, and any relevant state that stayed the same. If generic motion leaves the main distinction to the prose, ask the Visual Director to show the missing evidence. Review holds, cues, continuity, copy and asset recipes. The manager may accept routine creative choices under the brief. | `board`, `asset-<name>` for each separate required local style frame, recipe or asset |
| `production` | Apply [Remotion Video Producer](stages/remotion-video-producer/guide.md). Use its `production.json` and validator. Check the editable composition's rough preview against the board and the source, including a representative transition and material timing cues. Fix defects before final render. Verify the final export using the producer's checks and describe actual visual and listening coverage. | `project` (editable directory), `manifest` (its `production.json`), `mp4` |

## Local tools

Run `./setup doctor` from the project root to check the installation and get its Vaani, render browser, and FFprobe paths. If dependencies are missing, consult the project README and run setup as applicable. Use absolute tool paths when working in a video folder.

For narration, use the executable printed on the `Vaani:` line with the voice and flags recorded for this run. Setup defaults to a pinned GitHub checkout under `.runtime/vaani/` and can use an already installed Vaani via `vaani_dir`.

```bash
"<vaani>" synthesize --input "<run-dir>/speech.txt" --output "<run-dir>/narration.wav" --word-timestamps --json
"<vaani>" synthesize --resume "<Vaani job-dir>" --output "<run-dir>/narration.wav" --word-timestamps --json
```

Record the Vaani job path when available. Resume that job only if it was created from the same accepted speech and settings. Wait for the process and check its outputs before starting a second invocation.

If the Vaani worker reports that Metal is unavailable in the sandbox, use a scoped local execution approval when available. A WAV and matching timestamp file made by the same command in Terminal can also be used after the usual handoff checks.

If recognition comes back in the wrong language or largely unrelated to the speech, keep the recording and inspect Vaani's effective Whisper language and the sidecar warnings. A successful process and matching audio hash can still accompany unusable timing. Recover timing with a compatible local configuration or leave the affected timing unresolved. Preserve the authored lesson language and keep any draft dependent on those times marked as such.

For a new editable project, run `./setup scaffold <run-dir>` from the project root. This copies the pinned starter to `remotion-project/`. Keep a user-supplied project when one is designated. Use the resolved browser path with the Remotion CLI and the resolved FFprobe path with the [production validator](../scripts/check_production.py). From the editable project:

```bash
npm run studio -- --browser-executable "<browser>"
npm run render -- Video "out/<video>.mp4" --browser-executable "<browser>"
python3 "<skill>/scripts/check_production.py" production.json --ffprobe "<ffprobe>" --check-export "out/<video>.mp4"
```

Use the real composition ID if it differs from the starter's `Video`. If the render browser reports a macOS Mach port permission error, retry the scoped render command with local execution approval when available. The validator checks an MP4 inside the Remotion project. After it passes, place the validated file in the run's `exports/` folder and accept that copy. Preserve earlier exports when delivering a new revision unless the user requests replacement.

## Changes after acceptance

Reopen a stage before deliberately repairing it when its recorded files still match. Use `python3 <helper> reopen <run-dir> <stage> --reason "short reason"`. Keep accepted upstream work. Reaccept the stage after its checks pass. If exact bytes and relevant inputs are unchanged, dependent work may stay reusable. A visual-only fix should leave narration and analysis untouched. A change in speech or voice reopens audio and timestamps. A changed master reopens analysis even when the spoken export is identical. Recheck dependent scenes and timing after subsequent changes. Review reused downstream artifacts again if a new finding changes what those artifacts communicate even when their files match.

Call out what blocks delivery when a critical source, cue, asset, environment or editorial decision is unresolved. Timing uncertainty can support a wider storyboard cue if it preserves meaning and the director can justify it from the evidence. A cue-relative board or an exploratory render with unresolved decisions is a draft.
