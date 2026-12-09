# Daily Learning video jobs

The local worker checks the GitHub ledger at login and every 15 minutes. It uses the GitHub response tag to skip unchanged data. It adds verified lessons to a local SQLite queue. The worker starts one video at a time between 10:00 a.m. and 2:00 a.m. IST. An active render can finish after 2:00 a.m. The worker starts Codex in the Videos project with the verified lesson and a proposed run folder. Video Maker creates or resumes the run and handles Remotion setup with its configured settings. Codex requests automatic review if a local production command needs extra permissions. Open the Codex chat from the job record. Review the MP4 before you publish it.

## Commands

| Command | Result |
| --- | --- |
| video-jobs list | Show jobs and their status. |
| video-jobs list --ready | Show accepted exports and chat links. |
| video-jobs show AL-202 | Show one job, its run folder, and its chat link. |
| video-jobs open | Show up to five recent jobs with saved chats. Scroll for older jobs. Click a row or select it with the arrow keys and press Enter. |
| video-jobs open --latest | Open the newest job with a saved chat. |
| video-jobs open AL-202 | Open the saved chat in Codex. |
| video-jobs add AL-202 | Add a verified lesson by ID. |
| video-jobs sync --dry-run | Show lessons that are not in the queue yet. |
| video-jobs run AL-202 | Run one queued lesson now, including outside the start window. |
| video-jobs retry AL-202 | Put a blocked job back in the queue. |
| video-jobs pause | Stop new automatic renders. |
| video-jobs enable | Allow automatic renders in the start window. |
| video-jobs kick | Start a local queue check now. |

The queue, lesson snapshots, and per-lesson logs are in ~/Library/Application Support/VideoJobs. The job record gives the MP4 path. The worker does not call the publishing workflow.

The picker uses `fzf`. To install it on a new Mac, run `brew install fzf`. Press Esc to close the picker.

When the worker verifies an MP4 and marks the job ready, it posts a **Video ready** notification from **Video Jobs**. Click the notification to open that video's chat in Codex. Allow notifications from Video Jobs in System Settings. If the job has no saved chat or the helper cannot post a notification, the worker uses a Script Editor alert with the command to run. See `worker.stderr.log` for notification errors.

## Stop the system

1. Run video-jobs pause.

Pausing preserves the queue, chats, and render files. An active render continues.
The paused worker can still check for lessons. To stop the intake too, unload the
LaunchAgent after the active render finishes:

    launchctl bootout "gui/$(id -u)/com.utkarshgupta.video-jobs"

To load the same worker later:

    launchctl bootstrap "gui/$(id -u)" "$HOME/Library/LaunchAgents/com.utkarshgupta.video-jobs.plist"

## Run the local tests

Open this folder in Terminal. Run `python3 -B -m unittest -v test_video_jobs`.
