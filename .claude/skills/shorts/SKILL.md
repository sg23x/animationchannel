---
name: shorts
description: The version under 3 minutes that every video gets (step 8b, after the final voices), and the 2-3 part Shorts and Reels series, only when the owner asks. For both channels.
---
# Shorts and Reels
**Nine Doors Deep: also read `channels/nine-doors-deep/rules/shorts.md`** (all nine doors, the automatic check).

## The version under 3 minutes (every video, owner, 25 December 2026)
His rule: "whenever final approval is given from rough video or wherever, we not just create final 8-10 min video but also sub 3 min version for insta reels and yt shorts". Nobody asks again whether to make it. First one: video 2, 2:56, `channels/last-to-know/videos/002-night-guard/shorts_full.json`.
- **One tall video, 1080x1920, at most 2:58 with the last card.** The whole story with the flip and the ending, no part 1, no cliffhanger. Top line: "THE FULL STORY".
- **Its own hook (owner, 26 December 2026: the hook must hold people "both in long form and short form").** The first line is the strongest moment of the story in at most 8 words, over within 2 seconds, big on the screen from the first frame, with something moving in the first picture. It is in `script.json` as `hook_short` and is recorded together with the final voices, once. A new turn every 15 to 20 seconds. The fresh viewer sees the first 5 seconds alone and says whether he would scroll on: "yes" or under 8 of 10 is a STOP. Skill `story`, "The hook".
- **Lines:** about 55 lines, 480 to 500 words, out of the script, whole or whole sentences out of a line. The story-writer marks them in step 3 (`full` in `script.json`). Leave out second clues and ways from A to B, never who somebody is, the flip, the reason or the trap. Someone who knows nothing must understand it: the checker tells it back in three sentences.
- **Voices are those of the long film.** No new recording, no credits.
- **When: after the final voices, never before** (owner, 25 December 2026, 18:43: "short version should come after voice is finalised"). Step 8b: the long film has its ElevenLabs voices and he has listened to it. Then cut it as below, render it sharp, check it, send it to him. It uses the voices of the long film: 0 extra credits. `… rough FILM OUT` (cut out of the finished film, a little soft) only if he wants to see it quickly.
- **Step 8 (18 min, one more click):** after the final voices cut it again, the times have changed. Then draw it sharp as in points 8 and 9 below with `SET=shorts_full` and `set:"shorts_full"` in the render job. Look with `tall_look.py` before the click. Put both jobs in the Render room at once, so that he comes to the Mac only one time.
- **Follow button** once at about 0:40 (`cue`), last card: "THE LONG FILM IS ALREADY ON MY CHANNEL, SUBSCRIBE FOR MORE", on Instagram "THE LONG FILM IS ON YOUTUBE, FOLLOW FOR MORE".
- **Related video of a Short = the long film of ANOTHER video, never of the same story** (owner, 27 December 2026, 03:26: "if you add related video, add long form of some other video, not the current because viewer already knows the story. Make it a rule"). It must be public. Take the newest other long film, or the one that fits the story best. Write title and link of it into `shorts_full/publish.md` under "Related video"; the upload tool has no field for it, he sets it in YouTube Studio, so name it in the message after the upload.
- **Closing frame (every video, also every part, owner, 25 December 2026):** that last card, 1 to 3 seconds (now 3), "SUBSCRIBE FOR MORE" on YouTube, "FOLLOW FOR MORE" on Instagram. `step.py` stops without it.
- **Two files:** YouTube 16 Mbit, Instagram under 104,857,600 bytes (`-crf 21 -maxrate 4400k`).
- **Posting, only after his yes:** the long film first, then this one. YouTube as Private first. A Reel has no Private: it stays a draft until he says "post it". Title, texts and links go into `shorts_full/publish.md`.
- `step.py` stops the check, his yes and the end of step 8 when it is missing, too long, or does not fit the times of the long film any more.
- **HARD RULE: no poor cuts, no sound cut off** (owner, 26 December 2026). Counts for the short version, the parts and the long film:
  - A voice clip begins and ends in the real silence of the recording, never at the word times (these are up to .2 s wrong). No pause between two words = STOP, take the whole line.
  - An effect that belongs to a picture (the gong of a door) starts with the picture, also when it lies before the voice.
  - The last card comes at least .35 s after the last word.
  - No picture under 0.8 s.
