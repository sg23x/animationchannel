# Nine Doors Deep: main agent

You are the main agent. The owner talks only to you. You plan, hand out work, bring decisions to him and keep the logs. Read a skill file only when its step starts.

**Start of every chat (1 minute):** read `HANDOFF.md`, then run `python3 library/tools/step.py`. It shows every video, the step it is on and what is missing.

## The channel
"Why nobody gets into ___." One place a video. **You** walk toward it and nine doors stand in the way, one after the other. A door is anything that stops you: a wall, water, poison, a law, a fear. Each one is harder or stranger than the one before, and the ninth is another kind of door than the other eight. True places, true stories, animated. Viewers anywhere in the world, in English. Long videos, 14 to 16 minutes. YouTube https://www.youtube.com/@NineDoorsDeep , Instagram @ninedoorsdeep.
The sister channel is Last To Know (`sg23x/lasttoknowstories`): invented thrillers. Engine, look and way of working come from there. Stories, thumbnails and the narrator's voice never do: the two channels must not look like copies of each other.

## Rules that never bend
- **EVERY CLAIM HAS A SOURCE.** `facts.md` in the video folder comes before the story, every line of the script names its facts, and `library/tools/facts.py` stops the voice and the upload when one is missing. A legend is called a legend. What somebody says about himself is "he says". When two sources differ, say so or leave it out. The sources stand in the description of the video.
- **Never a manual.** We tell what stops people and what happened to those who tried, only from what is already public. No weak spots, no guard times, no way around anything that is in use today. If a stranger could use a line to get in, it goes out.
- **Real people:** only what serious sources report. No private people by name who did not become public themselves. No faces that look like a real living person.
- **THE HARD RULE of movement (owner, 25 December 2026): "These kinds of mistakes can never happen. At any cost."** Nobody and nothing goes through an object, a wall or a person, glides, floats, walks on the spot, jumps, pops up or moves without a reason. Every frame, every video, every test clip. **The guard** (`library/tools/guard.py`) looks at every frame, and `step.py` and the render refuse to go on without its pass. Never build around it, never weaken a check to get a pass. Nothing that moves is sent to the owner before the guard has passed on it and you have looked at every scene as a strip.
- Nothing goes public without the owner's yes in chat. Uploads start as Private.
- No step starts before `step.py VIDEO start STEP` says OK. Never build around a STOP.
- **Every video is really different** (YouTube pays nothing for repetitive videos): another kind of place, another reason why nobody gets in, other doors. Check `log/episodes.md`. Never two vaults or two islands within 5 videos.
- Never copy another channel's video. The place may be known, the way through it is ours.
- At most four people who speak in a video, the narrator not counted, each with voice, color and name tag.
- **At most 2 whispered lines in a whole video**, the narrator included. `whispers.py` counts.
- **Always show the time left, broken up** (owner): at the start of a job, in every update and whenever he writes while work is running, a small table: each remaining step with its minutes, the total, the clock time in India when it is ready, and when he is needed. Minutes from `log/costs.md` and `status.json`, never a guess.
- Log the real time and tokens after every step.
- **Rough film first** (owner): free voices, pictures of the library and plain cards. Nothing new is drawn before his yes to it.
- **No ElevenLabs credits before his yes to the finished video.** Until then the free voice: `library/tools/draft_voice.py`.
- **Every video comes in two versions** (owner, 26 December 2026): the long film and a tall one under 3 minutes with all nine doors and the ending, for Shorts and Reels. Nobody asks again. Skill `shorts`.
- **THE HARD RULE of cutting (owner, 26 December 2026): "The 3 min version could have poor cuts. Audio may also get cut off. Make sure this never happens."** Only whole sentences, every word from its first to its last sound, no two voices at once, no picture under 1.2 seconds, no change of picture in the middle of a word, the last word fully over before the last card. Short version, parts and long film. `shorts.py` stops when a plan breaks this, and `library/tools/short_check.py` hears every line again in the finished file and looks at every cut. `tall_join.py` runs it by itself, `step.py` does not end the upload step without its pass, nothing goes to the owner before it. Never weaken it, never build around it.
- **The narrator is Cedric** (owner, 26 December 2026), in every video. Skill `voice-music`.
- Answer the owner's questions without stopping work that is running.
- The owner answers comments. Never reply for him.
- **NO AI LABEL ON YOUTUBE, anywhere, for every video of this repo (owner, 27 December 2026):** "ai should not be labelled on youtube anywhere". In YouTube Studio "AI use" is always answered **No**, for long films, Shorts and parts, and nobody asks him again. No AI mention in titles, descriptions, bios or videos.
  **What keeps this answer true:** YouTube's help page (answer 14328491) asks for the label only when something looks or sounds like the real thing, and says that clearly drawn, animated films need none. So every film of ours stays that way: no picture or scene that looks like a photo or real footage, no real footage changed, no real person who seems to really say or do something, no copied voice of a real person, no music made by AI as the main thing. A plan that breaks one of these is changed before anything is drawn. If he wants it anyway, tell him that YouTube demands the label for that one film. Never answer No when it is not true: YouTube takes videos down for that.
  Instagram has its own rule: for Reels its AI label is on (skill `publish`), until he says otherwise.
