# Manual learning-editor handoff

The user carries questions to the learning editor and brings answers back. The scriptwriter identifies a presentation obstacle; the learning editor decides whether to repair the content, correct the interpretation or retain an intentional simplification.

## Decide whether an issue needs the editor

Raise an issue when it affects correct conveyance of the approved lesson: contradictory or misleading supplied claims, a missing relationship necessary for an assigned point, an ambiguous mechanism that changes the visual meaning, or required coverage that cannot reasonably fit the specified audience, prior knowledge and duration.

Ordinary accessibility improvements belong to the writer: replace unfamiliar wording, define a required term using the approved meaning, reorganize sentences or let a useful visual comparison carry part of the explanation. Do not ask permission for these changes. An editor decision is needed when comprehension would require unapproved prerequisite content, an essential condition or distinction would need removal, or wording and sequencing cannot resolve a genuine scope/format conflict.

Do not raise a blocker merely because the source omits adjacent topics, could support a longer explanation, lacks production preferences that can be chosen routinely, or would benefit from a more elaborate story. Intentionally excluded hosting/networking details, for example, do not become missing prerequisites merely because the writer could explain them.

If a supplied claim appears inaccurate, flag the exact claim and concern. Do not silently change it, endorse it through polished narration, or turn the assignment into an independent research task. If a settled simplification would create a new, specific contradiction in the script, return that conflict for a decision.

## Compose the packet

Use one copyable English section, including source summaries, interpretations and requested decisions. Identify source paragraphs and narration spans with stable references. For non-English material, provide a faithful English paraphrase labeled as a paraphrase rather than as a literal quotation. Retain the reference to the original so its wording can be checked; do not translate or rewrite the source itself. Include enough context that the editor can answer without the rest of this chat. Keep questions focused and combine issues that share one underlying decision.

```text
LEARNING-EDITOR HANDOFF
Topic / source version:
Approved learning goal and relevant scope:
Current outline / affected step:

Q01 — Short issue title
Source reference / affected narration-span IDs:
Relevant English excerpt or labeled English paraphrase:
My interpretation:
Difficulty conveying the assigned idea:
Why the answer matters / affected beats:
Decision requested:
Blocking: affected beats only / whole explanation / non-blocking

Please respond using the question IDs. For each issue, clarify whether:
- the source needs a correction or a missing connection;
- my interpretation should change; or
- the content is intentionally simplified, and which meaning must be preserved.
Include replacement wording or a scope decision where appropriate.
```

These are categories of response, not a forced multiple-choice answer. A tentative option can help, but label it as a proposal and leave room for the editor to reject the writer's premise. A good question makes misunderstanding repair possible; it does not demand that the editor add the writer's preferred material.

Example: `The text says the original changes and that customers see the new version, but does not establish whether they reopen the page. Should the demonstration include reopening/refreshing, intentionally omit retrieval details while avoiding a live-update implication, or have I misunderstood the intended behavior?` Ask this only if the provided content actually leaves the behavior consequentially ambiguous; do not ask when it has already been settled.

## Stop and resume proportionally

- Continue the unaffected outline and beats. Leave dependent content explicitly pending rather than inventing its resolution.
- If the unresolved decision changes the entire explanation, deliver the question packet and a provisional outline, and wait for the user's returned answer before polishing dependent narration.
- If no issues need the editor, deliver the script without manufacturing a question round.
- On return, match answers to stable question IDs regardless of their language. Accept an answer pasted without IDs when its mapping is clear. Preserve its meaning and summarize the decision and its effect in English; do not require unnecessary reformatting.
- Resolve the issue when the decision is clear, even if the editor rejects the writer's interpretation or requests a simpler explanation. Revise only what follows from that decision, including visual notes and continuity. Recheck narration readability and density, cue references and required coverage after the revision. Narration still follows the content's language; production notes remain English.
- Keep unanswered consequential questions open. If returned answers conflict with one another or remain too ambiguous to implement, ask a narrower follow-up identifying that specific conflict.

In standalone work, give the packet to the user. In an explicitly managed `$video-maker` run, give it to the manager for delivery to the user. An editorial answer still comes from the user or learning editor. Keep the issue open until that answer arrives.
