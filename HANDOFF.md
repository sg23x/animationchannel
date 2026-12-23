# Handoff, 24 December 2026, 01:25 India time
Read this after `CLAUDE.md` when you start in a new chat. It holds what was said and learned but is not in the skill files. Keep it up to date: rewrite the "Now" part at the end of every session.

## Now
- **Video 2, "Your new job has 7 rules. You just broke rule 5", is in step 4 (scenes).** He said "continue" on 24 December at 1:02 am: go on to the finished video without asking.
- **Done:** script (115 lines, 1,378 words, two cold reads), voice, 18 new sounds, `sound_plan.json`, `timeline.json`: 9:31 long, 5.0 s a scene. ElevenLabs downloads and vidIQ uploads were tested and work.
- **Being made:** three artists build `library/lobby.js`, `library/building.js`, `library/guards.js`, after that the scenes in `videos/002-night-guard/scenes/`. Who draws what, clothes, clocks: `videos/002-night-guard/notes.md`. Missing scenes are those without a `shot(id`.
- **After that:** render on his Mac (one click), mix, check, his yes. `Desktop/Channel Studio` was connected in this chat; a new chat must ask again.
- **Six wake-ups** are set for 24 December, 3:20 to 8:10 am ("Video 2: go on after the limit"). Delete the rest when the film is with him.
- **If this chat stopped:** see "If the session limit runs out" in `CLAUDE.md`. Half-finished work is on the branch `autosave`.
- **Everything runs only on his command** (see `CLAUDE.md`). No schedule.
- **Video 1 (DNA test, mob boss) is shelved.** Do not publish it.
- **Still open:** Private upload test of the short DNA clip (the owner said yes to Private only); Shorts version (vertical) never tested; demand check of the ideas in vidIQ (20 free credits a day after 5:30 am India time, `vidiq_daily_credits_claim`).

## The owner
- In India, often on the phone. Short plain answers, no jargon. US viewers, English videos.
- Stops you when he has a question. Answer it and go on with the work: "never stop the background works if i interrupt with a question".
- Wants every step fixed in a skill file, and the file changed whenever he corrects something.
- Wants agents for each job, low token use, and to talk only to the main agent. Models and effort are in `.claude/agents/` and on the dashboard.
- Gives the command for every new video and for Shorts. Inside a job he wants autopilot: he approves the pitch, the story and the finished video. Nothing goes public without his yes in chat.
- **Hard rule:** always break up the work and show the time left for each step, in every update. How: `CLAUDE.md`, "Rules that never bend".

## What he said about taste
- First look: "bad ai slop", cuts too fast. Then too slow. Now 4-5 seconds a scene.
- Must look 2D. Approved style: sharp shadows, detailed. Video 1's pictures got no complaint, the story did.
- Voice must hook, build suspense and hold viewers.
- Dark stories, "very very much", inside YouTube's ad rules.
- Dashboard: calm, one thing at a time.
- Story: gripping from the first seconds. Danger now, not secrets from the past.

## Decisions
All in `log/decisions.md`. Posting times are in the `publish` skill, the voice in `voice.json`.

## Where things are
- **GitHub (this repo):** guide, skills, agents, drawing library, sounds, scripts, scenes of video 1, thumbnails, brand art, logs.
- **Dashboard:** artifact `9e48315d-ae31-4345-931e-f55d75eda446`. **Plan document:** Claude Doc `9f94cb69-c1a3-4deb-92c0-b63019528dbc` (roadmap, his ten answers, posting times). **Render room page:** artifact `765c503d-65d6-4dd3-9d37-75a3df2e30f2`.
- **ElevenLabs:** flow `uHZ0wqpCBCytJaBKdTOc` holds every recording of video 1, flow `GTkeAY0UnYDxThjU2ENN` those of video 2. Creator plan, 131,000 credits a month, about 10,800 used.
- **His Mac:** `Desktop/Channel Studio` with Videos, Work and Brand. A new chat must be given the folder again. All sounds of video 1 are in Downloads as `video1_all_sounds.mp3`.
- **Finished videos are not in GitHub.** They were sent in the old chat.

## Lessons that cost time
- Network: fixed on 24 December. `elevenlabsusercontent.com` and `storage.googleapis.com` are open for new chats. `api.elevenlabs.io` and `youtube.com` stay closed, that is fine: the connectors do that part.
- If ElevenLabs is blocked: join all sounds into one file in its sandbox (`creative_execute_sandbox`), open that file's link in the Mac's built-in browser, and he presses Save once.
- Never ask him to click many times. Creating scheduled tasks was blocked by auto mode: ask first.
- A narration's word times count the silence after a line as speech and are up to 0.4 s late at line starts. Run `library/tools/fit_words.py VIDEO`, then `library/tools/tighten.py VIDEO` before `sound.py timing`: video 2 went from 10:08 to 9:31.
- The Mac drops off when it sleeps, so it must be awake for a render. His Mac draws about 88 frames a second in the Render room page, its Linux side 3, the cloud 4.
- Give each artist one file of scenes. Three artists at once is the limit of the two processor cores.
- The checker with fresh eyes found real faults (a portrait read as a third person, hands read as gloves). Always run it before the owner sees a video.
- The biggest mistake: 115 scenes were drawn before he had read the story.
