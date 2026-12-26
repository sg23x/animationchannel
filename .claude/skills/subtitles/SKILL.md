---
name: subtitles
description: Subtitle rules for long videos, Shorts and Reels. Use after the voice is recorded.
---

# Subtitles (3 min)
- Every spoken line, on every video.
- **Line breaks:** break near the middle, best after a full stop or comma. Keep names together, never leave one word alone. `sound.py` does this.
- **Long videos:** in the lower black bar, League Gothic 58 px, capitals, cream `#F4E9D2`, centered, words fade in as they are spoken, one line, at most 46 characters. One key word per scene may be red `#EE3B32`.
- **Name tag (24 December 2026):** when a person talks, a round portrait with the name under it stands at the left edge, half in the picture, half in the lower bar (at 1920 px: center 192/885, radius 105). It is there 0.12 s before the first word, its ring moves with the voice, and it leaves when the person is done. The line is in the person's color and a little bigger (66 px). The narrator has no tag and stays cream. Same color for one person in the whole video, at most four colors. Somebody we have not seen yet is a black outline and gets his face when he walks in.
- Red is a person's color if somebody has it: then no red key words in that video.
- **Shorts and Reels:** 2-4 words at a time in the middle third, 110 px, the spoken word in gold, clear of the app's buttons (keep 380 px free at the bottom, 160 px on the right).
- Also save an `.srt` file (`python3 library/tools/srt.py VIDEO`, for videos 1 and 2 `library/sound.py srt`) and upload it to YouTube.
- Times come from the recorded voice, never from guessing.

## Boxes: a word nobody may read yet (video 4, 27 December 2026)
One empty box for each letter, with the label SECRET WORD, like a password. While the word is said, muffled, a star comes into each box. Later the same boxes with stars turn into the letters. Dots alone were not understood.
`sound.json`, list `dots`: `{"line": start of the line that follows, "d": seconds before it when the word begins, "len": seconds the word takes, "pre": seconds the empty boxes stand there before, "hold": seconds the full boxes stay, "n": letters, "who": "YOU", "say": start of the line with the word, "fx": "mouth"}`. `say` plays that line's own recording so muffled that it cannot be understood (test it: the recognizer must not hear the word). Without `say` the boxes stand there full of stars. The line with the word itself gets `"spell":1` in `script.json`: each star turns into its letter while the word is said. With final voices `cut.py final` does the same with the new recording. `srt.py` leaves the boxes out. **To do before the short version: `library/shorts.py` and `tall.js` do not know the boxes yet.**
