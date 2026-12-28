# Step 7b: the finished long film, the Reel, the teaser (90 min, 0 credits)
**In:** the final voice is cut in (`cut.py VIDEO final`), guard 0 faults. **Out:** three finished films and their texts.

## 1. The long film
Draw it again into a **new** folder with `audio/mix.m4a` of the final voice (`09_FILM_AND_CHECK.md`, 32 min). Then:
- `python3 library/toon/hear.py VIDEO FILM.mp4 lines` hears every line in the finished file, with music. It names more than there is: words of the line before or after at the edges and numbers written as digits do not count. A fault is a word missing or changed in the middle of a line, or the first or last word cut.
- `motion.py` for every picture that is new or has another length, the same two checkers. Repair, delete those pieces, draw again.
- `python3 library/tools/srt.py VIDEO` writes `subtitles.srt`. It goes up with the film: **no words are burned into the picture** (his decision for us, 28 December 2026: they disturb under a Spanish or Hindi voice, the big channels have none).
- Sound about -15.5 LUFS, peak under -1 dB, voice clear over music. Nobody of us can hear it with ears: say so once.
While it draws, prepare the two short ones: they need only `timeline.json`, `lines.json` and the voice.

## 2. The Reel: the whole story in under 3 minutes (every film, his rule of 25 December 2026)
Tall, 1080x1920, at most 2:58 with the last card, the flip and the ending in it. **Cut out of the long film with the same voice, only after the final voice.** Instagram only, as long as the teaser test runs.
- **First write down the one line of the story:** who, what is impossible, what you want, what decides it, why. Every thread that is not needed for it goes out whole, also a good one ("slightly confusing", "everything happened so fast", 27 December 2026). About 50 to 60 lines, 370 to 500 words.
- **Its own hook:** the strongest moment in at most 8 words, over within 2 seconds, something moves in the first picture. A line of the film may stand first (`"mixed":1`). What a viewer must know comes in gold above it (`tops`).
- Something new at least every 15 seconds. Jumps in time get a gold line (ONE YEAR LATER).
- `shorts_full/plan.json` (form: `handbook/forms/reel_plan.json`): `lines` whole lines or "from-to", `view` = where the tall window looks in each picture (`cx` = x of its middle in the world, `z` size, `up`; two values follow somebody who walks: `"cx":[620,1180]`; words on paper need `z` .74 to .85; nothing given = the middle of the wide picture). Without `view` people are cut off in one picture of three: look at all of them, set `cx` for each where a face is not whole. Big words (`K.WORD`) stand at y 430 there, another place: `ty`. Example: `videos/906-starter/shorts_full/plan.json`, `hold` = a longer rest after a line, `tops`, `music`, `own` = a picture only for this version.
```
python3 library/toon/short.py VIDEO shorts_full            times and sound. It stops when a cut breaks the hard rule: change the plan, never the rule
python3 library/toon/film.py VIDEO sheet /tmp/r.jpg set=shorts_full n=40 c=8 w=200      look: faces whole, nothing important cut off at the sides
python3 library/toon/film.py VIDEO tall ~/render/VIDEO_reel ~/out/"Video N full story Instagram.mp4" VIDEO_FOLDER/shorts_full/mix.m4a set=shorts_full ig=1
python3 library/toon/hear.py VIDEO FILE.mp4 shorts_full
```
- **Then a fresh viewer on the finished file, never on green checks alone:** first 5 seconds alone ("would you scroll on?", 8 or more), then the whole: told back in three sentences, why did it happen, where was it too fast? And both sides of every cut: a sideways jump from the same camera, an arm cut off, a thing that is suddenly there, two pictures too alike (then the second one at least 1.25 times closer), words over a face or a word cut off.
- **Once at about 0:40 a small gold line FOLLOW FOR MORE** (his wish, 25 December: "Add a cue to follow also somewhere if possible"): in `tops`, `"size":56`, `"len":1.8`, where it covers no face.
- Last card: SUBSCRIBE / FOLLOW FOR MORE comes by itself. Instagram takes at most 100 MB (104,857,600 bytes).

## 3. The teaser: the YouTube Short of every film (test since 27 December 2026)
"you've revealed essentially the entire nine-minute story ... Why would someone watch the longer version after learning the ending?" So: **25 to 45 seconds with the last card, one clue, cut at the strongest question, the main mystery stays closed.**
- 8 to 13 whole lines: the impossible thing in the first 2 seconds · who you are · the proof that it seems true · one clue that makes it worse · **cut there.** Never in it: the reason, the ending, the scene that explains the clue, and no clue lying in the picture that gives it away.
- `teaser/plan.json` (form: `handbook/forms/teaser_plan.json`), `short.py VIDEO teaser`, `film.py … tall … set=teaser` → `Video N teaser YouTube.mp4`, `hear.py … teaser`.
- Last card: the open question in gold (`last`), "FULL STORY BELOW". It asks the same question as the last sentence.
- **Test with a fresh viewer who sees only the teaser:** he can say the question, he wants the answer (8 of 10), he can **not** name the solution. He guesses it: another clue or an earlier cut.
- **Related video of the teaser = the long film of the same story.** (Only a Short that tells the whole story gets the long film of another one.)

## 4. Texts and phone copies
`publish.md`, `teaser/publish.md`, `shorts_full/publish.md` (forms in `handbook/forms/`). A phone copy of each film: 1280 wide (tall 720), `-crf 27`, for the chat. Big files into `Desktop/Channel Studio/Videos` on his Mac when it is connected (one try, then without it).
`step.py VIDEO done final MIN TOKENS`.

## Only when he asks: "make shorts" (a series of 2-3 parts)
The same story in 2 or 3 parts, each under 60 seconds: hook in the first 2 seconds, a one-line recap from part 2 on, a cliffhanger at the end, the last part stops just before the flip. "PART 1 OF 3" small on top, last card "PART 2 IS ALREADY ON MY CHANNEL, SUBSCRIBE FOR MORE". All parts public on the same day in the order 1, 2, 3, the long film first. Same tools: a set folder for each part (`part1/plan.json`, …).
