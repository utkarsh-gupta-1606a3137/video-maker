# Draft for the pilot and future wiring

## First run

1. Select an existing storyboard fragment with separate needs. CL-201 has a terminal, a moving packet, and an optional sound decision. Use this as a short trial with no change to the finished video.
2. Compare the previous topic-wide search with short searches by need. Record relevant results, actual selections, and the reason for a local build or omission if used.
3. For one selected part, compare manual construction with the provider command or existing local component. Use the same required copy, timing, and fit. Keep the preview and reviewer findings as evidence.
4. If token counts are available, record the total for search, acquisition, adaptation, review, and repair. Record elapsed time and review passes as separate measures. Report limits when the runs use different models, contexts, or scopes. Use the result to decide whether to expand the trial.

## Future file changes if the trial supports them

| File | Proposed change |
| --- | --- |
| Video Maker `setup` | Expose the shared app's resource types and an optional ranked search. Continue recording the query and matching IDs. Keep current calls usable. |
| Shared Remotion `scripts/resources.mjs` | Offer ranked partial matches for discovery. Keep strict search available. Show matched terms so the agent can explain the result. |
| Shared Remotion `resources/references.jsonl` | Add exact component entries or useful parts from earlier lessons when their source and usage are clear. Use an ID and local path for existing parts. |
| Video Maker `run_state.py` | If automatic acceptance is useful, add a resource-plan candidate to runs that opt into the experiment. Make its review and accepted revision visible to the board. Keep previous accepted runs readable. Verify that a change to a selected resource only invalidates the handoffs that depended on it. |
| Video Maker run-state and shared-app tests | Check legacy runs, successful resource review, changed asset versions, rejected source or license evidence, and a run that chooses a custom part without any external import. |

The first trial uses the existing catalog commands and one separate written review. The future changes in this table are proposals for a later implementation.