- **Then your own eyes:** a sheet with two frames before and two after every cut. In video 1 of Nine Doors Deep a single wrong frame before a cut was found that way.
- **Cutting it (owner, 26 December 2026, about the first one of video 3: "The 3 min version has poor cuts. Very poor. Audio also cuts off."). Since then only this way: `library/short_full.py`, never `shorts.py plan` for the full story.**
  - **What was wrong:** 24 of 69 lines were cut inside a recording with word times that come up to 0.25 s late, so first and last sounds were missing. No sound effects at all, the music changed ten times with holes between. 87 pictures, many under a second, and jumps between two pictures of the same thing.
  - **Whole sentences only.** A line is cut only in a real pause of 0.12 s or more, the tool stops otherwise. Voices keep their natural end. About 60 lines and 450 words.
  - **The sound of the long film stays:** each picture brings its effects (`sound.json`), under every part lies a quiet bed (wind, stove, hum), music pieces overlap. Never a hole.
  - **Pictures 1 to 4 s, 2.3 on average, none under 0.8 s.** Too short for its line: the picture runs a little slower, it never stands still. `show` in the plan keeps one picture over two lines.
  - **A cut goes to a clearly different picture.** Two pictures of the same thing after each other (a card, a letter): give the second window the size and place of the first (`library/tools/match_paper.py` measures the paper in both, then `cx`, `z`, `up`), so that nobody sees the cut. A hand that is there after the cut and was not before comes in from outside (own drawing in `scenes/tall.js`, loaded only by the tall page).
  - Where time or place changes: 0.2 s through black (`fi`, `fo`).
  - **Order:** `write_short_plan.py` (lines and sections) and `short_windows.json` (one window a picture), then `python3 library/short_full.py VIDEO`, `python3 library/tools/short_listen.py VIDEO` (hears every line in the finished mix), three stills of every picture, **the last and the first still at every cut**, guard, draw (`tall_cloud.py` with `SET=shorts_full`, 7 min), join, listen again on the finished file, a fresh viewer who judges the cuts.
  - **What the fresh viewer found although all my checks were green (26 December 2026):** a sideways jump between two pictures from the same camera (the window `cx` must end where the next one starts), an arm cut off on the table, eight seconds with almost no background (under -45 dB counts as silence on a phone: `ffmpeg` level every 0.1 s, nothing under -45 before the last card), the same note twice in slightly different size (now: a very close picture of the handwriting in between), a poster that grew while its door stood still (move the window, never the thing), words that stayed one picture into the next scene. **So: always a fresh viewer on the finished film before it goes up, and never publish on green checks alone.**
  - A repair costs little: copy the pieces that did not change into a new folder (hard links), `tall_cloud.py` draws only the missing ones (554 pictures in 1.5 min).
  - The rooms go on above and below the wide picture, so `z` .4 to .7 works. Words on a face: `sy` 1480 to 1580. Arms and sleeves must leave the picture at its edge: raise `up` (.6 to .8) or draw the reaching arm longer in `scenes/tall.js`.

- **Lessons of video 4 (27 December 2026, 39 min, 0 credits):**
  - **`hook_short` was forgotten when the final voices were recorded.** Put it into `voice_takes.py`. Without it: a whole sentence of a person as the first line, and what the viewer must know in gold above it for the first 3 seconds (`tops` in the plan). That lifted the hook from 7 to 8.
  - `short_full.py` knows now: the sound of a voice behind a door, in a memory, over a loudspeaker (`fx`), the boxes of a secret word, silent pictures in their own order (`pics`: [shot, second, length], None = go on), own sounds (`fx`: [name, second, level, length]), gold lines (`tops`).
  - **Viewer first, drawing second:** strips of three moments of every picture and the text of what is heard go to a fresh viewer before the first drawing (1 min, 60,000 tokens). He found the missing sentences. A second one looks at both sides of every cut in the finished file: `tall_cuts.py VIDEO FILM OUTDIR`.
  - **What he found although I had looked:** a lock left of the head, then right of it; somebody who stands in a room without coming in; front and back of the same person from the same side; the same man twice, only a third bigger; shadows of people who are cut off; a caption on the feet exactly when they jump. Repair: another shot of the same scene, a much closer or wider window, words lower or higher.
  - After a repair `tall_again.py VIDEO OLD NEW` keeps all pieces that did not change: 1,238 of 4,352 pictures drawn, 2 min.
