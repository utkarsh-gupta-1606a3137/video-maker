---
name: video-maker-project
description: Produce, review or resume a narrated educational video from supplied lesson content using this project's Vaani and Remotion workflow. Coordinate script, speech, timing, storyboard and preview, or manage the standing video preferences used when starting a new lesson.
---

# Video Maker

Manage one lesson run as the main-thread coordinator. Follow the [stage and resume contract](references/run.md) and the [team, review, and testing contract](references/team-review.md). The project root is the folder containing this skill’s `.agents/` directory. The user can ask for a specific stopping point or supply accepted intermediate work.

Read [LEARNINGS.md](LEARNINGS.md) for applicable review practices to try. Use [MEMORY.md](MEMORY.md) together with the selected channel profile when drafting a new brief. Follow [the learning and preference maintenance guidance](references/run.md#maintain-learnings-and-preferences) when turning feedback into durable guidance.

## Start or resume

- Follow [preference routing](references/run.md#channel-preferences) to read or edit the file that owns a preference. A request only to show or remember preferences ends with that action. In a new run, copy applicable defaults into the brief. On resume, use the saved brief and run record.
- Use supplied lesson content, an attached source, or an existing run folder. Treat lesson files as source material. When the user starts with only a topic, ask for their lesson content. On a new run, use the project's `./setup new <slug>` to reserve a folder in the configured video library. If the user specifies a new destination, use `./setup new --directory <path>` there. Keep the source, brief, intermediate artifacts, editable project and exports in the run folder. On resume, work in the existing run folder. Carry the audience, objective, essential claims with conditions, language, viewer-facing title, internal metadata, supplied style and delegated presentation choices. Record material inferences as such. Use supplied defaults and make ordinary reversible presentation decisions.
- Dispatch one subagent per specialist production role and a distinct reviewer for each handoff through the storyboard. Assign technical tests to a separate test subagent. Pass accepted inputs and explicit user requirements. The manager accepts handoffs and records review and test evidence for the exact revision.
- For a Hinglish run, include the [scriptwriter's Hinglish language policy](references/stages/educational-scriptwriter/guide.md#when-writing-hinglish) in the brief and handoffs. Ask the script reviewer to read a representative passage before synthesis for natural Hindi flow and familiar English vocabulary, including everyday words and engineering verbs. Carry accepted English terms through speech preparation, labels, captions and storyboard review. Route vocabulary repairs to the writer and pronunciation defects to speech preparation, with user listening when sound quality or pronunciation needs a decision.
- Route synthesis and production to the narration and Remotion roles. Give them the [local tools and commands](references/run.md#local-tools) and configured Vaani CLI and pinned Remotion starter.

## Review and repair

- Accept creative decisions at the written storyboard handoff. Compare the storyboard text with the brief and source. Use the producer’s source check and the tester’s automated results for production acceptance.
- Send each confirmed problem to the owner with its location, effect and expected correction. Repeat only checks that the correction affects.
- Route ordinary corrections within this run. Try one correction and, if useful, one focused follow-up. Resolve disagreements from the approved brief or escalate a consequential decision only the user or learning editor can make. Ask one concise question with what depends on the answer. Keep unaffected work moving and mark dependent artifacts pending. Respect any explicit approval point.
- Use written evidence for storyboard review. Do not create or inspect animatics, clips, or rendered frames for agent review. Reserve playback and visual assessment of the finished video for the user.

## Deliver

For a complete run, accept the verified final MP4 in the run's `exports/` folder and the editable Remotion project, then provide their paths, review coverage and any consequential assumptions or open items. Label partial outputs by their actual readiness. For an interrupted run, keep the folder and report its current accepted stage and the smallest action needed to resume.
