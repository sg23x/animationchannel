# Handoff, 25 December 2026, 00:08 India time
Read this after `CLAUDE.md` when you start in a new chat. It holds what was said and learned but is not in the skill files. Keep it up to date: rewrite the "Now" part at the end of every session.

## Now
- **Video 2 is finished with the final voices (he got it at 6:16 pm, 24 December).** Film on his Mac: `Channel Studio/Videos/Video 2 final.mp4` (8:52). He approved the film at 6:00 pm. The voices are recorded once: NEVER record them again.
- **The long video is PUBLIC since 8:22 pm, he did it himself:** https://www.youtube.com/watch?v=kuSECuowvdg. He makes it public himself ("i will make it public myself"): do not set a time.
- **Shorts and Reels:** three parts (58, 53, 51 seconds), drawn sharp and checked every second (9 pm). The files are in the Render room (version `1798125884-6494`), tested. **Finished at 9:52 pm (rendered in the cloud with his yes for one time) and sent to him at 9:57 pm.** Drafts for YouTube are ready, ids in `shorts/publish.md`. **All three Reels are public since 10:24 pm. YouTube Shorts: he uploads all three himself (his words, 10:37 pm) and deletes the old ones. No wake-up is set. Do not upload them again. When he says they are up: links into `shorts/publish.md`.**
- **Bios:** `brand/bios.md`. He changed both (12:03 am, 25 December). YouTube text read back: right, only the line "New here? Start with ..." is not there. Instagram bio and the new Shorts not seen yet: vidIQ has 3 credits, 20 new ones can be claimed after 5:30 am India time. Then `vidiq_user_videos` (5) and `vidiq_ig_profile` (5) when he asks.
- **New rule (4:16 pm):** every person gets a background in one short line. Added: guard's first night, boss owns the building, Nora is his bookkeeper, Ray worked there for nine years.
- **Story now:** `videos/002-night-guard/write_script.py` writes `script.json` (142 lines, 4 people, Nora never talks). New early line: you have been in prison. Rule 8: "Hire someone nobody will believe". He got the new ending as a rough film at 3:50 pm.
- **Pictures:** 97 new ones in `scenes/v2_l.js` (lobby), `v2_y.js` (lobby, second round), `v2_b.js` (boss and Ray), `v2_g.js` (stairs, basement, office), `v2_m.js` (radio), `v2_x.js` (fixes, loaded last). What each one shows: `videos/002-night-guard/shots.py`. All other shots show an old scene (`src` in `timeline.json`). Which are still missing: the ids in `timeline.json` without `src` and without a `shot('sNN'` in those files.
- **Tools:** `library/cut.py 002 [draft|final]` makes `timeline.json`, `tags.json` and the sound. `library/stage.js` draws the name tags. `timeline_v1.json` is the first film's timeline, the old scenes need it.
- **Voices** for both stages are in `cast.json`.
- **Thumbnail and title stay.** `thumb.png` is version A: two of his ChatGPT pictures joined, with our letters HE'S OUTSIDE.
- **Old files:** the rejected film is still on his Mac (`Channel Studio/Videos`). Delete only if he says so, together with `Downloads/Video 2 silent.mp4`, the old copies in `Work` and `Work/up`.
- **Nothing runs by itself.** All wake-ups are deleted. Autosave runs while the Shorts are made.
- **Folders:** `Desktop/Channel Studio` and `Downloads` (read only) are connected in this chat; a new chat must ask again.
- **Video 1 (DNA test, mob boss) is shelved.** Do not publish it.
- **Still open:** demand check of the ideas in vidIQ (20 free credits a day after 5:30 am India time, `vidiq_daily_credits_claim`).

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
- **ElevenLabs:** flow `uHZ0wqpCBCytJaBKdTOc` holds every recording of video 1, flow `GTkeAY0UnYDxThjU2ENN` those of video 2. Creator plan, 131,000 credits a month, about 13,600 used.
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
