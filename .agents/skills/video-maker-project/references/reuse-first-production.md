# Reuse first when building video scenes

Use this standard for characters, props, icons, layouts, editable scene components, transitions, animation, sound effects, ambience, and music. The scene must still show the required action and its result on cue. Treat a proposal to build a replaceable part from scratch as a review finding until the plan explains the exception.

For an older run with an existing editable project, use its [local asset procedure](run.md#standalone-project).

## Find, adapt, then build

1. Group the storyboard's needs by function and reuse them across shots. For example, list one support agent, one ticket system, one phone view, and a small set of cuts or transitions. Record what each part must do, including any required pose, editable layer, or trigger.
2. Search the shared Remotion catalog and library first. Also check relevant earlier compositions for useful parts that the catalog does not yet list. Search by action and asset type. Read the source for a shortlisted component and the record for shortlisted media.
3. When the local search leaves a gap, search suitable online libraries or providers. Inspect promising examples for the required action, editable parts, visual fit, and terms. Use the provider's authorized download or installation route. Check license, modification rights, and credits for the actual item. Use related search terms or a second suitable source when a broad search is empty.
4. Choose a ready part or assemble existing parts. Adapt copy, data, colors, crop, motion timing, or a small layer. Assemble lesson scenes from these parts. Creating a lesson composition and connecting the parts to narration are ordinary production work.
5. Use a custom part when the storyboard requires something unique to the lesson and a suitable adaptation cannot provide it, or when the user rejects a concrete sourced or adapted treatment. Search for the closest reusable base first. Record the fit gap, the evidence, and the smallest part that must be custom. If a common part still has no suitable result, present the closest options and their limits during review. Continue the scenes that can use available parts.
6. Make useful parts findable for the next video. Use the shared library and catalog for reusable code and media. Record the function, available actions, source, license where applicable, and exact revision. Keep lesson-specific changes with the lesson. Use the app’s intake procedure for new reusable components, including its ResourceDemo check.

Aim to source or adapt about 80–90% of the material resource needs. Count each distinct need once, even if it appears in many shots. Count a reused or adapted part in the same group. Report the ratio and the custom exceptions as a planning measure. Use the storyboard's teaching needs to decide what fits.

## Evidence to save before building

Use one resource plan. Group repeated needs and map them to scene or cue IDs. For each group, record the required behavior, the search terms or local paths checked, the chosen source and revision, and the change required. Mark the decision as **reuse**, **adapt**, **custom**, or **omit**. For custom work, cite the closest candidates and the reason the exception applies. For a new external asset, link its local record and credit instructions.

The main agent checks the plan before the storyboard is accepted for production. The producer checks it against the asset paths and recipes before building. The existing storyboard reviewer flags replaceable custom work without evidence. The built-composition reviewer checks each selected part’s path and revision and checks the library records for new reusable parts.

## Plan sound by event or section

Decide on sound in visual direction before searching. Check whether a short effect would make an important action or state change easier to notice. Separately choose where music or ambience serves the section, or record that the section uses narration alone and give the reason. Record a repeated cue or music bed once and link to it from the affected scenes.

- **Sound effect.** State the visible trigger, what the viewer should hear, its purpose, start and end or duration, and how it should sit under the narration. Use the same event ID for the visual and sound. Distinguish a required cue from an optional accent.
- **Music or ambience.** State the section, purpose, sound character, entry, fade or exit, and any changes in level under speech. For example, look for a soft instrumental bed with no vocals for an opening where speech starts soon.
- **Resource search.** Search the shared audio index with terms such as `--type audio beep`, `--type audio whoosh`, or `--type audio bell`. If the shared audio index has no suitable clip, check `--type sound-effect` for an individual effect or `--type media-source` for a provider. Use terms such as `calm instrumental` for an approved music bed. Check the exact clip, its terms, and how its useful section fits the cue. Link its library ID and trim to the event or section.

| Visible event | Storyboard cue | Search by sound |
|---|---|---|
| A response marker travels from server to client | Start one soft whoosh as the marker moves. Match a short clip to the visible movement. If the marker disappears before the client, the sound stops by the disappearance. Keep the spoken line clear. A longer trip can use a short departure cue or a longer sound if the viewer needs to follow the full motion. | `whoosh`, `short sweep` |
| The first doorway sensor detects a person and lights up | Flash the sensor and play one short, soft beep on the same event. In the turn-back case, the second sensor stays dark and has no beep. The display stays at 11. | `single beep`, `short electronic tone`, `bleep` |
| A timer or bell marks the end of a step | Place one brief bell or ding when the mark is shown. Hold the resulting state. | `single bell`, `ding`, `chime` |
| An opening has a calm music bed | Start a soft instrumental bed under the opening picture. Lower it as speech begins and fade it out before the dense walkthrough. | `calm instrumental`, `ambient music`, `no vocals` |

Use silence or narration alone when adding a sound would compete with the explanation or imply the wrong state. A search for `network` describes the topic. A search for `short whoosh` describes the resource.

### Worked handoff. A sensor flash and beep

1. **Visual direction.** The person approaches the doorway and triggers the first sensor. Flash its light and play one soft electronic beep at the same point. The beep marks detection. The display marks the count. When the person turns back, show no second flash or beep and hold the count at 11.
2. **Resource plan.** Search `--type audio beep`. Select the local CC0 clip `slapalert-single-beep`, revision `v1`, from the shared Remotion catalog. Use the complete 300 ms source, from 0 to 300 ms. Use the staged file `public/library/slapalert-single-beep/v1/beep.wav` and its catalog hash.
3. **Timed board.** In this example the visual director puts event `S03-sensor-a-detect` at frame 126 of a 30 fps composition. Start the light and the audio at that frame. Play the clip for nine frames on its own layer, at a level that leaves speech clear. Keep the next event, the turn-back, free of a second sensor sound.
4. **Built check.** Trace the light and the audio to the same event start. Check the selected file, clip length, and audio level in source. The scene needs a revision if the beep occurs on the turn-back or if a second cue suggests another detection. Check audible balance during playback.

Use the reasoning with the current lesson's action, asset, and timing. The frame number and clip choice are specific to this example.

## Worked resource decisions

| Need | Search and comparison | Decision and handoff |
|---|---|---|
| **Support agent drawing attention to an order** | Find the original editable support-pilot character and inspect its role, reach, gaze, and facing controls. Compare those actions with a flat downloaded portrait. | **Reuse and adapt.** Move the reusable figure into the shared library before using it in another lesson. Change expression, hand position, or shirt as needed. Record its useful poses and revision. Keep the lesson's exact ticket data separate from the character. |
| **Person walking to a sensor and turning back** | Check the local support figure for leg movement. If the figure supports desk gestures only, search for a flat character with walk and idle clips and a usable turn or mirrored facing. One candidate is this [Rive character](https://rive.app/marketplace/21142-39735-character-animation/). | **Adapt.** Verify the candidate's downloadable file, license, poses, and preview. Use the walk and idle actions that fit. Change position, timing, and facing to match the scene. Register the character and available actions so later scenes can reuse them. |
| **A phone view alongside an order record** | Search the catalog for a screen layout or picture-in-picture transition. Check whether the existing layout keeps the ticket ID readable in both views. [Remotion Picture in Picture Transition](https://www.remotion.dev/elements/layouts/picture-in-picture-transition/) | **Adapt.** Keep the layout if it provides the required framing. Replace the sample screen and text, fit the two records, and time the move on the reveal. Reuse the pattern in related cuts. |
| **Several cuts between agent, ticket, and order record** | List what each cut has to reveal. Check normal sequence cuts and the existing slide or fade presentations. [Remotion transitions](https://www.remotion.dev/docs/transitioning) | **Reuse.** Cut directly when the next view is clear. Reuse one transition where it preserves the relationship between two views. Keep the same prop colors and timing conventions across the sequence. |
| **A matching phone, envelope, and folder** | Search the local icon set first. Check its available objects, stroke weight, and editable paths. [Lucide icons](https://lucide.dev/icons/) | **Reuse and adapt.** Use one family and set sizes and colors in the lesson. Animate the icon or prop layer on the cue. Add the exact order ID as editable text. |
| **A search screen for a small brand** | Find an editable layout for a similar product. Use the user's supplied logo, name, and colors when available. Check the rights for the template and the supplied brand files. | **Adapt.** Replace the sample data, copy, and branding. If a unique control is needed, keep the source layout and build only that control after checking suitable analogues. |
| **User dislikes the chosen character** | Keep the timing and background. Compare a different character from the same family or a light edit to clothing and silhouette. | **Adapt first.** Show the change on the affected shot. A custom rig is an option when these treatments fail the user's stated need. Keep the existing scene layout and props. |
| **A unique mechanism with no close asset** | Search for components that perform each part of the motion. Check whether a generic base can be combined with existing markers, paths, and controls. | **Custom exception.** Record the missing behavior and the closest checked sources. Build only the unique moving part. Reuse its stage, supporting objects, and transitions. |

These examples show how to make a resource decision. In a new lesson, use its own assets and verify the exact candidate before installation.

## Example plan for a support-pilot sequence

One candidate plan covers an opening desk shot, a ticket handoff, an order-record check, and a before-and-after shot. Use the existing FD-201 composition as the first place to check for the character, phone, monitor, ticket, and magnifier. Confirm each part against the new board before moving it into the library.

| Need | Proposed reuse or adaptation |
|---|---|
| Agent with headset | Reuse the desk figure. Change the reach or gaze for each action. |
| Second person | Use another role in the same figure family. Keep the palette and stroke weight consistent. |
| Phone view | Reuse the phone frame. Replace the content with the new lesson's message. |
| Order record | Use the existing monitor frame and put the new record fields inside it. |
| Ticket | Reuse the ticket shape. Supply the current lesson's ID as editable text. |
| Match animation | Reuse the lens and adapt its path and cue to the new fields. |
| Cut to the record | Use a regular sequence cut or a catalog transition that keeps the match clear. |
| Before-and-after layout | Adapt a catalog comparison layout. Set both initial states and run the cases in sequence. |
| Brand-specific approval control | Try an existing control with the supplied brand label and colors. If that cannot represent the required behavior, build only this control and record the fit gap. |

These are eight source or adaptation candidates plus one possible custom exception. This is a decision example. Confirm the fit and exact revision before using any candidate.
