# Step 7b: the finished film (50 min, 0 credits)
**In:** the final voice is cut in (`cut.py VIDEO final`), guard 0 faults. **Out:** one finished film and its text.
**Only the long film, ever** (owner, 28 December 2026, 7:17 pm: "we will only focus on long form from now on. no shorts and no reels. ever"). No Reel, no teaser, no tall version. How they were made until then: `history/11_FINAL_FILM_AND_SHORTS_until_28_December.md`.

**60 pictures a second, always** (owner, 29 December 2026). When the rough film was already drawn in 60 with the real voice and he said yes without a change, it IS the finished film: only the checks below, no second drawing.
Draw it again into a **new** folder with `audio/mix.m4a` of the final voice (`09_FILM_AND_CHECK.md`, 32 min). Then:
- `python3 library/toon/hear.py VIDEO FILM.mp4 lines` hears every line in the finished file, with music. It names more than there is: words of the line before or after at the edges and numbers written as digits do not count. A fault is a word missing or changed in the middle of a line, or the first or last word cut.
- `motion.py` for every picture that is new or has another length, the same two checkers. Repair, delete those pieces, draw again.
- `python3 library/tools/srt.py VIDEO` writes `subtitles.srt`. It goes up with the film: **no words are burned into the picture** (his decision for us, 28 December 2026: they disturb under a Spanish or Hindi voice, the big channels have none).
- Sound about -15.5 LUFS, peak under -1 dB, voice clear over music. Nobody of us can hear it with ears: say so once.

## The text and the phone copy
`publish.md` (form in `handbook/forms/`). A phone copy of the film: 1280 wide, `-crf 27`, for the chat. The big file into `Desktop/Channel Studio/Videos` on his Mac when it is connected (one try, then without it).
`step.py VIDEO done final MIN TOKENS`.
