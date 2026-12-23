# Handoff, 24 December 2026, 00:10 India time
Read this after `CLAUDE.md` when you start in a new chat. It holds what was said and learned but is not in the skill files. Keep it up to date: rewrite the "Now" part at the end of every session.

## Now
- **Video 2 is next:** "You're the new night guard. Rule 7: never let the day guard in." The owner picked it. Nothing is written yet.
- **First step in the new chat:** show the owner the one-page story in `videos/002-night-guard/brief.md` in plain words and ask for a yes. Script, voice and drawing only after that yes.
- Then: script, voice, scenes, render, check, send. Expected about 3 hours, because the building is all new.
- **Video 1 (DNA test, mob boss) is shelved.** The picture, voice and sound are finished, but the owner called the story "shitty" and the second version "not gripping". He likes the idea of mob and DNA test. Do not publish it.
- **Still open:** Private upload test of the short DNA clip (the owner said yes to Private only); Shorts version (vertical) never tested; demand check of the ideas in vidIQ (20 free credits a day after 5:30 am India time, `vidiq_daily_credits_claim`).

## The owner
- In India, often on the phone. Short plain answers, no jargon. US viewers, English videos.
- Stops you when he has a question. Answer it and go on with the work: "never stop the background works if i interrupt with a question".
- Wants every step fixed in a skill file, and the file changed whenever he corrects something.
- Wants agents for each job, low token use, and to talk only to the main agent. Models and effort are in `.claude/agents/` and on the dashboard.
- Wants autopilot: he approves the pitch, the story and the finished video. Nothing goes public without his yes in chat.
- Never state an expected time without a basis; always say one before a job.

## What he said about taste
- First look: "bad ai slop", cuts too fast. Then too slow. Now 4-5 seconds a scene.
- Must look 2D. Approved style: sharp shadows, detailed. Video 1's pictures got no complaint, the story did.
- Voice must hook, build suspense and hold viewers.
- Dark stories, "very very much", inside YouTube's ad rules.
- Dashboard: calm, one thing at a time.
- Story: gripping from the first seconds. Danger now, not secrets from the past.

## Fixed decisions
- Channel Last to Know, @lasttoknowstories on YouTube (id UCK201-JXMg7D45JzKon43Zg) and Instagram (vidIQ account id 29896234073378026). Both are connected in vidIQ and can publish.
- 3 long videos a week: Sunday 20:30, Tuesday 19:30, Friday 22:30 India time. Shorts and Reels daily at 4:30 am India time: 2-3 parts of the same story, one part a day.
- No AI mention anywhere, except Instagram's own AI label on Reels with this voice.
- He answers the comments himself.
- Narrator: `voice.json`. Hindi is on hold.

## Where things are
- **GitHub (this repo):** guide, skills, agents, drawing library, sounds, scripts, scenes of video 1, thumbnails, brand art, logs.
- **Dashboard:** artifact `9e48315d-ae31-4345-931e-f55d75eda446`. **Plan document:** Claude Doc `9f94cb69-c1a3-4deb-92c0-b63019528dbc` (roadmap, his ten answers, posting times). **Render room page:** artifact `765c503d-65d6-4dd3-9d37-75a3df2e30f2`.
- **ElevenLabs:** flow `uHZ0wqpCBCytJaBKdTOc` holds every recording of video 1. Creator plan, 131,000 credits a month, about 6,300 used.
- **His Mac:** `Desktop/Channel Studio` with Videos, Work and Brand. A new chat must be given the folder again. All sounds of video 1 are in Downloads as `video1_all_sounds.mp3`.
- **Finished videos are not in GitHub.** They were sent in the old chat.

## Lessons that cost time
- He allowed network access to all sites on 23 December. It only works in chats started after that. In a new chat, first test: `curl -sI https://storage.googleapis.com` and `https://elevenlabsusercontent.com`. If both answer, voice files download directly and uploads through vidIQ (`vidiq_video_upload` with localFile) work.
- If ElevenLabs is blocked: join all sounds into one file in its sandbox (`creative_execute_sandbox`), open that file's link in the Mac's built-in browser, and he presses Save once.
- Never ask him to click many times. Creating scheduled tasks was blocked by auto mode: ask first.
- A narration's word times are up to 0.4 s late at line starts. `sound.py` corrects the cuts.
- The Mac drops off when it sleeps. The cloud renders 9 minutes of video in about 55 minutes, two workers.
- Give each artist one file of scenes. Three artists at once is the limit of the two processor cores.
- The checker with fresh eyes found real faults (a portrait read as a third person, hands read as gloves). Always run it before the owner sees a video.
- The biggest mistake: 115 scenes were drawn before he had read the story.
