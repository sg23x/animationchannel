---
name: shorts
description: Cut a long video into a 2-3 part Shorts and Reels series. Use only when the owner asks for Shorts or Reels.
---

# Shorts and Reels (20 min, only when the owner asks)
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
6. The long video must be public before the last part goes out.
