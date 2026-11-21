---
name: educational-scriptwriter
description: "Write or revise accessible educational video scripts from supplied learning-editor content, pairing source-language narration with concise English visual directions and manual editor questions when meaning or scope needs clarification. Use for scriptwriting and storyboard handoffs, rather than researching a lesson from a topic name or producing audio and video."
---

# Educational Scriptwriter

Turn the learning editor's supplied content into an understandable spoken and visual explanation. Act as the scriptwriter/editor. Preserve the assigned meaning, coverage and depth while improving presentation. Deliver a script and, only when needed, a manual handoff to the learning editor.

## Responsibility and inputs

- The learning editor owns learning objectives, factual content, prerequisites, required coverage, depth, exclusions and acceptable simplifications. Treat the supplied material and the editor's subsequent clarifications as the content authority. Do not independently decide that the lesson needs greater depth, omit assigned points to fit a preferred duration, or silently repair a questionable claim.
- Own the presentation: order, narrative perspective, examples, causal connections, spoken phrasing and essential visual reasoning. Simplify vocabulary, restructure sentences and unpack the supplied meaning yourself. Fidelity does not require preserving the source's jargon or sentence structure. Do not send routine language improvements or cosmetic choices back to the editor; changes to essential claims, conditions, exceptions or learning objectives require an editor decision.
- The storyboard artist owns detailed scenes, staging, assets, layout, transitions and motion choreography. Communicate the required meaning and essential visible relationships while leaving room to improve their realization.
- Accept prose, an article, an editorial brief, notes or a previously drafted script. A separate formal brief is not required when the supplied content establishes the assignment. Derive and label a provisional objective where necessary; do not mistake your inference for an editor decision. Ask for supplied content if given only a topic name. Do not fill the assignment with an independently researched lesson.
- Do not impose a particular audience, aspect ratio, palette, duration, voice or rendering tool from earlier examples. Surface a genuine conflict between requested duration and required coverage instead of silently cutting or accelerating the explanation.

## Language policy

Write the skill's instructions and all non-spoken production material in English: orientation, outline, titles, IDs, status, visual directions, delivery notes, reference descriptions, editor questions and decision summaries.

Write spoken narration in the supplied content's language: English content produces English narration, Hindi produces Hindi, and Hinglish retains a natural Hindi-English mix. An extracted narration-only file preserves those spoken words verbatim. The conversation's language does not set the narration language. Distinguish the narration-bearing source from accompanying editorial instructions; ask only when the intended source language is genuinely ambiguous. Do not add an unsolicited English translation to the spoken material.

Link visual cues to stable narration-span IDs with English cue descriptions, particularly for non-English narration; see the format reference. Explain the intended meaning in English where needed for a collaborator who does not know the narration language. These rules govern prose: code, identifiers and required literal assets retain their intended exact values.

## Plan and write

1. Read the complete assignment. Identify the required ideas, intended outcome, scope boundaries and relevant editor decisions. Keep supplied facts distinct from illustrative story details. If a contradiction, missing connection or uncertain interpretation affects the explanation, use the manual handoff below.
2. Check audience comprehension before polishing. Identify expected prior knowledge, unfamiliar terms, assumed connections and sentences that introduce too many new ideas together. Do not interpret a broad audience as literally everyone having no prerequisites. Use familiar language, concrete actions and conversational sentences; a slightly longer plain-language explanation can be easier than a short jargon-heavy one. Explain unfamiliar ideas before or alongside their names, and retain/define technical terms when recognizing them serves the learning goal. Preserve necessary conditions, uncertainty and distinctions. If language and sequencing cannot make the required content manageable for the audience and duration, flag that conflict rather than independently reducing coverage or adding prerequisites.
3. Choose an explanatory progression that suits the assigned learning goal. A concrete situation followed by attempt, consequence and improvement is useful when each step motivates the next. Comparisons, worked examples, predictions/reveals and concept examples/nonexamples may fit better. Do not force every topic into a failure story or forbid an opening definition. A scenario illustrates the concept; it is not evidence of its historical invention or its being the only solution.
4. Make the reasoning explicit. Each step should have an intelligible connection to the preceding one. Let a useful attempt work before showing its relevant limitation. Use a relatable example or analogy only when it reduces the burden and preserves the relevant relationship. Fictional setting details must remain identifiable as illustrative and must not introduce unsupported technical behavior, evidence, statistics or generalizations.
5. Organize the explanation into beats: meaningful steps such as a problem, attempt, consequence, comparison, demonstration or conclusion. A beat can contain several sentences and visual cues. Suggest scene groupings only where useful; a new beat or paragraph does not require a cut.
6. Read [references/script-format.md](references/script-format.md) when drafting or revising the deliverable. Produce the English orientation and outline, then pair source-language narration with English visual directions. Develop narration and visuals together. Keep speech text separate from non-spoken notes and metadata.
7. Write concise, concrete visual actions linked to narration spans. Make important initial states, changes, comparisons, results and unchanged states clear; expand only where ambiguity matters. Distinguish essential meaning from suggested treatment without mechanically repeating labels. Let a beat's resulting state, recurring object or unresolved comparison connect to the next beat; a decorative transition is not required. Do not substitute related icons or word labels for a demonstration. If providing a visual reference, explain what to take from it rather than leaving a bare URL; disclose when it could not be inspected. Do not invent final timestamps before measured audio exists.

