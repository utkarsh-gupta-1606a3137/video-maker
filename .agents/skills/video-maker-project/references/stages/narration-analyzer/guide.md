---
name: narration-analyzer
description: "Create one compact visual-production timing handoff from a master script and Vaani word-timestamp JSON. Preserve narration IDs and meaning, map important phrases and actions to recorded speech, and use audio when identity or uncertain recognition needs checking."
---

# Narration Analyzer

Explain **what matters in the narration and when it is spoken**, in one compact Markdown file. The master supplies intended meaning; Vaani JSON supplies estimated word positions. Audio supplies recording verification and actual listening evidence. This handoff precedes storyboard design.

## Inputs

- Use the **final master script** and **Vaani `*.timestamps.json`**. Read all narration and visual-intent notes. In educational-scriptwriter output, only the `Narration — spoken` column is speech; headings, IDs, directions, delivery notes, questions and `No narration` markers are not spoken. Reuse beat/span IDs such as `B02.N01`. If absent, assign document-order IDs with source row/paragraph and a short exact locator; they belong to that revision.
- Locate the **final audio** when supplied or available beside the JSON under `audio.filename`. A matching basename is not proof of identity: compare its SHA-256 with `audio.sha256`. On mismatch, stop applying those timings to that recording; request the correct pair and retain script-derived cues as Partial. Without audio, continue with JSON-reported identity explicitly unverified. Request audio only when an important uncertainty needs it.
- No separate narration export, manifests, logs, model paths or configuration are required. Do not rerun usable ASR or load another model just to read JSON. Use existing local tools when needed; do not silently install tools, download models or use paid services.

## Read Vaani evidence

Parse JSON programmatically when tools allow, not from a truncated preview. Read all relevant words in order.

- Expect `schema_version: "vaani-word-timestamps/1"`. Read `audio.{filename,sha256,duration_seconds}`, `segments[].words[]` (`word`, `start`, `end`, optional `probability`) and `warnings`. Record master/JSON identities, preferably SHA-256. An unsupported schema, missing words or invalid timing cannot establish fine locations; explain the gap and retain cue selection.
- Word times are **already global seconds from the final recording start**, including joins. Never add chunk/segment offsets again. `chunks` are coarse metadata; neither chunk extents nor segment text establish internal phrase times. Retain original segment/word array indices when flattening; a cue may cross either boundary.
- Check duration is positive and finite, times are finite numbers, `0 <= start <= end <= duration`, and word starts do not move backward. Flag malformed, backward, out-of-range or unusably zero-width anchors; do not silently sort, clamp or invent replacements. Use unaffected valid evidence. Overlap alone need not be an error.
- Preserve material warnings. Recognition probability is not timing accuracy or verified pronunciation. Word gaps are not confirmed silence; timestamps/text alone cannot establish emphasis, emotion, delivery quality or sound effects.

## Select cues and locate speech

1. Account for **every spoken span**. Select important entities, who acts on what, actions, state changes or unchanged states, comparisons, results, conditions, alternatives and negations. Choose meaningful short phrases, not every noun. Preserve direction and qualifications: `reply never reaches the client` differs from `reply reaches client`. Use visual intent to identify essential meaning; do not add unsupported events or impose a fixed object/action grammar. Keep entity labels consistent.
2. Match script passages to recognized words using ordered surrounding context and neighboring spans. Resolve **occurrences**, not just strings. Do not force matches across omitted, repeated, inserted, reordered or different-revision speech. Account for unmatched ASR material too. Semantic similarity alone supplies no word boundary.
3. Comparison may ignore punctuation/whitespace/case and recognize contextual Hindi/English transliterations or number forms. Preserve original script quotations and JSON. Accept contextual matches only when surrounding ordered speech makes the occurrence and endpoints unambiguous; disclose that basis. Missing negations or changed values, identifiers or actors are material. Treat script-versus-ASR differences as suspected speech discrepancies until audio supports them.
4. Derive a cue’s range from its **first matched word’s start and last matched word’s end**, retaining word references. Derive span ranges likewise only when outer boundaries are supported. Keep a known boundary when the other is unresolved; an interior match is not the whole passage. Identify repeated phrases by occurrence within their span. Leave competing candidates `AMBIGUOUS` and missing evidence `UNRESOLVED`. Never interpolate by word count, distribute paragraph duration, borrow another occurrence’s timing or invent an unrecognized word’s location.
5. Retain important cues with unresolved timing. When audio and suitable playback/inspection tools are available, check affected passages if useful; otherwise name the missing evidence. Record actual listening coverage. Listening may check wording, delivery or approximate location; it does not make ASR boundaries exact. Do not claim acoustic findings from text alone.

Keep narration/cue quotations verbatim in their source language; write labels and explanations in English. Add short English meaning labels where helpful. A translated gloss is not a literal non-English timing anchor.

## Deliver and review

Use [references/output-format.md](references/output-format.md) for **one compact analysis file**: input identities, span ranges, selected phrases/times, word evidence and material flags. Reference the canonical master instead of duplicating the script or raw transcript. Include pauses/delivery only when supported and useful.

Mark `Complete for estimated mapping` only when every spoken span and important cue has a usable location with no material mapping gap; otherwise mark `Partial` with affected IDs. Keep recording verification, listening and speech-comparison coverage separate: complete mapping proves none of them. Check IDs, meaning/negations, occurrences, word-derived boundaries and unmatched speech before delivery. For each consequential repeated phrase, verify that the selected occurrence has the surrounding words and qualifiers of its intended master span. Listen to the disputed audio when available and useful.

Ask concise questions only for unresolved inputs, meaning or evidence and continue independent work. In standalone work, send meaning questions to the scriptwriter through the user. In an explicitly managed `$video-maker-project` run, return material issues to the manager with the affected span, viewer consequence, evidence and the correction or decision needed. Fix a mapping when the recording or word evidence settles it. The manager routes an upstream repair or carries an unresolved interpretation to the user/editor. Reconcile mappings after script edits and revalidate after audio/JSON changes. Leave scenes, assets, layout, choreography, transitions and sound design to visual production. Do not rewrite narration or generate audio/video.
