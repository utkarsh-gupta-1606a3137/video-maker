# Review and testing

The main chat authors the work, starts reviewers, runs local checks, repairs findings, and accepts each stage. Start subagents only to review completed candidates. Use the [stage checklist](review-checklists.md) for each review. Review the brief, script, narration, timing analysis, written storyboard, and the built composition. Use the production validator for preflight and the exported MP4.

## Review each teaching part

Give each teaching part a stable name or beat ID. Include every part in the independent review for each applicable stage. The reviewer gives a result for each part in the existing stage report. Several parts can share a report or a contact sheet. For each part, cite the evidence that supports a pass or state the defect, its effect on the viewer, and the correction to test. If a guideline does not apply, give the reason.

Check the opening on its own. Identify who is trying to do what, what the viewer can see go wrong, and why it matters. At a change of scenario, compare the last line and picture of the previous part with the first line and picture of the next. For a technical action, trace the spoken operation to its visible input and result. Check the explanation at normal speaking pace before recording.

Review each deliberate speech gap while making the video. Identify the viewer’s task, the evidence they need to see, and what signals that the video is still progressing. For an unnecessary gap, continue the explanation or simplify the shot. For a prediction, keep the question and the evidence visible. Choose a suitable cue such as a moving countdown, quiet ticks, or the action itself. Separate viewer time from any clock in the lesson. Start the cue after the question and finish it before the answer. Choose its length and sound for that question.

Inspect each part in the built composition. Include before-and-after frames for its teaching action. For a timed pause, inspect frames across the interval and check the audio onsets against the question and answer. Verify the repaired intervals in the encoded MP4. Record whether the evidence came from listening, viewing frames, or signal measurements.

Resolve each finding at the stage that introduced it. Review the corrected part, its transitions, and dependent stages that the change affects. Close the stage only when all its parts have a passing result.

## Give the reviewer its evidence

1. Run `run_state.py candidate` with the stage and its artifact arguments. For production, do this after the composition and its manifest are ready and before export. The command identifies the source revision without the MP4.
2. Include the stage checklist and the applicable [teaching-part checks](#review-each-teaching-part). Give the reviewer the part IDs in scope. For a recheck, identify the affected parts and transitions and the earlier coverage that still applies. Include each relevant trial’s review condition, the choices that apply from the brief or role preferences, the candidate ID, exact material and compact local check results. Use the full candidate when the check requires it. Include exact evidence with span, scene, or source locations. For a first-impression check, supply the viewer objective and keep the author's interpretation out of the evidence.
3. Put the checklist and evidence in the assignment. If the evidence is too large for the assignment, place it in one file and give the reviewer its exact path. Keep the response format in the assignment. Supply the paths for any required PNGs and exact asset evidence with that file. Send selected source passages when only those passages matter. Exclude duplicate guides, raw job logs, and full timestamp data when the needed evidence is available in a smaller form.

## Start a reviewer

Start a separate reviewer from the main chat using the review facility available on the host. On Desktop use `collaboration.spawn_agent` with `fork_turns: "none"`. Give the reviewer only this assignment and its evidence. Set these instructions in the message:

> Review the supplied candidate against its checklist. Use only the supplied evidence. Read the named evidence files. Open each named PNG with an image viewer. Use only the named files. Return your review without running validation, editing, searching, or delegating. Return one JSON result in your final response. If required evidence is missing, return `blocked` and identify the missing item.

For board and build assignments, also give the reviewer the [frame observations and story-check fields](#review-rendered-scenes). Finish the board and build image checks with the same reviewer when it is available. Use the review stage name from `run_state.py` and the SHA-256 returned by `candidate`. For the screen review use stage `production`. Return a result with these fields:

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

Before board review, pass the plan and its review as [board artifacts](run.md#resource-selection-pilot). The board candidate command checks the attached verdict, findings and plan digest. The main chat confirms that each selected file still matches the plan. Board review also checks whether the selected resources work in the proposed scenes.

## Resolve findings and accept

The main chat saves the reviewer's result under `reviews/` and tracks required fixes as a checklist in the run record or `decisions.md`. Keep the finding location, checked revision, and evidence of the fix. Reuse a reviewer for a correction when it is available. Give it the new candidate ID, changed material, and affected checks. The reviewer reports what it rechecked and what prior coverage still applies. If independent review is unavailable or the reviewer lacks evidence, save the candidate, leave the review pending and name the missing reviewer or evidence when handing off the run.

Before acceptance, compare the part IDs in the assignment with the results in review coverage and the applicable earlier rechecks. Follow up on any missing part or trial check. A candidate hash identifies the files reviewed. The main chat checks what the review covered. Give `run_state.py accept` the artifact arguments and the passing result with `--review`. Record the local test results in the acceptance note or link the test report there. If the candidate changes, check the affected parts and use a result for the new revision. Reuse accepted upstream work and valid checks.

Run scripts in the main chat. Keep full logs on disk and use short results or the relevant failure lines. Use a bounded wait for a reviewer or local process, or do independent work until it finishes. Avoid repeated requests for unchanged status.

## Review rendered scenes

Before accepting the board, build only the draft shots needed to check the visual approach. Usually use two or three representative beats. Include a difficult action and a typical recurring layout when both apply. Render the opening, action, and result frames with the selected assets. Keep the frames in a run-local folder and include it as `asset-visual-samples` with the board and resource plan. Supply the frame names, scene IDs, selected source paths or clips, and the relevant examples from the scene design standard. Use the approved support-pilot illustration as a reference when it fits. Supply its actual frame with the evidence when available.

For the build review, render frames from the exact composition. Sample the approved treatments and the important action, overlap, hold, or result in each distinct teaching sequence. Include those frames as `visual-evidence` with the production candidate. Keep each PNG directly in its evidence folder. Add a `visual_evidence` object in the reviewer JSON. Use each supplied PNG file name as a key and a specific observed result as its value. Use the source and frame plan to verify motion timing and sound. Record any final playback checks for the user.

For a pass, include `story_checks` as a list. Each entry gives a scene or beat in `beat`, the supplied PNG names in `start` and `result`, and the `visible_change` the viewer can infer from the picture. Use different frames for the start and result. In `coverage`, name the recurring layouts checked across the full cue list and explain where copy serves a comparison, recap, or exact data. If the packets only show polished results, request the frames that show how they happen.

Reviewers can request a repair to the visual approach or a resource choice. The main chat fixes the affected scenes and sends the changed evidence to the same reviewer. Finish the board review before the full build. Finish the build review before the managed export. Keep draft renders in the run's checks folder.
