# Resource selection and preparation

Use this guide for a [shared-app resource pilot](../../run.md#resource-selection-pilot). The main chat prepares the resource plan after visual direction and before the timed storyboard. Use the brief, draft direction, relevant narration cues, and the run's Remotion binding.

## Find and compare

1. Decide where reuse could change the choice for the beat. Group repeated needs. Follow the brief's source instructions and the shared app's catalog rules. If a simple construction already serves the need or an optional cue adds little, record that decision and move on. When reuse could help, check the shared library, catalog, and relevant earlier lesson code. Search a suitable provider's catalog or the web if another candidate could help.
2. Search for the exact behavior or material the beat needs, such as a multiline terminal panel, a packet arrow, or a short keypress. Examples of source types include Elements, components, templates, layouts, effects, transitions, images, short clips, fonts, sound effects, music, ambience, and source audio. From the shared app root, run a short query such as `npm run resources:find -- terminal` or `npm run resources:find -- --type sound-effect click`. The catalog matches all search terms. After an empty result, try a shorter query or synonym if it could turn up a useful choice. For local media, the Video Maker `./setup resources "<run-dir>" --type image <terms>` command can also record the search.
3. Compare specific items where the choice matters. Keep the strongest options and say what each supplies, what needs adapting, and which one you recommend. Check whether it preserves the lesson's meaning, required copy, timing, and format. Prefer a reusable part when it saves work. Build the part or omit an optional cue when that serves the beat better. A plan can select zero items.

## Prepare the selected resource

| Resource | Preparation |
| --- | --- |
| Local code or media | Use the existing library ID and revision. If an earlier lesson has a useful part, adapt it for the library before another lesson imports it. |
| Remotion Element | Follow the shared app's `remotion-elements` skill. For a page with an Element payload, run `npx remotion elements use <element-page-url> --composition <intake-id> --dry-run`. Inspect the target, changed files, dependencies, and media. Install into an intake composition and test the reusable part in `ResourceDemo`. Put the reusable source in `src/library/` before the lesson imports it. |
| Registry component, template, layout, or package | Use the provider's supported registry command, package manager, or source download for the selected item. Use an intake location that can absorb changes to the project or its configuration. Keep the selected reusable code in `src/library/`. For a package, record its resolved version and shared entry point. |
| Image, clip, or audio | Use the provider's supported download for the exact file. Check that the item terms cover the planned use and edits. Keep the original and `resource.json` under `resources/library/` according to the app catalog. Put the prepared render copy in `public/library/<resource-id>/<revision>/` and verify its hash. |
| Font | Use the provider's package or font file and keep the exact version and license. For a file, keep the original and a `source.json` record in the library. Put the render copy in `public/library/<resource-id>/<revision>/` and give its path and hash to preflight as a file asset. Use the catalog's package reference type when the font is distributed as a package. |

Check the terms for the exact resource and its dependencies where applicable. Keep the original item page or local source path, creator, license or terms, and any required credit or notice with the reusable copy. Link that record from the resource plan. Keep the item identifiable if the source moves. If the intended use is unclear, try another source or build the part.

Register reusable items before use when the app's catalog supports their type and source. For a font file or a local component without a source URL, record its ID, description, source, and revision in a library `source.json`. Look for these records when you search local files. The current media index reads `resource.json` records for images, video, and audio.

Keep original media intact. Put lesson-specific crop, trim, gain, text, color, placement, and timing in the lesson or its prepared copy. Use short previews, relevant props, and selected source excerpts for checks. Use commands to bring in the original code and media and write only the adaptation the lesson needs.

## Write the resource plan

Save `resource-plan.md` in the run folder. Identify the direction revision or draft source and timing basis. For each material need, identify the beat or event, its purpose, whether it is optional, and the decision. Record alternatives when they explain the decision. For a selected item, give its source, library ID, revision, exact local files and hashes, the planned adaptation, and any credit placement or source time range. For a local build, record what the board must specify. If no added resources serve the lesson, record that outcome and its reason.

**Example.** A long `curl` command must stay readable during the narration. A steady terminal panel can serve this better than a simulator that changes the camera view. An optional keypress can mark a visible Enter event. Omit the cue if that action already reads clearly.

Give the plan and the relevant preview or check evidence to the [resource reviewer](../../team-review.md#review-the-resource-plan). Finalize the timed storyboard after that review passes.
