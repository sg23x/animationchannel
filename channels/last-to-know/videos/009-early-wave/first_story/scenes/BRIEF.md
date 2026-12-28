# How to draw the final pictures of ltk-009 (for everybody who draws)
**The story in three lines.** "You" (9, green hoodie) are scared of Friday's jump from the tower and find a suitcase that holds the sky over your town: you make bad weather so that nobody has to jump. Dad, the TV weatherman, is suddenly wrong and a goat gets his job; at night you catch the one who always brings back the sun: it is Dad, he wanted good weather for your jump, and he has hidden all thunder for five years because you were scared of it. On Friday the goat pulls the thread, everything comes out, you both let it thunder, and then you jump.

**What the owner said after the rough film: "i feel i am confused as a viewer". The words stay exactly as they are. So the PICTURES must make it clear.** That is your most important job:
1. **Who is talking is seen.** In every line with spoken words (`script.json`) the speaker's face is in the picture, big, mouth moves (`talk:voice(S)`), everybody else has the mouth shut and looks at him. Never the mouth of somebody who does not speak, and no mouth moves while the narrator tells.
2. **What the word names is in the picture on that word,** big, in the middle, nothing next to it that is more interesting.
3. **Day and night are clear at first sight.** The first picture of each day shows the place wide enough to know where we are.
4. **Cause, then effect:** hand in the suitcase, then the same thing outside at the same place in the picture.

## Your job
The rough pictures stand in your part file already, they pass the guard, most of them are a good base. Go through your part in the order of `shots.md` (what is seen) with `script.json` next to it (what is said). **Make each picture better than it is:** the right thing seen, faces that change on the word, hands that really touch and hold, something small that lives in every picture (a slow camera alone is no picture), light, richer things. Leave what is already good, rewrite what is weak. The list of your part at the end is a MUST.
Read before you start: `handbook/08_DRAWING.md` (all of it), `handbook/16_KNOWN_FAULTS.md`, this file, your part file, `kit.js` from "shared by all parts" and "for the final drawing" on.
**Change only your own part file.** Not `kit.js`, `shots.md`, `script.json`, the library, other parts. Something missing in the kit: write it on top of your own file. Scratch files `/tmp/<your letter>_*.jpg`.

## Same in every part (never change it)
- **You:** `Y(S,x,y,{…})`: green hoodie, blue jeans, red shoes. At the pool, on the raft, in the changing room and in the side pool the kit puts you into green swim shirt, blue trunks, bare feet by itself. Little you, four years old: yellow (`as:'you4'`), only lines 90 to 94.
- **Dad:** bald on top, brown hair at the sides, brown mustache. On TV and outside: orange jacket, blue tie (`D`). At home by day: light blue shirt (`DN`). **At night, lines 75 to 107: blue pajamas (`DP`).** Red oven gloves only when he or you hold the little sun or a storm (`SUNM`, `MITT`).
- **Goat:** blue tie on TV, red band with bell in the kitchen from line 72 on, orange jacket only on the last Monday (151 to 155). It never blinks, always chews; it stops chewing only in 111c.
- **The crooked rainbow** (`bow:1`) is in EVERY outside picture from 33c to 116, always the same. After the storm it is gone. On Saturday a real one, very light (`even:1`).
- **Flood** (`flood:1`) from line 56/57 to 103b. People stand on the raft, in tubs, on roofs, never at a dry pool.
- **Suitcase:** pocket sewn with six stitches; it bulges (`bulge`) from 39 on; from 107 on a loose thread (`thread:1`); in 116/117 the seam bursts (`rip:0..1`, then `torn:1`), after that it is torn and empty.
- **The tower is seen only from your view** (ladder up into the clouds, feet on the board) until 145. It is small, that is the joke: never show it before.
- The counter top left (to x 520, y 130 on the screen) and nothing else important there.
- Friday at the pool (112 to 117): `pool(S,{party:1,bow:1})` = the whole town, flags.
- No words on the screen except on things. No new writing.