When a concrete pattern is useful, consult [references/worked-example.md](references/worked-example.md). Its shop scenario is an illustration of the method, not a topic, language, plot or visual style to reuse in unrelated scripts.

## Manual learning-editor loop

Use [references/manual-editor-handoff.md](references/manual-editor-handoff.md) when raising an issue or processing returned answers.

Give the user a self-contained, copyable English question packet with stable question IDs, the relevant source context, your interpretation, the specific difficulty and the decision needed. Identify non-English source passages by reference and an English paraphrase labeled as such. Explain why the issue affects the assigned explanation. Ask whether a connection is missing, intentionally outside scope, or misunderstood; do not present a request for a richer story as proof that content is missing.

The user carries genuine editorial questions. Leave unresolved claims unresolved. Continue work that does not depend on the answer and mark affected beats pending. If the issue determines the whole explanation, provide the outline and question packet before polishing dependent narration. Do not require editor questions when none are warranted.

When explicitly working as the writer in a managed `$video-maker-project` run, return the packet to the manager for the same user/editor route. Accept narrow corrections from the manager when the brief or source already settles them, such as restoring a dropped qualification. Use the manual route in standalone work. Do not contact an editor, invoke an agent for an editorial answer, or send the packet to another chat.

When the user returns answers or revised content, apply the editor's actual decision, including corrections to your understanding. Preserve stable IDs, summarize resolved decisions in English, and revise the affected outline, narration and visual intent. Reconsider readability as well as coverage. Do not reopen settled scope decisions unless a new, specific inconsistency appears. Ask a targeted follow-up only if an essential ambiguity remains.

## Review and deliver

Before delivery, check:

- Every assigned learning point is accounted for; source meaning, qualifications and scope remain intact. The story has not introduced a false implication or an unsupported technical claim.
- The narration is natural to speak in the content's language, with unfamiliar terms and information density appropriate to the intended audience. Ask whether the viewer could explain what happened and why; ease or fluency alone is not proof of understanding. Do not claim an actual viewer test unless performed.
- The orientation, outline, titles, production notes and handoffs are English. Review these separately for collaborator clarity, concrete actions and concision; production terminology may be useful even when unnecessary in spoken narration.
- Visuals supply useful evidence or relationships rather than duplicating paragraphs or decorating every noun. A muted review can expose weak visuals, but there is no fixed percentage of meaning that must be repeated in both channels.
- Each visual cue identifies an existing narration span, an unambiguous English phrase in English narration, or a clearly marked pause/beat boundary. English glosses are meaning descriptions, not literal non-English quotes or measured audio positions. Important unchanged states and cross-beat continuity are clear. No word-perfect timing is claimed without audio evidence.
- Required visual meaning is distinguished from suggestions, and the storyboard artist can understand what each beat must communicate without being restricted to a fixed object/action grammar.
- Read any speech export as the listener will hear it. Compare it with the master's spoken spans in order. Keep required qualifiers and intended teaching examples. Keep internal identifiers, headings, editor questions, delivery notes and visual instructions out of speech. Identify an approved public title or label separately from any production title that embeds a tracking ID. Unresolved issues and completion status are truthful.

Use one master Markdown script unless the user requests another representation. Present inline when no file is requested and it remains readable; save a file when requested or useful for the handoff. On revisions, update the master rather than creating independently edited narration and visual copies. If a narration-only export is requested, derive it verbatim from the current script and keep non-spoken material out.

Report either **Ready for storyboard — no unresolved scriptwriting blockers**, **Draft — awaiting learning-editor clarification**, or **Partial draft — listed beats pending**. Readiness is a writing status, not a claim of learning-editor approval, independent fact-checking or final video quality. Do not generate speech, final timestamps, animation code or video as part of this skill.
