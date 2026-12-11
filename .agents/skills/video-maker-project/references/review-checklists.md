# Stage review checklists

The main chat selects the current section and includes it in the [review assignment](team-review.md). Include enough exact evidence for the scope of the check. Reviewers use the evidence supplied with the assignment.

## Brief

- **Evidence.** Brief, viewer objective, constraints, and the source passages that establish material claims and qualifications. Include the original passage if the brief uses a translation or extract.
- **Check.** Confirm the audience, expected outcome, scope, facts, assumptions, and the distinction between an illustrative example and a measured result. Identify the public title and any internal metadata separately.

- **One outcome.** Write one observable decision or explanation the viewer should be able to make after the lesson and choose one concrete example that carries it. Show the core mechanism before secondary arithmetic, exceptions, or terminology that depend on it. Keep required depth in a later beat or distinct section. If the requested scope and format conflict, ask about that conflict rather than silently dropping coverage.

- **Example choice.** For a conceptual lesson, plan a familiar story for the idea that needs the most explanation. Name who is trying to do what, what changes or fails, what result the viewer can predict, and how it maps to the lesson. If a direct example teaches the idea better, name the example and give a reason specific to the mechanism or audience. The brief reviewer returns a missing or unsupported choice for revision.

## Script

- **Evidence.** Exact master script, the brief's example choice and any reason for a direct example, audience and prior knowledge, viewer outcome, relevant original claims and conditions, and the spoken-export comparison result. Include all spoken spans and associated visual directions for a whole-script review. Include the applicable viewer checks and findings guidance from the [script review rubric](stages/educational-scriptwriter/references/script-review.md) in the assignment.
- **Check.** Follow the explanation in order. Check the opening, whether each detail arrives in time, which line or cue gives each key term meaning, and whether the example supports the intended inference. Try a fresh case when the outcome requires applying a rule or making a choice. Check analogy mappings and limits where applicable. Read a demanding passage at speaking pace. In Hinglish, check natural phrasing with familiar technical terms. Flag production words in speech or a public title that contains an internal tracking label. Use the comparison result for exact export equality.
- **Story check, before synthesis.** For a new conceptual script, check the story choice against the brief. Cite the spans that show the familiar setup, action, consequence, and connection to the real mechanism. State what the listener can predict from the story. For a direct example, cite the brief's reason and the spans that show how the direct case helps the intended viewer reach the inference. Return `changes_needed` if the chosen story is missing, serves only as decoration, or leaves a misleading connection. For a direct example, return `changes_needed` if the brief gives no specific reason or the script does not deliver that benefit. Resolve the finding and recheck the affected material before narration.
- **Code walkthrough, before synthesis.** For every meaningful code line or keyword in scope, point to the narrated operation, its input or state, and its visible effect in the paired intent. In the first-listen passage, cite the exact fragment and trace one concrete value through it in order. Require a revision if the viewer must infer which fragment or input the narrator means, what the code does, or why the result changes.
- **First-listen evidence, before synthesis.** In the existing script review, read the densest representative 30–45 seconds at speaking pace (or the whole passage if shorter). Judge it in sequence using only stated prerequisites and what the viewer has already been shown or told. In the existing review coverage, cite the span and paraphrase what changed, why it happened, and the next decision or inference the lesson supports; point to the line or visual cue for each. Later context, an unexplained key term, or terminology that obscures the action is a blocking finding, not a pass on factual accuracy alone. The main chat makes one focused repair and asks the same reviewer to recheck the changed passage before synthesis. If the remaining conflict is about required coverage, ask the user or learning editor; otherwise report the precise blocker without guessing or starting downstream work.
- **Findings.** Use the existing JSON fields. Give the span or cue in `location`, show the specific gap in `evidence`, state the likely viewer misunderstanding in `effect`, and give a concrete revision and a result to check in `fix`.

- **Linked scenarios.** Read across the cut. Check that the spoken lines connect the previous success to the changed condition, the failure point and the next question. Cite the two spans if the listener must supply that link.

## Narration

- **Evidence.** Approved speech settings, completed Vaani job manifest, recording and timing validation result, recognized wording beside approved wording at material discrepancies, rate basis, and known added gaps.
- **Check.** Look for omissions, changed meaning, disputed terms, and gaps that interrupt the explanation. State where recognition provides uncertain evidence. Record what the user needs to hear during playback.

## Timing analysis

