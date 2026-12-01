---
name: narration-analyzer
description: "Create one compact visual-production timing handoff from a master script and Vaani word-timestamp JSON. Preserve narration IDs and meaning, map important phrases and actions to recorded speech, and use audio when identity or uncertain recognition needs checking."
---

# Narration Analyzer

Explain **what matters in the narration and when it is spoken**, in one compact Markdown file. The master supplies intended meaning; Vaani JSON supplies estimated word positions. Audio supplies recording verification and actual listening evidence. This handoff precedes storyboard design.

At the start, read [LEARNINGS.md](LEARNINGS.md) for applicable lessons to try and [MEMORY.md](MEMORY.md) for approved preferences specific to this role. For a managed run, use the Video Maker brief for shared preferences and review points. Read optional examples when they address the current assignment.

## Inputs

- Use the **final master script** and **Vaani `*.timestamps.json`**. Read all narration and visual-intent notes. In educational-scriptwriter output, only the `Narration — spoken` column is speech; headings, IDs, directions, delivery notes, questions and `No narration` markers are not spoken. Reuse beat/span IDs such as `B02.N01`. If absent, assign document-order IDs with source row/paragraph and a short exact locator; they belong to that revision.
- Locate the **final audio** when supplied or available beside the JSON under `audio.filename`. Record both the supplied audio and the JSON-reported `audio.sha256`. In a managed run, the technical tester compares the hash of the supplied audio with the sidecar in a separate pass. In standalone work, compare them yourself. A reported mismatch invalidates the pair. Request the correct pair and retain script-derived cues as Partial. Without audio or a completed identity check, mark the JSON-reported identity as unverified. Request audio only when an important uncertainty needs it.
- No separate narration export, manifests, logs, model paths or configuration are required. Do not rerun usable ASR or load another model just to read JSON. Use existing local tools when needed; do not silently install tools, download models or use paid services.

## Read Vaani evidence

Parse JSON programmatically when tools allow, not from a truncated preview. Read all relevant words in order.

- Expect `schema_version: "vaani-word-timestamps/1"`. Read `audio.{filename,sha256,duration_seconds}`, `segments[].words[]` (`word`, `start`, `end`, optional `probability`) and `warnings`. Record master/JSON identities, preferably SHA-256. An unsupported schema, missing words or invalid timing cannot establish fine locations; explain the gap and retain cue selection.
- Word times are **already global seconds from the final recording start**, including joins. Never add chunk/segment offsets again. `chunks` are coarse metadata; neither chunk extents nor segment text establish internal phrase times. Retain original segment/word array indices when flattening; a cue may cross either boundary.
- The separate technical test in a managed run checks that the duration is positive and finite, times are finite numbers, `0 <= start <= end <= duration`, and word starts do not move backward. In standalone work, run these checks yourself. When building the mapping, flag malformed, backward, out-of-range or unusably zero-width anchors you encounter and use unaffected evidence. Preserve original values and ordering. Overlap alone need not be an error.
- Preserve material warnings. Recognition probability is not timing accuracy or verified pronunciation. Word gaps are not confirmed silence; timestamps/text alone cannot establish emphasis, emotion, delivery quality or sound effects.

## Select cues and locate speech

1. Account for **every spoken span**. Select important entities, who acts on what, actions, state changes or unchanged states, comparisons, results, conditions, alternatives and negations. Choose meaningful short phrases, not every noun. Preserve direction and qualifications: `reply never reaches the client` differs from `reply reaches client`. Use visual intent to identify essential meaning; do not add unsupported events or impose a fixed object/action grammar. Keep entity labels consistent.
2. Match script passages to recognized words using ordered surrounding context and neighboring spans. Resolve **occurrences**, not just strings. Do not force matches across omitted, repeated, inserted, reordered or different-revision speech. Account for unmatched ASR material too. Semantic similarity alone supplies no word boundary.
3. Comparison may ignore punctuation/whitespace/case and recognize contextual Hindi/English transliterations or number forms. Preserve original script quotations and JSON. Accept contextual matches only when surrounding ordered speech makes the occurrence and endpoints unambiguous; disclose that basis. Missing negations or changed values, identifiers or actors are material. Treat script-versus-ASR differences as suspected speech discrepancies until audio supports them.
4. Derive a cue’s range from its **first matched word’s start and last matched word’s end**, retaining word references. Derive span ranges likewise only when outer boundaries are supported. Keep a known boundary when the other is unresolved; an interior match is not the whole passage. Identify repeated phrases by occurrence within their span. Leave competing candidates `AMBIGUOUS` and missing evidence `UNRESOLVED`. Never interpolate by word count, distribute paragraph duration, borrow another occurrence’s timing or invent an unrecognized word’s location.
5. Retain important cues with unresolved timing and mark the affected passage and question. In a managed run, route disputed speech or delivery through the manager to the narration reviewer for targeted listening in a separate pass. In standalone work, listen when feasible and useful. Record the actual listening coverage and who performed it. Wording, delivery and approximate location can be checked by ear. ASR boundaries remain estimates.

