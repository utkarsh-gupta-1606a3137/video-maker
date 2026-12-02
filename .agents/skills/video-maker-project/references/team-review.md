# Team, review, and testing

## Assign roles

The main thread is the manager. It owns the brief, the run record, acceptance, and delivery. It starts one worker for each specialist role when the approved inputs are ready. It reuses that worker for corrections. Leave a slot for a worker’s reviewer when the session has a limit. Each worker owns its draft and, where the table requires review, starts its own separate reviewer after the draft is ready. The manager starts the reviewer for the brief because the manager writes the brief. Keep one separate technical tester for the run.

| Owner | Candidate | Independent review checks |
|---|---|---|
| Manager | Brief and source snapshot | Audience, outcome, scope, source fidelity, and assumptions. |
| Educational Scriptwriter | Master script and spoken export | Lesson logic, source claims and qualifications, natural phrasing, and visual cues. Read a dense passage at speaking pace. Apply the script review rubric. |
| Narration Producer | Recording and timestamp handoff | Compare the approved speech text with the transcript. Check estimated pace, gaps, warnings, and pronunciation guidance from text. Leave audible delivery for user playback. |
| Narration Analyzer | Timing analysis | Match claims and significant cues to the approved script and timestamp evidence. Check occurrences, boundaries, and uncertainty. |
| Visual Director | Written storyboard | Trace the setup, cause, result, and unchanged evidence. Check exact on-screen copy, objects, layout, actions, and read time. Resolve creative issues in the storyboard. |
| Remotion Video Producer | Editable composition and MP4 | The producer checks React source and the frame plan against the approved board. The separate tester checks the build and export. |

Use written evidence for agent review. Reserve visual and audible playback assessment for the user. Agents must not make or inspect stills, animatics, clips, or videos for review. An explicit request for a user preview permits production to make that preview for the user.

## Start a worker

Use the collaboration tools available in the current session. The Desktop tool is `collaboration.spawn_agent`. Use `fork_turns: "none"` for a focused worker or reviewer when supported. Make each assignment self-contained because the child starts without the caller's conversation. Use the returned agent path for follow-ups.

Send the worker its role and stage, the absolute paths to the role instructions and this contract, and the run directory. Include the approved input paths and revisions, effective user constraints, acceptance criteria, and expected outputs. Give it the tester's path when the worker needs to request a test before it can finish. Explicitly ask the author to spawn its independent reviewer when the draft is ready for review. Scope that instruction to the current run.

Example arguments for the storyboard worker. Replace the paths and revision references with the current ones.

```json
{
  "task_name": "storyboard",
  "fork_turns": "none",
  "message": "Write the timed storyboard in /run/storyboard.md. Read /skill/visual-director/guide.md and /skill/team-review.md. Use the accepted source, brief, master, recording identity, and analysis listed in /run/run-state.json. Settle exact screen copy, objects, actions, cues, and holds. When the candidate is stable, spawn one independent reviewer using the contract. Fix review findings directly. Return the reviewed artifacts and report path once, or report a decision that blocks the stage."
}
```

## Start the reviewer

Pass the exact candidate files and their SHA-256 digests or equivalent recorded identities. Give the reviewer the relevant approved evidence, criteria, and report path. Include the learning objective for a first-inference check. Keep the author's intended interpretation out of that check. The reviewer reads the relevant files, writes the verdict, and returns it to the agent that requested the review. The reviewer leaves the candidate unchanged and does not delegate the review.

Example arguments from the storyboard worker. Use the actual paths and digests. The child can read files from these paths if the session permits it.

```json
{
  "task_name": "reviewer",
  "fork_turns": "none",
  "message": "Independently review /run/storyboard.md at SHA-256 <digest>. Use the approved brief, master, and analysis listed in /run/run-state.json. Check whether a developer can follow the setup, action, result, and unchanged evidence from the written scenes. Check screen copy, object placement, action cues, and hold times. Use written evidence only. Write your verdict, candidate identity, coverage, and scene-specific findings to /run/reviews/board.md. Leave the candidate unchanged. Return the verdict and report path to your parent."
}
```

Keep one compact report per reviewed stage in the run folder, for example `reviews/board.md`. Save it outside the candidate files. Name the reviewer, candidate identity, verdict, and actual coverage. Use `Pass`, `Changes needed`, or `Blocked`. Give each finding its location, effect, and smallest correction. When a local fix changes the revision, use `followup_task` with `target` set to the same reviewer path and `message` naming the new candidate identity and changed areas. The reviewer checks affected items and any downstream effects within the candidate, then records which earlier checks still apply. On resume, use a new reviewer only if more review is required and the previous reviewer is unavailable.

Keep the candidate stable while checks run. If it changes unexpectedly, check the new revision before acceptance. If the runtime denies nested spawn, send the manager the same reviewer assignment once. The manager starts the reviewer and gives its path to the worker for direct feedback. Use the saved report if direct routing is unavailable. If a required independent review cannot run, keep the handoff pending.

## Run technical tests

The manager assigns tests that only gate the next stage when it receives the reviewed handoff. If the worker needs a result to continue, give it the existing tester path so it can request the check directly. This includes Remotion preflight before the build or export. Start the tester with its first actual check. If a direct request is unavailable, send the manager one request for that checkpoint.

To assign the existing tester, use `followup_task` with its path as `target`. In `message`, include the requester path, exact candidate identity, files, validator or checks, and a report path outside the editable project. For example, use `tests/production-export.md` in the run folder. The tester sends the requester a short result or a report pointer. Reviewers and testers can check the same stable candidate in parallel. Run the required checkpoints. Reuse a passing result for a repeated check when its inputs and checks still match. Preserve recording-identity, timestamp, asset, frame-schedule, preflight, and export checks. Use the source, metadata, and automated text results for these checks.

## Keep coordination short

Use the tool's final response for ordinary completion. Keep routine progress in the run files. Send one short message when another agent needs to act before the task can finish. Use the concrete agent path and include the stage, location or revision, and the needed action. Keep work that can proceed moving. When waiting is necessary, use a bounded wait for completion or a blocker. An unchanged status needs no reply or progress request.

A worker's final handoff gives the manager the stage, output paths and revision, reviewer verdict and report path, and any completed test results or unresolved blockers. The manager checks that the evidence applies to that revision, accepts it in the run record after its gates pass, and advances. Keep local review fixes between the worker and reviewer. Escalate source conflicts, scope changes, user decisions, and checks that cannot run.

For the fewer-handoffs trial, compare agent messages, model calls, and token usage after delivery if session logs are available. Record any missing checks and any playback corrections the user reports. Use this evidence to assess both usage and quality.
