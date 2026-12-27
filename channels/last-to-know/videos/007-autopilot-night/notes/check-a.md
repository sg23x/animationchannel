# Checker A, first half: s1a to s51c (sheets 01 to 24, all looked at, 28 December 2026, 4:12 to 4:20)
Looked at: the sheets of 4:12 (8 pictures a second), about 200 stills in large, single-frame strips of the suspicious places. At 4:19 script, timeline and scenes were being changed: what was changed after that is not checked here.
**Score for the pictures: 6 of 10. Not a pass.** Faces, rooms, light, corridor and town are good. Hands and "who is in front of what" are not.

## A, must be repaired
| shot | what is wrong | smallest repair |
|---|---|---|
| s3, s7b, s42a, s51b | Ben stands in front of the seat with his legs down, then in ONE frame the seat jumps in front of him and cuts his legs off (s3 at 0.7 s, s7b at 1.4 s, s42a at 1.45 s, s51b at 1.2 s). The order of drawing flips while the camera moves in | in `sit()`: a fixed `near` for Ben (seat always behind or always in front), not dependent on the camera; then look at s24a, s28 and all later shots with the chair |
| s9 | the potato leaves Ben's plate while Leo's hand is still a forearm away (0.96 s), sits in the hand at once, then goes into his forehead and vanishes. The empty hand stays on his forehead until the end | hand really to the plate (x about -900), potato leaves in the frame it is touched, then hand to the MOUTH (300 lower), then down |
| s17b (and s57c, same drawing) | the hands are the wrong way round: the fingertips are at the sleeves, the palms in the middle. Broken wrists in the most important clue picture | turn both hands by 180 degrees in `sinkC`: wrist at the sleeve, fingers under the water |
| s18 | the dark man slides sideways into the gap without a step, he is taller than the door, the frame cuts his head off: a black block with two bright corners | he stands there from the first frame, still, 20 percent smaller, whole head in the gap |
| s22b to s23 | same picture, same camera: the mask was not on the tray in s22b, in the first frame of s23 it lies there. It pops up | lay the mask on the tray in s22b too (and in s38b it is gone: right) |
| s24a | at 1.15 to 1.2 s the hands flip from "up" to "down" in one frame and run down over her own back | delete the lowering: the hands stay at the strings until the cut |
| s26a | your hand is the wrong way round: the fingers point back to your own elbow, the sleeve ends behind the palm | turn the hand by 180 degrees (angle + PI), fingers over Ben's fist |
| s30a | the hand has eight fingers in two rows (fist plus four extra ones) | take out the four extra `skinBox` fingers |
| s32 | "your hand covers your ring": the ring stays in full view for 3 seconds, the hand lies beside it. And the hand is turned the wrong way (fingers away from the arm, thumb up) | hand 80 to 100 px to the left and 100 up, onto the ring; fingers up-left, in line with the arm |
| s44a | at 0.7 s the head turns in one frame (eyes and head from the door to us), large in the picture | `lerp` over 0.25 s instead of `l>.7?` |
| s45 | at 0.4 s the key goes through the fingers: first behind them, one frame later in front | key in front of the fingers from the first frame |

