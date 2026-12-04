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

For a [resource selection pilot](../../../run.md#resource-selection-pilot), give the resource stage any material needs by beat or event. Use one line per distinct need and refer to it from other beats when useful. Record the purpose, behavior, cue or span, and any condition the resource must preserve. If the beat works either way, mark the cue as optional.

Example. At the visible Enter press, add an optional short, quiet keypress if it makes the action clearer and leaves the speech clear.

## Worked visual example

**Scope.** This example illustrates a design decision. Use its reasoning to decide what evidence the present lesson needs. The current master script and brief determine the facts, requirements, and setting. Derive the treatment from the current beat. The assets, layout, motion, and outcome below apply to this example.

- **Input.** “After the database updates a price, the cache can still serve the old price.”
- **Reasoning.** The viewer must recognize the same product in both places, see which copy changes, and identify the source of the old value. The product identity stays fixed while its stored prices diverge.
- **Storyboard.** Show product 42 priced at ₹100 in both locations. Update the database price to ₹120 and leave the cache price at ₹100. Follow a read from the cache to the user and hold both prices on screen. With the narration muted, the viewer can see which copy changed and which copy the user received.
- **Apply to a different beat.** A lesson about a cache hit could show where the read stops and which store responds. A price change belongs in a scene only when the current lesson calls for it.

## Pass 2. Timed storyboard

List shared elements once. Give each its stable name/ID, what it represents, required appearance or states, and an identified asset or sufficiently concrete construction notes. Reuse approved assets if available. Define reusable treatments with enough detail to reproduce them, including durations or rules when timing affects the result.

For a resource selection pilot, use the reviewed `resource-plan.md` before finalizing the timed board. Identify the selected resource by ID and name its entry cue and any changes for the lesson, such as text, crop, source range, placement, or sound behavior. Give construction directions for custom parts.

For other shared-app runs, use the app's resource search before requesting new media. Read each shortlisted `resource.json` and check the item or selected excerpt when the record leaves a material question. Identify the selected resource ID, file hash and source time range when applicable. Record what needs custom work so the producer can resolve the assets during preflight. See [shared app asset preparation](../../remotion-video-producer/references/assets.md#media-in-a-shared-app).

Use the following structure for each scene. Collapse fields that are already resolved by a shared rule or can be stated together.

```text
S02 | 05.20–09.80 s | B02.N01–N03 | <teaching purpose>
Entry | <shot/layout, visible elements, opening states, focus>
E01 | <source cue or visual dependency> | <planned time or offset + duration>
    <element, visible action, end state, and any concurrent behavior>
E02 | <next event or hold, with its end condition>
Copy | <literal copy where not already specified>
Exit | <last visible state, transition, what carries forward or resets>
Issue | <owner · span> — <viewer consequence>. <evidence>. <correction or decision needed>
```

Scene bounds and action times refer to the final recording's global clock. Use an explicit start/end or a resolvable anchor with offset and duration. Assign relevant speech intervals to scenes. Show what stays visible through the next related line or transition. Record the purpose and length of any intentional silent beat. An ASR estimate supports synchronization within its limits. A director's chosen visual time is a design decision and should be presented as such even when it coincides with an estimated word time. If no safe timing can be chosen, identify the affected item and leave its time open. One missing endpoint need not stop a scene with a usable broader anchor.

Describe motion through observable changes. Give direction, target or path where it affects the explanation. Name the state that continues and when it ends. Include intended camera changes, layers or exact placement where they change meaning, focus or fidelity to the look. Give an intended sound treatment and reference or construction direction when it matters. Tie sound cues to the same named event as the visual. Final mixing belongs to production.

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
