# Resource selection and preparation

The main chat selects resources after visual direction and before the timed storyboard. Use the brief, cue decisions and [reuse standard](../../reuse-first-production.md). Search the shared app recorded for the run. For repairs to older runs with their own editable project, follow the [existing project instructions](../../run.md#standalone-project).

## Find and compare

For a flat illustrated character or prop, compare poses and source records in the project’s [2D illustration gallery](../../../../../../drafts/illustration-references/README.md). Use the draft opening state and motion to check that a candidate has the parts and actions the scene needs. Check any condition the scene must preserve against the candidate's defaults, such as an automatic chime. For audio, use the [sound search and timing examples](../../reuse-first-production.md#plan-sound-by-event-or-section). Search by the sound named in the draft cue. Keep the selected file and source range under the event ID or section that the timed board will use.

1. Use the Visual Director's draft cue decisions. Group repeated needs. Translate each need into search terms that describe the action, function, and feel, such as a direction marker for a lookup path, a persistent pending label, or a short soft tick. Return a proposed change to a cue's purpose or necessity to the Visual Director.
2. Check relevant asset types and component capabilities in the shared library, catalog, and earlier lesson code. From the shared app root, start with one to three search words, such as `npm run resources:find -- row highlight` or filter by type with `npm run resources:find -- --type audio beep`. The catalog requires all terms to match. If a query returns zero, remove lesson-specific words or try a synonym. Check local code when it could help. A single broad zero match is insufficient evidence for a custom build. Use `./setup resources "<run-dir>" --type <type> <terms>` to record typed searches.
3. Prefer a compatible existing part or a combination of existing pieces. Use authorized external sources for gaps. Try adapting the closest base. Apply the custom exception in the reuse standard before selecting a new build. Omit an optional cue when the director confirms that it adds little.

**System diagrams.** When a beat shows a route, branch, handoff, or state change in a system, start with the category query `./setup resources "<run-dir>" --type component-library system diagram`. Then search for the individual actions. Compare the [make.pictures 2D diagram example](https://github.com/make-pictures/make-pictures-studio#-native-remotion-studio--stylelab--visual-kits-v300) with the closest local part. If you choose the technique, test it in `ResourceDemo` at the lesson's frame rate.

## Find local Remocn components

If the shared app has `resources/library/remocn/components.jsonl`, search it for a component that can do the action in the draft cue. For example, run `./setup resources "<run-dir>" --type component animated bar chart`. Open the result's `localPath` to check the installed source. Read the shared app's `remocn` skill and the result's upstream reference to confirm the props, timing, and dependencies. Test the selected component in `ResourceDemo` before you use it in a lesson.

## Find motion guidance

Read the relevant skill in the shared app's `.agents/skills/` folder when a draft cue needs one of these techniques. Record the skill and the technique you plan to use on that cue.

| Skill | When to use it |
| --- | --- |
| `video-shotcraft` | Show a screenshot, a UI close-up, or a camera move that directs attention to a screen action. Open one shot recipe and check that it keeps the target and result visible. |
| `stopmotion-video` | Use stop-motion timing or cut a music-led sequence to the beat. |
| `cut-the-curve` | Continue a movement across a cut. Use the timing and easing examples as a reference for the Remotion implementation. |
| `oversized-cursor` | Show which click causes a visible change in an interface. Use the cursor and click examples as a reference for the Remotion implementation. |

## Prepare the selected resource

| Resource | Preparation |
| --- | --- |
| Local code or media | Use the existing library ID and revision. If an earlier lesson has a useful part, adapt it for the library before another lesson imports it. |
| Installed Remocn component | Reuse the installed source. Use its catalog ID in the resource plan and enter its canonical source paths under `resources/library/remocn/` in the production manifest's `shared_inputs`. Include the shared files that the component uses. Keep changes for the lesson in its composition. |
| Remotion Element | Follow the shared app's `remotion-elements` skill. For a page with an Element payload, run `npx remotion elements use <element-page-url> --composition <intake-id> --dry-run`. Inspect the target, changed files, dependencies, and media. Install into an intake composition and test the reusable part in `ResourceDemo`. Put the reusable source in `src/library/` before the lesson imports it. |
| Registry component, template, layout, or package | Use the provider's supported registry command, package manager, or source download for the selected item. Use an intake location that can absorb changes to the project or its configuration. Keep the selected reusable code in `src/library/`. For a package, record its resolved version and shared entry point. |
| Image, clip, or audio | Use the provider's supported download for the exact file. Check that the item terms cover the planned use and edits. Keep the original and `resource.json` under `resources/library/` according to the app catalog. Put the prepared render copy in `public/library/<resource-id>/<revision>/` and verify its hash. |
| Font | Use the provider's package or font file and keep the exact version and license. For a file, keep the original and a `source.json` record in the library. Put the render copy in `public/library/<resource-id>/<revision>/` and give its path and hash to preflight as a file asset. Use the catalog's package reference type when the font is distributed as a package. |

Check the terms for the exact resource and its dependencies where applicable. Keep the original item page or local source path, creator, license or terms, and any required credit or notice with the reusable copy. Link that record from the resource plan. Keep the item identifiable if the source moves. If the intended use is unclear, try another source or build the part.

Register reusable items before use when the app's catalog supports their type and source. For a font file or a local component without a source URL, record its ID, description, source, and revision in a library `source.json`. Look for these records when you search local files. The current media index reads `resource.json` records for images, video, and audio.

Keep original media intact. Put lesson-specific crop, trim, gain, text, color, placement, and timing in the lesson or its prepared copy. Use short previews, relevant props, and selected source excerpts for checks. Use commands to bring in the original code and media and write only the adaptation the lesson needs.

## Write the resource plan

Use a row for each distinct character, prop, layout, motion pattern, or sound that materially serves the lesson. Include the closest part inspected and where it came from. For a custom choice, name the missing capability and the smallest part the producer must build. Arrange the board samples around the selected parts so the reviewer can judge the actual result.

Save `resource-plan.md` in the run folder. Identify the direction revision or draft source and timing basis. For each material need, identify the beat or event, its purpose, whether it is optional, and the decision. Record alternatives when they explain the decision. For a selected item, give its source, library ID, revision, exact local files and hashes, the planned adaptation, and any credit placement or source time range. Record the purpose-led queries or code locations checked and the useful capabilities found or missing. For existing parts, give a usable ID or path and revision. For a combination, list the parts and how they fit together. For custom work, give the reason and the behavior the board must specify. For an omitted cue, explain why the beat still works. If no added resources serve the lesson, record that outcome and its reason.

**Example.** A long `curl` command must stay readable during the narration. A steady terminal panel can serve this better than a simulator that changes the camera view. An optional keypress can mark a visible Enter event. Omit the cue if that action already reads clearly.

Give the plan and relevant check evidence to the storyboard reviewer. For the pilot, obtain the [additional resource review](../../team-review.md#review-the-resource-plan) before finalizing the timed board.
