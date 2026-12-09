# Stage and resume contract

Use the run-state helper for the [selected Remotion mode](#remotion-mode-and-commands). Use paths inside the run folder. Save pending issues and decisions in `decisions.md`. Keep the candidate, reviewer result, and test evidence tied to the same revision. Follow the [review contract](team-review.md).

```bash
python3 <helper> init <run-dir>
python3 <helper> status <run-dir>
python3 <helper> candidate <run-dir> brief --artifact source=lesson.md --artifact brief=brief.md
python3 <helper> accept <run-dir> brief --artifact source=lesson.md --artifact brief=brief.md --review reviews/brief.json
```

New run records require passing review evidence. Existing accepted records remain readable. Use `--review` for stages newly accepted or repaired under this workflow, including in older runs. Use the first pending or stale stage to resume. Reuse accepted artifacts when their inputs and identities still match. Imported work needs applicable review and provenance.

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

The main chat performs each stage and prepares evidence for its [review checklist](review-checklists.md).

| Stage | Main chat work and acceptance check | Artifact roles |
|---|---|---|
| `brief` | Save the source and brief for independent review. Snapshot material external inputs. | `source`, `brief` |
| `script` | Use the [scriptwriter guide](stages/educational-scriptwriter/guide.md). Write the master and export the spoken spans. Record effective narration settings before approval. Verify the spoken export and obtain script review before synthesis. | `master`, `speech`, `speech-settings` |
| `narration` | Generate the WAV and word timestamps. Check identity and timing bounds. Provide written review evidence and record open playback questions. | `audio`, `timestamps`, `vaani-job` |
| `analysis` | Use the [timing guide](stages/narration-analyzer/guide.md). Map the approved script to the recording. Check material occurrences, boundaries and uncertainty with the timing reviewer. | `analysis` |
| `board` | Use the Visual Director's [timed storyboard format](stages/visual-director/references/handoff.md#pass-2-timed-storyboard). Review scene states, timed motion, sound, and any conditions the build must preserve. Check the resource plan and screen copy. | `board`, `asset-resource-plan`, `asset-visual-samples`, and required source assets |
| `production` | Use the [Remotion producer guide](stages/remotion-video-producer/guide.md). Run preflight. Build and verify the independent screen-content review before export. Validate the MP4. Give the export to the user for playback. | `project`, `manifest`, `visual-evidence`, `mp4` |

Run the compact input checks from the selected run-state helper's scripts directory. Use the reports as evidence for script and narration reviews.

```bash
python3 <scripts>/check_inputs.py speech "<run-dir>/master.md" "<run-dir>/speech.txt"
python3 <scripts>/check_inputs.py narration "<run-dir>/narration.wav" "<run-dir>/narration.timestamps.json"
```

### Resource selection for every new run

1. Decide what the viewer needs to see and hear before you search. Read [Reuse first when building video scenes](reuse-first-production.md), including its sound planning examples, and the [resource guide](stages/resource-selection/guide.md).
2. Save `resource-plan.md` before you finalize the storyboard. Record selected parts, planned edits, and evidence for custom exceptions. Include the plan in the board candidate and acceptance with `--artifact asset-resource-plan=resource-plan.md`. Give it to the existing storyboard reviewer.
3. Before building, confirm that the prepared assets match the plan. Include the reuse decisions and any reusable parts added to the library in the existing production review. Recheck changed selections if they affect the board or production.

Earlier accepted boards remain valid under their original requirements. When revising a scene or starting new asset work, apply the reuse standard to the work in scope.

### Resource selection pilot

To opt in on a shared-app run, ask to “Use the resource selection pilot for this shared-app run” with `$video-maker-project` or `$video-maker`. Record the user's choice in `decisions.md` for resume. The pilot is off by default. In every workflow, make the Visual Director's cue decisions before asset search.

On resume, check the pilot before choosing the next stage from run-state status. If a board already exists, confirm its accepted artifacts include both the resource plan and its review. Check the verdict, plan digest, and current hashes of the selected files in the shared app. If the board predates the pilot or an input is missing or changed, reopen the board if it is still accepted and resolve the affected resource checks before using it. Keep the accepted upstream work that still applies.

1. Draft the visual direction after timing analysis. Use the [Visual Director handoff](stages/visual-director/references/handoff.md#pass-1-visual-direction) to record the cue decisions and material resource needs before searching.
2. Use the [resource guide](stages/resource-selection/guide.md) to find and prepare resources. Save `resource-plan.md` in the run folder. Obtain a passing [resource review](team-review.md#review-the-resource-plan) before finalizing the board. Record any custom exceptions or a justified decision to omit an optional cue.
3. Complete the timed board using the reviewed resource IDs. Include `--artifact asset-resource-plan=resource-plan.md --artifact asset-resource-review=reviews/resource-selection.json` in the existing board candidate and accept commands. These board inputs track the reviewed files during resume and production.
4. Use the usual board and production checks. When a selected item or a material part of its intended use changes, review the affected resource again and update the dependent board and production handoffs. Keep the accepted narration and timing analysis when they still apply.

## Local tools

Run `./setup doctor` from the project root to check the installation and get its Vaani, render browser, and FFprobe paths. If dependencies are missing, consult the project README and run setup as applicable. Use absolute tool paths when working in a video folder.

For narration, use the executable printed on the `Vaani:` line with the voice and flags recorded for this run. Setup defaults to a pinned GitHub checkout under `.runtime/vaani/` and can use an already installed Vaani via `vaani_dir`.

```bash
"<vaani>" synthesize --input "<run-dir>/speech.txt" --output "<run-dir>/narration.wav" --word-timestamps --json
"<vaani>" synthesize --resume "<Vaani job-dir>" --output "<run-dir>/narration.wav" --word-timestamps --json
```

Before script acceptance, record the effective settings for the approved spoken export:

```bash
python3 <scripts>/narration_provenance.py --vaani-dir "<vaani-dir>" \
  --speech "<run-dir>/speech.txt" --language hi --voice utkarsh \
  > "<run-dir>/speech-settings.json"
```

Use the same language, voice, seed, and audio normalization for synthesis. With
the older pinned Vaani installation, use its configured voice and omit the CLI
language flag if its help does not list that flag. Keep planned audio edits in
the run notes. For MCP, make one `generate_narration` call with `word_timestamps: true`.
Keep the call open until it returns the result or an error. Do not poll the
job or repeat setup checks while the call runs. Progress notifications are
optional and do not require a follow-up call. If a call fails, inspect its
result before you resume the same job or start a new one.

After narration, copy the completed `manifest_file` from the Vaani result into
the run folder as `vaani-job.json`. Include `--artifact vaani-job=vaani-job.json`
in both the narration candidate and acceptance commands. Use the exact WAV and
timestamp JSON from this job. The helper checks the approved speech and
settings, model and voice profile, plus both output digests. If the voice,
reference, or speech changes, create a new settings file and approve it before
generating a new narration. Record the source pair before editing its timing.
If you edit the audio later, derive the timing analysis from the edited clock
and keep the source pair and edit evidence.

If Vaani reports that Metal is unavailable in the sandbox, use a scoped local execution approval when available. A WAV and matching timestamp file made by the same command in Terminal can also be used after the usual handoff checks.

If recognition comes back in the wrong language or largely unrelated to the speech, keep the recording and inspect Vaani's effective Whisper language and the sidecar warnings. A successful process and matching audio hash can still accompany unusable timing. Recover timing with a compatible local configuration or leave the affected timing unresolved. Preserve the authored lesson language and keep any draft dependent on those times marked as such.

For short videos, check important spoken terms in a short take and use the result to choose pronunciation guidance. Treat ASR spellings as estimates. Check cadence on the selected take. When there is time after the last line, show a specific detail the viewer can inspect or use a shorter hold if the required duration allows it. If you change the audio timing, derive cues from the final audio and record how you measured or adjusted them.

## Remotion mode and commands

For a new run, `./setup new` records the app in `remotion_dir` when configured, even when `--directory` puts the run elsewhere. Use `./setup new --standalone` to select standalone production explicitly. If the user supplies a project, use that project and its supported run mode. When resuming, use the app and composition ID recorded in `remotion.json` or the accepted standalone project. Use the browser and FFprobe for that app or project. Open Studio for the user when the user requests a preview.

### Shared app

Run `./setup composition "<run-dir>"` from the Video Maker project root. It prints the editable composition path and writes `remotion.json` in the run folder. Read the app's `AGENTS.md` and the relevant local Remotion skill. Run `./setup doctor --run-dir "<run-dir>"` to check the chosen folder and shared app separately. If app registration fails because of write access, request scoped access for registration and keep accepted upstream work. Follow [resource selection for every new run](#resource-selection-for-every-new-run). Use `./setup resources "<run-dir>" --type <resource-type> <search-terms>` and the [asset instructions](stages/remotion-video-producer/references/assets.md) before choosing resources.

Write the production manifest in the run folder. Keep the source and selected shared dependencies in the app. Copy the required media into the app's `public/` paths and verify each copy against the recorded hash. Use the saved composition ID in all Remotion commands.

```bash
# From the Remotion app root
npm run studio
# Use the managed export command below for a deliverable MP4.

# From the Video Maker project root
python3 "<skill>/scripts/check_production.py" "<run-dir>/production.json" --shared --ffprobe "<ffprobe>"
python3 "<skill>/scripts/check_production.py" "<run-dir>/production.json" --shared --ffprobe "<ffprobe>" --check-export "exports/<video>.mp4"
```

Run the first validator command before building. Before export, fingerprint the built project and manifest with `candidate <run-dir> production` and obtain the passing screen-content review. Use a new output path for a new revision unless the user requests replacement. After the export check, use the following artifact arguments when accepting production.

```bash
--artifact project=remotion.json --artifact manifest=production.json --artifact visual-evidence=checks/build-frames --artifact mp4=exports/<video>.mp4 --review reviews/production.json
```

### Standalone project

For a new standalone project, run `./setup scaffold "<run-dir>"` from the project root. This copies the pinned starter to `remotion-project/`. Export from the editable project. Use the [production validator](../scripts/check_production.py) for standalone preflight and export checks.

Use the [managed export command](#managed-export) for the deliverable MP4.

Run the validator from the editable project:

```bash
python3 "<skill>/scripts/check_production.py" production.json --ffprobe "<ffprobe>" --export-root "<run-dir>" --check-export "exports/<video>.mp4"
```

Use the real composition ID if it differs from the starter's `Video`. If the render browser reports a macOS Mach port permission error, retry the scoped render command with local execution approval when available. The validator checks the MP4 in the run's `exports/` folder. Accept that file after validation. Preserve earlier exports when delivering a new revision unless the user requests replacement.

Use the built editable directory as `project` and its `production.json` as `manifest` for the screen-review candidate and production acceptance. Store review files outside the editable project.

## Managed export

For a new run, include `--artifact asset-visual-samples=checks/board-frames` in the board candidate and acceptance. Follow the [rendered scene review](team-review.md#review-rendered-scenes). Use these same three source artifacts for the production candidate, managed export, and production acceptance. Add the MP4 artifact only when accepting production.

```bash
python3 -B <scripts>/managed_export.py "<run-dir>" \
  --artifact project=remotion.json --artifact manifest=production.json \
  --artifact visual-evidence=checks/build-frames --review reviews/production.json \
  --output exports/<video>.mp4 --browser-executable "<browser>"
```

For a standalone run, set the project to the editable directory and the manifest to its `production.json`. Supply `--composition` if its ID differs from `Video`. Use the project helper for a shared Remotion run and the installed helper for an installed standalone run. Use the media validator on the rendered MP4 before acceptance and delivery.

## Changes after acceptance

Reopen a stage before deliberately repairing it when its recorded files still match. Use `python3 <helper> reopen <run-dir> <stage> --reason "short reason"`. Keep accepted upstream work. Reaccept the stage after its checks pass. If exact bytes and relevant inputs are unchanged, dependent work may stay reusable. A visual-only fix should leave narration and analysis untouched. A change in speech or voice reopens audio and timestamps. A changed master reopens analysis even when the spoken export is identical. Reuse the reviewer for the affected checks and repeat the applicable local tests. Review a reused downstream artifact again if a new finding changes what it communicates.

Call out what blocks delivery when a critical source, cue, asset, environment or editorial decision is unresolved. Timing uncertainty can support a wider storyboard cue if it preserves meaning and the director can justify it from the evidence. A cue-relative board or an exploratory render with unresolved decisions is a draft.
