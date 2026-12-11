# Video Maker agent instructions

Read [README.md](README.md) for setup commands and configuration. For video production, read the [project skill](.agents/skills/video-maker-project/SKILL.md) and its linked stage instructions. Produce the video in the main chat. Start subagents only for independent reviews required by the [review and testing contract](.agents/skills/video-maker-project/references/team-review.md). If your agent does not load project skills automatically, read those files directly.

## Check the execution host

Check the operating system, version, and CPU architecture in the shell where the tools will run. Use the operating system of the container or remote host when the shell runs there.

| Execution host | Setup path |
| --- | --- |
| Apple Silicon Mac with macOS 26 or later | Use the full setup below. The voice and timestamp workers need access to Metal. |
| Intel Mac or earlier macOS | The current Vaani build and Video Maker installer do not support this host. Use the workflow below for hosts without Vaani. |
| Linux, including containers and WSL | The Video Maker installer requires macOS and uses Mac-specific paths for Chromium and FFprobe. Use the workflow below for hosts without Vaani. |
| Native Windows | The Video Maker installer and run-state helper use Python's Unix-only `fcntl` module. Use the workflow below for hosts without Vaani. |

## Set up a supported Mac

1. Check the requirements in the README. Make sure the shell can run Git, Node.js, npm, and `python3`.
2. To use an existing Vaani installation, set `vaani_dir` in `config.local.json`. The folder must contain a working Vaani CLI with word timestamps. The installer checks that installation and uses its existing Whisper settings.
3. Set `remotion_dir` in `config.local.json` to the shared Remotion app.
4. Run `./setup` from the repository root. With the default configuration, it fetches the revision in `dependencies/vaani.json` into `.runtime/vaani/`. An initial installation can require network access for dependencies, models, and Chromium.
5. Run `./setup doctor`. Use the Vaani, browser, FFprobe, and video library paths that it shows. For new videos, use the reported shared app path and the [shared app procedure](.agents/skills/video-maker-project/references/run.md#shared-app).

Keep machine-specific paths in `config.local.json`. Use the README procedures if the shell blocks Metal access or the render browser. A successful `doctor` check confirms setup. Use a short narration or render to verify those operations when required.

## Work on a host without Vaani

- Write or revise the brief, script, and visual plan. If the narration is unavailable, keep the storyboard untimed.
- To continue the existing narrated workflow, get the final WAV and matching Vaani word timestamps from a supported Mac. Use the local checks to verify the `vaani-word-timestamps/1` schema and confirm that the sidecar's `audio.sha256` matches the WAV. Route remaining input and timing checks through the stage instructions. Keep incomplete stages pending and report the missing input.
- You can continue work in the shared app or an existing editable project when its tools are available. Run `npm ci` in that project with its lockfile. Use a browser and FFprobe for the execution host. Check that the fonts and media are available before preview or export. When the production manifest is available, run the validator with the host’s FFprobe path.

## Keep local files out of Git

Commit source, documentation, examples, and dependency pins. Keep `config.local.json`, `channel-profile.md`, `.runtime/`, and video folders out of commits. Use a local setting or dependency path to reuse an existing Vaani installation.
