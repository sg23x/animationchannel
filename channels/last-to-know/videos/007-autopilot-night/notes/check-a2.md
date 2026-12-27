# Checker A, second look, first half: s1a to s51c (28 December 2026, 4:33 to 4:45)
Looked at: /tmp/sheets2/sheet01 to sheet23, all of them (8 pictures a second), about 150 stills in large, strips of the repaired places. The guard I did not run, it writes a file.
**Score: 7 of 10. Not a pass yet: four causes of A, four of B.** All other A and B faults of the first look are gone.

## A
1. **s2, s6b, s8a, s8b, s22b, s23, s26a, s30a, s32, s37a, s37b, s38b, s51c (and s52c, s64a, s64b in the other half): Ben behind the hand is drawn in two versions.** With legs, or with the seat cutting through his lap; in s6b and s32 he is there or he is not there at all. It depends on which shot was drawn before. Seen in the sheet: s8a at 0.90 without legs, at 0.946 with legs. The cloud draws with two processes, one from the front and one from the back, so the version can change in the middle of a shot. The guard and a clean sheet do not prove the opposite.
   Cause: `sit()` asks `nearA`, and that reads `camA`, the camera of the LAST shot. `room()` in `a.js` never sets it before the background is drawn and kept.
   Repair: in `room()`, inside the drawing function, first set `camA` to the camera of the background (for example `mv(K,K,0,1)` with K = the camera that `dent` gets). Not tried out by me. Test: `render.py stills` with `s7b@.5 s8a@.5 s32@.02` and again with `s8a@.5 s32@.02` alone, both must look the same.
2. **s9: Leo has three arms.** The new straight sleeve starts at his chin, ends open in the air (0.65 to the end), and his own arm still lies on his belly. Repair: own arm off (`k:'none'` and no arm drawn), the sleeve starts at his shoulder, drawn before the head; after the bite the hand goes down.
3. **s17b (s57c, same drawing): both hands float.** A gap between hand and sleeve, no wrist. Repair: sleeves about 90 px further in and 60 px up, until the cuff lies over the heel of the hand.
4. **s49, from 0.6 to the end: the key floats.** It stands level in the air beside his fist, only a loose string leads to it. Before, the cork stands beside your fist in the same way. Repair: after the handover turn `corkKey` so that the key hangs down on its string under his fist; before it, your fingers on the cork.

## B
1. **s24b, s33a: Ben is not in his chair,** he stands in front of or beside a big green box. Repair: camera half as far round, so that the back of the chair is behind his head.
2. **s26a, s32: the thumb is a loose sausage** beside the hand (the known fault of `open`). Repair: thumb root 40 px into the palm, or draw it joined as in `s95a` of video 6.
3. **s48c: white coat, empty hands,** between s48a (takes the dark coat) and s49 (dark sleeve). Repair: the dark coat of s50 here.
4. **s3: the leg rest looks like a school bag with two buckles on his lap.** Repair: two trouser legs from the knees to the shoes, shoes at the lower end, larger, tips above the edge.

## C, taste
s16b only a door that gets dark · s22b the finger lands above the button · s35a head cut by the edge · s36a the jacket hangs below the bar of the chair, not over it, and no such chair is seen in the room before · s39c four people in a line.