- **Evidence.** Relevant cue entries, exact master wording and nearby recognized words with original word references, times and uncertainty flags. Include material repeated or disputed anchors and the coverage and bounds results.
- **Check.** Confirm the intended occurrence, actor, direction, negation, conditions, and supported endpoints. Leave uncertain endpoints open or use a wider supported window when it preserves the intended inference.

## Resource selection and preparation

- **Evidence.** Exact resource plan, relevant beat or event, prepared local revision, applicable source and credit evidence, and any preview or local check needed to assess the proposed use. Include the reason for adapting, building, or omitting a part when it affects the lesson.
- **Teaching fit.** Check that each selected resource supports the beat. Inspect defaults that could change the meaning or distract from it, such as sample data, text, camera movement, branding, or sound.
- **Practical fit.** Check that the proposed crop, trim, timing, or styling preserves the evidence. For sound, check that the planned cue has a clear purpose and leaves room for the narration. Confirm the chosen library path and revision, and the license and credit evidence for external resources.
- **Reuse evidence.** Check that searches reflect the cue's action, function, or feel and cover useful asset types and local component capabilities. A broad topic miss is insufficient. Trace each material decision to an existing reference, a composition recipe, a licensed source, or a reason for custom work or omission. Confirm that the director resolved any change to cue intent.

## Storyboard

- **Action across the lesson.** Check the full cue list for every recurring layout that carries a teaching action, including chapter sections outside the sample set. Name those layouts and the beats they serve. Inspect opening and result frames from a representative action in each. Ask what the viewer can infer with explanatory headings and captions set aside. Keep necessary labels, measured values, and exact code. Give `changes_needed` if an important action is conveyed chiefly by explanatory cards or if that pattern repeats across a section. For example, show Meera opening the carrier record and matching its scan to the parcel. A row of cards naming those steps cannot show her doing them. Request more frames if the supplied evidence leaves an important pattern unchecked.

- **Draft frames and assets.** Open the rendered samples and identify the actual subject, action and result. Check whether the scene makes sense with its necessary labels and values. Use the preferred visual reference when it fits the lesson. Look for recognizable 2D characters and props, continuity, clear focus, readable state changes, and recurring cards that substitute copy for actions. Check the exact asset selected for each major need and the closest alternative for any material custom build. Return a revision with the scene ID if the pattern or asset choice obscures the story.

- **Scene handoff.** Check that the producer can find the opening state, timed motion, and sound decision for each scene. A shared rule can cover several scenes. Check any `Must preserve` condition against the narrated result and the planned exit.

