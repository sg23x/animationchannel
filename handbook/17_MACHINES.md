# On which machine am I, and what is connected

## The normal case (he: "i will 90% use the current device and claude account only"): the Claude app with his account
The work runs in a private Linux workspace in the cloud, he talks from his phone or his Mac. **Nothing has to be installed on his Mac.** Two processors, no graphics chip, about 50 GB free.
- **Start of a new chat, his sentence:** `Use the repo sg23x/animationchannel, branch toi. Read CLAUDE.md there and make a new video.` The branch must be named: `main` holds the old rules. The repo is not there yet: `add_repo` with `sg23x/animationchannel`, access push, run the clone command it returns, `git checkout toi`, `register_repo_root`.
- **The workspace may be new or used.** `./setup.sh` finds out and brings only what is missing. Files outside git (recordings, drawn pieces, films in `~/out`, `~/render`) may be gone in a new one: recordings come back through the ids in `sounds.json`, pictures are drawn again.
- **Another chat may be working in the same folder.** `git status` shows files you did not write: then do not touch them, take your own copy: `git worktree add ../toi-2 toi` or a second clone. Drawn pieces: always a folder with the name of the film.

**What is connected in his account, and what we use it for** (load tools by name with `ToolSearch` when they are not there yet):
| Connection | For | Limits |
|---|---|---|
| GitHub (git in the shell) | everything is saved there | branch `toi`, never force |
| **ElevenLabs** (`…Elevenlabs_MCP__creative_…`) | only the final voice: `creative_create_flow`, `creative_generate_speech`, `creative_get_generations`, `creative_transcribe_audio`, `account_get_usage` | after his yes to the rough film. Pictures there: refused by him |
| **Built-in browser** on his Mac (`…remote-devices__Claude_Browser__…`: `preview_start`, `javascript_tool`, `get_page_text`, `tabs_context`) | the scan on youtube.com, YouTube Studio for results | the Claude app on his Mac must be open. Read the skill `built-in-browser` first. It cannot choose files. Signed in to all his channels, only one is active: remember which |
| **vidIQ** | `vidiq_get_images` (free) shows thumbnails; uploading, when it has credits | 18 credits on 28 December 2026, 7:22 pm (add-on, they do not come back), the monthly 150 return on 22 January 2027. `vidiq_balance` is free |
| **Claude Docs** | the script for him to read | |
| `SendUserMessage`, `SendUserFile` | news and films for him in the chat | files up to about 100 MB: make phone copies |
| `send_later`, `delete_trigger` | wake-ups while a film is made | only those |
| Folder on his Mac (`device_…` tools) | finished films to `Desktop/Channel Studio/Videos` | only when connected. His disk is nearly full: look before copying |
| Dashboard "Last to Know studio", artifact `9e48315d-ae31-4345-931e-f55d75eda446` | his overview, his notes (`asks`, `notes`) when he writes "check" | update after a finished film, not after every step |
| Agents (`Agent` tool, `.claude/agents/`) | `15_TEAM.md` | at most 4 that draw at once |
**Closed from the shell here:** youtube.com, api.elevenlabs.io (the connection does that). Open: GitHub, Python packages, elevenlabsusercontent.com, storage.googleapis.com.

## Directly on his Mac (Claude Code or another agent in its terminal), a reserve
Everything works the same way, with these differences. (The setup for it was tried on Linux in the same way, not yet on a real Mac: read what it prints.)
1. `df -h ~`: at least 6 GB free (his disk was 95 % full in December). Git must be signed in to GitHub.
2. `git clone -b toi https://github.com/sg23x/animationchannel.git ~/animationchannel && cd ~/animationchannel && ./setup.sh`. It puts everything into `.venv` in this folder and uses his Chrome only to draw, in a window nobody sees. It ends with the line to put in front of every command.
3. Drawing: `caffeinate -i` in front, or the Mac falls asleep in the middle. He can go on working, it is only slower. About as fast as the cloud.
4. No `apt`, no `setsid`: use `nohup … &`.
5. Files: into `~/Desktop/Channel Studio/Videos`, tell him where.
6. The connections (ElevenLabs, vidIQ, browser) belong to his Claude account. An agent without them: the scan with any browser it can control, only reading, or he pastes `wave_scan.js` himself. The final voice he makes on elevenlabs.io from `voice_takes.json`, take by take, and puts the files into `audio/final_a.mp3` …; the times of the words then come from a transcript with times (`final_words.json`).

## Another agent than Claude
The tools `SendUserMessage`, `ToolSearch`, `send_later` and the names of agents are those of Claude: use what you have for the same purpose. All rules stay.
