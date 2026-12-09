# Asset preparation

An asset can be a supplied file or a layer you construct from the board. The production project needs each required element in a form that supports its planned action. Organize decisions by scene and element ID, and define shared media once.

| What the storyboard calls for | What to use or prepare |
|---|---|
| A diagram, simple UI, or stylized scenery | Assemble the approved components and editable shapes. Build a missing part only when the resource plan records the fit gap. Keep independently animated shapes in their own elements or SVG groups. Match the style frame’s palette, silhouettes, scale, line weight and visual hierarchy. |
| A photographic background or rich painted scene | Use a matching approved still or clip as local media. A single still can support a fixed view or an overall pan or zoom when specified. Check the crop and spare image area at both ends. |
| Parallax, occlusion or a character moving through scenery | Use clean separable layers with the right transparency and front-to-back order. Prepare usable layers from approved art when extraction is feasible. A moving foreground may reveal hidden background, which needs a clean layer underneath. |
| Character movement | A separate cutout can translate, rotate or scale. A walk, gesture or expression change needs corresponding poses, editable parts, a sprite sequence or appropriate animated media. |
| Typography, captions and sound | Resolve the specified font and script glyphs, exact copy or approved caption source, and required media. Preserve the storyboard’s timing and relationship to narration. |

Start with the approved local files and recipes in the handoff. Draw directly when the recipe specifies a treatment you can reproduce. If an asset requires sourcing, editing or generation, resolve it in an authorized asset preparation step and bring the approved local result into preflight. Check the terms for sourced media and record useful source and attribution information. Use the same approved character, object and background across shots when continuity requires it.

A style frame establishes what a shot should look like. Use it directly on screen when it is approved for that use, suited to the framing and goes through the required motion intact. When the storyboard needs independent movement, refer to its editable parts, reconstruct them from the specified design, or obtain the appropriate layers. Keep editable source for constructed artwork and package media files locally so preview and rendering use the same inputs.

## Media in a shared app

For a [managed run](../../../run.md#resource-selection-for-every-new-run), use the accepted resource plan and the exact library revisions it names. Apply the crop, trim, placement, text, and sound treatment from the board. Check the render copy against the plan. Send any material substitution or change in intended use back through the affected resource and storyboard checks.

1. When the plan needs a replacement, start with the local catalog. For example, run `./setup resources "<run-dir>" --type audio beep` from Video Maker for a short sensor tone. The command records the query and matching resource IDs in the run's `resource-search.jsonl`.
2. Open the `resource.json` records for the relevant results. Check the description, rights, file hash and source segments. Open the actual file or a short preview when a material detail about the action, sound, crop or timing is still open.
3. Prepare the selected media for the render. Use `public/videos/<composition-id>/` for narration and other media for one video. Use `public/library/<resource-id>/<revision>/` for reused media.
4. Record the resource ID, SHA-256 digest and source time range when applicable. See the [production manifest fields](preflight.md#shared-app-fields).

For new reusable media, follow the app's intake instructions. Keep its original and `resource.json` under `resources/library/`. Rebuild the catalog with `npm run resources:index` after the records change.

Keep each video independent. It can import shared components from `src/library/`. Keep lesson-specific code and style with its own composition.

## Forest example

For a flat illustrated forest, build a far canopy, trunks in the middle, and leaves at the front as separate SVG groups. If the board calls for sideways camera motion, move the front group farther than the middle group and the canopy least. Reuse the approved palette and silhouettes. An animal the board says to move behind a trunk goes on its own layer between the relevant groups. Provide room at the edges for the full camera path and inspect the composition at its extremes.

For a photoreal forest, start with an approved photo, footage or layered artwork that has the required look. A flattened reference for a parallax shot needs to be turned into usable layers or replaced with an approved shot that already performs the planned action. If the camera move is open to revision, propose a whole-image push-in for approval. For a locked tracking shot, keep the intended move. An issue can read **Visual director · S04 forest — please supply clean depth layers, the occluding trunk and a matching animated fox walk, or an approved clip that already performs the shot.**