## New in the kit
`SIDEPOOL` `TOWERS` (the tower from the side, board over the water; stand on it `Y(S,760,986,{up:392,on:'tower'})`, x 480 to 880) `INWATER(S,1120,940,y=>Y(S,1120,y,{mood:'laugh',noSh:1,ok:'in the water'}))` `SPLASH(S,1120,940,l-.05)` · `ROOF(S)` with `D(S,960,985,{pose:'sit',seat:398,feetUp:250})` · `SILL(S,{s:1,rain:1,wet:.8})` your window sill at night with the tiny cloud (s = its size, 0 = gone) · `THIEF(S)` your drawing · `SUNLIGHT(S,x,y)` AFTER the people: warm light of the little sun in the dark room (x,y = the sun) · `BLUELIGHT(S,x,y,k)` · `mapP(c,{bite:1})` the map in a hand, `cornerP(c)` the bitten corner · `CO(S,x,y,{blow:1})` + `BLOW(S,x,y)` the coach blows his whistle · `CASE(…,{rip:.5})` · `pool(S,{party:1})` · the studio has a weather map now. Cards: `CARD(…)`; make them big (scale 1.3 to 1.6 with `K.holds(…,c=>{c.scale(1.4,1.4);cardP(c,'sun')})`).
Look at all of them once: `python3 library/toon/film.py ltk-999 sheet /tmp/X_kit.jpg u=.5 w=640 c=3`.

## THE HARD RULE (the owner: "These kinds of mistakes can never happen. At any cost.")
Nobody and nothing goes through a thing, a wall or a person, glides, floats, walks on the spot, jumps or pops up. People move only with `walk` or `hop`. Who comes or goes in the middle of a picture comes from outside the picture. Things move with a reason and with a soft start. Hands change with `arms`. No thumb or finger alone straight up in a fist. A thing in a hand never lies in front of a face.

## Check, again and again (from the root of the repo)
- 6 to 8 pictures, then `python3 library/tools/guard.py ltk-009 12a 12b …` until 0 faults.
- `python3 library/toon/film.py ltk-009 sheet /tmp/a_1.jpg 12a 12b … w=640 c=3` and **LOOK at it with Read.** A strip of everything that moves: `… strip /tmp/a_2.jpg 12a n=12 w=320`.
- Two in a row from the same place: the second at least 1.25 times closer or from another side. Never three times the same size.
- Look for: face covered, somebody cut off, hands that hold nothing, somebody standing in a thing, tiny people, joke not readable in one second.
- Save after every group. No web, no questions. You have about 45 minutes. Report at the end in at most 12 lines: what you changed, which pictures you looked at as strips, what is still weak.

# MUST list, part a (lines 1 to 35), letter a
The first 30 seconds decide everything: 20 pictures, each must be understood in half a second.
- 1a: his thumbnail: hand as big as a church with a green sleeve GRABS the cloud: fingers close, cloud is squeezed out of shape. 1b: you in bed under the blue blanket, laughing, holding the same gray cloud, tiny: the same hand, the same sleeve.
- 1c/1d: the goat stands exactly where Dad stands in 2a (same place in the picture, same frame LIVE), so that everybody understands "instead of him". 1d very close, chews, stares, on the last third the mouth opens (the sound "meh" is there at 0.72 s).
- 2a to 6b: 2b big card with the sun. 4a he smiles with shut eyes, the hand with the cloud comes down behind his back. 4b the squeeze is seen: hand closes, cloud gets thin, water hits his head, splashes to both sides, hair flat. From here to 13a he is WET: drops on face and jacket, wet card. 6a six people, each another shocked face, they look at HIM. 6b only he looks up, a green sleeve disappears upwards.
- 7a: match cut to 6b/4b: your small wet hand in the same position with the same cloud. Your face: oops.
- 8a you pull the suitcase out from under the bed (your hands on it), light through the crack. 8c from above: the town with your two hands at the edges of the open suitcase, tiny sun, clouds, a tiny bird, all moving a little.
- 10a Dad on TV drips, still smiles; 10b you next to the TV, you look from him to us.
- 11a the flooded town: a bathtub with the mailman drifts by. 11b Dad and goat face to face, same tie, both chew. 12a you at the window, look far away.
- 13a Dad, wet, "4 DAYS". 14a/14b ladder into the clouds, a cloud passes. 15a the bird flies BELOW you. 15b toes curl over the edge.
- 16 to 17: scared is seen: knees, sweat, big eyes; then the slow grin at the cloud.
- 18a coach marches with whistle. 18b your finger pushes the cloud over the map to the RIGHT, in 19a the cloud comes over the coach at the same side: cause and effect. 19a he walks left, the cloud follows exactly over him and rains ON him. 19c the cloud waits beside the tree like a dog, one drop.
- 21b he turns a sign from CLOSED to OPEN. 22 he points up, all heads go up. 23a flat face in the line. 24a/24b Nina: thumb is fine only as part of an open cheerful hand; she slips off the END of the board.
- 25b knees knock like drum sticks. 26a/26b/27a: you walk away very straight, Nina looks after you.
- 29a the spoon in your hand stirs the cloud, 29b the tornado at the same place, coach reaches for his hat, 29c the dog gets it. 33a to 33d: crayon draws the rainbow with your hand, one end lower; then the same crooked one outside; then the eraser does nothing.
- 34a: the hoodie hangs on a chair, evening light, dry; ONE sleeve drips into a small puddle: this is a clue for the end, a third of the picture wide. 35a three fat gray clouds are parked over the pool by your hand.

