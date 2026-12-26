---
name: shorts
description: The tall version under 3 minutes that every video gets (step 8), and the 2-3 part Shorts and Reels series, only when the owner asks.
---

# Shorts and Reels
## The version under 3 minutes (every video, owner, 26 December 2026: "3. Yes")
Nobody asks again whether to make it. First one: video 1, 2:57, `videos/001-first-emperor/shorts_full.json`.
- **One tall video, 1080x1920, at most 2:58 with the last card.** The whole way through all nine doors and the ending. No part 1, no cliffhanger. Top line: "THE FULL STORY".
- **Lines:** about 58 lines, 465 words, whole or whole sentences out of a line (`"w":[0,4]` must start and end at a full stop, `shorts.py` stops otherwise). Every door keeps its name, one thing that stops you, and one picture. Door nine and the ending get a third of the time. A word like "them" or "that" must still have its noun. A legend stays called a legend.
- **Voices are those of the long film.** No new recording, no credits. The effects of the long film come along by themselves.
- **How (45 min):** `shorts_full.json` with `lines`, `music`, `cue` (follow button at about 0:44) and **`crop`: for every scene where the tall window looks**: `cx` middle 0 to 1 (a list pans), `z` 1 = full height, .62 fits most scenes, .35 to .5 for maps and wide groups, `up` share of the extra height above, `sy` height of the words (1500 to 1560 when the scene has its own text there), `dim` where the wide drawing ends at the bottom and goes to black, `cut`/`cx2`/`z2` when the scene changes its own picture, `stop` where the scene must stop. Then `SET=shorts_full python3 library/shorts.py VIDEO plan`.
- **HARD RULE: no poor cuts, no sound cut off** (owner, 26 December 2026). What the plan does by itself, and where it says STOP:
  - A voice clip begins and ends in the real silence of the recording, never at the word times (these are up to .2 s wrong). No pause between two words = STOP, take the whole line.
  - .25 s rest between two lines, .3 when the speaker changes, .5 before a door card. Too long in the end: drop a whole line, never squeeze the rests.
  - Every picture at least 1.2 s: give its line a `pad` (.3 to .5). A change of picture lies .14 s before a voice, never in the middle of a word.
  - An effect that belongs to a picture (the gong of a door) starts with the picture, also when it lies before the voice.
  - The last card comes .35 s after the last word.
- **The check (3 min, both files; making them 8 min):** `python3 library/tools/short_check.py VIDEO sound` before anything is drawn. After the drawing `tall_join.py` runs it by itself on both files: every line is heard again and compared with its own recording, sound as long as the picture, no flash pictures, no black, no standing still. Faults: the files are named FAULTY, fix and draw again. `selftest FILE` puts 13 faults in on purpose, all must be caught; run it after every change of the tools.
- **Then your own eyes:** a sheet with two frames before and two after every cut. In video 1 a single wrong frame before a cut was found that way (the check knows it now).
- **`cut` and `stop` in `crop` come from the frames of the long film, never from a guess, and are taken again whenever its timing changes:** the window must jump on the very frame where the scene changes its own picture, and a scene must stop before its next own picture or before it goes black. Four of these were wrong in video 1.
- **Look (2 min):** `SET=shorts_full python3 library/tools/tall_look.py VIDEO OUTDIR step=.75 w=200 c=12`. Check: no cut-off words and numbers, no words over a face's eyes, no edge where the drawing ends. Too much text for the narrow picture: an own drawing in `scenes/tall.js` (example: `i15`).
- **Draw:** Render room (`tall:1`, `set:"shorts_full"`, `mbit:12`) if his Mac is connected, else `tall_cloud.py`, then `tall_join.py`.
- **Two files:** YouTube 16 Mbit, Instagram under 104,857,600 bytes. Last card: "THE LONG FILM IS ALREADY ON MY CHANNEL, SUBSCRIBE FOR MORE", on Instagram "THE LONG FILM IS ON YOUTUBE, FOLLOW FOR MORE".
- **Posting, only after his yes:** the long film first, then this one. YouTube as Private first. A Reel has no Private: it stays a draft until he says "post it". Texts and links go into `shorts_full/publish.md`.

## The series in parts (20 min, only when the owner asks)
- The same story as the long video, in 2-3 parts, each under 60 seconds, 1080x1920.
- Every part: hook in the first 2 seconds, a one-line recap from part 2 on (under 3 seconds), story, cliffhanger.
- The last part stops just before the flip and points to the full video.
- Redraw the framing for vertical: faces and hands fill the frame. Never a small wide picture with bars.
- "Part 1 of 3" small at the top.
- The parts come from `shorts` in `script.json`.

## How (since video 2, 24 December 2026)
1. **Choose the lines (8 min):** `shorts.json` in the video's folder: for every part the lines of `script.json` (whole or from word to word), where the tall window looks (`cx`), the size (`z`), sounds, music. Copy `examples/night-guard/shorts.json`. Voices are reused: no ElevenLabs credits.
2. `python3 library/shorts.py VIDEO plan` makes times, words and sound.
3. **Rough parts first (3 min):** `python3 library/shorts.py VIDEO rough FILM OUT` cuts them out of the finished film. A little soft, pages with much text do not fit yet. He says yes to them before anything is drawn sharp.
4. A part ends on a question: 1 = somebody is gone, 2 = a question he asks you, 3 = the sentence just before the flip. Recap = the last words of the part before, plus one short line at the top.
5. His face is in the picture: only the name, no round portrait (it covers the mouth).
6. **Last card in every part (owner, 24 December 2026): the other parts are already up, and subscribe or follow.** Text only, no voice, 3 seconds. YouTube and Instagram get their own card (`end` in `shorts.json`): "PART 2 IS ALREADY ON MY CHANNEL. SUBSCRIBE FOR MORE" and "... ON MY PROFILE. FOLLOW FOR MORE". Last part: "THE FULL STORY IS ALREADY ON MY CHANNEL", on Instagram "THE FULL STORY IS ON YOUTUBE". Top line all the time: "PART 1 OF 3 · ALL PARTS OUT NOW".
7. **Order of posting (owner, 24 December 2026): 1, 2, then 3**, on Instagram and YouTube. The long video is public first, all parts within a few minutes of each other, so that "already on my channel" becomes true at once. So all parts must be uploaded as Private before the first one goes public: plan for the limit of 3 uploads a day and 5 vidIQ credits for each change.
8. **Draw sharp (15 min):** `library/tall.js` shows the same scenes through a tall window, in full sharpness. `z` under 1 shows more of the room, `up` moves it, `sy` puts the words lower when they cover something. Scenes with much text get their own tall drawing in `scenes/tall.js`. Look with `python3 library/tools/tall_look.py VIDEO OUTDIR step=1` (75 seconds for all parts), fix, look again.
9. **Render on his Mac, one click for all parts:** files with `room.py`, then a job `jobs/shorts-1` `{status:"queued", video:"002-night-guard", tall:1, mbit:12, file:"Shorts silent.mp4"}`. Then `python3 library/tools/tall_join.py VIDEO FILM OUTDIR` makes six files with sound (YouTube and Instagram for every part).
10. **Upload files:** at most 16 Mbit (`-crf 20 -maxrate 16M`, 100 to 115 MB a part): Instagram takes no files over 100 MB (104,857,600 bytes), so use 12 Mbit there. A phone copy with 720x1280 for him. vidIQ takes 3 YouTube uploads a day, so three parts and the long video need two days.
