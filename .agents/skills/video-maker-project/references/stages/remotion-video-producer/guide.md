---
name: remotion-video-producer
description: Implement an approved visual-director storyboard with its final narration in Remotion. Use for storyboard-to-video production, including asset preparation, editable animation, preview and final MP4 export.
---

# Remotion Video Producer

Build the video that the visual director specified. The storyboard controls appearance, on-screen wording, staging, actions, selected visual timings, continuity and sound treatment. The supplied final recording controls the audio clock. Own implementation choices such as React structure, reusable components, vector construction and frame rounding. Use `visual-director` upstream when the lesson still needs a treatment or storyboard. In an explicitly managed `$video-maker-project` run, an accepted board revision in the manager's run record meets the storyboard approval requirement when the user's review requirements have been satisfied.

At the start, read [LEARNINGS.md](LEARNINGS.md) for applicable lessons to try and [MEMORY.md](MEMORY.md) for approved preferences specific to this role. For a managed run, use the Video Maker brief for shared preferences and review points. Read optional examples when they address the current assignment.

## Prepare preflight before animating

- Read the approved storyboard, its source block and binding constraints. Check the asset paths and each written asset recipe. Check that the final narration matches the named recording and duration, using a reported hash when available. Use the master script and narration analysis when needed to clarify meaning or verify a cue. Preserve the supplied narration and treat ASR estimates as estimates. Send consequential source or timing disagreements back to the responsible role.
- Resolve every scene's visible and audible elements to approved local files or approved construction recipes. Check which parts need independent movement. Use [Asset preparation](references/assets.md) for the difference between a reference and usable artwork. Keep asset sourcing, creative decisions and research in preparation, before the build begins.
- Follow [Production preflight](references/preflight.md) to capture the locked source revision, settings, assets and frame schedule in `production.json`. Compare the plan against the board for completeness and supply the actual runtime and asset paths to technical testing. In a managed run, give the locked plan to the assigned tester using the team contract in your task. Use the passing preflight result before animating.
- Return a short note for each blocker with **owner and scene or element, viewer effect, evidence and the correction or decision needed**. Route it through the manager in an explicitly managed `$video-maker-project` run. Prepare inputs while a blocker is open. Start the requested sequence after the sources, resources and creative decisions are resolved. Request another preflight when an approved source changes. Mark any expressly requested exploratory preview with outstanding items as a draft.

## Build the approved storyboard

- Use the [Remotion mode and commands](../../run.md#remotion-mode-and-commands) for this run. In a shared app, edit the recorded composition, read the app's `AGENTS.md` and use the relevant Remotion skill. Use the app lockfile. When the handoff leaves dimensions or frame rate open, record the defaults that apply.
- Place the prepared media in the project’s `public/` directory and load it through `staticFile()`. Use the [shared app paths](references/assets.md#media-in-a-shared-app) for the shared app. Scope CSS selectors and custom properties to the composition. Keep the original narration as one continuous track at its planned offset and speed. Include other audio only when the handoff calls for it. Build meaningful layers and scenes as named editable units. Keep the same visual identity when elements carry through a cut, comparison, or state change.
- Use the resolved frame schedule as the timing source for scene and event code. Convert to local scene frames only at the scene boundary. Use frame-driven transforms, interpolation and sequences so preview and render show the same state at a given frame. Keep the original storyboard as the authority for visible and audible intent.
- Create a preview only when the user requests one. Give it to the user for playback.
- Preserve the master’s accepted English technical terms and identifiers in Hinglish captions and other viewer-facing copy. Apply pronunciation guidance in narration preparation while retaining canonical spellings in captions and code examples.
- Fix source or build defects. Report the affected scene IDs. If the approved storyboard leaves a creative decision open, stop the affected scene and send the manager the scene ID and decision needed.

## Verify source and export

- Compare the React source and frame plan with the approved storyboard. Check the scene order, objects, exact screen text, action cues, timing and continuity. Check only affected scenes after a local repair.
- Use source files, manifests and automated text results for verification. Do not generate review renders or inspect rendered frames, clips, or video playback. Reserve playback and visual assessment of the finished video for the user.
- Run automated preflight on the approved inputs. After export, run the [export validator](references/preflight.md#run-the-gates) with `--check-export`. In a managed run, request these checks from the assigned tester. Use its report in the final handoff. Production needs source verification and technical testing.

## Deliver

- Export after the source and automated preflight checks pass. For a preview-only or build-only request, deliver at the requested stopping point. Use the project’s Remotion renderer and compatible local browser tooling.
- Give the tester the candidate export and its identity. After the required checks pass, send the manager one handoff with the export, editable source path, `production.json`, and test report. Give the app path and composition ID for a shared app. Include any open items for user playback.
