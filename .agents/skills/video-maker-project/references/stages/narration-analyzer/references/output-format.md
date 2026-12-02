# One compact analysis file

Deliver one UTF-8 Markdown file, normally `<topic>-narration-analysis.md`; inline is sufficient for a short request. This is a readable handoff, not a renderer contract. Prefer basenames/relative references where sufficient; avoid private installation/model paths. Keep a single analysis document and refer to the existing script and timestamps. Keep the reviewer and tester reports separate.

```text
# Narration analysis — <title>
Status: <Complete for estimated mapping / Partial — affected IDs and reason>
Master: <filename, revision or SHA-256> | Language: <spoken language>
Timings: <JSON filename, SHA-256> | Schema: vaani-word-timestamps/1
Audio: <filename> | SHA-256: <JSON-reported hash>
Identity: <check result and who checked / JSON-reported only / mismatch>
Duration: <seconds, JSON-reported unless independently checked>
Evidence: <ASR estimates; exact/contextual matching; shared limitations>
Listening: <user playback pending / who listened, checked passages and observations>
Comparison: <script vs ASR coverage; suspected or confirmed differences>
Pace (optional): <spoken WPM and duration basis | overall WPM and runtime basis | unavailable evidence>
Added gaps: <affected span boundaries, measured duration and evidence, when supported>
Word refs: sN:wM = zero-based segment/word ARRAY indices; ranges inclusive.

B02.N01 | <start–end s, partial boundary, or UNRESOLVED>
- <English meaning/action label> | "<exact script phrase>" | <range s> @ <word refs>
- <another cue> | "<exact phrase>" | AMBIGUOUS: <candidate ranges/refs>
Flag: <material local issue; only when needed>
Pause/delivery: <supported observation and evidence; only when useful>
```

State shared limitations once. A cue normally needs only a meaning label, original phrase, time and word references; add local detail for consequential mismatches or uncertain endpoints. Probability values are optional evidence, not an invented confidence score.

Use the pace and added-gap fields when relevant to the run. State what could
be measured from assembly or audio evidence. A gap in ASR words alone cannot
establish silence. Keep independent review and test reports outside this handoff.

The master holds complete narration and visual intent. Add a short `Text:` locator only for assigned IDs or hard-to-find passages. Account for a span needing no finer cue with its supported range and `No additional visual cue`. Add `Unmatched speech` only for extra/repeated ASR material or an unassigned interval.

Times locate speech, not animation commands or mandatory cuts. Keep conditions/negations in cue wording; distinguish hypothetical and observed events in meaning labels. `s0:w14–20` is within one segment; `s0:w41–45 + s1:w0–6` crosses segments. These times already include offsets. Normally round to hundredths of a second; rounding adds no accuracy.

Use `UNRESOLVED` for missing evidence and `AMBIGUOUS` with unselected candidates for competing occurrences. A partly located span can say `12.34–UNRESOLVED`; give a supported interior range only to its own smaller cue. Chunk/segment extents and neighboring words cannot fill missing endpoints. Material unresolved cues make the report Partial. Absent audio alone does not prevent complete estimated mapping, but identity/listening remain unverified.

## Fictional example

These words/times are invented; no recording was analyzed.

```text
B01.N01 | 0.50–7.40 s
- Request arrival | "The request arrives" | 0.50–2.00 s @ s0:w0–2
- Processing | "The server processes it" | 2.40–4.30 s @ s0:w3–6
- Reply blocked | "the reply never reaches the client" | 4.60–7.40 s @ s0:w7–12

B01.N02 | UNRESOLVED
- Possible retry | "The client might retry" | UNRESOLVED
Flag: No unambiguous ASR counterpart; audio inspection needed. Report status: Partial.
```

Keep non-English quotations in their original language and meaning labels in English. End with a short question only when an artifact or decision is needed. Do not append a storyboard, rewritten narration, raw word dump or decorative effects list.
