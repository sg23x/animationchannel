# Handoff, 25 December 2026, 00:12 India time
Read this after `CLAUDE.md` when you start in a new chat. It holds what was said and learned but is not in the skill files. Keep it up to date: rewrite the "Now" part at the end of every session.

## Now
- **Open: a new look and a new library (since 25 December, 00:15).** He does not like the visuals of videos 1 and 2. That chat is only for fixing old mistakes, no new video. He wants simple 2D made with code, no copy of professional animation. Ten test looks and the proof from YouTube are in `looks/` (read `looks/README.md`). **He is torn between 2 Cartoon and 4 Flat, so a mix of both was made (look 11). Waiting for 2, 4 or mix, and his yes or no to showing the face of "you".** Then: the starter set of people, about 8 places and objects. The old library stays until the new one is ready.
- **After that comes video 3, only when he asks ("new video"), and not before he has picked the look.** Then: read the skill `story`, send 3 or 4 pitches of two sentences each (step 0). Free to use from `ideas.md`: A (911 operator, the call comes from your own house), C (Juror 7), D (survival stories). Check `log/episodes.md` first: nothing from video 2 again within 10 videos (rules, workplace at night, being framed, confession over an open phone).
- **Video 2 is finished and public (24 December 2026):** https://www.youtube.com/watch?v=kuSECuowvdg, three Reels (links in `videos/002-night-guard/shorts/publish.md`), three YouTube Shorts that he uploaded himself. Never record, render or upload anything of it again.
- **"check"** from him means: read the settings of his three Shorts (`vidiq_user_videos`, 5 credits) and write their links into `shorts/publish.md`. **"results":** skill `results`, best after a day or two.
- **vidIQ credits:** free account, 20 a day after 5:30 am India time with `vidiq_daily_credits_claim`. Making a video public costs 5, uploads are free but only 3 a day. Plan the long video and three Shorts for that.
- **What works now and is built:** cut with free or final voices (`library/cut.py`), rough film, Render room, tall Shorts engine (`library/tall.js`, `library/shorts.py`, `tall_join.py`). Each skill says how.
- **In a new chat ask once** for the folders `Desktop/Channel Studio` and `Downloads` (read only) on his Mac, but only when the render comes.
- **Bios are final** (`brand/bios.md`).
- **Old files on his Mac** (rejected film, silent films in Downloads, old copies in `Work` and `Work/up`, about 2 GB): delete only if he says so.
- **Video 1 (DNA test, mob boss) is shelved.** Do not publish it.
- **Nothing runs by itself.** No wake-ups, no autosave.

## The owner
- In India, often on the phone. Short plain answers, no jargon. US viewers, English videos.
- Stops you when he has a question. Answer it and go on with the work: "never stop the background works if i interrupt with a question".
- Wants every step fixed in a skill file, and the file changed whenever he corrects something.
- Wants agents for each job, low token use, and to talk only to the main agent. Models and effort are in `.claude/agents/` and on the dashboard.
- Gives the command for every new video and for Shorts. Inside a job he wants autopilot: he approves the pitch, the story and the finished video. Nothing goes public without his yes in chat.
- **Hard rule:** always break up the work and show the time left for each step, in every update. How: `CLAUDE.md`, "Rules that never bend".

## What he said about taste
- First look: "bad ai slop", cuts too fast. Then too slow. Now 4-5 seconds a scene.
- Pictures: the sharp-shadow style of 23 December is no longer approved (25 December). He does not like the visuals of the uploaded videos and wants a new library. New look: open.
- Voice must hook, build suspense and hold viewers.
- Dark stories, "very very much", inside YouTube's ad rules.
- Dashboard: calm, one thing at a time.
- Story: gripping from the first seconds. Danger now, not secrets from the past.

## Decisions
All in `log/decisions.md`. Posting times are in the `publish` skill, the voice in `voice.json`.

## Where things are
- **GitHub (this repo):** guide, skills, agents, drawing library, sounds, scripts, scenes of video 1, thumbnails, brand art, logs.
- **Dashboard:** artifact `9e48315d-ae31-4345-931e-f55d75eda446`. **Plan document:** Claude Doc `9f94cb69-c1a3-4deb-92c0-b63019528dbc` (roadmap, his ten answers, posting times). **Render room page:** artifact `765c503d-65d6-4dd3-9d37-75a3df2e30f2`.
- **ElevenLabs:** flow `uHZ0wqpCBCytJaBKdTOc` holds every recording of video 1, flow `GTkeAY0UnYDxThjU2ENN` those of video 2. Creator plan, 131,000 credits a month, about 17,700 used, new ones on 23 January 2027.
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
