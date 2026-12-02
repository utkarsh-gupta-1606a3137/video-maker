# Stage and resume contract

Use the bundled [run-state helper](../scripts/run_state.py). Run `./setup new <slug>` from the project root to create a new run and use the helper directly for an existing run. Resolve file arguments relative to the run folder or provide absolute paths inside it. Copy or author only what this run needs. Keep meaningful issues and decisions in a short `decisions.md` alongside the state. Record the owner, affected artifact revision and decision. The manager accepts a revision after confirming that the relevant reviewer and tester reports cover those files and that any user approval is complete. Record the report paths in the acceptance note. The helper records file identity. The reports provide review and test evidence.

```bash
python3 <helper> init <run-dir>
python3 <helper> status <run-dir>
python3 <helper> accept <run-dir> brief --artifact source=lesson.md --artifact brief=brief.md --note "Brief review passed. Evidence in reviews/brief.md"
```

Pass only arguments for completed artifacts with the applicable independent review and technical test evidence recorded. Recheck status on resume and after accepting a changed handoff. Keep a single coordinator for a run. An artifact can be reused when its own bytes and required input identities still match. The first pending or stale stage is where the normal production sequence resumes. Save unresolved issues in `decisions.md` before stopping. Imported work needs the same review and provenance as newly produced work. Use an audio hash to verify recording identity. Use the transcript and approved speech text to check wording. Record any open playback questions for the user.

## Team and independent checks

Apply the [team, review, and testing contract](team-review.md). The author runs the required independent review and sends one reviewed handoff. The separate tester records applicable technical results. The manager advances the run after the checks pass.

## Channel preferences

Use the explicitly requested channel profile first, then the file named by `channel_profile` in the project's `config.local.json`. The default is `channel-profile.md` at the project root, as shown in `config.example.json`. Use applicable workflow memory and lesson instructions when no profile exists. Report an explicitly selected profile that cannot be read.

- **Start a video.** Read [workflow memory](../MEMORY.md) and the selected profile while drafting the brief. Use scoped workflow preferences as defaults and apply channel-specific choices from the selected profile. Current lesson instructions and source facts take precedence. Preferences supply defaults and do not grant permissions. Record the source and effective choices in the brief before accepting it. Resolve relative asset paths from the profile's physical directory and copy used assets into the run before registering the relevant handoff.
- **Carry forward visual standards.** Apply the selected visual style and visual explanation standard during written storyboard review.
- **Choose a visual style.** When a named or available style is relevant, consult the [visual style library](visual-styles.md). Record the chosen style and lesson-specific adaptations in the brief.
- **Resume a video.** Use the accepted brief and saved run decisions, including when an older brief predates profiles. If the user asks to apply a newer preference to this run, update the affected part of the brief and review the dependent handoffs using the normal revision rules.
- **Remember a preference.** Use Video Maker's `MEMORY.md` for shared workflow defaults, the selected profile for channel-specific defaults, and a specialist's `MEMORY.md` for choices specific to that role. Change standing preferences when the user requests or approves them. Edit the resolved profile file when using a link. Record the choice and its scope once in the owning file. Keep one-video choices in the run's `decisions.md`. A preference-only request does not need a lesson or a new run folder.

“Remember Amit for future backend videos” updates the profile for that series. “Use Amit for this video” belongs in this run's brief and speech settings.

## Maintain learnings and preferences

- When reviewing a completed run or receiving later feedback, identify any concrete
  issue that changes a future decision. Keep run-specific evidence in
  `decisions.md` when working in the run. Put the reusable trial in the owning
  skill's `LEARNINGS.md` when updating the skills is in scope. Capture the
  observation, affected scope, proposed practice, and what to check on another
  use. Record reports and verified findings as such. A run without a new lesson
  needs no entry.
- Prefer an edit to the existing entry when new evidence refines the same
  learning. Tie it to a specific stage and use its review condition in the
  existing handoff review. Keep detailed worked examples in
  `references/learnings/` and link them from the entry that uses them.