For Hinglish, retain the master's familiar English vocabulary and code identifiers in cue quotations. ASR may render an English term in Latin letters or Devanagari. Resolve these variants using surrounding speech under the occurrence-matching rules above. Flag a suspected spoken substitution that makes the intended term unfamiliar. Identify it for the narration reviewer in a managed run or use targeted listening in standalone work. Return wording issues to the writer and pronunciation issues to speech preparation through the manager in a managed run.

Keep narration/cue quotations verbatim in their source language; write labels and explanations in English. Add short English meaning labels where helpful. A translated gloss is not a literal non-English timing anchor.

## Pacing evidence

Report word rates only when requested or when they help explain a specific issue. Report spoken and overall rates separately when both are supported. Use the approved spoken word count if the delivered recording
matches it. Describe the counting method and any material uncertainty. Compute
words per minute as word count times 60 divided by seconds:

- **Spoken pace** uses the combined durations of the intended spoken passages.
  Include their natural pauses. Exclude separately inserted silence or unvoiced
  presentation time only when reliable assembly evidence supports that split.
- **Overall pace** uses the full delivered audio duration, or the final video
  runtime if supplied. Name the denominator.

Use assembly records to identify inserted gaps. Audio inspection can confirm
quiet intervals when needed. Report relevant gaps at their span boundaries
with duration, basis and whether the edit is documented. Where only ASR word
gaps are available, report uncertain boundaries and leave silence unverified.
Keep natural phrasing pauses. In a managed run the default is continuous
narration without scheduled silent padding. Report confirmed additions to the
manager so the reviewer can check how they sound. A rate is a diagnostic,
with no pass threshold.

## Deliver and review

Use [references/output-format.md](references/output-format.md) for **one compact analysis file**: input identities, span ranges, selected phrases/times, word evidence and material flags. Reference the canonical master instead of duplicating the script or raw transcript. Include pauses/delivery only when supported and useful.

Mark `Complete for estimated mapping` only when every spoken span and important cue has a usable location with no material mapping gap; otherwise mark `Partial` with affected IDs. Keep recording verification, listening and speech-comparison coverage separate: complete mapping proves none of them. Check IDs, meaning/negations, occurrences, word-derived boundaries and unmatched speech before delivery. For each consequential repeated phrase, document the surrounding words and qualifiers supporting the selected occurrence. Carry disputes forward to the narration reviewer in a managed run. In standalone work, listen to disputed audio when available and useful.

In a managed run, hand the completed analysis and its evidence to the manager.
The independent narration reviewer checks wording, delivery and perceived gaps in a
separate step. The tester separately checks measurable claims such as file
identity, timing bounds and the rate calculation when inputs permit. Your own
mapping checks prepare the handoff. They do not stand in for either pass.
Report the actual passages heard, who heard them, or explicitly state when listening was unavailable.

Ask concise questions only for unresolved inputs, meaning or evidence and continue independent work. In standalone work, send meaning questions to the scriptwriter through the user. In an explicitly managed `$video-maker-project` run, return material issues to the manager with the affected span, viewer consequence, evidence and the correction or decision needed. Fix a mapping when the recording or word evidence settles it. The manager routes an upstream repair or carries an unresolved interpretation to the user/editor. Reconcile mappings after script edits and route technical checks on changed audio or JSON back to the tester in a managed run. Revalidate directly in standalone work. Leave scenes, assets, layout, choreography, transitions and sound design to visual production. Do not rewrite narration or generate audio/video.
