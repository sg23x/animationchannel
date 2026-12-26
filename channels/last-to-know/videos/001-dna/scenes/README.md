# Building the shots of video 1
`script.json` has every line (`say` is heard, `see` is the picture). `timeline.json` has each shot's length and word times: `said(id,'crow')` gives the second a word is spoken, counted from the start of the shot. Time what changes on screen to it.
- One `shot(id, fn, opts)` per line. Export nothing. Import from `/library/stage.js`.
- Something moves in every shot from first to last frame: a slow camera push or drift, plus breath, steam, dust, light, a hand, a message. Ease everything. Nothing slides or pops without a cause.
- Vary size and side from shot to shot: look at the shots before and after yours in the script, also those of the other artists. No two neighbours with the same framing.
- Sets are shared between shots: set every handle (lights, doors, cars, cards) at the start of every shot.
- Readable on a phone: the one thing that matters is big, bright and in the middle two thirds. No important detail in the outer 80 px.
- "You" never show a face. From shot 92 on "you" wear Dad's blue cap. Dan has none after that. Eleanor's face is hidden until 102. Eleanor's gloves are gray.
- Story time is Saturday evening: clocks near ten to nine. Shots 10 and 12 are memories by day.
- No blood, no weapons. Red syrup must look like strawberry syrup.
- `{fi, fo}`: soft fade in on 1 (.5) and 99 (.6), fade out on 17, 33, 52, 73 (.3) and 98 (.5). All other cuts are hard.
- Under 0.6 s a frame. Cache still layers with your own `once(key, …)`.
- Test: `w=640 c=3 python3 library/render.py stills /tmp/NAME.jpg 001-dna 5@.1 5@.5 5@.95` then look at the picture. Check every shot at its start, middle and end. Fix what is weak, then check again.