- When use across examples supports a stable practice and skill maintenance is
  authorized, incorporate its distilled guidance into the owning `SKILL.md`
  or its regular reference. Remove the promoted or superseded trial and link any
  supporting example that still serves the core instruction. An empty learnings
  file is a valid state.
- Keep `MEMORY.md` for approved choices among acceptable approaches. Larger
  preference references may live under `references/memory/`. A preference
  remains scoped to its owner and is separate from promotion of a trial.

## Production stages

| Stage | Instruction and checkpoint | Roles for acceptance |
|---|---|---|
| `brief` | The manager saves the source and brief for independent review. Snapshot material external inputs before relying on them. | `source`, `brief` |
| `script` | The Educational Scriptwriter authors the master and spoken export. Its reviewer checks the lesson logic, high-density phrasing, visual evidence, and source coverage before synthesis. The test role confirms the spoken export matches the master. Before script acceptance, obtain the effective speech settings from the Narration Producer. | `master`, `speech`, `speech-settings` |
| `narration` | The Narration Producer uses the accepted speech settings, generates the WAV and word timestamps, and reports any engineered gaps. The narration reviewer checks wording, timestamp-derived pace, and gap reports. Record audible delivery as a user playback question. The technical tester checks the recording identity, warnings, and usable timestamp coverage. | `audio`, `timestamps` |
| `analysis` | The Narration Analyzer maps script spans to the accepted recording, identifies ambiguous cues, and reports pacing evidence. Its reviewer checks material mappings and uncertainty. Route technical timing validation to the test role. | `analysis` |
| `board` | Review the written storyboard for visible objects, exact screen text, setup, action, result, continuity and cue timing. Resolve creative questions before production. | `board`, plus separately required source assets |
| `production` | Build the approved storyboard in Remotion. The producer compares React source and the frame plan with the board. The tester runs automated preflight and export checks. Give the export to the user for playback. | `project`, `manifest` and `mp4` as specified under [Remotion mode and commands](#remotion-mode-and-commands). |

## Local tools

Run `./setup doctor` from the project root to check the installation and get its Vaani, render browser, and FFprobe paths. If dependencies are missing, consult the project README and run setup as applicable. Use absolute tool paths when working in a video folder.

For narration, use the executable printed on the `Vaani:` line with the voice and flags recorded for this run. Setup defaults to a pinned GitHub checkout under `.runtime/vaani/` and can use an already installed Vaani via `vaani_dir`.

```bash
"<vaani>" synthesize --input "<run-dir>/speech.txt" --output "<run-dir>/narration.wav" --word-timestamps --json
"<vaani>" synthesize --resume "<Vaani job-dir>" --output "<run-dir>/narration.wav" --word-timestamps --json
```

Before script acceptance, ask the Narration Producer for the voice, language, effective Vaani settings, and planned post-processing. Reuse that worker for synthesis when the script and settings are accepted. Record a proposed pause only when it supports a concrete viewer task. Record the Vaani job path when available. Resume that job only if it was created from the same accepted speech and settings. Wait for the process and check its outputs before starting a second invocation.

If the Vaani worker reports that Metal is unavailable in the sandbox, use a scoped local execution approval when available. A WAV and matching timestamp file made by the same command in Terminal can also be used after the usual handoff checks.

If recognition comes back in the wrong language or largely unrelated to the speech, keep the recording and inspect Vaani's effective Whisper language and the sidecar warnings. A successful process and matching audio hash can still accompany unusable timing. Recover timing with a compatible local configuration or leave the affected timing unresolved. Preserve the authored lesson language and keep any draft dependent on those times marked as such.

For short videos, check important spoken terms in a short take and use the result to choose pronunciation guidance. Treat ASR spellings as estimates. Check cadence on the selected take. When there is time after the last line, show a specific detail the viewer can inspect or use a shorter hold if the required duration allows it. If you change the audio timing, derive cues from the final audio and record how you measured or adjusted them.

## Remotion mode and commands

For a new run, `./setup new` records the app in `remotion_dir` when configured, even when `--directory` puts the run elsewhere. Use `./setup new --standalone` to select standalone production explicitly. If the user supplies a project, use that project and its supported run mode. When resuming, use the app and composition ID recorded in `remotion.json` or the accepted standalone project. Use the browser and FFprobe for that app or project. Open Studio for the user when the user requests a preview.

### Shared app

Run `./setup composition "<run-dir>"` from the Video Maker project root. It prints the editable composition path and writes `remotion.json` in the run folder. Give the skills the app's `AGENTS.md` and the relevant paths under `.agents/skills/` because the app is a separate project. Run `./setup doctor --run-dir "<run-dir>"` to check the chosen folder and shared app separately. If app registration fails because of write access, request scoped access for registration and keep accepted upstream work. Use `./setup resources "<run-dir>" --type image <search-terms>` and the [asset instructions](stages/remotion-video-producer/references/assets.md) before selecting media.

Write the production manifest in the run folder. Keep the source and selected shared dependencies in the app. Copy the required media into the app's `public/` paths and verify each copy against the recorded hash. Use the saved composition ID in all Remotion commands.

```bash
# From the Remotion app root
npm run studio
npm run render -- "<composition-id>" "<run-dir>/exports/<video>.mp4" --browser-executable "<browser>"

# From the Video Maker project root
python3 "<skill>/scripts/check_production.py" "<run-dir>/production.json" --shared --ffprobe "<ffprobe>"
python3 "<skill>/scripts/check_production.py" "<run-dir>/production.json" --shared --ffprobe "<ffprobe>" --check-export "exports/<video>.mp4"
```

Run the first validator command before building. Use a new output path for a new revision unless the user requests replacement. After the export check, use the following artifact arguments when accepting production.

```bash
--artifact project=remotion.json --artifact manifest=production.json --artifact mp4=exports/<video>.mp4
```

### Standalone project

For a new standalone project, run `./setup scaffold "<run-dir>"` from the project root. This copies the pinned starter to `remotion-project/`. Export from the editable project. Use the [production validator](../scripts/check_production.py) for standalone preflight and export checks.

```bash
npm run render -- Video "out/<video>.mp4" --browser-executable "<browser>"
```

The separate test role runs the validator from the same editable project:

```bash
python3 "<skill>/scripts/check_production.py" production.json --ffprobe "<ffprobe>" --check-export "out/<video>.mp4"
```

Use the real composition ID if it differs from the starter's `Video`. If the render browser reports a macOS Mach port permission error, retry the scoped render command with local execution approval when available. The validator checks an MP4 inside the Remotion project. After it passes, place the validated file in the run's `exports/` folder and accept that copy. Preserve earlier exports when delivering a new revision unless the user requests replacement.

Accept the standalone editable directory as `project` and its `production.json` as `manifest`.

## Changes after acceptance

Reopen a stage before deliberately repairing it when its recorded files still match. Use `python3 <helper> reopen <run-dir> <stage> --reason "short reason"`. Keep accepted upstream work. Reaccept the stage after its checks pass. If exact bytes and relevant inputs are unchanged, dependent work may stay reusable. A visual-only fix should leave narration and analysis untouched. A change in speech or voice reopens audio and timestamps. A changed master reopens analysis even when the spoken export is identical. Give an affected revision back to its original owner. The owner reuses its reviewer if review applies. The tester repeats affected technical checks. Review a reused downstream artifact again if a new finding changes what it communicates.

Call out what blocks delivery when a critical source, cue, asset, environment or editorial decision is unresolved. Timing uncertainty can support a wider storyboard cue if it preserves meaning and the director can justify it from the evidence. A cue-relative board or an exploratory render with unresolved decisions is a draft.
