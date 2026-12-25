---
name: shorts
description: The version under 3 minutes that every video gets (steps 5b and 8), and the 2-3 part Shorts and Reels series, only when the owner asks.
---

# Shorts and Reels

## The version under 3 minutes (every video, owner, 25 December 2026)
His rule: "whenever final approval is given from rough video or wherever, we not just create final 8-10 min video but also sub 3 min version for insta reels and yt shorts". Nobody asks again whether to make it. First one: video 2, 2:56, `videos/002-night-guard/shorts_full.json`.
- **One tall video, 1080x1920, at most 2:58 with the last card.** The whole story with the flip and the ending, no part 1, no cliffhanger. Top line: "THE FULL STORY".
- **Lines:** about 55 lines, 480 to 500 words, out of the script, whole or from word to word. The story-writer marks them in step 3 (`full` in `script.json`). Leave out second clues and ways from A to B, never who somebody is, the flip, the reason or the trap. Someone who knows nothing must understand it: the checker tells it back in three sentences.
- **Voices are those of the long film.** No new recording, no credits.
- **Step 5b (9 min):** write `shorts_full.json` (same keys as `shorts.json`), `SET=shorts_full python3 library/shorts.py VIDEO plan`, then `… rough FILM OUT` cuts it out of the finished long film. This rough version goes to the checker, then to him together with the long film (yes 4).
- **Step 8 (18 min, one more click):** after the final voices run `plan` again, the times have changed. Then draw it sharp as in points 8 and 9 below with `SET=shorts_full` and `set:"shorts_full"` in the render job. Look with `tall_look.py` before the click. Put both jobs in the Render room at once, so that he comes to the Mac only one time.
- **Follow button** once at about 0:40 (`cue`), last card: "THE LONG FILM IS ALREADY ON MY CHANNEL, SUBSCRIBE FOR MORE", on Instagram "THE LONG FILM IS ON YOUTUBE, FOLLOW FOR MORE".
- **Closing frame (every video, also every part, owner, 25 December 2026):** that last card, 1 to 3 seconds (now 3), "SUBSCRIBE FOR MORE" on YouTube, "FOLLOW FOR MORE" on Instagram. `step.py` stops without it.
- **Two files:** YouTube 16 Mbit, Instagram under 104,857,600 bytes (`-crf 21 -maxrate 4400k`).
- **Posting, only after his yes:** the long film first, then this one. YouTube as Private first. A Reel has no Private: it stays a draft until he says "post it". Title, texts and links go into `shorts_full/publish.md`.
- `step.py` stops the check, his yes and the end of step 8 when it is missing, too long, or does not fit the times of the long film any more.
- **To do with video 3, before step 5b:** since the new way of directing one line has two or more pictures. `shorts.py` still takes only the last picture of a line (`Q[i]=q`). Let it take all pictures of a line, each with its own `cx` and `z`, and look at the result as strips.

## The series in parts (20 min, only when the owner asks)
- The same story as the long video, in 2-3 parts, each under 60 seconds, 1080x1920.
- Every part: hook in the first 2 seconds, a one-line recap from part 2 on (under 3 seconds), story, cliffhanger.
- The last part stops just before the flip and points to the full video.
- Redraw the framing for vertical: faces and hands fill the frame. Never a small wide picture with bars.
- "Part 1 of 3" small at the top.
- The parts come from `shorts` in `script.json`.

## How (since video 2, 24 December 2026)
1. **Choose the lines (8 min):** `shorts.json` in the video's folder: for every part the lines of `script.json` (whole or from word to word), where the tall window looks (`cx`), the size (`z`), sounds, music. Copy `videos/002-night-guard/shorts.json`. Voices are reused: no ElevenLabs credits.
2. `python3 library/shorts.py VIDEO plan` makes times, words and sound.
3. **Rough parts first (3 min):** `python3 library/shorts.py VIDEO rough FILM OUT` cuts them out of the finished film. A little soft, pages with much text do not fit yet. He says yes to them before anything is drawn sharp.
4. A part ends on a question: 1 = somebody is gone, 2 = a question he asks you, 3 = the sentence just before the flip. Recap = the last words of the part before, plus one short line at the top.
5. His face is in the picture: only the name, no round portrait (it covers the mouth).
6. **Last card in every part (owner, 24 December 2026): the other parts are already up, and subscribe or follow.** Text only, no voice, 3 seconds. YouTube and Instagram get their own card (`end` in `shorts.json`): "PART 2 IS ALREADY ON MY CHANNEL. SUBSCRIBE FOR MORE" and "... ON MY PROFILE. FOLLOW FOR MORE". Last part: "THE FULL STORY IS ALREADY ON MY CHANNEL", on Instagram "THE FULL STORY IS ON YOUTUBE". Top line all the time: "PART 1 OF 3 · ALL PARTS OUT NOW".
7. **Order of posting (owner, 24 December 2026): 1, 2, then 3**, on Instagram and YouTube. The long video is public first, all parts within a few minutes of each other, so that "already on my channel" becomes true at once. So all parts must be uploaded as Private before the first one goes public: plan for the limit of 3 uploads a day and 5 vidIQ credits for each change.
8. **Draw sharp (15 min):** `library/tall.js` shows the same scenes through a tall window, in full sharpness. `z` under 1 shows more of the room, `up` moves it, `sy` puts the words lower when they cover something. Scenes with much text get their own tall drawing in `scenes/tall.js`. Look with `python3 library/tools/tall_look.py VIDEO OUTDIR step=1` (75 seconds for all parts), fix, look again.
9. **Render on his Mac, one click for all parts:** files with `room.py`, then a job `jobs/shorts-1` `{status:"queued", video:"002-night-guard", tall:1, mbit:12, file:"Shorts silent.mp4"}`. Then `python3 library/tools/tall_join.py VIDEO FILM OUTDIR` makes six files with sound (YouTube and Instagram for every part).
10. **Upload files:** at most 16 Mbit (`-crf 20 -maxrate 16M`, 100 to 115 MB a part): Instagram takes no files over 100 MB (104,857,600 bytes), so use 12 Mbit there. A phone copy with 720x1280 for him. vidIQ takes 3 YouTube uploads a day, so three parts and the long video need two days.
