# Visual direction and timed storyboard

Use one Markdown handoff with a short source block and the two sections below. Link to the canonical inputs by filename or relative path. Refer to their existing IDs and cues. Keep repeated information in the shared definitions and keep scene-specific directions in the scenes.

## Source block

Identify the viewer title separately from any internal lesson ID. Give the master script revision or identity, narration analysis reference with timing basis, and final audio reference and duration when known. Record material timing or identity limitations. Carry forward supplied audience, video format, budget, assets and other constraints that affect the direction. State any defaults you choose. Report `Direction only`, `Storyboard ready for production`, or `Partial storyboard` with the affected scene IDs and reason. Readiness requires sufficient resolved instructions and the inputs the production author actually needs, including the recording for timed production.

## Pass 1. Visual direction

| Item | Deliver |
|---|---|
| Approach | The viewer takeaway, chosen representation, and why it fits. Include what the picture must make evident and the limits of any analogy. |
| Visual progression | The setup, evidence or change, and conclusion in a few beats. Keep the source's comparisons, causes and alternatives intact. |
| Shared look and motion | Specify typography, layout, color, recurring objects and motion rules in text. List exact text for recurring elements. |
| Hardest moment | Describe the setup, trigger, result and unchanged state as written steps. Include the narration window and expected inference. |

Record each material cue before searching. Group repeated uses and refer to the same cue ID when useful.

`Scene (if assigned) and beat or event ID | narration anchor and visible trigger (or play range) | intended effect on the viewer | cue type | placement or duration | required or optional | constraints`

