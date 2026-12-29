# START: you know nothing yet. Read this first.
This repo makes animated films for one YouTube channel, **Frizzo** (`@HeyFrizzo`, until 29 December 2026 called Last to Know), from the first idea to the finished film. Everything is made with code and with agents: story, voice, drawing, sound, film. One person owns the channel ("the owner", "he"). He writes to you in chat, mostly from his phone. Nothing goes public before he writes "publish".

**This handbook is the only truth.** Files in `history/` and old films show how it was done before. Where an old file says something else, the handbook wins. A newer sentence of the owner beats the handbook: then change the handbook in the same reply (`01_OWNER.md`, "When he changes a rule").

## The film we make
A cartoon in English, as long as its story needs (the story decides the length, never the other way around), 1920x1080. **A simple plot: one wish, one power, one problem, one price, at most four main characters.** **A "What If" story: "you" are a kid, and one impossible thing is true.** Funny and warm, sometimes a little scary. One narrator speaks everything. Example: video 8, `channels/last-to-know/videos/008-title-wave/` (https://youtu.be/cWPGnO2MV3g), in the old flat look. The new look: `videos/905-new-look/` and the small example film `videos/906-starter/` and `videos/908-handbook-test/`, made in 19 minutes by an agent that knew only this handbook.
**Only this long film, ever** (owner, 28 December 2026, 7:17 pm: "we will only focus on long form from now on. no shorts and no reels. ever"). No Short, no Reel, no teaser, no tall version. What older pages, tools and films show of them is the past.

**THE WORLD OF THE CHANNEL: GLOBAL LEGENDS (owner, 29 December 2026, 3:45 pm: "I want to attract global audience but i don't wanna 100% copy my friend's channel theme. We can use everything and use global legends or urban legends to fill in the blanks instead of japanese").** Every proven title of every kind may be used, the blank is filled with a legend or an urban legend that people know around the world. How: `03_WAVE.md` part 2.
**The old theme is gone (owner, 28 December 2026, 6:43 pm: "i am abandoning the idea of last to know where secrets are there and everything like that. I will rebrand the existing channel soon. So you don't have to play by those rules or using the theme").** A secret kept from "you" is one possible story, never a must. Everything about how we work stays: movement, cutting, look, thumbnail form, team, voice, steps.
**THE NAME IS FRIZZO (owner, 29 December 2026, 1:19 am: "i am going with Frizzo"; 1:40 am: "save the theme to toi branch of the repo. so that new video follow the design pattern").** `name`, `show` (the closing frame) and `handle` stand in `channels/last-to-know/channel.json`. **The design every new film, thumbnail and picture follows stands in `channels/last-to-know/brand/BRAND.md`:** the boy with the frizzy brown hair and the green hoodie, sunny yellow against deep violet, the yellow letters with the thick black outline, the small sparks. Read it before a thumbnail prompt (page 04), before drawing (page 08) and before an upload (page 12). The folder and the short name `ltk` stay, nobody sees them. Name, handle, picture, banner and description on YouTube he set himself.

## The first five minutes of every chat
1. `git checkout toi && git pull --rebase origin toi`
2. `./setup.sh` installs programs, voices and the listening test, and tries the drawing. It must end with READY.
3. Read `01_OWNER.md` and `02_HARD_RULES.md` completely. They are short and they count in every step.
4. Read "Now" at the top of `channels/last-to-know/HANDOFF.md`: what is open.
5. `python3 library/tools/step.py` shows every video, the step it is on and what is missing.
6. Only then read the page of the step you are on. Never all pages at once.

## What he says, and what you do
| He says | You do |
|---|---|
| "new video" | step 0: scan, the team fills the blank, he gets the best 3-4 titles |
| "new video" with the word **"autopilot"** | everything alone until the film is finished: `14_NIGHT_AND_LIMITS.md` |
| "continue" | the next step of the open video, up to his next yes |
| "scan" | only the scan (10 minutes), the list and one sentence, no video is started |
| "ideas" | a new batch into `channels/last-to-know/ideas.md` |
| "results" | how the published videos did: `13_RESULTS.md` |
| "publish" | public at once: `12_PUBLISH.md` |
| "new channel" | ask him the open points in one message (kind of story, titles, thumbnail, colors, accounts, texts, what may repeat), then `python3 library/tools/new_channel.py ID "Name" @handle "one line"`. It gets this handbook; only what is different stands in its own folder. Two channels never look like copies of each other |
| "check" | read his answers and notes on the dashboard |
Any wording with the same meaning counts. **Nothing starts by itself:** no scheduled work, no video, no ideas, no results without his word. When a job is done, stop and say what he can ask for next.

## The steps of one film
`VIDEO` = channel and number, `ltk-010`. `python3 library/tools/where.py VIDEO` prints its folder. `step.py` keeps the order and says STOP when something is missing. **Never build around a STOP.**
| Step | `step.py` name | What | Page | Leaves behind | Minutes |
|---|---|---|---|---|---|
| 0 | `pitch` | scan YouTube, take the earliest proven sentence, the team fills its blank | `03_WAVE.md` | `wave.json`, `team.md` | 30 |
| | | **HE PICKS A TITLE** | | `yes pitch` | |
| 0b | (`title`) | title and the prompt for the thumbnail. He makes the picture in ChatGPT | `04_TITLE_THUMBNAIL.md` | `titles.md`, `thumb_prompt.md`, later `thumb.png` | 15 |
| | | **HIS YES TO TITLE AND PICTURE** | | `yes title` | |
| 1 | `story` | the story on one page, the team argues | `05_STORY.md` | `story.md`, `team.md` | 40 |
| | | **HIS YES TO THE PAGE** | | `yes story` | |
| 2 | `script` | the script, the team argues, cold read | `06_SCRIPT.md` | `script.json`, `team.md` | 40 |
| | | **HIS YES TO THE SCRIPT** | | `yes script` | |
| 3 | `voice` | free voice, list of all pictures, rough film | `07_ROUGH_FILM.md` | `shots.md`, `sound.json`, `timeline.json` | 45 |
| | | **HIS YES TO THE ROUGH FILM.** The last one: from here nobody asks him anything until the film is finished | | `yes rough` | |
| 4 | `scenes` | missing places, then every picture, guard | `08_DRAWING.md` | `scenes/`, `guard.json` | 75 |
| 5 | `render` | the film with the free voice, for the checkers | `09_FILM_AND_CHECK.md` | film outside git | 32 |
| 6 | `check` | two checkers, repair, once more | `09_FILM_AND_CHECK.md` | `check.md` | 60 |
| 7 | `final` | the real voice with ElevenLabs, once. Then the film again with it | `10_FINAL_VOICE.md`, `11_FINAL_FILM.md` | the finished film | 60 |
| 8 | `publish` | one message with everything. **HE SAYS "PUBLISH"** | `12_PUBLISH.md` | `publish.md` … | 15 |
Later: `13_RESULTS.md`. Working with agents: `15_TEAM.md`. Faults that came back again and again: `16_KNOWN_FAULTS.md` (read it before drawing and before checking). Where every decision of his stands: `DECISIONS_MAP.md`.

**A test film or a mini film** (he wants to see something quickly): the same order in small, 2.6 words a second, the times of the clock shrunk. Take the next number from 907 on; `step.py new` makes the folder, its other checks are only for real films. Example: `videos/906-starter`.
**Commands of `step.py`:** `new ltk-010 short-name "Working name"` · `VIDEO` (what is done, what is next) · `VIDEO start STEP` · `VIDEO done STEP MINUTES TOKENS` · `VIDEO yes GATE "his words"` (gates: pitch, title, story, script, rough) · `VIDEO no GATE "his words"` · `VIDEO redo STEP` · `VIDEO title "New title"` · `VIDEO shelve "why"` · only with his word autopilot: `VIDEO autopilot "his words"`, `VIDEO team GATE "why"`.

## Where things are
| What | Where |
|---|---|
| Rules, step by step | `handbook/`, empty forms in `handbook/forms/` |
| Name, channel pictures, colors, letters, the boy: the design every film follows | `channels/last-to-know/brand/BRAND.md`, `icon.png`, `banner.png`, `prompts.md`, `bios.md` |
| One folder for each film | `channels/last-to-know/videos/NNN-name/` (a new one is a copy of `_template/`) |
| The new look: light, places, kit | `library/toon/lit/` |
| Figures, faces, things, stage, guard | `library/toon/` |
| Sounds and music, all free | `library/sounds/` (`toon_*.mp3`, `sfx_*.mp3`, `music_*.mp3`) |
| Tools | `library/tools/`, `library/toon/*.py` |
| Used jokes, twists, endings | `channels/last-to-know/log/episodes.md` |
| His decisions with date | `channels/last-to-know/log/decisions.md`, `DECISIONS.md` |
| Real minutes and tokens | `channels/last-to-know/log/costs.md` |
| Waves we saw | `library/waves.md`. How the channels work that start them: `library/makers.md` |
| Finished films | not in git (too big): sent to him in chat, and `Desktop/Channel Studio/Videos` on his Mac when it is connected |
| How it was done before 28 December 2026 | `history/`, `library/flat/`, videos 1 to 7. Never use it for a new film |

## Words we use
**Wave** = a title sentence that is breaking out on several channels right now. **Blank** = the part of that sentence we fill in ourselves. **Guard** = the program that looks at every frame for impossible movement. **Rough film** = the whole film with the free voice, with a plain card where a picture is not drawn yet. **Free voice** = Kokoro on this machine, costs nothing. **Pass** = the team's scores of 9 or more. **Closing frame** = the last 2.5 seconds, "SUBSCRIBE FOR MORE".