- **Sound decisions.** Check the [sound plan](reuse-first-production.md#plan-sound-by-event-or-section). For an effect, check the visible trigger, intended sound, purpose, timing and mix direction. For music or ambience, check the section, entry, exit and speech priority. Confirm the decision where a section uses narration alone.

- **Resource plan.** Check the [reuse-first evidence](reuse-first-production.md#evidence-to-save-before-building). Verify the selected parts can perform their required actions. Flag a custom proposal that lacks a checked candidate and a justified exception. Give the scene or cue ID and the evidence needed.

- **Evidence.** Exact written board, viewer objective, relevant narration anchors, binding visual decisions and assumptions.
- **Check.** Trace setup, trigger, result, and what stays the same. Check whether the planned visual teaches the intended mechanism. Check continuity, focus, time to inspect a result, exact scene copy, and literal text in recurring elements such as a chapter header. Flag any creative decision the build needs that the board has left open.
- **Takeaways.** Identify what the viewer must remember, copy, or use later. Check that the screen preserves the complete useful relationship, condition, or instruction in concise words. Check where it appears and how long the viewer can inspect the complete set.
- **Linked scenarios.** Compare the exit of the first scene with the entry of the next. Check that the same example carries forward and that the changed condition and its consequence appear on the spoken cue.
- **Visual story.** Apply the [visual explanation standard](visual-explanation-standard.md#review-the-written-storyboard). Check the storyboard in order. Cite representative shots where the actor or object, action, and visible result carry the explanation without explanatory copy. Identify repeated layouts that hide a change in the story. Include the contact sheet in the evidence when the user reviews visual direction.
- **Cue intent and timing.** Trace each material cue from direction to its timed event. Check what it helps the viewer notice, its target, duration, and what stays visible or audible. Check that each required cue has a usable reference or build recipe. An omitted optional cue must preserve meaning. Check that event sounds support the intended action and leave narration clear. Cite the scene or event ID and hold acceptance if a required cue is unresolved.
- **Attention cues.** Check where the viewer should look at each important spoken point. A clear reveal can stand alone. Check that a highlight identifies an element already on screen when the narration returns to it or when other visible elements compete for attention. For a narrated relationship, check which elements the connector joins and when it appears.
- **Resource pilot.** Use the reviewed resource plan to check the proposed use. Verify the entry cue, duration or exit, any crop or trim that changes meaning, and how an audio cue works with narration. Give the scene or event ID in a finding.
- **Code walkthrough.** Trace each taught operation from the exact fragment and operand to its visible result. Check the narrated phrase, target and timing for each distinct action, including failed comparisons and later filters. Require a revision if focus stays on the whole query, the operand is hard to locate, or the result changes before its cause is shown.

## Built composition

- **Action across the lesson.** Check the full cue list for every recurring layout that carries a teaching action, including chapter sections outside the sample set. Name those layouts and the beats they serve. Inspect opening and result frames from a representative action in each. Ask what the viewer can infer with explanatory headings and captions set aside. Keep necessary labels, measured values, and exact code. Give `changes_needed` if an important action is conveyed chiefly by explanatory cards or if that pattern repeats across a section. For example, show Meera opening the carrier record and matching its scan to the parcel. A row of cards naming those steps cannot show her doing them. Request more frames if the supplied evidence leaves an important pattern unchecked.

- **Rendered frames.** Compare the rendered composition with the approved samples and written board. Inspect the actual scene states and selected assets. Check that the repeated layouts still show the important actions and results. Cite the frame and source when requesting a change.

- **Audio cues.** Compare the audio source, trim, start, end, and level in the source or frame plan with the approved event or section. Flag an omitted required sound, a sound on the wrong event, or a planned level that could mask speech. Record audible balance questions for playback.

- **Resource use.** Check the implemented component or asset against the accepted resource plan. Flag an unexplained rebuild or substitution. Verify library records for reusable additions in the shared app. For older runs with an editable project, use the [local asset evidence](run.md#standalone-project).

- **Evidence.** Approved copy, visual and media decisions, and the implemented screen content for the exact candidate. Provide visible text and its source location or exact source excerpts. Include the shared components, overlays, captions, conditional states, and media that can change what appears on screen. Use extracted text or markup when it covers the implemented state. Name any material gap in the evidence.
- **Check.** Compare the implemented content with the approved board for each scene and recurring element. Flag added tracking IDs, placeholders, unapproved labels, misleading images, omitted teaching evidence, and states that no longer convey the intended action. Keep IDs, terms, source values, and labels that serve the viewer. Report a missing comparison as blocked. Record remaining full-timeline motion and audio checks for user playback.
- **Visual action.** Apply the [scene design standard](scene-design-standard.md#carry-the-decisions-into-the-build). Cite the implemented object, action, narration cue, and visible result against the approved storyboard. Return the beat for revision if screen copy supplies the main action or result in place of the built scene. Use source and frame-plan evidence.
- **Reasoning and attention.** For an interaction, trace what each participant can see, the decision that changes, and its consequence. For several changing values, identify the single detail the viewer needs next. Carry any remaining comprehension and attention questions into the final playback check.
- **Cue implementation.** Before export, use source or local check evidence to verify required cues, their timing and targets, and the planned narration balance. Check that the implemented resource or recipe matches the board and that the reuse claim matches what the implementation uses. Record any mix or timing question that needs user playback.
- **Scene conditions.** Trace each `Must preserve` condition to the implemented state or frame range. Return a change if the build alters a required value, adds a sound where the board calls for silence, or loses a required state at the cut. Cite the scene or event ID.
- **Attention cues.** Compare reveals, highlights, and connectors with the approved timing and targets. Flag a missing cue that makes the viewer search for the subject. Flag an added highlight when the reveal already identifies the subject clearly.
- **Resource pilot.** Verify the implemented selection and version against the plan and board. Check visible credit placement and use source or local check evidence for crop, timing, and audio settings. Record playback questions for the user.

- **Code walkthrough.** Use the implemented state and cue evidence to compare the actual fragment, input or state, visible action and result against the storyboard. Check at least the state before, during and after each consequential change. Require a revision for a wrong target, missing action, or cue that changes the output on the wrong spoken phrase. Matching the storyboard text alone is insufficient.

## Technical checks run by the main chat

- Confirm the spoken export, recording identity, timestamp bounds, and accepted input versions.
- Run the production preflight validator for the selected app or project. Validate the delivered MP4 for frame coverage, resolution, frame rate, duration and audio.
- Use the [final playback questions](../LEARNINGS.md#check-understanding-and-attention-separately) on the verified MP4. Keep evidence for the exact tested files. Record any remaining playback questions separately.
