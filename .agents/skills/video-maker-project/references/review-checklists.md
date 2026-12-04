# Stage review checklists

The main chat selects the current section and includes it in the [review assignment](team-review.md). Include enough exact evidence for the scope of the check. Reviewers use the evidence supplied with the assignment.

## Brief

- **Evidence.** Brief, viewer objective, constraints, and the source passages that establish material claims and qualifications. Include the original passage if the brief uses a translation or extract.
- **Check.** Confirm the audience, expected outcome, scope, facts, assumptions, and the distinction between an illustrative example and a measured result. Identify the public title and any internal metadata separately.

## Script

- **Evidence.** Exact master script, audience and prior knowledge, viewer outcome, relevant original claims and conditions, and the spoken-export comparison result. Include all spoken spans and associated visual directions for a whole-script review. Include the applicable viewer checks and findings guidance from the [script review rubric](stages/educational-scriptwriter/references/script-review.md) in the assignment.
- **Check.** Follow the explanation in order. Check the opening, whether each detail arrives in time, which line or cue gives each key term meaning, and whether the example supports the intended inference. Try a fresh case when the outcome requires applying a rule or making a choice. Check analogy mappings and limits where applicable. Read a demanding passage at speaking pace. In Hinglish, check natural phrasing with familiar technical terms. Flag production words in speech or a public title that contains an internal tracking label. Use the comparison result for exact export equality.
- **Findings.** Use the existing JSON fields. Give the span or cue in `location`, show the specific gap in `evidence`, state the likely viewer misunderstanding in `effect`, and give a concrete revision and a result to check in `fix`.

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
- **Proportionality.** Assess the selected treatment and the effort needed to adapt it. A custom part or an omitted optional cue can pass. Judge the choices that affect the lesson.

## Storyboard

- **Evidence.** Exact written board, viewer objective, relevant narration anchors, binding visual decisions and assumptions.
- **Check.** Trace setup, trigger, result, and what stays the same. Check whether the planned visual teaches the intended mechanism. Check continuity, focus, time to inspect a result, exact scene copy, and literal text in recurring elements such as a chapter header. Flag any creative decision the build needs that the board has left open.
- **Resource pilot.** Use the reviewed resource plan to check the proposed use. Verify the entry cue, duration or exit, any crop or trim that changes meaning, and how an audio cue works with narration. Give the scene or event ID in a finding.

## Built composition

- **Evidence.** Approved copy, visual and media decisions, and the implemented screen content for the exact candidate. Provide visible text and its source location or exact source excerpts. Include the shared components, overlays, captions, conditional states, and media that can change what appears on screen. Use extracted text or markup when it covers the implemented state. Name any material gap in the evidence.
- **Check.** Compare the implemented content with the approved board for each scene and recurring element. Flag added tracking IDs, placeholders, unapproved labels, misleading images, omitted teaching evidence, and states that no longer convey the intended action. Keep IDs, terms, source values, and labels that serve the viewer. Report a missing comparison as blocked. Leave rendered legibility, motion, and aural delivery for user playback.
- **Resource pilot.** Verify the implemented selection and version against the plan and board. Check visible credit placement and use source or local check evidence for crop, timing, and audio settings. Record playback questions for the user.

## Technical checks run by the main chat

- Confirm the spoken export, recording identity, timestamp bounds, and accepted input versions.
- Run the production preflight validator for the selected app or project. Validate the delivered MP4 for frame coverage, resolution, frame rate, duration and audio.
- Keep evidence for the exact tested files. Record any remaining playback questions separately.
