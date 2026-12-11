---
name: video-maker-project
description: Produce, review or resume a narrated educational video from supplied lesson content using this project's Vaani and Remotion workflow. Coordinate script, speech, timing, storyboard and preview, or use feedback from a finished lesson to update trials and standing video preferences.
---

# Video Maker

Produce one lesson in the main chat. Use the [production stages](references/run.md#production-stages) to find the author guide, checks and outputs for the current stage. Use the [review contract](references/team-review.md) for independent reviews. The project root is the folder containing this skill’s `.agents/` directory. The user can ask for a specific stopping point or supply accepted intermediate work.

For production, read [workflow trials](LEARNINGS.md) for practices that apply to this lesson. When drafting a new brief, read [workflow preferences](MEMORY.md) and the selected channel profile. Follow [the learning and preference maintenance guidance](references/run.md#maintain-learnings-and-preferences) when turning feedback into durable guidance.

## Start or resume

Create every new video as a composition in the configured shared Remotion app. Use that app for previews and exports. The [resume instructions](references/run.md#standalone-project) cover older runs that already have an editable project.

- Follow [preference routing](references/run.md#channel-preferences) to read or edit the file that owns a preference. A request only to show or remember preferences ends with that action. In a new run, copy applicable defaults into the brief. On resume, use the saved brief and run record.
- Use supplied lesson content, an attached source, or an existing run folder. If the user gives only a topic, ask for their lesson content. For a new run, use `./setup new <slug>` or `./setup new --directory <path>`. Run `./setup composition "<run-dir>"` before visual or production work. If setup or access blocks that step, follow the [shared-app recovery instructions](references/run.md#remotion-mode-and-commands). Keep the source, brief, intermediate files and exports in the run folder. On resume, follow its saved binding or editable source. Carry forward the audience, objective, essential claims and conditions, language, viewer title, internal metadata, style and delegated choices. Record material inferences and use applicable defaults.
- Do each production stage in the main chat. Start an independent subagent only to review a finished candidate. Send the stage checklist and its evidence using the [review contract](references/team-review.md). Run local checks and fix review findings in the main chat.
- For each new brief, apply the [brief checks](references/review-checklists.md#brief). Carry its outcome, example choice, and first-listen trial into the script handoff. Before synthesis, require the [script review](references/review-checklists.md#script) to pass the story and first-listen checks for the exact script. Use the existing reviewer.
- For a Hinglish run, include the [scriptwriter's Hinglish language policy](references/stages/educational-scriptwriter/guide.md#when-writing-hinglish) in the brief and handoffs. Ask the script reviewer to read a representative passage before synthesis for natural Hindi flow and familiar English vocabulary, including everyday words and engineering verbs. Carry accepted English terms through speech preparation, labels, captions and storyboard review. Record pronunciation or sound quality questions for user playback.
- Use the configured [local tools](references/run.md#local-tools) for Vaani and Remotion. Use the recorded composition, the app instructions and its catalog or relevant Remotion skill for shared-app work. Use the role guides bundled with this project for its runs.
- Before accepting a storyboard or building any scene, apply [Reuse first when building video scenes](references/reuse-first-production.md). Prepare the resource plan between visual direction and the timed storyboard. Include its evidence in the existing board review. Use the [resource selection pilot](references/run.md#resource-selection-pilot) when the user asks for the additional review.

## Review and repair

- Accept the exact candidate that passed review and required local checks. Compare the built screen content with the approved board before export, including recurring and conditional elements.
- Fix findings in the main chat and send only the affected material for recheck. Use the approved brief for ordinary choices. Ask the user or learning editor only for consequential decisions they own. Keep unaffected work moving and respect explicit approval points.
- Inspect rendered frames at storyboard and built-composition review. Review actual looks and asset use before the full build. Use source and timing evidence for cue checks, and give the user the finished video for playback.

## Deliver

For a complete run, accept the verified MP4 in the run's `exports/` folder and the editable Remotion source. Give their paths and the composition ID for a shared app. Report review coverage and any consequential assumptions or open items. Label partial outputs by their actual readiness. For an interrupted run, keep the folder and report its current accepted stage and the smallest action needed to resume.