Use the exact spoken anchor when available. Types include a reveal, connector, highlight, label, pending state, motion, or sound. State which evidence must stay visible and which speech must stay clear. Mark a cue optional if the beat preserves its meaning without it. Give these decisions to [resource selection](../../../run.md#resource-selection-for-every-new-run).

Use the [sound examples](../../../reuse-first-production.md#plan-sound-by-event-or-section) to record the audible character, trigger, duration, and mix intent before searching. A response's motion can carry a soft whoosh. A sensor flash can carry a brief beep on that same event. Give music and ambience a section, entry, exit and speech priority, or record a decision to use narration alone.

## Carry a result into the next scenario

For a spoken bridge between related scenarios, use the first scene’s result as the starting picture for the next one. Keep the same object and its successful state visible. Change the condition on the words that introduce it. Show where the consequence appears before revealing the next fix. In the order example, keep the saved order and one accepted email in view as the worker stops. Show the empty acknowledgment slot at the queue.

## Worked visual example

**Scope.** This example illustrates a design decision. Use its reasoning to decide what evidence the present lesson needs. The current master script and brief determine the facts, requirements, and setting. Derive the treatment from the current beat. The assets, layout, motion, and outcome below apply to this example.

- **Input.** “After the database updates a price, the cache can still serve the old price.”
- **Reasoning.** The viewer must recognize the same product in both places, see which copy changes, and identify the source of the old value. The product identity stays fixed while its stored prices diverge.
- **Storyboard.** Show product 42 priced at ₹100 in both locations. Update the database price to ₹120 and leave the cache price at ₹100. Follow a read from the cache to the user and hold both prices on screen. With the narration muted, the viewer can see which copy changed and which copy the user received.
- **Apply to a different beat.** A lesson about a cache hit could show where the read stops and which store responds. A price change belongs in a scene only when the current lesson calls for it.

## Pass 2. Timed storyboard

List shared elements once. Give each its stable name/ID, what it represents, required appearance or states, and an identified asset or sufficiently concrete construction notes. Reuse approved assets if available. Define reusable treatments with enough detail to reproduce them, including durations or rules when timing affects the result.

Bind each chosen cue to its event ID, narration anchor or visible trigger, and planned start and end or duration. Specify its target or placement, the visible or audible result, and what stays visible or audible during and after the cue. Give a selected reference or construction recipe. For sound, specify the intended level or mix behavior relative to narration. Record a meaningful omission and its reason. Resolve all required cues before production. Mark any scene with an unresolved required cue as partial.

Use `resource-plan.md` before finalizing every new timed board. Identify each selected resource by ID, its entry cue, and changes such as text, crop, source range, placement, or sound behavior. For sound, use the same event ID as its visible trigger or an explicit timed section. Give construction directions for custom exceptions. See [shared app asset preparation](../../remotion-video-producer/references/assets.md#media-in-a-shared-app).

Use the following structure for each scene. Keep the scene's opening state, timed motion, and sound easy to find. A shared scene or sound rule can cover several scenes. Use `Must preserve` when a build choice could change the lesson, such as a count that must stay fixed or a sensor that must stay silent.

```text
S02 | 05.20–09.80 s | B02.N01–N03 | <teaching purpose>
Entry | <shot/layout, visible elements, opening states, focus>
Motion E01 | <source cue or visual dependency> | <planned time or offset + duration>
    <element, visible action, end state, and any concurrent behavior>
Motion E02 | <next event or hold, with its end condition>
Sound | <event ID or section and timing, selected sound, level under narration, or narration alone>
Must preserve | <condition, unchanged state, or specific omission that protects meaning, if applicable>
Copy | <literal copy where not already specified>
Exit | <last visible state, transition, what carries forward or resets>
Issue | <owner · span> — <viewer consequence>. <evidence>. <correction or decision needed>
```

**Classroom example.** Entry shows a person, two doorway sensors, and a display of 11. Motion event `E01` makes the first sensor flash as the person approaches. The sound line puts one soft beep at the start of `E01`. The `Must preserve` line says that the second sensor stays dark and silent when the person turns back. The display stays at 11 through the exit.

Scene bounds and action times refer to the final recording's global clock. Use an explicit start/end or a resolvable anchor with offset and duration. Assign relevant speech intervals to scenes.

For a dense beat, give each state change the viewer must follow its own cue.
Keep the same object or comparison visible through the line that uses the
result. If the viewer still needs more time after you simplify the view and
sequence the reveals, add an `Issue` for the writer. Cite the span and the
step the viewer cannot yet explain.

Record the purpose and length of any intentional silent beat. An ASR estimate supports synchronization within its limits. A director's chosen visual time is a design decision and should be presented as such even when it coincides with an estimated word time. If no safe timing can be chosen, identify the affected item and leave its time open. One missing endpoint need not stop a scene with a usable broader anchor.

Describe motion through observable changes. Give direction, target or path where it affects the explanation. Name the state that continues and when it ends. Include intended camera changes, layers or exact placement where they change meaning, focus or fidelity to the look. Give an intended sound treatment and reference or construction direction when it matters. Tie sound cues to the same named event as the visual. Final mixing belongs to production.

## Show a code operation

For code that the narration explains, specify the exact line or keyword and its visible operand, the starting state, and the result. In the timed storyboard, identify the spoken phrase that cues each focus change or action. Show the relevant code fragment and direct the viewer to the exact cell, value, object, or state it acts on. Use a clear reveal, brief focus cue, or connector as needed. Show the operation and its result on their respective phrases when the narration separates them. Keep the result in view long enough for the viewer to follow the next operation.

For a comparison that changes one clause, keep the other inputs fixed. If the narration moves a predicate and later explains the result, move the predicate on the first phrase and change the affected rows on the second. Check both moments. A whole listing or a broad highlight leaves the viewer without a target when several lines or values compete.

### Example excerpt (invented times)

This excerpt illustrates the timed handoff format. Choose beat content, staging, timing, and outcomes from the current lesson.

Suppose the lesson explains a possible outcome where server work completes and the returning reply is lost. The visual direction uses a fixed client/server view. The written states show both parties before completion, then the server done while the client remains waiting. A visible `Possible outcome` label distinguishes this branch from confirmed observations. The comparison must remain legible in one frame.

| Time and basis | Visible sequence |
|---|---|
| 05.20 s, chosen scene start | Carry forward the same client on the left with `Waiting`. Show the server on the right with `Processing`. Reveal `Possible outcome` above both. |
| 06.05–06.95 s, estimated phrase about completed work | At 06.15 s, chosen reveal, change the server label from `Processing` to `Done` over 0.20 s. Keep the client label unchanged. |
| 07.20–08.40 s, estimated phrase about the lost reply | At 07.30 s, move the reply marker from the server towards the client. Over 0.75 s it reaches the midpoint and fades out without touching the client. |
| 08.05–09.80 s, chosen hold | Keep `Done` and `Waiting` visible together. End with a static view that carries both states into the recap. |

If the script establishes only a delay, show the waiting state and the unknown outcome. A claim that a particular reply was lost needs source support. A blocking timing note can be as short as: **Narration analysis · B02.N03 — Two matches for the reveal phrase. Confirm the intended occurrence.**

Link required changes to the master, timing evidence, and asset or build instructions. Make every creative decision needed for implementation clear in the written handoff.
