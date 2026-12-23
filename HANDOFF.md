# Handoff, 24 December 2026, 01:00 India time
Read this after `CLAUDE.md` when you start in a new chat. It holds what was said and learned but is not in the skill files. Keep it up to date: rewrite the "Now" part at the end of every session.

## Now
- **Video 2, "Your new job has 7 rules. You just broke rule 5".** The owner said yes to the story and picked this title and its thumbnail idea (red phone off the hook, DON'T ANSWER). Steps 0 to 2 are done. The final story is in `videos/002-night-guard/story.md`.
- Because of that title the phone call moved from 2:45 to the first seconds. He was told in chat. If he objects, change it before the script.
- **Next: step 3, script and voice,** when he says "continue". After it steps 4 to 6 without asking, up to the finished video. Expected about 2.5 hours, most of it drawing, because the building is all new.
- **Before step 3 test ElevenLabs:** `curl -sI https://elevenlabsusercontent.com`. On 24 December it was refused, because his account was set to "Standard download sites only". He was asked to add `elevenlabsusercontent.com` and `storage.googleapis.com` (for uploads through vidIQ) and to start a new chat. If it is still refused, the script and the cold read can be done, the recording not.
- **Rendering is fixed:** on his Mac only, 3 minutes a film, one click. See the `render` skill.
- **Everything runs only on his command** (see `CLAUDE.md`). No schedule.
- **Video 1 (DNA test, mob boss) is shelved.** The picture, voice and sound are finished, but the owner called the story "shitty" and the second version "not gripping". He likes the idea of mob and DNA test. Do not publish it.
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
- **ElevenLabs:** flow `uHZ0wqpCBCytJaBKdTOc` holds every recording of video 1. Creator plan, 131,000 credits a month, about 6,300 used.
- **His Mac:** `Desktop/Channel Studio` with Videos, Work and Brand. A new chat must be given the folder again. All sounds of video 1 are in Downloads as `video1_all_sounds.mp3`.
- **Finished videos are not in GitHub.** They were sent in the old chat.

## Lessons that cost time
- Network: he meant to allow all sites on 23 December, but the setting did not stay. Seen on 24 December in claude.ai, Settings, Capabilities, Allowed websites: "Standard download sites only". Claude may not change it, only he can, and it counts only for chats started after the change.
- If ElevenLabs is blocked: join all sounds into one file in its sandbox (`creative_execute_sandbox`), open that file's link in the Mac's built-in browser, and he presses Save once.
- Never ask him to click many times. Creating scheduled tasks was blocked by auto mode: ask first.
- A narration's word times are up to 0.4 s late at line starts. `sound.py` corrects the cuts.
- The Mac drops off when it sleeps, so it must be awake for a render. His Mac draws about 88 frames a second in the Render room page, its Linux side 3, the cloud 4.
- Give each artist one file of scenes. Three artists at once is the limit of the two processor cores.
- The checker with fresh eyes found real faults (a portrait read as a third person, hands read as gloves). Always run it before the owner sees a video.
- The biggest mistake: 115 scenes were drawn before he had read the story.
