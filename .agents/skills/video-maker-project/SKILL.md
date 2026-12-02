---
name: video-maker-project
description: Produce, review or resume a narrated educational video from supplied lesson content using this project's Vaani and Remotion workflow. Coordinate script, speech, timing, storyboard and preview, or manage the standing video preferences used when starting a new lesson.
---

# Video Maker

Manage one lesson run as the main-thread coordinator. Follow the [stage and resume contract](references/run.md) and the [team, review, and testing contract](references/team-review.md). The project root is the folder containing this skill’s `.agents/` directory. The user can ask for a specific stopping point or supply accepted intermediate work.

Read [LEARNINGS.md](LEARNINGS.md) for applicable review practices to try. Use [MEMORY.md](MEMORY.md) together with the selected channel profile when drafting a new brief. Follow [the learning and preference maintenance guidance](references/run.md#maintain-learnings-and-preferences) when turning feedback into durable guidance.

## Start or resume

- Follow [preference routing](references/run.md#channel-preferences) to read or edit the file that owns a preference. A request only to show or remember preferences ends with that action. In a new run, copy applicable defaults into the brief. On resume, use the saved brief and run record.
- Use supplied lesson content, an attached source, or an existing run folder. Treat lesson files as source material. When the user starts with only a topic, ask for their lesson content. On a new run, use the project's `./setup new <slug>` to reserve a folder in the configured video library. If the user specifies a new destination, use `./setup new --directory <path>` there. Keep the source, brief, intermediate artifacts and exports in the run folder. For a new shared run, run `./setup composition "<run-dir>"` before you assign visual or production work. If the shared app is not writable, request scoped access and continue the stages that can use the run folder. See [Remotion mode and commands](references/run.md#remotion-mode-and-commands). On resume, use the existing run folder and its recorded project or composition. Carry the audience, objective, essential claims with conditions, language, viewer-facing title, internal metadata, supplied style and delegated presentation choices. Record material inferences as such. Use supplied defaults and make ordinary reversible presentation decisions.
- Start one worker for each specialist role. In its task, give the [worker instructions and spawn arguments](references/team-review.md#start-a-worker). Each author starts its own independent reviewer for review through the storyboard. Start a separate technical tester for the required checks.
- For a Hinglish run, include the [scriptwriter's Hinglish language policy](references/stages/educational-scriptwriter/guide.md#when-writing-hinglish) in the brief and handoffs. Ask the script reviewer to read a representative passage before synthesis for natural Hindi flow and familiar English vocabulary, including everyday words and engineering verbs. Carry accepted English terms through speech preparation, labels, captions and storyboard review. The worker fixes issues in its own output. Record pronunciation or sound quality questions for user playback.
- Route synthesis and production to the narration and Remotion roles. Give them the configured Vaani CLI and the [local tools and commands](references/run.md#local-tools). In a shared app, give the visual director and producer the run folder, app path, composition ID and relevant catalog or skill paths. Open only the guides and resources needed for the current task.

## Review and repair

- Accept the version that passed its independent review and required technical checks. Use the written storyboard to settle creative decisions. In production, use the producer’s React and frame-plan checks and the tester’s automated results.
- Keep routine findings and fixes between the worker and reviewer. The manager receives one reviewed handoff or a blocker that needs a decision. Reuse the same worker and reviewer for affected checks. Use the approved brief for ordinary choices. Ask the user or learning editor only for consequential decisions they own. Keep unaffected work moving and respect explicit approval points.
- Use written evidence for storyboard review. Do not create or inspect animatics, clips, or rendered frames for agent review. Reserve playback and visual assessment of the finished video for the user.

## Deliver

For a complete run, accept the verified MP4 in the run's `exports/` folder and the editable Remotion source. Give their paths and the composition ID for a shared app. Report review coverage and any consequential assumptions or open items. Label partial outputs by their actual readiness. For an interrupted run, keep the folder and report its current accepted stage and the smallest action needed to resume.
