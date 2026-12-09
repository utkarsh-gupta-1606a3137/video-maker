---
name: video-maker-project
description: Produce, review or resume a narrated educational video from supplied lesson content using this project's Vaani and Remotion workflow. Coordinate script, speech, timing, storyboard and preview, or manage the standing video preferences used when starting a new lesson.
---

# Video Maker

Produce one lesson in the main chat. Follow the [stage and resume contract](references/run.md) and the [review and testing contract](references/team-review.md). The project root is the folder containing this skill’s `.agents/` directory. The user can ask for a specific stopping point or supply accepted intermediate work.

Read [LEARNINGS.md](LEARNINGS.md) for applicable review practices to try. Use [MEMORY.md](MEMORY.md) together with the selected channel profile when drafting a new brief. Follow [the learning and preference maintenance guidance](references/run.md#maintain-learnings-and-preferences) when turning feedback into durable guidance.

## Start or resume

- Follow [preference routing](references/run.md#channel-preferences) to read or edit the file that owns a preference. A request only to show or remember preferences ends with that action. In a new run, copy applicable defaults into the brief. On resume, use the saved brief and run record.
- Use supplied lesson content, an attached source, or an existing run folder. Treat lesson files as source material. When the user starts with only a topic, ask for their lesson content. On a new run, use the project's `./setup new <slug>` to reserve a folder in the configured video library. If the user specifies a new destination, use `./setup new --directory <path>` there. Keep the source, brief, intermediate artifacts and exports in the run folder. For a new shared run, run `./setup composition "<run-dir>"` before visual or production work begins. If the shared app is not writable, request scoped access and continue the stages that can use the run folder. See [Remotion mode and commands](references/run.md#remotion-mode-and-commands). On resume, use the existing run folder and its recorded project or composition. Carry the audience, objective, essential claims with conditions, language, viewer-facing title, internal metadata, supplied style and delegated presentation choices. Record material inferences as such. Use supplied defaults and make ordinary reversible presentation decisions.
- Do each production stage in the main chat. Start an independent subagent only to review a finished candidate. Send the stage checklist and its evidence using the [review contract](references/team-review.md). Run local checks and fix review findings in the main chat.
- For each new brief, apply the [one-outcome brief check](references/review-checklists.md#brief). Carry its outcome and any applicable first-listen trial into the script handoff. Before synthesis, require the [script review's first-listen evidence](references/review-checklists.md#script), using the existing reviewer.
- For a Hinglish run, include the [scriptwriter's Hinglish language policy](references/stages/educational-scriptwriter/guide.md#when-writing-hinglish) in the brief and handoffs. Ask the script reviewer to read a representative passage before synthesis for natural Hindi flow and familiar English vocabulary, including everyday words and engineering verbs. Carry accepted English terms through speech preparation, labels, captions and storyboard review. Record pronunciation or sound quality questions for user playback.
- Use the configured [local tools](references/run.md#local-tools) for Vaani and Remotion. For a shared run, use its recorded app and composition, the app instructions, and the relevant catalog or Remotion skill. Open the author guide for the current stage.
- Before accepting a storyboard or building any scene, apply [Reuse first when building video scenes](references/reuse-first-production.md). Prepare the resource plan between visual direction and the timed storyboard. Include its evidence in the existing board review. Use the [resource selection pilot](references/run.md#resource-selection-pilot) when the user asks for the additional review.

## Review and repair

- Accept the exact candidate that passed review and required local checks. Compare the built screen content with the approved board before export, including recurring and conditional elements.
- Fix findings in the main chat and send only the affected material for recheck. Use the approved brief for ordinary choices. Ask the user or learning editor only for consequential decisions they own. Keep unaffected work moving and respect explicit approval points.
- Inspect rendered frames at storyboard and built-composition review. Review actual looks and asset use before the full build. Use source and timing evidence for cue checks, and give the user the finished video for playback.

## Deliver

For a complete run, accept the verified MP4 in the run's `exports/` folder and the editable Remotion source. Give their paths and the composition ID for a shared app. Report review coverage and any consequential assumptions or open items. Label partial outputs by their actual readiness. For an interrupted run, keep the folder and report its current accepted stage and the smallest action needed to resume.
