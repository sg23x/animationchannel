# Handoff, 24 December 2026, 16:30 India time
Read this after `CLAUDE.md` when you start in a new chat. It holds what was said and learned but is not in the skill files. Keep it up to date: rewrite the "Now" part at the end of every session.

## Now
- **Video 2, second version is finished with free voices and with him since 5:03 pm (24 December), 8:46 min. Waiting for his yes to the finished video.** Film: `Channel Studio/Videos/Video 2 new.mp4`, phone copy `Work/Video 2 new for the phone.mp4`. **After his yes:** `step.py 002 yes video "his words"`, record all lines once with ElevenLabs (voices in `cast.json`, about 4,000 credits, one recording per person, cut into `audio/final/` with the names from `voicename.py`), `cut.py 002 final`, second render (one click, Mac awake), he listens, then upload as Private.
- **His notes on the finished film (5:17 to 5:24 pm) are all done and rendered again (5:38 pm):** woman behind the desk (5:42), no flat side views, door and lock clear (`v2_z1.js`, `v2_z2.js`, `v2_z3.js`), "Rule 5, broken one more time" (6:39), rule 8 on the back of the page (8:39). He approved the film at 6:00 pm ("Approved"). The final voices are recorded once (6:02 pm, 3,894 credits, ids in `videos/002-night-guard/sounds.json`, texts in `voice_takes.json`): NEVER record them again. Next: download, cut into `audio/final/`, `cut.py 002 final`, look at the scenes, render (one click), sound, phone copy, he listens, upload as Private. Three wake-ups are set (7:20, 8:50, 10:30 pm): delete them when the final film is with him.
- **New rule (4:16 pm):** every person gets a background in one short line. Added: guard's first night, boss owns the building, Nora is his bookkeeper, Ray worked there for nine years.
- **Story now:** `videos/002-night-guard/write_script.py` writes `script.json` (142 lines, 4 people, Nora never talks). New early line: you have been in prison. Rule 8: "Hire someone nobody will believe". He got the new ending as a rough film at 3:50 pm.
- **Pictures:** 97 new ones in `scenes/v2_l.js` (lobby), `v2_y.js` (lobby, second round), `v2_b.js` (boss and Ray), `v2_g.js` (stairs, basement, office), `v2_m.js` (radio), `v2_x.js` (fixes, loaded last). What each one shows: `videos/002-night-guard/shots.py`. All other shots show an old scene (`src` in `timeline.json`). Which are still missing: the ids in `timeline.json` without `src` and without a `shot('sNN'` in those files.
- **Tools:** `library/cut.py 002 [draft|final]` makes `timeline.json`, `tags.json` and the sound. `library/stage.js` draws the name tags. `timeline_v1.json` is the first film's timeline, the old scenes need it.
- **Then:** check with a picture every half second, fix, check again; render on the Mac (one click by him); his yes; `draft_voice` files are replaced by ElevenLabs files with the same names in `audio/final/`; `cut.py 002 final`; second render.
- **Voices** for both stages are in `cast.json`.
- **Thumbnail and title stay.** `thumb.png` is his ChatGPT picture with our letters HE'S OUTSIDE.
- **Not uploaded.** The rejected film is still on his Mac (`Channel Studio/Videos`). Delete only if he says so, together with `Downloads/Video 2 silent.mp4` and the two copies in `Work`.
- **Nothing runs by itself.** The six wake-ups were deleted at 5:03 pm. Set new ones when the final voices are made.
- **Folders:** `Desktop/Channel Studio` and `Downloads` (read only) are connected in this chat; a new chat must ask again.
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
