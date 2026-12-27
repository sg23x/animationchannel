# The owner, and lessons for all channels
Read it once in a new chat. What counts only for one channel stands in its `HANDOFF.md`.

## The owner
- In India, often on the phone. Short plain answers, no jargon. English videos for viewers anywhere in the world.
- Stops you when he has a question. Answer it and go on with the work: "never stop the background works if i interrupt with a question".
- Wants every step fixed in a skill file, and the file changed whenever he corrects something.
- Wants agents for each job, low token use, and to talk only to the main agent. Models and effort are in `.claude/agents/` and on the dashboard.
- Gives the command for every new video and for Shorts. Inside a job he wants it to run by itself: his last yes is the one to the rough film, then he gets both finished films with ElevenLabs voices (27 December 2026, `CLAUDE.md`). Nothing goes public without his yes in chat. With the word "autopilot" there is no yes at all before both films (skill `autopilot`).
- **Wants to hear all the time what is happening** (28 December 2026): a short line every few minutes while work runs, never more than about 3 minutes of silence. How: `CLAUDE.md`, "Keep telling him what is happening".
- **Hard rule:** always break up the work and show the time left for each step, in every update. How: `CLAUDE.md`, "Rules that never bend".

## Lessons that cost time
- Network: fixed on 24 December. `elevenlabsusercontent.com` and `storage.googleapis.com` are open for new chats. `api.elevenlabs.io` and `youtube.com` stay closed, that is fine: the connectors do that part.
- If ElevenLabs is blocked: join all sounds into one file in its sandbox (`creative_execute_sandbox`), open that file's link in the Mac's built-in browser, and he presses Save once.
- Never ask him to click many times. Creating scheduled tasks was once blocked by auto mode; a wake-up with `send_later` worked on 27 December 2026.
- A narration's word times count the silence after a line as speech and are up to 0.4 s late at line starts. Run `library/tools/fit_words.py VIDEO`, then `library/tools/tighten.py VIDEO` before `sound.py timing`: video 2 went from 10:08 to 9:31.
- The Mac drops off when it sleeps, so it must be awake for a render. His Mac draws about 88 frames a second in the Render room page, its Linux side 3, the cloud 4.
- Give each artist one file of scenes. Three artists at once is the limit of the two processor cores.
- The checker with fresh eyes found real faults (a portrait read as a third person, hands read as gloves). Always run it before the owner sees a video.
- The biggest mistake: 115 scenes were drawn before he had read the story.
- **Sound cut off:** the word times of the recordings are up to .2 s wrong. Cut only in the real silence, and let the soft end of a word run into the pause (`cut.py` and `shorts.py` do it now).
- **After leaving out lines, read what is left in one go.** "They go to the government again" made no sense without the first time.
- A comment behind code in one line switches the rest of the line off: seven minutes of recording were lost that way. Test one line first.
- The free British voices (`bm_`, `bf_`) need British sounds (`en-gb`), `draft_voice.py` does it now. Print the sounds of names and years before recording.
- **YouTube Studio:** after "Publish" wait for "Changes published" (up to 20 seconds with pictures). Leaving the page earlier throws everything away.
- Chrome is not connected, and the built-in browser has no tool to upload files. Pictures were drawn by code inside the page and put into its file field.
- YouTube searches in the built-in browser are free and good enough to test an idea. vidIQ gives 20 credits a day for all channels, and making a video public costs 5.