## B, should be repaired
| shot | what is wrong | smallest repair |
|---|---|---|
| s1b, s8c | "finger on his lips": the finger points at the cheek, beside the mouth. This is the gesture of the hook and comes back in s70a | finger about 60 to 90 px to the left, tip on the lips |
| s3 | your right hand lies on the back of your own head | second hand `none` or at the phone |
| s4a | the door opens by itself, the corridor behind it is empty, one frame later Dr. Webb stands there | draw him behind the opening door from 0.6 s, hand on the handle |
| s6b | phone in the right hand, but thumb left and fingers right | the same order as in s8a |
| s8a, s8b, s21a | the photo of Leo: a handlebar hangs in front of his throat, his hands hang down, no wheel. Nobody sees a bicycle | handlebar at his hands, front wheel below (as in s13a) |
| s12 | at 1.0 s head and eyes turn in one frame | `lerp` over 0.2 s |
| s14b | a big blue box in front (car roof, cut off) covers the bicycle, nobody knows what it is, and it is blue before s57a | take it out |
| s15b | the rings come out of the street lamp: the lamp seems to ring (known fault of 902), no Leo anywhere | small dark Leo on his bicycle under the lamp, rings on both sides of him |
| s19a | under the tree a brown patch in another color with a hard edge swims along, like a raft | patch in the color of the water at that height, soft edge |
| s19a, s33b, s46b, s50c | raindrops run over the window frame and the inner sill: it rains in the room | clip the drops to the glass |
| s24b to s25 | same picture twice in a row, only head and size hop a little | s25 at least 1.25 times larger, or go on exactly where s24b ends |
| s43b to s44a | the same: size hops by a tenth | s44a at 1.1 or go on from the end of s43b |
| s34 | the number boards are cut off by the gables (6, 7, 8 only half). The number is the clue | boards 15 cm lower, in front of the gable |
| s36a, s36b | Ben's brown jacket hangs where in s3, s5a, s21c, s48a only Dr. Webb's dark coat hangs. It comes from nowhere (s53b, s65b too) | behind the jacket the back of the chair instead of the wall with the photo, or a brown jacket on the hook board in every shot of the room before |
| s36b, s37a, s37b, s45, s49 | the string ends in the air, the cork hangs on nothing, a gap between key and cork | in `corkKey`: string from the ring to a hole in the cork |
| s38b | Ben sleeps, but on the phone his eyes are open | closed eyes on the phone in this shot |
| s39b | the hand covers the Y of ALL LINES BUSY | line 60 px higher, or shorter: NO LINE FREE without the hand on it |
| s43a, s49 | the key is in your left hand, in s37 and s45 in the right one. In s43a the cork is empty, the 7 is missing | mirror s43a, put the 7 on; in s49 it is enough when s43a and s45 fit together |
| s47 | the glass of water from s41b is gone | glass in his hanging hand, or on the bench |
| s48a | the coat is a hard dark board that sinks straight down, no sleeves (fault of video 3) | shoulders, a sleeve, two folds, wavy hem; it falls over his arm |
| s50b | he took his coat, but walks away in the white coat with empty hands. In s78a he wears the dark one | the dark coat of s78a here |
| whole half | Ben from the front in the same picture 17 times in the first 130 seconds (s1a, s1b, s5b, s7a, s8c, s22a, s24b, s25, s26b, s27, s29a, s30b, s31a, s31b, s33a, s35b, s38a); Dr. Webb in front of the blue door 7 times in 40 seconds | three of them from another side: s24b over your shoulder (as s28), s33a from the side, s48c with you in the picture (as s41b) |

## C, taste
s2, s51c Ben wears the ring on the right hand, the hands lie on each other, they do not hold · s5a the tooth is as big as a thumb · s10a, s10b "heads together": they stand upright side by side · s12 he does not bite his lip · s13a moon and stars in the rain · s16a Ben goes out without a jacket · s16b only a door that gets dark, the empty hook is not there · s21a the photo shows to us, not to him · s22b the finger lands above the button · s29b he stands rather than kneels · s35a head cut by the edge · s36a fingers stay visible while the wrist is in the pocket · s37a 3 seconds without movement · s39c four people stand in a line like in a shop window · s44b the brown flood in a memory of another day · s48a one shot in the room between two in the corridor.

## The list of jumps (jumps.log)
With a reason (mouth, blink, red dot, nod, hand that comes): s1a, s1b, s6a, s6b, s11, s13b, s14a, s15a, s20, s21a, s21b, s22b, s26a, s27, s28, s29a, s29b, s31b, s32, s33b, s35a, s36a, s38a, s41a, s41b, s42a at 1.46 (NO: the seat, A), s43a, s43b, s48c, s50. Real faults: s9, s12 at 1.0, s18, s24a at 1.17, s42a at 1.46, s44a at 0.71, s45 at 0.42, s51b at 1.17. Not in the list, but there: s3 at 0.7, s7b at 1.4.

