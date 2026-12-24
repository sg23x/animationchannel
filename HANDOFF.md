# Handoff, 25 December 2026, 03:45 India time
Read this after `CLAUDE.md` when you start in a new chat. It holds what was said and learned but is not in the skill files. Keep it up to date: rewrite the "Now" part at the end of every session.

## Now
- **He does not like the directing of test film 902 (25 December, 03:33: "The videography is poor. Characters and all are ok").** The first 34 seconds directed again (903, 13 shots, about 2.6 s each) got at 04:02: **"This is fine, but we can add some more definition i believe"**. So: the directing is right, the pace too.
- **WAITING FOR HIS PICK (sent 04:08): definition A, B or C.** Same two shots three times: A light and shade, B plus detail (my advice), C plus dark lines. In code: `DEFN.lvl` 1, 2, 3 in `library/flat/base.js`, set in each video's `scenes/common.js`; 903 is on 2, 902 on 0. After his pick: write it into the skill `look` (it still says no texture and no small detail), log/decisions.md, make it the start value for new videos, give close things (`night.js`, `you.js`) the same level.
- **Then the whole test film again with the new directing** (promised, about 95 minutes): shot list by the main agent, three artists, guard, two checkers, render on his Mac, phone copy.
- **The Mac works with the new look** (tested 04:09: 814 frames in 11 s, level B, no faults). He said at 04:06 "Mac awake for rendering if you want". The Render room page now holds 903, not video 2.
- Test 902 stays private, never upload it. The rules of directing are in the skill `scenes`.
- **OPEN: one tall video under 3 minutes with the whole story of video 2 ("Full story, single video", asked 25 December 03:29).** Lines and framing: `videos/002-night-guard/shorts_full.json`. The rough version (2:56) was sent to him at 03:39. It is cut from the public film, so in the OLD look; the chat that made it did not know yet about the new one. **Open question to him: old look or wait for the new look?** On 25 December at 03:33 he called the scenes of 902 poor, so do not use them: the way now is the old look (his answer is still open). 04:01 he asked "Can you upload too?": yes, texts and limits in `videos/002-night-guard/shorts_full/publish.md`. Tested: `SET=shorts_full python3 library/tools/tall_look.py 902 …` draws the tall pictures in the new look at once (0.1 s each, no Mac needed), only `cx` and `z` must be set again, into `videos/902-night-guard-new/`. After his answer and his yes: let `tall.js`, `tall.html`, `tall_look.py`, `tall_join.py`, `room.py` and `room.js` read the folder `shorts_full` too, own tall drawing for rule 8 (s140, s142), look, render on his Mac (one click), sound, check, his yes. Upload only as he says (Instagram file under 100 MB).
- **Rule (25 December, 02:07): "Always on mac if mac available. If not then proceed with cloud".** Skill `render`.
- **The team works:** 3 artists, 2 checkers, guard. The checkers found 26 faults the guard cannot see. The guard now knows 29 faults. Lessons at the end of the skill `scenes`.
- **Next is video 3 when he says "new video", in a new chat.**
- **The new look is picked and the starter library is built (25 December, 01:35): the mix, `library/flat/`, list in `library/INDEX.md`.** The face of "you" is never shown. **He said yes to it at 01:40 ("Other than that it is fine").** What he can ask for: a new channel picture and banner in the new look, and "delete the old ones" (`library/old/`, scenes of videos 1 and 2) only if he says so.
- **The guard is built (25 December, 01:50).** He saw a lady glide on the road and wants such mistakes made impossible. `python3 library/tools/guard.py VIDEO` checks every frame; `step.py`, `room.py` and `pack.sh` stop without its pass (from video 3 on). Read "THE HARD RULE" in `CLAUDE.md`.
- **After that comes video 3, only when he asks ("new video"), in a new chat.** Then: read the skill `story`, send 3 or 4 pitches of two sentences each (step 0). Free to use from `ideas.md`: A (911 operator, the call comes from your own house), C (Juror 7), D (survival stories). Check `log/episodes.md` first: nothing from video 2 again within 10 videos (rules, workplace at night, being framed, confession over an open phone).
- **Video 2 is finished and public (24 December 2026):** https://www.youtube.com/watch?v=kuSECuowvdg, three Reels (links in `videos/002-night-guard/shorts/publish.md`), three YouTube Shorts that he uploaded himself. Never record or upload anything of it again (the test 902 is a private copy).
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
- Pictures: the sharp-shadow style of 23 December is no longer approved (25 December). He does not like the visuals of the uploaded videos. New look: the mix, skill `look`.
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
