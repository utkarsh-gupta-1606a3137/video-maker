# Resource selection experiment

Review copy. These files propose changes to the Video Maker project skill and the installed Codex skills. The production workflow does not load this folder.

## Decision to review

Put resource selection and preparation between the two Visual Director passes. The first pass can describe a useful resource without choosing a provider. The new stage finds, compares, prepares, and reviews the resource. The timed board uses its accepted ID and defines how the viewer sees or hears it.

The ten categories are a toolbox. The visual team can use any of them when they serve the lesson. A scene can use a simple diagram and narration. The reviewer checks the quality of the selected resources and their use. There is no minimum count of assets or categories.

Start with a manual trial on an explicitly selected shared-app run. Keep the resource plan and its review in that run folder. Use the trial to test search quality and token cost before adding a formal stage to the run-state helper.

## Drafts by target

| Draft | Target |
| --- | --- |
| [Project stage routing](project-stage-routing.md) | Existing project `SKILL.md`, `references/run.md`, and `references/team-review.md`. |
| [Visual Director guide](visual-director-guide.md) | Existing `references/stages/visual-director/guide.md`. Includes the ten optional categories. |
| [Visual Director handoff](visual-director-handoff.md) | Existing Visual Director `references/handoff.md`. |
| [Resource stage guide](resource-stage-guide.md) | New `references/stages/resource-selection/guide.md` in the project skill. Includes the proposed plan format and a worked example. |
| [Review checklist](review-checklists.md) | Existing `references/review-checklists.md`. Includes resource, storyboard, and built-composition checks. |
| [Producer handoff](producer-handoff.md) | Existing producer `references/assets.md` and `references/preflight.md`. |
| [Installed Codex skills](installed-codex-skills.md) | Proposed routing for the installed `video-maker` skill and optional cue guidance for the installed `visual-director` skill. |
| [Pilot and future wiring](pilot.md) | Trial procedure and proposed changes to `setup`, `run_state.py`, and the search command if the trial supports them. |
