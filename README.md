# Video Maker

Video Maker uses Codex to make narrated videos from source material that you supply. The project skill makes a script and a storyboard. It uses Vaani to make the narration and Remotion to make the MP4. Choose a shared Remotion app for new runs, or keep each editable project in its video folder.

## Requirements

- An Apple Silicon Mac with macOS 26 or later.
- Codex and Git.
- Node.js 22 or later with npm.
- Python 3.9 or later. The command name must be `python3`.
- Approximately 25 GB of free disk space for the tools, caches, and models.

Vaani recommends 32 GB of unified memory.

For agent setup on other operating systems, see [AGENTS.md](AGENTS.md).

## Install and start Video Maker

1. Extract the source ZIP or clone the Git repository.
2. Make sure that the project folder contains the hidden `.agents/` folder.
3. Open Terminal.
4. Go to the project folder.
5. Run `./setup`.
6. Open the project folder as a local project in Codex.
7. Start a chat in the project.
8. Select **Video Maker (Project)** or enter `$video-maker-project` in your prompt.

The first time you run `./setup` with the default settings, the command gets Vaani from GitHub. It saves the specified revision in `.runtime/vaani/`. The command installs the Vaani tools and models. It also downloads the Whisper weights, the Remotion dependencies, and the browser.

The skill files are in `.agents/skills/`. Vaani makes narration and word timestamps on the Mac. Video Maker uses a local npm cache and a browser for Remotion.

### Make an example video

Enter this prompt in the Codex chat.

> Use $video-maker-project to make a short narrated video from `examples/ice-and-water.md`. Show me the preview before you export the final MP4.

### How agents hand off work

The main chat starts the specialist workers. Each author starts an independent reviewer for work through the storyboard. The worker fixes review findings and sends one reviewed handoff to the main chat. Remotion production uses source checks and automated tests. You review the rendered video. See the [team and review workflow](.agents/skills/video-maker-project/references/team-review.md).

## Video folders

By default, Video Maker creates one folder for each video in `videos/YYYY-MM-DD-title/`. The video folder contains the source material, script, audio, storyboard, and `run-state.json`.

- Find the final MP4 in `exports/`.
- For a shared app, find the app path and composition ID in `remotion.json`.
- For a standalone run, find the editable project in `remotion-project/`.
- To continue work on a video, give Codex the path to its video folder.
- To save a new video in a different folder, include the new path in your prompt.

Codex usually creates a video folder at the start of a run. To create a folder and its run record manually, run `./setup new product-intro`.

## Change the settings

1. Copy `config.example.json` to `config.local.json`.
2. Change the necessary values in `config.local.json`.
3. After a change to the Vaani, Whisper, or browser settings, run `./setup`.

You can use an absolute path, a path relative to the project folder, or a path that starts with `~/`.

| Setting | Default | When to change the value |
| --- | --- | --- |
| `library_dir` | `videos` | To use a different video library, set the path to that folder. For example, use `~/Movies/Video Maker`. Codex must have write access to the folder. |
| `channel_profile` | `channel-profile.md` | To use a different channel profile, set the path to its Markdown file. The profile can specify the voice, visuals, and text for viewers. The profile is optional. |
| `vaani_dir` | `null` | To use an existing Vaani installation, set the path to its folder. For example, use `~/Projects/vaani`. The installation must support word timestamps. |
| `whisper_model_dir` | `null` | To use an existing MLX Whisper model with the project-managed Vaani installation, set the path to the model folder. With the default value, setup downloads the specified model from Hugging Face. |
| `whisper_language` | `auto` | If automatic language recognition gives incorrect results, set a language code such as `en` or `hi`. This setting applies to the project-managed Vaani installation. |
| `remotion_dir` | `null` | To use a shared Remotion app for new runs, set the path to its folder. For example, use `~/Projects/Remotion`. |
| `browser_executable` | `null` | If the Remotion browser download is unavailable, set the path to a local Chromium-compatible executable. |

The bundled skill's [workflow memory](.agents/skills/video-maker-project/MEMORY.md)
defines shared teaching and production preferences. Your channel profile can set
different preferences for your channel. Each guide also has a `LEARNINGS.md`
for practices under trial and a `MEMORY.md` for approved choices specific to that role.

### Use a shared Remotion app

1. Set `remotion_dir` to the shared app folder in `config.local.json`.
2. Run `./setup` from the Video Maker project root.
3. Run `./setup doctor` to check the app and the render tools.

Video Maker records the configured app when it creates each run. Use `--standalone` with `./setup new` to select standalone production. A custom run folder can use the shared app. Video Maker adds one editable composition per shared run. It keeps the run record, production manifest and MP4 in the video folder. To create or recover a composition for a run manually, use `./setup composition /path/to/run`. Read the app's `AGENTS.md` for its catalog and Remotion skills. Use the saved app and composition to continue a shared run. Use the original project to continue a standalone run.

### Use an existing Vaani installation

Set `vaani_dir` to the path of the existing installation. Run `./setup` to check the installation. Vaani uses its current Whisper settings and its usual job and cache folders.

### Use existing model files with the project-managed Vaani installation

1. Set `vaani_dir` to `null`.
2. Run `./setup install --import-vaani /path/to/vaani` with the path to the existing Vaani folder.

The setup command checks the model files before it copies them. To use Whisper weights in their current folder, set `whisper_model_dir` to that folder.

## Check the installation

- Run `./setup doctor` to show the paths to the video library and tools. The command also shows missing dependencies.
- Run `./setup install --offline` to use the files and caches on the Mac. The command tells you if it needs a download or a local path.
- If you move a project folder that has an installed runtime, run `./setup` in the new location.

## Correct setup and run errors

| Condition | Procedure |
| --- | --- |
| Setup stops before it is complete. | Run `./setup` again. |
| Codex does not show the skill. | Select the project folder in Codex. Start a new chat. Look for **Video Maker (Project)**. |
| Vaani reports that no Metal device is available in the Codex shell. | If Codex asks for permission, approve the local Vaani command. You can also run the same command in Terminal. Give Codex the WAV file and its matching timestamps file. |
| Remotion reports a Chromium launch error with a permission error for `MachPortRendezvousServer`. | If Codex asks for permission, approve the render command. You can also run the same command in Terminal. |

## Share the project

Share a Git checkout or the source ZIP. Include the `.agents/` and `dependencies/` folders. Git ignores the project-managed Vaani checkout, runtime caches, local settings, and default video library.

## Project files

| File or folder | Description |
| --- | --- |
| `.agents/skills/video-maker-project/` | This folder contains the manager instructions and the instructions for each stage. |
| `dependencies/vaani.json` | This file specifies the Vaani repository and revision. The Vaani checkout contains the license and third-party notices. [Vaani source](https://github.com/utkarsh-gupta-1606a3137/vaani) |
| `.agents/skills/video-maker-project/assets/remotion/` | The Remotion starter files specify the dependency versions. |
| `dependencies/whisper-model.json` | This file specifies the default Whisper revision and checksums. [Whisper model](https://huggingface.co/mlx-community/whisper-large-v3-turbo/tree/a4aaeec0636e6fef84abdcbe3544cb2bf7e9f6fb) |
