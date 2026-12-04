# Review and testing

The main chat authors the work, starts reviewers, runs local checks, repairs findings, and accepts each stage. Start subagents only to review completed candidates. Use the [stage checklist](review-checklists.md) for each review. Review the brief, script, narration, timing analysis, written storyboard, and the built composition. Use the production validator for preflight and the exported MP4.

## Give the reviewer its evidence

1. Run `run_state.py candidate` with the stage and its artifact arguments. For production, do this after the composition and its manifest are ready and before export. The command identifies the source revision without the MP4.
2. Select the stage checklist. Supply the candidate ID, exact material to review, applicable approved constraints, and compact results of relevant local checks. Use the full candidate when the check requires it. Include exact evidence with span, scene, or source locations. For a first-impression check, supply the viewer objective and keep the author's interpretation out of the evidence.
3. Put the checklist and evidence in the assignment. If the evidence is too large for the assignment, place it in one file and give the reviewer its exact path. Keep the response format in the assignment. An optional read of that file is the only lookup. Send selected source passages when only those passages matter. Exclude duplicate guides, raw job logs, and full timestamp data when the needed evidence is available in a smaller form.

## Start a reviewer

Start the reviewer directly from the main chat. On Desktop use `collaboration.spawn_agent` with `fork_turns: "none"`. Give the reviewer only this assignment and its evidence. Set these instructions in the message:

> Review the supplied candidate against its checklist. Use only the supplied evidence. If a file is supplied, read only that file. Do not open other files, search for resources, run validation, edit files, or start another agent. Return one JSON result in your final response. If required evidence is missing, return `blocked` and identify the missing item.

Use the review stage name from `run_state.py` and the SHA-256 returned by `candidate`. For the screen review use stage `production`. Return a result with these fields:

```json
{
  "stage": "<stage>",
  "candidate": "<candidate SHA-256>",
  "verdict": "pass",
  "coverage": "<checks performed and any limits>",
  "findings": []
}
```

Use `changes_needed` for required corrections and `blocked` for missing evidence. For each required correction give `location`, `evidence`, `effect`, and `fix`. For a blocked review state what evidence is missing in `coverage`. Return `pass` when the required checks pass and there are no open findings. Record questions for user playback in coverage.

## Review the resource plan

For a pilot run, the main chat runs `shasum -a 256 "<run-dir>/resource-plan.md"`. Give one independent reviewer that digest as `candidate`, the `resource-selection` stage name, and the evidence from the [resource checklist](review-checklists.md#resource-selection-and-preparation). The resource plan identifies the exact prepared files, their hashes, and the relevant source evidence. Use the same verdict and findings format as above. Save the result as `reviews/resource-selection.json`.

Before board review, check that the review has a `pass` verdict, matches the current plan digest, and has no open findings. Confirm that the selected files still match the plan. Pass the plan and review result as [board artifacts](run.md#resource-selection-pilot). Board review also checks whether the selected resources work in the proposed scenes.

## Resolve findings and accept

The main chat saves the reviewer's result under `reviews/` and tracks required fixes as a checklist in the run record or `decisions.md`. Keep the finding location, checked revision, and evidence of the fix. Reuse a reviewer for a correction when it is available. Give it the new candidate ID, changed material, and affected checks. The reviewer reports what it rechecked and what prior coverage still applies. A required review that cannot run or lacks evidence stays pending.

Accept only the checked revision. Give `run_state.py accept` the artifact arguments and the passing result with `--review`. Record the local test results in the acceptance note or link the test report there. If the candidate changes, check the affected parts and use a result for the new revision. Reuse accepted upstream work and valid checks.

Run scripts in the main chat. Keep full logs on disk and use short results or the relevant failure lines. Use a bounded wait for a reviewer or local process, or do independent work until it finishes. Avoid repeated requests for unchanged status.

Use source and written evidence for agent review. Reserve visual and audible playback assessment for the user. A requested preview is for the user.
