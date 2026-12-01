# Team, review, and testing

## Roles and handoffs

The main thread is the Video Maker manager. It owns the brief, scheduling, handoffs, acceptance, the run record, and delivery. It delegates specialist production, reviews, and tests.

Assign one production subagent to each specialist role. Use independent reviewers for handoffs through the storyboard. Use the same owner for corrections and a separate tester for automated checks.

| Production role | Owns | Its independent reviewer checks |
|---|---|---|
| Manager | Brief and source snapshot | Viewer, outcome, scope, source fidelity, and stated assumptions |
| Educational Scriptwriter | Master script and plain spoken export | First-listen logic, source claims and qualifiers, understandable phrasing, cognitive load, and whether visual intent supplies the needed evidence |
| Narration Producer | Speech settings, synthesis, recording and timestamps | Compare written speech with transcription. Check pace estimates, gap reports and pronunciation guidance. The user assesses audible delivery. |
| Narration Analyzer | Span mapping, timing estimates, and uncertain anchors | Check the script, timestamp evidence, recording identity and the effect of uncertainty on downstream cues. |
| Visual Director | Visual direction, stageable storyboard, asset recipes and decisions | Visible setup, trigger, result, relevant unchanged state, continuity, readable holds, and placement of each cue |
| Remotion Video Producer | Editable composition, source verification and export | The producer compares source with the approved storyboard. The separate tester checks the build and export with tools that return text results. |

Dispatch each review and test as its own task after its candidate revision is ready. Review and technical testing of the same immutable candidate can proceed independently. Start dependent production after the required results pass and the manager accepts that revision. With limited slots, queue ready work and keep the assignments distinct. If an independent role cannot run, report the missing role and leave the affected handoff pending. Respect any user-specified stopping or approval point.

The reviewer receives the artifact, its revision and acceptance criteria, with relevant upstream evidence. Check visible copy such as headings, captions and artwork for source fidelity and unintended internal metadata. For a first-inference check, give the viewer objective before sharing the author's intended interpretation. Return the verdict, concrete locations, viewer effect, actual coverage, and unresolved checks. The technical tester returns the commands or checks actually run, results, and the exact candidate tested. The manager records both findings separately, sends corrections to the owner, and routes affected checks back to the appropriate reviewers or tester on the new revision. Author readiness, automated recognition, and successful file validation each establish a different kind of evidence.

## Pacing and visual review

- **Script, before synthesis.** The script reviewer reads a dense passage at speaking pace and checks whether a first-time viewer can follow the logic. Shorten or split overloaded sentences and align each material claim with evidence the viewer can inspect.
- **Narration, before timing and storyboard.** Compare the spoken text with the transcript. Use timestamps and warnings to flag dense passages, suspect words and long gaps. Report estimates as estimates. Leave audible delivery for the user.
- **Storyboard.** Review written scene descriptions, exact screen copy, objects, layout, actions, cue timing and holds. Trace the setup, action, result and unchanged evidence in writing. Resolve creative issues before production. Use text only for this review. Reserve playback and visual assessment of the finished video for the user.
- **Technical tests.** Check recording identity, timestamp coverage, frame schedules, asset references and the approved revision. Use automated checks for export streams and duration. Return a short report with actionable failures.
