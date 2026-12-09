# Draft for the Resource Selection and Preparation guide

Proposed new file `references/stages/resource-selection/guide.md`.

## Inputs and result

Use the brief, draft visual direction, relevant narration cues, source preferences, and the run's Remotion binding. Deliver one `resource-plan.md` with the references, decisions, and locations that the Visual Director and producer need. Group repeated uses of the same part.

Handoff order is draft visual direction, resource search and preparation, resource review, then timed storyboard.

## Search and choose

1. Read the stated need and the action it must support. Use a short functional search such as `terminal output`, `packet arrow`, or `quiet keypress`. If the first search is empty or broad, try a shorter term or a relevant synonym. Search the shared catalog and relevant earlier lesson code. Use supplied sources as directed by the brief. Search a suitable provider catalog or the web when another candidate could improve the decision.
2. Choose source types that fit the need. Search Elements, registry components, templates, layouts, chart and motion libraries, photos, short clips, illustrations, icons, fonts, effects, transitions, sound effects, ambience, music, or source audio as applicable. Use catalog summaries, previews, and the relevant props to compare exact items. A category list does not require a search on each beat.
3. Compare the best available choices when the trade-off matters. State what each item supplies, what needs to change, and what would make it unsuitable. Prefer reuse when it preserves the intended lesson and reduces adaptation work. Record a local build or omission when that gives the clearer result. A match is a candidate until its use is justified.

## Acquire and prepare

| Selected item | Preparation |
| --- | --- |
| Local shared component or media | Reuse its recorded library ID and revision. Find the earlier lesson's source when it has a useful part. If it is tied to that lesson's style or data, extract the reusable part before another lesson imports it. |
| Remotion Element | Use `npx remotion elements use <element-page-url> --composition <intake-id> --dry-run`. Check the target, files, dependencies, and assets. Use the supported install command on an intake composition. Preview the part in `ResourceDemo` and put the reusable source in `src/library/`. Keep the source revision and any required notices. |
| Third-party component, template, layout, or package | Use the provider's supported registry, package manager, or source download for the selected version. Use an intake location when the command creates a project or alters configuration. Take the part needed for the lesson. Put reusable source in `src/library/`, or record the pinned dependency and reusable wrapper when the resource is a package. |
| Photo, clip, font, or sound | Use a provider download or a documented command for the exact asset. Check the item page for the applicable terms, including the intended edit. Put the original and its source record in `resources/library/`. Put the prepared render copy in `public/library/<resource-id>/<revision>/`. Keep the original bytes and record the derivative, source time range, and credit as applicable. |

Use the shared app's catalog and versioning rules. Make the reusable item available at its library path before the lesson imports it. Apply scene-specific crops, text, clip ranges, gain, and timing in the lesson or its prepared copy. Use a compact preview of the selected use to check any material question before the handoff.

Keep the agent's work small. Use the command that brings in the original code or media. Read source excerpts when they are needed to check compatibility, adapt a part, or fix a problem. Record the exact source and revision so later uses can start with the existing library item.

## Plan format

Start with the run, draft direction revision, and timing basis. For each distinct need, give the scene or beat IDs, teaching purpose, required or optional status, decision, and reason. Record the source link or local path, the selected library ID and revision, and any required adaptation or review evidence. For sourced material, include creator, license, credit placement, and any relevant edits or selected times. Put detailed search logs in their existing log when available.

| Need | Options and recommendation | Preparation and review evidence |
| --- | --- | --- |
| CL-201 curl trace. Keep a long command readable while the narrator explains its timing fields. | Start from the workbench terminal used by FE-201 for a steady panel. Consider the snapcn terminal if playback of the command helps. Check whether its camera movement leaves enough time to read the command. | Example decision only. If the local panel wins, put the reusable part in the library. Supply a preview of the complete command at the lesson size. |
| CL-201 Enter action. Optional sound cue. | If the Enter animation already makes the action clear, omit the sound. If the cue helps the viewer mark the instant, listen for a short keypress that leaves the words clear. | If selected, store the exact clip with its source and credit record. Tie it to the Enter event and check a short preview with narration. |