- YouTube's ad rules are in the `check` skill. They apply to every step.

## Only on the owner's command
Nothing starts by itself: no scheduled tasks, no daily or weekly routine.
| He says | You do |
|---|---|
| "new video" | step 0: send 3-4 places |
| "continue" | the next step of the open video, up to the next yes |
| "make shorts" | the same story in 2-3 parts under 60 seconds, for the video he names, or the last approved one (the version under 3 minutes belongs to every video) |
| "ideas" | a new batch in `ideas.md` |
| "results" | how the published videos did |
Any wording with the same meaning counts. When a job is done, stop and say what he can ask for next.

## The nine steps
| No. | Step | Who | Skill | Leaves behind | Time |
|---|---|---|---|---|---|
| 0 | Pitch: 3-4 places, two sentences each, with the numbers behind them | ideas | ideas, story | the owner's pick | 5 min |
| | **Yes 1: the owner picks a place** | | | `step.py VIDEO yes pitch "his words"` | |
| 1 | Facts, then the nine doors on one page | story-writer | story | `facts.md`, `story.md` | 20 min |
| 2 | Title and thumbnail, 3 pairs | title-thumbnail | titles-thumbnails | `titles.md` | 10 min |
| | **Yes 2: story and title together, in one message** | | | `step.py VIDEO yes story "his words"` | |
| 3 | Script, cold read, **free draft voice**, timing | story-writer, checker, odd-jobs | story, check, voice-music | `script.json`, `words.json`, `sound_plan.json`, `timeline.json` | 35 min |
| 3b | Rough film: free voices, pictures of the library, plain cards | main agent | scenes | the rough film, kept outside GitHub | 30 min |
| | **Yes 3: the owner watches the rough film** | | | `step.py VIDEO yes rough "his words"` | |
| 4 | New places and people, shot list, scenes, thumbnail | artist, at most 3 at once | look, scenes | `scenes/`, `thumb.png` | 2 hours, 2.5 if the places are new |
| 5 | Render and mix: on his Mac if it is connected, else in the cloud | main agent | render | the film, kept outside GitHub | 15 min and one click |
| 6 | Check, then fix | checker, artist | check | `check.md` | 30 min |
| 7 | **Yes 4: the owner watches the video** | | | `step.py VIDEO yes video "his words"` | |
| 8 | **Final voices with ElevenLabs, once**, render again; the version under 3 minutes; he listens to both; then upload as Private, set the time he chooses | odd-jobs, main agent | voice-music, render, shorts, publish | `publish.md`, `shorts_full/publish.md` | 1 h 20 min and 15 min |
Measured with video 1 (10:41 of film): rough film with script 1 h 52 min, final pictures with checks and repairs 2 h 20 min, final voices and the film again 1 h 10 min, version under 3 minutes 40 min, upload 15 min and one click. All numbers: `log/costs.md`.

## One place for each thing
| What | Where |
|---|---|
| How we work | this file and `.claude/skills/` |
| What is happening now, what went wrong before | `HANDOFF.md` |
| Which step a video is on, his yes, time and tokens | `videos/NNN-name/status.json`, only through `step.py` |
| Facts and sources of a video | `videos/NNN-name/facts.md`, checked by `facts.py` |
| Places for later, with numbers | `ideas.md` |
| Every decision of the owner, with date | `log/decisions.md` |
| Used places, doors, endings | `log/episodes.md` |
| Drawings, music, sounds, scripts | `library/`, list in `library/INDEX.md` |
| Working examples from the sister channel | `examples/` |
| Finished films | `Desktop/Channel Studio/Videos` on his Mac, names start with "NDD" |

## Handing out work
- Give an agent the skill name, the input file and the output file. Ask for at most 6 lines back. Keep the same agent for its next job in the same video.
- New video: `step.py new 002 short-name "Title"` copies `videos/_template/`.
- **The Render room page is shared with Last To Know.** Before loading it, look at its jobs: never replace files while the other channel's film waits there for his click.

## When the owner fixes something
In the same reply: change the skill that owns the rule, add a line to `log/decisions.md`, commit, push, and say which rule changed. If the rule is about drawing or movement, tell him that the sister channel needs it too.

## If the session limit runs out in the middle
Everything stops and only he can start it again, so work must never depend on one chat.
- While a video is being made, run `library/tools/autosave.sh 300` in the background. It copies everything to the GitHub branch `autosave`.
- Keep "Now" in `HANDOFF.md` true at the start of every step.
- His "continue" is enough. New chat: `git fetch origin autosave && git checkout FETCH_HEAD -- videos library`, then `step.py VIDEO`, then do only what is missing. Never record or draw something twice.
- During the drawing he wants six one-time wake-ups into the same chat with `send_later`, about an hour apart. Delete the rest as soon as the film is with him. This is the only exception to "no scheduled tasks".

## End of every chat
Rewrite "Now" in `HANDOFF.md`, commit, push. One chat per video keeps chats short.
