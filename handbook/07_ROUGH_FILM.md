# Step 3: free voice, all pictures as a list, rough film (45 min)
**In:** the script he said yes to. **Out:** `audio/draft/`, `shots.md`, `sound.json`, `timeline.json`, `tags.json`, the rough film. **Then he watches it. His yes here is the last one before everything is finished.**
His rule: the whole film with the free voice comes before anything new is drawn. He judges the story, the order and the pace, not the acting and not the drawing.

## 1. The free voice (2 min, 0 credits)
`python3 library/toon/draft.py VIDEO am_puck 1.0` records every line of `script.json` into `audio/draft/ID.wav`, later only lines that changed. Listen by numbers: `python3 library/tools/listen.py VIDEO draft`.

## 2. The list of all pictures: `shots.md` (15 min, by the main agent, never by the artists)
One picture a line, cut on a word:
```
12a | close: Mom at the stove looks at us, finger on her lips
12b @All | kitchen, wide: Mom, the table, one bowl of cereal, morning sun
12c @word:2 | … the second time the word comes · @-0.5 | half a second before the line begins · @+0.2 | 0.2 s after its last word
```
`python3 library/toon/cut.py VIDEO draft times` makes the times and prints how long the pictures are. It stops when one is under 0.8 s and names it. What it writes, `timeline.json`: a list of `{id, t0, t1, see, lines, words:[{t,s,e}], subs, count}` in seconds of the film.
- **A new picture about every 2 to 2.6 seconds**, at most 4, none under 0.8. A film of 8:40 has about 230 to 260.
- **Every picture has one thing to see:** a face changes, a thing drops, somebody comes in, a hand takes, or somebody holds perfectly still for a reason. A camera that moves is never that thing.
- **A picture where somebody acts gets a second line right under it** (it begins with `>`, `cut.py` leaves it out): `> wants: rain on Dad · does: grips the cloud, squeezes · cue: "squeeze" · reaction: laughs · ends: hand still on the cloud · camera: locked`. A few words each. Always for the opening, every turn and the payoff: the most work goes there. Quiet pictures stay quiet. The opening joke must be clear without sound. No gag and no pose comes twice without a reason.
- **The picture tells the joke before or on the word, never after it.** What the words name is in the picture on that word.
- Change size and angle each time: very close, wide, from another side. Never three of the same size in a row, never the same place and zoom of the camera twice in 10 pictures (whether it moves does not matter). A new place or angle at least every 3 pictures.
- The camera shows things in an order: first the shadow, then the man. First the page, then the face.
- One thing at a time. The one thing that matters is big, bright and in the middle two thirds (a phone is small).
- The moment of the thumbnail stands in the first 30 seconds.
- **A picture that comes back** (the same table, the same turn of the hourglass after every game) saves work and is a joke of its own.
- Clues are seen, nobody points at them. What the words reveal at the end is not visible before.
- Write on top of the file what comes back, and which clue stands in which picture.

**Clear beats funny and short (28 December 2026, 11:52 pm: "i feel i am confused as a viewer").** Test viewers see still pictures with the words under them and can read twice; that hides confusion. Whoever really watches hears everything once. So before the rough film goes to him: who wants what, why, and what is in the way must be SAID in the first 30 seconds, in the order it happens; no more than one look into the future; every day begins with one plain sentence; nobody speaks without the words or the picture showing who; the sentence that explains the most stands alone with a pause.

**After the blind viewer of the rough film: shorten before it goes to him.** Every place he names as long or as the same joke again is cut in the words, not only drawn better (`ltk-009`: 18 seconds went out only after the owner asked).

## 3. Simple pictures and plain cards (15 min)
Fill `scenes/a.js` to `d.js` with **simple** pictures for everything we have already: one place, the people, one face, one camera (`08_DRAWING.md`, "The smallest picture"). No detail, no tricks, two minutes for five pictures. **Everything that needs a new place or a new thing stays empty:** a plain card with the sentence of `shots.md` stands there by itself. 
`python3 library/tools/guard.py VIDEO` must say 0 faults (it names the pictures that are cards).

## 4. Sound (5 min)
`sound.json`: `{"start":0.1,"tail":1.4,"sfx":[["thud","12b@word",0.05,-9]],"music":[["toon_tiptoe","1a","15a",-31]]}` = name, picture (or picture@word), seconds after it, level in dB.
- **Names of effects:** the files in `library/sounds/` without beginning and end: `toon_ding.mp3` → `"ding"`, `sfx_glass.mp3` → `"glass"`. A wrong name stops with the list of all. The best for jokes: pop ding ding2 boing thud bigthud smack snap poof swish gulp gasp squeak tick drumroll win lose sparkle camera doorbell.
- **Names of music:** four loops of our own: `"toon_tiptoe"` sneaking, `"toon_bounce"` cheerful, `"toon_clock"` tension, `"toon_heart"` warm. Levels: effects -9 (loud joke) to -20, music -30 to -33.
- **Few sounds, each with a reason** (owner, 29 December 2026, 1:50 am: "there are unnecessary sounds (like the one at 4:13)"). A sound only when you SEE the thing that makes it and it matters for the joke or the story: rain, splash, door, thunder, a crunch. No pop, whoosh or creak for a cut, a look, a step or a thing in the background. About one every 8 seconds: `ltk-009` went from 269 to 47. Test: leave it out. Does anybody miss it? If not, it stays out.
- Music: light under the years, tension under the big situation, soft at the quiet moment. **It stops for the biggest joke and before the most important line.** Never a hole without any sound for longer than 2 seconds: a quiet room hum lies under everything.
- Missing sounds are made by code: `library/toon/synth.py` (effects), `library/toon/music.py` (loops). No credits.
`python3 library/toon/cut.py VIDEO draft` mixes it into `audio/mix.m4a`.

## 5. The rough film (10 to 25 min in the background)
```
V=$(python3 library/tools/where.py VIDEO)
nohup python3 library/toon/film.py VIDEO film ~/render/VIDEO_rough ~/out/rough.mp4 $V/audio/mix.m4a cards=1 > ~/render/rough.log 2>&1 &
ls ~/render/VIDEO_rough/*.mp4 | wc -l          how many pictures are ready
ffmpeg -y -i ~/out/rough.mp4 -vf scale=1280:-2 -c:v libx264 -crf 27 -preset veryfast -c:a aac -b:a 128k ~/out/"Video N rough film.mp4"
```
**First the team** (`15_TEAM.md`): a fresh viewer who does not know the script gets a sheet with pictures in order and the text: understood, bored, gripped, too many names, a lesson? Score 7 or more, its hook 8 or more (`team.md`, `## rough`). Repair first.
**Then he gets the file,** and under it in at most 5 short lines what the cards will become. "This is the last stop before the finished film."
`step.py VIDEO done voice MIN TOKENS` before, `step.py VIDEO yes rough "his words"` after his yes. Then set the wake-ups and `autosave.sh` (`14_NIGHT_AND_LIMITS.md`) and go on without a question.