## Every shot
| shot | what I saw | verdict |
|---|---|---|
| s1a | Ben in the phone picture smiles, two thumbs hold it | ok |
| s1b | closer, finger comes up, but beside the mouth | B |
| s2 | two hands on each other, two rings, dark nails | ok |
| s3 | room, you film him; the seat jumps in front of his legs | A |
| s4a | you turn round, the door opens by itself, nobody behind it | B |
| s5a | Dr. Webb in the door with the dish and the tooth, photo beside him | ok |
| s5b | Ben beams | ok |
| s6a | Dr. Webb close, friendly, photo behind him | ok |
| s6b | phone shakes, MOM; thumb on the wrong side | B |
| s7a | Ben waves | ok |
| s7b | you at the phone, Ben waves; the seat jumps | A |
| s8a | Leo's photo, handlebar at his throat | B |
| s8b | the same photo, PHONE IS OFF | B |
| s8c | Ben, finger beside the mouth | B |
| s9 | kitchen, Leo takes the potato; it jumps into his hand and into his forehead | A |
| s10a | both at the front door, seen from the dark kitchen | ok |
| s10b | closer, they look at each other | ok |
| s11 | Ben, serious, speaks | ok |
| s12 | Leo promises, head turns in one frame | B |
| s13a | Leo on his bicycle, you wave, rain | ok |
| s13b | thumb presses the bell twice | ok |
| s14a | Leo speaks and grins | ok |
| s14b | he rides off, legs turn; blue box in front | B |
| s15a | your hand on the curtain, dark street | ok |
| s15b | lamp far away, two rings out of the lamp | B |
| s16a | Ben walks to the front door, real steps | ok |
| s16b | the shut door, it gets darker | ok |
| s17a | through the gap: Ben at the sink from behind | ok |
| s17b | water runs dark from hands that are the wrong way round | A |
| s18 | your fingers on the blanket, the dark man slides into the gap, no head | A |
| s19a | brown river, the tree swims by with a patch, drops on the sill | B |
| s19b | Dr. Webb at the window | ok |
| s20 | clock, ten | ok |
| s21a | phone with Leo's photo beside Dr. Webb's face (the photo: see s8a) | B |
| s21b | his hand on your shoulder | ok |
| s21c | the door falls shut | ok |
| s22a | Ben smiles upward | ok |
| s22b | finger presses, red button, REC; the mask is missing on the tray | A |
| s23 | the mask lies there at once, your hand takes it | A |
| s24a | you tie the mask, hands flip and run over your back | A |
| s24b | Ben looks at you for a long time; same picture as s25 | B |
| s25 | Ben giggles, picture hops against s24b | B |
| s26a | your hand comes onto his, wrong way round | A |
| s26b | his smile goes away slowly | ok |
| s27 | Ben close, sad | ok |
| s28 | from behind you, Ben in the chair | ok |
| s29a | Ben looks down at himself | ok |
| s29b | dark back, bicycle, nobody to recognize | ok |
| s30a | your hand on the arm of the chair, eight fingers | A |
| s30b | Ben smiles | ok |
| s31a | his eyes stop at you | ok |
| s31b | his eyes, very close | ok |
| s32 | hand beside the ring, ring in full view | A |
| s33a | Ben speaks, tired | ok |
| s33b | river with sheds through the window, drops on the sill | B |
| s34 | row of sheds at night, numbers cut | B |
| s35a | dark back lifts a long roll, nobody to recognize | ok |
| s35b | Ben sleeps and smiles | ok |
| s36a | your hand goes into the pocket; jacket from nowhere | B |
| s36b | your hand comes out with key and cork; string in the air | B |
| s37a | key and cork 7 in your right hand, string ends in the air | B |
| s37b | closer, 7 clear, string ends in the air | B |
| s38a | Ben sleeps | ok |
| s38b | your hand takes the phone, red goes out; Ben awake on the phone | B |
| s39a | you at the corridor window, phone at the ear | ok |
| s39b | EMERGENCY, BUSY; the Y covered | B |
| s39c | four people without faces, sandbags, two phones | ok |
| s40 | Dr. Webb comes with the glass, real steps | ok |
| s41a | Dr. Webb speaks, kind | ok |
| s41b | over your shoulder, he holds the glass | ok |
| s42a | Ben sleeps, seen through the door; the seat jumps | A |
| s42b | Dr. Webb waits, blinks | ok |
| s43a | closed fist, left hand, cork without a number | B |
| s43b | he looks to the door | ok |
| s44a | "No", head turns in one frame | A |
| s44b | Ben carries the spider in the glass, real steps | ok |
| s45 | your hand opens, the key goes through the fingers | A |
| s46a | he reads the number | ok |
| s46b | the sheds far away, drops on the sill | B |
| s47 | you walk off, he holds his arm out; the glass is gone | B |
| s48a | he takes a coat like a board from the hook | B |
| s48b | barrier, ROAD CLOSED, water behind it | ok |
| s48c | Dr. Webb, firm | ok |
| s49 | key goes from your left hand into his, cork hangs on nothing | B |
| s50 | he nods | ok |
| s50b | he walks away, real steps, but in the white coat | B |
| s50c | his car drives off, stays on its lane; drops on the sill | B |
| s51a | you at the window, phone at the ear | ok |
| s51b | Ben sleeps; the seat jumps | A |
| s51c | your hand lets go of his | ok |