## Every shot
| shot | what I saw | verdict |
|---|---|---|
| s1a | Ben in the phone picture smiles, a thumb on each side holds the phone | ok |
| s1b | closer, his finger comes up and lies on his lower lip | ok |
| s2 | two hands on each other, two rings; Ben behind them with or without legs (fault 1) | A |
| s3 | room, you film him, seat stays still, no hand on your head; his leg rest reads as a school bag with two buckles | B |
| s4a | you turn round, Dr. Webb stands in the open door from the first picture, with the dish | ok |
| s5a | Dr. Webb in the door, dish and tooth, photo beside him | ok |
| s5b | Ben beams, nobody else moves | ok |
| s6a | Dr. Webb close, speaks, blinks | ok |
| s6b | phone shakes, MOM, thumb right; Ben behind the phone is there or not (fault 1) | A |
| s7a | Ben waves | ok |
| s7b | you at the phone, Ben waves, knees stay the same to the end | ok |
| s8a | Leo's photo with handlebar and wheel is good; at 0.9 of the shot Ben's legs jump in behind the phone (fault 1) | A |
| s8b | PHONE IS OFF; Ben behind it with or without legs (fault 1) | A |
| s8c | Ben, finger at his lip, smiles | ok |
| s9 | hand reaches the plate, potato goes with it; but the arm is a third one and grows out of his chin | A |
| s10a | both at the front door, seen from the dark kitchen | ok |
| s10b | closer, they look at each other | ok |
| s11 | Ben speaks, serious | ok |
| s12 | Leo promises, eyes and head go over softly, no jump | ok |
| s13a | Leo on his bicycle, you wave, rain | ok |
| s13b | finger presses the bell twice | ok |
| s14a | Leo speaks | ok |
| s14b | he rides off, legs turn, nothing in front of the bicycle any more | ok |
| s15a | your hand on the curtain, dark street, lamp | ok |
| s15b | Leo, a small dark shape, rides through the light, two rings start at his bell | ok |
| s16a | Ben in his brown jacket walks to the front door, real steps | ok |
| s16b | the shut door, it gets darker | ok |
| s17a | through the gap: Ben at the sink from behind | ok |
| s17b | fingers now under the water, but both hands hang in the air beside the sleeves | A |
| s18 | your fingers on the blanket, the dark man stands still in the gap, whole head | ok |
| s19a | brown river, the tree swims by, no patch, no drops on the sill | ok |
| s19b | Dr. Webb at the window | ok |
| s20 | clock, ten, second hand ticks | ok |
| s21a | phone with Leo's photo, handlebar and wheel, Dr. Webb looks at it | ok |
| s21b | his hand on your shoulder | ok |
| s21c | the door falls shut behind him | ok |
| s22a | Ben smiles upward | ok |
| s22b | mask lies there from the start, finger presses, REC; Ben behind it with or without legs (fault 1) | A |
| s23 | your hand takes the mask, no pop; Ben behind it with or without legs (fault 1) | A |
| s24a | you tie the mask, both hands stay at the strings until the cut | ok |
| s24b | new angle, no hop to s25 any more; but Ben stands in front of a big green box, not in his chair | B |
| s25 | Ben giggles, clearly larger than the shot before | ok |
| s26a | hand the right way round now, its thumb lies loose beside it (B); Ben behind it with or without legs (fault 1) | A |
| s26b | his smile goes away slowly | ok |
| s27 | Ben close, sad | ok |
| s28 | from behind you, Ben in the chair, nothing jumps | ok |
| s29a | Ben looks down | ok |
| s29b | dark back, bicycle, nobody to recognize | ok |
| s30a | your hand on the arm of the chair, four fingers, good; Ben behind it with or without legs (fault 1) | A |
| s30b | Ben smiles back | ok |
| s31a | his eyes stop at you | ok |
| s31b | his eyes, very close | ok |
| s32 | hand covers the ring, good; thumb is a loose piece (B); the whole Ben behind it is there or not (fault 1) | A |
| s33a | he speaks, shuts his eyes; he sits beside his chair, the green box is to his right | B |
| s33b | river with sheds through the window, no drops on the sill | ok |
| s34 | row of sheds at night, 7 and 8 whole and readable | ok |
| s35a | dark back lifts a person, head left, legs right, nobody to recognize | ok |
| s35b | Ben sleeps and smiles | ok |
| s36a | jacket over a chair, your hand goes into the pocket | ok |
| s36b | your hand comes out with the key, cork on its string | ok |
| s37a | key and cork, string tied, good; Ben behind it with or without legs (fault 1) | A |
| s37b | closer, 7 clear; Ben and the seat behind it in two versions (fault 1) | A |
| s38a | Ben sleeps | ok |
| s38b | your hand takes the phone, red goes out, Ben asleep on it too; Ben behind it with or without legs (fault 1) | A |
| s39a | you at the corridor window, phone at the ear | ok |
| s39b | EMERGENCY, BUSY, ALL LINES BUSY, all words free | ok |
| s39c | four people without faces, sandbags, two phones | ok |
| s40 | Dr. Webb comes with the glass, real steps | ok |
| s41a | Dr. Webb speaks, blinks | ok |
| s41b | over your shoulder, he holds the glass | ok |
| s42a | Ben sleeps, seen through the door, knees and seat stay still | ok |
| s42b | Dr. Webb waits, blinks | ok |
| s43a | closed right hand, cork with the 7 | ok |
| s43b | he listens, looks up | ok |
| s44a | clearly larger, "No", head stays still | ok |
| s44b | Ben carries the spider in the glass, real steps | ok |
| s45 | your open right hand comes up, the key lies on the fingers from the first picture | ok |
| s46a | he reads the number | ok |
| s46b | the sheds far away, no drops on the sill | ok |
| s47 | you walk off, he holds his arm out, the glass is in his other hand | ok |
| s48a | he takes a coat with collar and sleeves from the hook, it goes down with his hand | ok |
| s48b | barrier, ROAD CLOSED, water behind it | ok |
| s48c | over your shoulder, he holds his hand up; the dark coat he just took is gone, one shot later he wears it | B |
| s49 | key from your hand into his, dark sleeve good; then the key stands level in the air beside his fist | A |
| s50 | he nods, dark coat | ok |
| s50b | he walks away in the dark coat, real steps | ok |
| s50c | his car drives off in its lane, no drops on the sill | ok |
| s51a | you at the window, phone at the ear | ok |
| s51b | Ben sleeps, seen through the door, nothing jumps | ok |
| s51c | your hand lets go of his, good; Ben behind them with or without legs (fault 1) | A |
