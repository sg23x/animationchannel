---
name: subtitles
description: Subtitle rules for long videos, Shorts and Reels. Use after the voice is recorded.
---

# Subtitles (3 min)
- Every spoken line, on every video.
- **Line breaks:** break near the middle, best after a full stop or comma. Keep names together, never leave one word alone. `sound.py` does this.
- **Long videos:** in the lower black bar, League Gothic 58 px, capitals, cream `#F4E9D2`, centered, words fade in as they are spoken, one line, at most 46 characters. One key word per scene may be red `#EE3B32`. Quoted speech is gold `#FFD27A`.
- **Shorts and Reels:** 2-4 words at a time in the middle third, 110 px, the spoken word in gold, clear of the app's buttons (keep 380 px free at the bottom, 160 px on the right).
- Also save an `.srt` file (`python3 library/sound.py srt VIDEO`) and upload it to YouTube.
- Times come from the recorded voice, never from guessing.
