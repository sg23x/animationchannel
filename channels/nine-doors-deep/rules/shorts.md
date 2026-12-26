# Shorts of Nine Doors Deep: only for this channel
The shared part is the skill `shorts`: way of cutting, number of lines, shortest picture and hook are the same in both channels.
- The whole way through all nine doors and the ending. Every door keeps its name, one thing that stops you, and one picture. Door nine and the ending get a third of the time.
- A word like "them" or "that" must still have its noun. A legend stays called a legend. .5 s rest before a door card.
- **The check (3 min, both files; making them 8 min):** `python3 library/tools/short_check.py VIDEO sound` before anything is drawn. After the drawing `tall_join.py` runs it by itself on both files: every line is heard again and compared with its own recording, sound as long as the picture, no flash pictures, no black, no standing still. Faults: the files are named FAULTY, fix and draw again. `selftest FILE` puts 13 faults in on purpose, all must be caught; run it after every change of the tools.

## How video 1 was cut (only to change video 1)
From video 2 on: `library/short_full.py`, as in the skill. Video 1 has its own plan for `shorts.py` (`"w":[0,4]` must start and end at a full stop, it stops otherwise):
Nobody asks again whether to make it. First one: video 1, 2:57, `channels/nine-doors-deep/videos/001-first-emperor/shorts_full.json`.
- **Voices are those of the long film.** No new recording, no credits. The effects of the long film come along by themselves.
- **How (45 min):** `shorts_full.json` with `lines`, `music`, `cue` (follow button at about 0:44) and **`crop`: for every scene where the tall window looks**: `cx` middle 0 to 1 (a list pans), `z` 1 = full height, .62 fits most scenes, .35 to .5 for maps and wide groups, `up` share of the extra height above, `sy` height of the words (1500 to 1560 when the scene has its own text there), `dim` where the wide drawing ends at the bottom and goes to black, `cut`/`cx2`/`z2` when the scene changes its own picture, `stop` where the scene must stop. Then `SET=shorts_full python3 library/shorts.py VIDEO plan`.
  - .25 s rest between two lines, .3 when the speaker changes, .5 before a door card. Too long in the end: drop a whole line, never squeeze the rests.
  - Every picture at least 1.2 s in video 1: give its line a `pad` (.3 to .5). A change of picture lies .14 s before a voice, never in the middle of a word.
- **`cut` and `stop` in `crop` come from the frames of the long film, never from a guess, and are taken again whenever its timing changes:** the window must jump on the very frame where the scene changes its own picture, and a scene must stop before its next own picture or before it goes black. Four of these were wrong in video 1.
- **Look (2 min):** `SET=shorts_full python3 library/tools/tall_look.py VIDEO OUTDIR step=.75 w=200 c=12`. Check: no cut-off words and numbers, no words over a face's eyes, no edge where the drawing ends. Too much text for the narrow picture: an own drawing in `scenes/tall.js` (example: `i15`).
- **Draw:** Render room (`tall:1`, `set:"shorts_full"`, `mbit:12`) if his Mac is connected, else `tall_cloud.py`, then `tall_join.py`.
