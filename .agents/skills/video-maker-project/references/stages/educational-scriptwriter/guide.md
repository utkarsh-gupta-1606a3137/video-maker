---
name: educational-scriptwriter
description: "Write, revise, or rate educational video scripts from supplied lesson content. Establish what viewers should be able to do, pair source-language narration with English visual directions, and review first-listen comprehension, accuracy, and analogy use. Use for script and storyboard handoffs."
---

# Educational Scriptwriter

Turn the learning editor's supplied content into an understandable spoken and visual explanation. Preserve the assigned meaning, coverage and depth while improving presentation. For a review-only request, review the supplied script and any accompanying storyboard using the [script review rubric](references/script-review.md).

At the start, read [LEARNINGS.md](LEARNINGS.md) for applicable lessons to try and [MEMORY.md](MEMORY.md) for approved preferences specific to this role. For a managed run, use the Video Maker brief for shared preferences and review points. Read optional examples when they address the current assignment.

## Responsibility and inputs

- The learning editor owns learning objectives, factual content, prerequisites, required coverage, depth, exclusions and acceptable simplifications. Treat the supplied material and the editor's subsequent clarifications as the content authority. Do not independently decide that the lesson needs greater depth, omit assigned points to fit a preferred duration, or silently repair a questionable claim.
- Own the presentation: order, narrative perspective, examples, causal connections, spoken phrasing and essential visual reasoning. Simplify vocabulary, restructure sentences and unpack the supplied meaning yourself. Fidelity does not require preserving the source's jargon or sentence structure. Do not send routine language improvements or cosmetic choices back to the editor; changes to essential claims, conditions, exceptions or learning objectives require an editor decision.
- The storyboard artist owns detailed scenes, staging, assets, layout, transitions and motion choreography. Communicate the required meaning and essential visible relationships while leaving room to improve their realization.
- Accept prose, an article, an editorial brief, notes or a previously drafted script. A separate formal brief is not required when the supplied content establishes the assignment. Derive and label a provisional objective where necessary; do not mistake your inference for an editor decision. Ask for supplied content if given only a topic name. Do not fill the assignment with an independently researched lesson.
- Do not impose a particular audience, aspect ratio, palette, duration, voice or rendering tool from earlier examples. Surface a genuine conflict between requested duration and required coverage instead of silently cutting or accelerating the explanation.

## Language policy

Write the skill's instructions and all non-spoken production material in English: orientation, outline, titles, IDs, status, visual directions, delivery notes, reference descriptions, editor questions and decision summaries.

Write spoken narration in the supplied content's language: English content produces English narration, Hindi produces Hindi, and Hinglish retains a natural Hindi-English mix. An extracted narration-only file preserves those spoken words verbatim. The conversation's language does not set the narration language. Distinguish the narration-bearing source from accompanying editorial instructions; ask only when the intended source language is genuinely ambiguous. Do not add an unsolicited English translation to the spoken material.

### When writing Hinglish

Use conversational Hindi sentence structure in Devanagari while retaining familiar English vocabulary and engineering verbs wherever they help the intended audience follow the explanation. Keep words such as row, title, request, response, fetch, update, pull, run, default, mapping and decision in English when natural. Avoid formal Hindi substitutions that make familiar concepts harder to recognize, such as using “पंक्ति” for row, “शीर्षक” for title or “अनुरोध” for request in a developer explanation. Apply the same familiarity check to everyday wording in analogies. Choose the mix by readability and spoken flow, without a fixed Hindi-to-English ratio.

Keep topic names, products, code identifiers, commands and APIs in their original English form. Briefly explain an unfamiliar technical term in simple language on first use while retaining its name. Preserve technical depth, causal reasoning, conditions and exceptions. An explicit request for pure Hindi, English or Roman Hindi takes precedence.

