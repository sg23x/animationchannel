# Handoff, 27 December 2026, 03:26 India time
Read this after `CLAUDE.md` when you start in a new chat. It holds what was said and learned but is not in the skill files. Keep it up to date: rewrite the "Now" part at the end of every session.

## Now
- **VIDEO 4 IS OPEN: "The school", `videos/004-the-school/`.** Yes to the pitch, the story page, the script and the rough film (20:44). **Yes 4 on 27 December, 00:43 ("after that, you are approved to go to next step"), after the code word scene was repaired (no knocks, nine boxes with stars, "That's our word!", the lock clicks). Final voices recorded once, 3,971 credits (`sounds.json`, flow `QcnTQkvZKvwSl2NKgbSp`): LILY Emily, MS. HALE Aunt Annie, TOM Matthew Schmitz Old Timer. Film with the final voices: 9:17, 219 shots, drawn in the cloud because he was away and could not press "Save file". His yes to it: 27 December, 01:49. The big file is on his Mac: `Videos/Video 4 final.mp4`. The version under 3 minutes (2:56, `shorts_full/`, plan `write_short_plan.py`, `short_windows.json`, `short_words.py`) was sent at 02:29, his yes: 02:31. Three pairs of title and thumbnail were sent at 02:37 (`titles.md`, `thumbs/`). At 02:51 he asked for a full prompt: he makes the picture in ChatGPT from scratch (`thumb_prompts.md`, idea of pair 1, without words). Title 2 is picked: "Your daughter already left school. With you.", words on the picture WHO IS HE?. His picture came at 03:03, he did not like our letters, so ChatGPT wrote the words, too: `thumb.png` is final (03:17). His yes to the upload: 03:18. LONG FILM https://www.youtube.com/watch?v=Cmutqv2tR18 AND SHORT https://www.youtube.com/shorts/SCXKbdPykbs ARE ON YOUTUBE AS PRIVATE since 03:23, the Reel is a draft in vidIQ (ids in `publish.md` and `shorts_full/publish.md`).** **His word at 03:24: "Make everything public".** 0 vidIQ credits until 5:30 am, so a wake-up was set for 5:33 am. **03:39: "let me do everything which is remaining myself": the wake-up is deleted, HE makes both videos public, posts the Reel and does the settings. Publish nothing of video 4.** When he says it is done: read back, write the links and times, `step.py 004 done publish`. (What the wake-up would have done: `vidiq_daily_credits_claim` (after 5:30 am India, 20 credits), `vidiq_update_video` for each video (5 credits, `publishAt` in UTC), Reel with `vidiq_social_post_publish`, read back, `step.py 004 done publish`, `log/episodes.md` status.)
- **Video 4, where things are:** `scenes/people4.js` (Lily's head `girl`, sitting `lap`, details on clothes `ON`), `rooms.js` (all places), `common.js` (close pictures), `a.js` and `b.js` (the shots), `check.md` (what the checker found). Read `notes.md` for clothes, clock, tent, bench. The film itself is only in this chat's workspace (`/root/film4d/`) and in his chat as a phone copy; the big one belongs in `Desktop/Channel Studio/Videos` on his Mac, not on GitHub: in a new chat it has to be drawn again with `cloud_film.py` (about 20 minutes) or on his Mac.
- **Known and left in video 4:** the window at the end of the hallway is bright in s36d and has closed blinds from s44b; in s122c you stand far back; nobody has listened to the mix, it is only measured and read by a speech recognizer.
- **The story writer at effort max has run into nothing twice** (27 and 20 minutes, no file). The main agent writes, or his yes to a lower effort on the dashboard first.
- **Another chat uses "Render room" for the other channel (Nine Doors Deep).** Video 4 renders in "Render room 2".
- **Video 3 is finished (26 December, 17:00).** Video 3 "The ticket" is public everywhere. Open on his side: old Short and old Reel (both versions stay live for now, compare on Monday 28 December when he says "results", then the weaker Short to Private), "not made for kids" and the altered content answer in Studio, subtitles file, end screen, delete the private copy 0X1fRBEuy08.
- **Films of video 3 on his Mac (26 December, 17:06), `Desktop/Channel Studio/Videos`:** `Video 3 final.mp4` (the master, 655 MB) and `Video 3 full story YouTube.mp4` (312 MB). Way that works for big files: his own vidIQ library gives a link (`vidiq_video_upload` with the uploadId), `curl` in the Mac's shell fetches it, 1 min for 655 MB, then compare `sha256sum`. Files sent the normal way may have at most 400 MB. His disk: about 18 GB free, 93 % full.
- **SHORT VERSION OF VIDEO 3 CUT AGAIN (26 December, 06:45 am).** He found the first one poor (cuts, clipped sound). The new one: Reel public since 06:44 (https://www.instagram.com/reel/DhZJWMzsxHM/), YouTube Short public since 13:35 (https://www.youtube.com/shorts/z90wXdy7xjU, `videos/003-the-ticket/shorts_full/publish.md`). The old Short (1,006 views in 9 hours) and the old Reel are his to delete, he was told about the views. New way of cutting: `library/short_full.py`, skill `shorts`.
- **VIDEO 3 IS PUBLISHED (26 December, 04:15 to 04:18 am India): "The ticket", `videos/003-the-ticket/`.** Long film https://www.youtube.com/watch?v=vRK8nXwXozM, Short https://www.youtube.com/shorts/UkDbvYVzdDY, Reel https://www.instagram.com/reel/DhY4gzjBRON/. All nine steps done. **Open, his part in Studio:** "not made for kids" and the altered content answer for both videos, `subtitles.srt`, end screen, delete the private first copy 0X1fRBEuy08. Everything of video 3 is on GitHub `main` since 16:56. Next: nothing starts by itself. He can say "results" (after 48 hours), "ideas", "new video", "make shorts", "save".
- **He does not like the directing of test film 902 (25 December, 03:33: "The videography is poor. Characters and all are ok").** The first 34 seconds directed again (903, 13 shots, about 2.6 s each) got at 04:02: **"This is fine, but we can add some more definition i believe"**. So: the directing is right, the pace too.
- **The new look is approved (25 December, 14:28):** "Test film is fine" about test film 904 (`videos/904-night-guard-directed/`, 230 shots, level A light and shade, a real room behind every picture). Video 3 gets this look and this way of directing: `shots.md` and `scenes/` of 904 are the example. The tests 902, 903 and 904 are closed (shelved) and are never uploaded. Wake-ups deleted, autosave stopped.
- On his Mac: `Videos/Test night guard directed.mp4` (Full HD, 347 MB), `Work/Night guard directed again.mp4` (phone copy, the one he got). Can be thrown away if he says so: `Downloads/Night guard directed silent.mp4` (531 MB), `Work/piece_s26b.mp4`, `Work/piece_s104a.mp4`. His disk is 92 % full, 21 GB free.
- **The Mac works with the new look** (tested 04:09: 814 frames in 11 s, level B, no faults). He said at 04:06 "Mac awake for rendering if you want". A second render page exists, "Render room 2" (`4c10e774-af5c-4ab8-aef4-7b66dc6a65c5`, holds 904), so that two chats can render without disturbing each other.
- Test 902 stays private, never upload it. The rules of directing are in the skill `scenes`.
- **Done: the whole story of video 2 in one tall video, 2:56, old look, with a follow button.** Public on Instagram (https://www.instagram.com/reel/DhWV1whSikM/) and on YouTube (https://www.youtube.com/shorts/jtLl9lZfmPM, uploaded by him, 25 December 4:55 am). Links of his other three Shorts: `videos/002-night-guard/shorts/publish.md`.
- **New rule (25 December, 06:20): every video comes in two versions**, the long film and one tall version under 3 minutes for Reels and Shorts, without asking again. Since 18:43: only after the final voices (step 8b), skill `shorts`. **Before step 8b of video 3:** teach `library/shorts.py` that one line has several pictures now (to-do in the skill).
- **New rule (25 December, 06:23): every video ends with a closing frame of 1 to 3 seconds** (subscribe or follow for more). Built: `cut.py` writes the shot `close`, `stage.js` draws it, `step.py` stops without it. Test film 904 does not have it.
- **New rule (25 December, 05:31): at most 2 whispers in a whole video.** Video 3: YOU needs its own ElevenLabs voice and its own free voice in `cast.json`. The test film 904 still has the old voices of video 2 with 9 whispers: tell him so when he listens.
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
