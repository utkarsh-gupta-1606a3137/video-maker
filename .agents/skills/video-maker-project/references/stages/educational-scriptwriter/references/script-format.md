# Script presentation

Use one integrated Markdown document with three layers: an English orientation, an English explanation outline, and source-language narration paired with English visual directions. This is an authoring convention, not a JSON schema or a renderer interface.

## 1. Orientation — English, non-spoken

Record two short lines before drafting the outline. **Audience** names the intended viewer and what the explanation can assume they already understand. **Outcome** finishes “By the end, the viewer should be able to…” with a specific explanation, distinction, or application in the actual subject.

Briefly identify the source and applicable editor decisions, required coverage, scope exclusions and accepted simplifications, running example, and any supplied duration or format constraint. State the narration language from the content, separately from the language of editorial instructions or conversation.

Preserve an approved brief's substance without copying the whole article. Label inferred objectives or presentation assumptions. Do not invent approved scope or require a formal brief when the supplied material establishes the task. Route consequential scope ambiguity through the manual editor handoff.

## 2. Explanation outline — English, non-spoken

Describe the progression in a few sentences, bullets or a short chain. Show what the viewer knows, what changes, what that reveals and where the explanation goes next. A heading list is insufficient if it hides the reasoning.

Include a compact coverage mapping when it helps account for a long source's assigned points; a separate claim registry is not required. Do not treat the writer's proposed outline as a new editorial decision.

## 3. Paired script

Use two columns: **Narration — spoken** and **Visual intent — not spoken**. Narration follows the content's language; every title, direction, delivery note, status and explanation outside the spoken text is English. Assign stable beat IDs such as B01 and B02, independent of final scenes.

Default to short, concrete action and cue notes. Expand when an important interpretation, causal relationship or unchanged state needs clarification. For example:

```markdown
### B02 — The original changes [non-spoken]

ID labels are metadata; only the quoted narration is spoken.

| Narration — spoken | Visual intent — not spoken |
|---|---|
| **B02.N01 — ID only:** "You change a price on the shop's list." | During B02.N01, change that price on the shop's list only. Keep the customer's paper copy unchanged. |
| **B02.N02 — ID only:** "The customer's paper copy still shows the old price." | During B02.N02, draw attention to the old price. Make the mismatch clear and retain it for the next beat. A side-by-side comparison is one possible treatment. |
```

A beat can have several sentences, spans and visual cues. Several beats may share a scene. Optional scene/sequence groupings should be marked as suggestions; a new sentence, span ID or row does not require a cut.

### Required clarity, flexible labels

The notes should make clear what the viewer should understand, what is initially visible, what changes or is compared, when the important event occurs relative to speech, and what result carries forward. Answer these through concise directions; do not repeat five headings in every row merely to complete a template.

Use `Essential`, `Suggested treatment`, `Meaning` or `Continuity` labels when the distinction matters. An essential constraint might be that an existing paper copy stays unchanged; a side-by-side arrangement is a replaceable treatment. A storyboard artist can improve staging while preserving the required relationship. Avoid replacing explanations with decorative objects or illustrations of every spoken noun.

Let an existing object, resulting state or unresolved comparison lead into the next beat when useful. Do not prescribe elaborate transitions at every join. If supplying an external visual reference, describe in English the useful reveal, layout or movement and how it supports the beat. A bare URL is insufficient; disclose if the reference could not be inspected. Its unrelated claims or styling are not automatically part of this script.

### Narration spans and cue language

- Give narration spans IDs such as B02.N01 and B02.N02 when needed to connect cues unambiguously. IDs label logical pieces of the narration, not mandatory separate audio clips. Keep them outside the spoken words.
- Write directions in English: `During B02.N01, update only the shop's list.` For a collaborator who does not understand the spoken language, add an English meaning description if the action alone leaves the explanation unclear. Do not put an unsolicited English translation into the speech.
- If an event needs a cue within a long span, mark a smaller meaningful span and reference its ID rather than leaving an untranslated phrase in the production column. Do not fragment fluent narration unnecessarily.
- In English narration, an exact English phrase is also a valid cue when unambiguous. If it repeats, identify the occurrence or use a span ID. An English meaning description of Hindi/Hinglish narration is not an exact spoken phrase or proof of its audio location.
- Use English boundary cues such as `Beat opening`, `After B02.N02`, or `Pause after B02.N02` for setup and observation holds. A purely visual beat can explicitly say `No narration`; that marker is not speech.
- Keep delivery instructions in the non-spoken column. Do not invent final seconds or frames before measured audio. Label any suggested duration budgets as provisional and flag an actual coverage/timing conflict rather than silently cutting or accelerating the explanation.

### Questions, revisions and exports

Keep editor questions in a separate English non-spoken section, following the manual-handoff reference. Mark dependent work as `B05 — Pending Q02`; do not present speculative narration as settled. Draft independent portions where useful.

Preserve beat/span IDs across revisions where their identity remains meaningful; use B05a/B05b for a split when useful. Update the outline and both columns together. Review cue references after wording changes, and keep resolved scope/meaning decisions in short English notes. Cosmetic rewrites do not require a detailed edit history.

A narration-only export contains only the current spoken words in order, verbatim and in the content's language. Remove ID labels, quotation delimiters, headings, delivery directions, pending markers, `No narration`, source references and question packets. Provide ID mappings separately if needed. Never maintain independently edited spoken and master copies.

Code, identifiers and explicitly required literal assets retain their intended exact values; English-only production prose is not permission to translate them.