For example, “हमारा code URL से ID निकालता है, database से उस post की row fetch करता है, और उसका title HTML में दिखाता है।” A workflow sentence can say, “दूसरी developer ने code pull किया, लेकिन उसके database में table missing है। Migration run करने पर वही schema change उसके environment में भी apply हो जाता है।” These illustrate vocabulary and flow, leaving topic and explanation choices to the current lesson.

Use familiar vocabulary and natural code-switching in representative explanatory passages. The separate script review explicitly checks both when the script is part of a managed run. Keep the master wording in the speech export. If synthesis needs pronunciation guidance, keep it separate from the canonical script, captions and code identifiers. Hand the affected terms to the manager for a separate listening check in a managed run.

Link visual cues to stable narration-span IDs with English cue descriptions, particularly for non-English narration; see the format reference. Explain the intended meaning in English where needed for a collaborator who does not know the narration language. These rules govern prose: code, identifiers and required literal assets retain their intended exact values.

## Plan and write

1. Read the complete assignment. Before outlining, establish the intended audience, what they can already be expected to understand, and what they should be able to explain, distinguish or apply afterward. Use the brief or supplied content and record the answer in the non-spoken orientation. Phrase the outcome as something a reviewer could check in the actual subject. Label a reasonable inference as provisional and proceed. Use the manual editor loop if uncertainty about the answer materially changes required content or depth, or if a contradiction affects the explanation.
2. Check what a first-time viewer needs to follow each step. Identify unfamiliar terms and hidden connections. Use familiar words and introduce necessary terms as their meaning becomes clear. For a mixed audience, give viewers a shared plain-language entry point and then build toward the assigned depth. Simplify language and sequencing while preserving the conditions, distinctions and relationships that determine the answer. Surface a genuine conflict between the audience, duration and required coverage through the existing manual loop.
3. Choose an explanatory progression that suits the assigned learning goal. A concrete situation followed by attempt, consequence and improvement is useful when each step motivates the next. Comparisons, worked examples, predictions/reveals and concept examples/nonexamples may fit better. Do not force every topic into a failure story or forbid an opening definition. A scenario illustrates the concept; it is not evidence of its historical invention or its being the only solution.
4. Make the reasoning explicit. Use an analogy when a familiar relationship helps the viewer understand the subject. Show the relationship in the familiar scene, connect it explicitly to the corresponding relationship in the subject, and return to a direct explanation. Where an analogy invites a plausible wrong inference, show the limit that matters. Use a brief new case or a prediction and reveal when it helps the viewer check their understanding during the video. Keep fictional details identifiable as illustrative and ground factual claims in the lesson source.
5. Organize the explanation into beats: meaningful steps such as a problem, attempt, consequence, comparison, demonstration or conclusion. A beat can contain several sentences and visual cues. Suggest scene groupings only where useful; a new beat or paragraph does not require a cut.
6. Read [references/script-format.md](references/script-format.md) when drafting or revising the deliverable. Produce the English orientation and outline, then pair source-language narration with English visual directions. Develop narration and visuals together. Keep speech text separate from non-spoken notes and metadata.
7. Write concise, concrete visual actions linked to narration spans. Make important initial states, changes, comparisons, results and unchanged states clear; expand only where ambiguity matters. Distinguish essential meaning from suggested treatment without mechanically repeating labels. Let a beat's resulting state, recurring object or unresolved comparison connect to the next beat; a decorative transition is not required. Do not substitute related icons or word labels for a demonstration. If providing a visual reference, explain what to take from it rather than leaving a bare URL; disclose when it could not be inspected. Do not invent final timestamps before measured audio exists.
8. Write short, speakable sentences and pace the explanation around one consequential change at a time. Keep a useful result visible during the next related line. Preserve natural sentence pauses and avoid scheduled silence between beats by default. Where a viewer task needs silent inspection, name the task and leave its timing provisional. See [the pacing trial](LEARNINGS.md#give-the-viewer-time-inside-the-explanation).

When a concrete pattern is useful, consult [references/worked-example.md](references/worked-example.md). Its shop scenario is an illustration of the method, not a topic, language, plot or visual style to reuse in unrelated scripts.

## Manual learning-editor loop

Use [references/manual-editor-handoff.md](references/manual-editor-handoff.md) when raising an issue or processing returned answers.

Give the user a self-contained, copyable English question packet with stable question IDs, the relevant source context, your interpretation, the specific difficulty and the decision needed. Identify non-English source passages by reference and an English paraphrase labeled as such. Explain why the issue affects the assigned explanation. Ask whether a connection is missing, intentionally outside scope, or misunderstood; do not present a request for a richer story as proof that content is missing.

The user carries genuine editorial questions. Leave unresolved claims unresolved. Continue work that does not depend on the answer and mark affected beats pending. If the issue determines the whole explanation, provide the outline and question packet before polishing dependent narration. Do not require editor questions when none are warranted.

When explicitly working as the writer in a managed `$video-maker-project` run, return the packet to the manager for the same user/editor route. Accept narrow corrections from the manager when the brief or source already settles them, such as restoring a dropped qualification. Use the manual route in standalone work. Do not contact an editor, invoke an agent for an editorial answer, or send the packet to another chat.

When the user returns answers or revised content, apply the editor's actual decision, including corrections to your understanding. Preserve stable IDs, summarize resolved decisions in English, and revise the affected outline, narration and visual intent. Reconsider readability as well as coverage. Do not reopen settled scope decisions unless a new, specific inconsistency appears. Ask a targeted follow-up only if an essential ambiguity remains.

## Writing handoff

In a managed run, the writer completes the author checks below and sends the script, speech export and one short, technically demanding passage for a first-listen check to the manager. The manager assigns the [script review rubric](references/script-review.md) to a separate reviewer after handoff. The writer makes any resulting script revisions. For a standalone writing task, apply the rubric in a distinct pass after drafting. Use the 0–3 scores when the user asks for a rating or rubric-based feedback. Keep the writing handoff focused on the script and consequential open issues.

Before handoff, check:

- Every assigned learning point is accounted for; source meaning, qualifications and scope remain intact. The story has not introduced a false implication or an unsupported technical claim.
- The narration is natural to speak in the content's language, with unfamiliar terms and information density appropriate to the intended audience. Make it possible to explain what happened and why from the information presented at that point.
- The orientation, outline, titles, production notes and handoffs are English. Write concrete actions and clear, concise directions for collaborators. Use production terminology where it helps.
- Visuals supply useful evidence or relationships rather than duplicating paragraphs or decorating every noun. Pair each cue with the evidence a reviewer should be able to identify.
- Each visual cue identifies an existing narration span, an unambiguous English phrase in English narration, or a clearly marked pause/beat boundary. English glosses are meaning descriptions, not literal non-English quotes or measured audio positions. Important unchanged states and cross-beat continuity are clear. No word-perfect timing is claimed without audio evidence.
- Required visual meaning is distinguished from suggestions, and the storyboard artist can understand what each beat must communicate without being restricted to a fixed object/action grammar.
- Compare any speech export with the master's spoken spans in order. Keep required qualifiers and intended teaching examples. Keep internal identifiers, headings, editor questions, delivery notes and visual instructions out of speech. Identify an approved public title or label separately from any production title that embeds a tracking ID. Unresolved issues and completion status are truthful.

Use one master Markdown script unless the user requests another representation. Present inline when no file is requested and it remains readable; save a file when requested or useful for the handoff. On revisions, update the master rather than creating independently edited narration and visual copies. If a narration-only export is requested, derive it verbatim from the current script and keep non-spoken material out.

For a writing handoff, report **Ready for storyboard — no unresolved scriptwriting blockers**, **Draft — awaiting learning-editor clarification**, or **Partial draft — listed beats pending**. Readiness is a writing status, not a claim of learning-editor approval, independent fact-checking or final video quality. Do not generate speech, final timestamps, animation code or video as part of this skill.