## The series in parts (20 min, only when the owner asks)
- The same story as the long video, in 2-3 parts, each under 60 seconds, 1080x1920.
- Every part: hook in the first 2 seconds, a one-line recap from part 2 on (under 3 seconds), story, cliffhanger.
- The last part stops just before the flip and points to the full video.
- Redraw the framing for vertical: faces and hands fill the frame. Never a small wide picture with bars.
- "Part 1 of 3" small at the top.
- The parts come from `shorts` in `script.json`.

## How (since video 2, 24 December 2026)
1. **Choose the lines (8 min):** `shorts.json` in the video's folder: for every part the lines of `script.json` (whole or from word to word), where the tall window looks (`cx`), the size (`z`), sounds, music. Copy `channels/last-to-know/videos/002-night-guard/shorts.json`. Voices are reused: no ElevenLabs credits.
2. `python3 library/shorts.py VIDEO plan` makes times, words and sound.
3. **Rough parts first (3 min):** `python3 library/shorts.py VIDEO rough FILM OUT` cuts them out of the finished film. A little soft, pages with much text do not fit yet. He says yes to them before anything is drawn sharp.
4. A part ends on a question: 1 = somebody is gone, 2 = a question he asks you, 3 = the sentence just before the flip. Recap = the last words of the part before, plus one short line at the top.
5. His face is in the picture: only the name, no round portrait (it covers the mouth).
6. **Last card in every part (owner, 24 December 2026): the other parts are already up, and subscribe or follow.** Text only, no voice, 3 seconds. YouTube and Instagram get their own card (`end` in `shorts.json`): "PART 2 IS ALREADY ON MY CHANNEL. SUBSCRIBE FOR MORE" and "... ON MY PROFILE. FOLLOW FOR MORE". Last part: "THE FULL STORY IS ALREADY ON MY CHANNEL", on Instagram "THE FULL STORY IS ON YOUTUBE". Top line all the time: "PART 1 OF 3 · ALL PARTS OUT NOW".
7. **Order of posting (owner, 24 December 2026): 1, 2, then 3**, on Instagram and YouTube. The long video is public first, all parts within a few minutes of each other, so that "already on my channel" becomes true at once. So all parts must be uploaded as Private before the first one goes public: plan for the limit of 3 uploads a day and 5 vidIQ credits for each change.
8. **Draw sharp (15 min):** `library/tall.js` shows the same scenes through a tall window, in full sharpness. `z` under 1 shows more of the room, `up` moves it, `sy` puts the words lower when they cover something. Scenes with much text get their own tall drawing in `scenes/tall.js`. Look with `python3 library/tools/tall_look.py VIDEO OUTDIR step=1` (75 seconds for all parts), fix, look again.
9. **Render on his Mac, one click for all parts:** files with `room.py`, then a job `jobs/shorts-1` `{status:"queued", video:"channels/last-to-know/videos/002-night-guard", tall:1, mbit:12, file:"Shorts silent.mp4"}`. Then `python3 library/tools/tall_join.py VIDEO FILM OUTDIR` makes six files with sound (YouTube and Instagram for every part).
10. **Upload files:** at most 16 Mbit (`-crf 20 -maxrate 16M`, 100 to 115 MB a part): Instagram takes no files over 100 MB (104,857,600 bytes), so use 12 Mbit there. A phone copy with 720x1280 for him. vidIQ takes 3 YouTube uploads a day, so three parts and the long video need two days.