# MUST list, part b (lines 36 to 74), letter b
- 36a "3 DAYS", 36b sun over the town through your window. 37a the three clouds hang empty like socks on a line, last drops.
- 38 to 39: Nina in your room, blue light of the suitcase on both faces, her eyes shine on CHOCOLATE; the pocket growls (bulges, seam trembles), both jump back.
- 40a/40b: 1,826 DAYS RIGHT falls to 0 (the number really changes), his face. 41a hooves only; 41b the goat whole, name once; 41c it chews his microphone cable, he looks at it.
- 42a the card with the snowflake is BIG (half the picture), disappears slowly in the goat's mouth. 42b the lady laughs at it. 42c/43a/43b Nina puts the little sad cloud into the freezer: her hand, the door, peas and ice cream left and right.
- 44a your hand puts the white cloud back over the pool on the map; 45a the whole town is white: joke is "only over the pool". 45c one green pea on the tongue or nose.
- 46a the lady points at the proud goat. 46b two scientists nod.
- 48a Dad opens his front door, next to him the goat with a tiny suitcase of its own. 48b hooves on kitchen tiles. 49a/49b the green thread from YOUR hoodie to its mouth: show you with it in 49a, spaghetti in 49b.
- 50a to 54c night: dark blue, moonlight. 50c the seam, somebody sewed it. 51a ladder, 51b you under the blanket at the thunder rumble. 52 Dad in the door frame of your room (night, DN with slippers), friendly, a bit too quick. 53a the house stands alone on a hill: NO neighbors, really empty around it. 54: a shadow of a person with a bun-less round head (Dad's shape, but not to be recognized), wooden slippers seen for half a second, stops next to your bed, you pretend to sleep.
- 55a "2 DAYS". 55b/55c the map with the bitten corner, tooth marks. 56a the sun hangs too low over the map, 56b the snowman melts. 57a your window: water everywhere.
- 58a coach rows past. 58b children in tubs. 59/60: feet, board, water one centimeter below, plop. 61a Nina, arms crossed, on the raft.
- 62a/62b long table with food on the raft, the whole town eats. 63a the lady with microphone; 63b she tears the poster BIG JUMP. 64 you cheer and clap alone, then all.
- 65a/65b/65c: "our weatherman against the GOAT": both seen, big. 66a the chair with JOB. 66b she asks for the cards. 67a your hands stop in the air.
- 68a/68c: `ROOF`: Dad alone on a roof in the flood, sad, holds up a big wet card with the sun. This picture must make everybody sorry for him: quiet, far, then close. 69a the goat eats the LIGHTNING card, big, on the raft and not in the studio. 70a all laugh, 70b you do not.
- 70c/71a/71b: `THIEF`: you draw it at your desk. 72a you tie the bell to the goat (both your hands at the band). 72b you wait in the dark. 73a/73b/73c somebody comes: shadow on the wall, the door opens, hands pull out the suitcase, red glove seen for a moment. 74a/74b: the bell rings in the kitchen: goat there, so it is NOT the goat: your eyes.

# MUST list, part c (lines 75 to 111), letter c
**This is the heart of the film and the longest talk: 4:00 to 5:20 mostly in one room. It may never look the same twice.** It is NIGHT from 75 to 101: `K.bedroom(S,{night:1,…})`, the only light is the little sun (`SUNLIGHT` after the people) and the blue of the suitcase. No green daytime window anywhere before 102.
- 75a your eyes, 75b light goes on: DAD, pajamas, gloves, the sun: the biggest surprise, give it the best picture of the film. 76a from the slippers up to the gloves. 76b the sun, close, he holds it like a hot potato.
- 77a/77b you point at each other. 77c the flashback of line 4: green sleeve in the sky over wet Dad.
- 78a: five mornings: Dad puts the sun into the suitcase in the garage (`K.cellar`), 78b 1,826 DAYS RIGHT, behind it Dad with gloves.
- 79 to 82, THE FIGHT, the best joke: when Dad lifts the sun up it is DAY outside and in the room, when he lowers it NIGHT. Window big in the picture, behind it a neighbor's lit window with the mailman in his bed who sits up and lies down each time. Not faster than twice a second. 82b the suitcase under YOUR bed.
- 84a "And the goat?" you hold the bitten map (`mapP`). 85a the kitchen: it chews the corner (`cornerP`), the bell rings.
- 86 to 89: the pocket: Dad's fingers open two stitches, blue-white light, small lightning like fireflies on both faces. Dad quiet, you shocked. From 84 to 101 the little sun lies on a stool or on the bed and lights the scene (say where and keep it).
- 90 to 94: five years ago: another warm dark living room, lightning in the window, little you in yellow on the sofa with Dad, the small hand around his thumb. 92a a picture falls off the wall. 94a the thumb, tender: it must look like holding a hand, never rude: Dad's hand open and lying, the small hand around the thumb. 94c Dad on a hill in the rain catches a black cloud with gloves.
- 95/96: "I don't even remember that." "I do.": two very quiet close faces, one after the other, different backgrounds. 97a both on the edge of the bed, side by side, seen from the front, a little space between them. 97c GRRR. 97d he sews it shut, needle and thread, hands on the case.
- 98a he shows how big: everything. 99a you between Dad and the card. 99b the goat sits in DAD'S chair in the studio, his jacket hangs over the back. 99c the tower. 100 Dad gives up his job for you: soft. 101b/101c you decide: you put on the gloves, hold the sun, look at him: big and calm, this is the choice of the film.
- 102a THURSDAY, bright day, still flooded, seen from your window. 103a you blow over the map, 103b the widest picture: the water runs out, 103c hundreds of hats. 104 the coach holds his hat, jumps for joy.
- 105 to 107: wind in your room: curtains, blanket, papers, hair, all in the same direction. 105b he points at the crooked rainbow in the window. 107a Dad pulls the wind like a cloth into the pocket and sews; at the end the curtain hangs still; a loose thread stays.
- 109a/110a `SILL`: night, one tiny cloud on your window sill, all alone, BIG in the picture; it rains itself smaller and smaller (s 1 to 0), the puddle grows. 110b you have seen it, fall asleep. The ending depends on this.
- 111a the pocket growls, one stitch goes. 111b/111c the goat stops chewing.

# MUST list, part d (lines 112 to 155), letter d
- 112 Friday: `pool(S,{party:1,bow:1})`, sun, whole town. 113a Dad pushes the lid with both hands, 113b he sits on it, proud card. 114b your foot on the ladder. 114c all look up at you. 115a/b/c the goat sees the thread: its eyes shine, thread very big.
- 116b it pulls, the thread runs, stitches pop one after the other (`rip`), Dad still smiles. **117a: the burst must be the biggest moment:** first the pocket very close rips open, blue light, then clouds, lightning, wind shoot out, Dad falls to the side of it, sky goes black. 117b the whole town under it. 118a coach blows (`blow`, `BLOW`), 118b everybody runs into the changing room.
- 119a little sun, 119b through the small window high up it gets worse, 119c wind: worse. 120a Dad with needle and thread. 121a `SILL` with the small cloud: you remember.
- 122 to 125: the storm outside, blue light, only you two are sharp. 123a Dad stops. 125a your hand around his thumb as in 94a (same drawing as part c: `THUMB`, now blue). 126a/b BOOM, everybody screams with open mouths, crouches. 127a Dad opens his mouth, nothing.
- 128: YOU say it, big, all look at you. 129 Dad understands. 130a dry face, 130b the piano in the sky. 131a Nina laughs, 132c the goat cloud sits down on the town, 133 all laugh, clock. 134a everybody waits. 135a one tiny cloud. 135b prrrt: all look at the goat. 135c the pocket is torn and empty.
- 136 to 143 evening, pink sky, wet floor. 136b microphone to Dad. 137a he turns his card: EMPTY on both sides. 138a you clap first, alone, 138b all. 139 he is moved. 140a contract. 141b the goat eats it. 142a coach. 143a your clapping hands stop.
- 144a a light real rainbow, soft rain. 145a the ladder from your view as always, **145b `SIDEPOOL` + `TOWERS`: the tower is SMALL, a duck beside it, Dad next to it is almost as high: the joke of the film.** 146a "That's ALL?" 147a you on the board, Dad on the far side. 147b you hold your nose (fingers on the nose, not on the eye). 147c you jump off the end of the board and fall into the water, `SPLASH` in 148a at the same place, 148c your head comes up laughing (`INWATER`), one second. 150a "Again!": you run up again, dripping.
- 149a to c: three quick memories.
- 151a the goat in the orange jacket on TV. 151b sunshine. 152a one cloud rains only on the goat. 153a you in the kitchen, **both hands deep in the pockets** (hands not seen, hoodie pocket bulges). 154a you look at Dad. 154b his sleeve, big, wet, drips. 155a "Just one": one finger (index finger pointing up next to a smiling face is fine). 155c the hand with the ORANGE sleeve goes back into the sky, the goat looks up.
