---
name: video-maker-project
description: Produce, review or resume a narrated educational video from supplied lesson content using this project's Vaani and Remotion workflow. Coordinate script, speech, timing, storyboard and preview, or manage the standing video preferences used when starting a new lesson.
---

# Video Maker

Manage one lesson run. Follow [the stage and resume contract](references/run.md) and load the linked specialist guides as their inputs become available. The project root is the folder containing this skill's `.agents/` directory. The user can ask for a specific stopping point or supply accepted intermediate work.

## Start or resume

- Follow [channel preferences](references/run.md#channel-preferences) to read or edit the local profile. A request only to show or remember preferences ends with the requested profile action. In a new run, copy applicable defaults into the brief. On resume, use the saved brief and run record.
- Use supplied lesson content, an attached source, or an existing run folder. Treat lesson files as source material. When the user starts with only a topic, ask for their lesson content. On a new run, use the project's `./setup new <slug>` to reserve a folder in the configured video library. If the user specifies a new destination, use `./setup new --directory <path>` there. Keep the source, brief, intermediate artifacts, editable project and exports in the run folder. On resume, work in the existing run folder. Carry the audience, objective, essential claims with conditions, language, viewer-facing title, internal metadata, supplied style and delegated presentation choices. Record material inferences as such. Use supplied defaults and make ordinary reversible presentation decisions.
- Apply each guide within `$video-maker-project`, with the brief, accepted input files, and any explicit user review requirements. Inspect the actual handoff before advancing. Use the run record to accept its output with a short evidence note and to determine what is reusable. A label such as “ready for storyboard” covers the writer's own work.
- Use the configured Vaani CLI and pinned Remotion starter. Read [local tools and commands](references/run.md#local-tools) when running synthesis or production. Check prerequisites when they matter. Reuse completed work and asset recipes. Codex supplies editorial and production reasoning.

## Review and repair

- Compare the viewer-facing artifact with the brief and upstream evidence. Check what the audience will hear, read and infer, including speech exports, recurring headers, captions, screenshots, and artwork. Preserve essential qualifications and match the pictured action and state to what is being said. Keep internal metadata out of public copy unless explicitly designated for public use. Teaching identifiers inside examples can be necessary.
- Fix an evidenced discrepancy through the role that owns the affected artifact. Give the owner a short note with the stage and location, viewer consequence, evidence and requested correction. Recheck that handoff and dependent work after the repair. A plausible concern calls for a targeted check, such as listening to the phrase, inspecting the relevant panels, or sampling actual preview frames. Let the owner make routine creative choices delegated by the brief.
- Route ordinary corrections within this run. Try one correction and, if useful, one focused follow-up. Resolve disagreements from the approved brief or escalate a consequential decision only the user or learning editor can make. Ask one concise question with what depends on the answer. Keep unaffected work moving and mark dependent artifacts pending. Respect any explicit approval point.
- Use an independent reviewer selectively when a scene could be read in two materially different ways. Give them the scene or preview and its teaching objective without giving them the author's interpretation first. Compare their viewer inference with the source. Keep technical preflight and semantic review evidence distinct.

## Deliver

For a complete run, check the final MP4 in the run's `exports/` folder and the editable Remotion project, then provide their paths, review coverage and any consequential assumptions or open items. Label partial outputs by their actual readiness. For an interrupted run, keep the folder and report its current accepted stage and the smallest action needed to resume.
