# Check of 902, first half (s1 to s63), before the render. 25 December 2026
Looked at: every half-second picture on sheets 1 to 12, then close strips (steps of about 0.1 s) of every hand that opens, closes, takes or lets go and of everybody who walks. Guard: `guard.json` read, 0 faults (not run again). Only pictures and movement were judged.

**Result: not ready. 12 faults must be fixed first.** Time = minute:second in the film.

## Must fix, worst first
| no. | scene | time | what a stranger sees | fix |
|---|---|---|---|---|
| 1 | s60, s61, s62 | 3:51 to 3:57 | "He starts to run", "you're both running", but Ray strolls: upright, arms hanging at his sides. From s60@.84 his legs are below the picture, so his upper body just grows and slides to the left. In s61 and s62 he covers only about 2 m in 2.2 and 2.6 s | a real running pose for `run`: body leans forward, elbows bent, fists pump past the chest, knees high. s60: camera lower or further back so the legs stay in the picture. s61, s62: `run` with running speed, start him further away |
| 2 | s9, s11, s35, s37 | 0:36 to 0:38, 0:43, 2:17 to 2:24 | the red receiver lies THROUGH the corner of the log book: both ends are on the desk, the corner of the thick book sticks out below the handle (clearest s35@.97) | put it on free desk between log and phone, about 12 cm to the right (`lay`), and the same place for phone 'off' in the lobby |
| 3 | s57 | 3:39 to 3:40 (from @.65) | the camera goes below the desk top and we see monitor foot, rules page, log and phone through the wood: they hang in front of the desk edge | draw the desk top and its front edge over the things when the camera is below 0.83 m, or stop the camera at 0.85 m |
| 4 | s26 | 1:41 to 1:43 | "Ray knocks on the glass", but his fist does not move: in every 0.05 s step it stands still in the air | pull the fist back clearly (a way at least 5 times longer, and smaller = away from the glass), three hits on the word, small lines or a shake of the glass at each hit |
| 5 | s32 | 2:06 to 2:08 | "He points at you" looks like a fist that holds a coin. At @.58 to @.70 a second first finger grows out of the same fist while the round one is still there | finger that can be read: hand at chest height in front of the glass, finger foreshortened but longer than the fist, nail at the tip. Then turn the whole hand, never two fingers at once. For "behind you" eyes and finger go past the camera, not up to the side |
| 6 | s29 to s34 | 1:55 to 2:16 | the breath on the glass is three hard ovals with corners that overlap like a diagram. It begins at his chest, his mouth is above it, and it lies over the wooden door posts left and right | one soft shape without inner lines, many more points, soft edge, starts at his mouth (height 1.45) and grows down, cut off at the glass of this door leaf |
| 7 | s53 | 3:20 to 3:24 | he holds the phone at his ear with the lit screen to us, and it says 3:07. It is about 5:15. The phone also changed from his left hand (s46) to his right. The arm with the key is the same gray as the wall: a hand without an arm | dark back of the phone as in s40 and s46, no clock. Lighter wall or a darker line around the sleeve behind the key hand |
| 8 | s50, s58 | 3:09 to 3:11, 3:40 to 3:43 | the pink sound lines are drawn across your thumb and look like a cut in the skin; on the other side there are none | same as s13: lines on both sides, starting outside the hand (`handRadio` in b.js) |
| 9 | s37 | 2:26 | LEAVE was dark in white breath in s34 (2:16), now it is bright white writing without breath, small, next to the receiver | fade by making the dark letters and the breath transparent together, do not change the color; or gone before the camera shows the doors |
| 10 | s5 | 0:22 to 0:24 | "It's 5:02": the top of the clock is cut off by the picture edge until the end | camera looks about 0.15 m higher at the end, whole clock with some wall above it |
| 11 | s21, s48 (also s10, s12, s13, s22, s58) | 1:21, 3:05 | the hand on the radio is the wrong one for the arm. s48: two right hands, one with the radio, one with the receiver; in s50 the thumb jumps to the other side | one change in `pov.hold`: arm from the right = thumb on the right edge, fingers on the left edge; arm from the left = the other way round. s50 is already right |
| 12 | s54 | 3:24 to 3:26 | the sound lines stand around the street lamp, so the lamp seems to ring. That is the only sign of the line going dead | receiver a little to the left or lamp out of the picture, lines clearly at the ear piece, then they stop |

## Nice to have
| scene | time | what | fix |
|---|---|---|---|
| s19 | 1:13 to 1:16 | "He pulls. You push." is nearly a still picture, he shows his teeth before he pulls | he leans back on "pulls", your hands press forward on "push", leaf shakes more |
| s22 | 1:23 to 1:27 | the street lamp behind your fingers looks like a ball stuck to your hand | radio 100 px to the left |
| s13 | 0:50 | a piece of the lamp shade behind your thumb looks like yellow paper | turn the camera a little |
| s61, s62, s63 | 3:52 to 3:58 | the name tag on his shirt is an empty white strip | write RAY here too |
| s59 | 3:43 to 3:47 | "only works halfway down", but a warm glow lies at the bottom of the stairs | light at the top, bottom dark |
| s26 to s28 | 1:46 to 1:50 | tears run in s26 and are gone in s28 | leave a wet line in s28 and s29 |
| s33, s34 | 2:09, 2:12 | the same side wall is bright blue when you turn, black when you turn back | same light in both |
| s51 | 3:16 | the bar over the seventh name stops before the end | finish it before the cut |
| s6 | 0:24 to 0:27 | your finger covers the lower half of "the day" in rule 7 | finger below the line |
| s1 | 0:00 | the first half second is nearly black | shorter fade |
| s2, s54 | 0:09, 3:24 | half a clock at the top edge | in or out |

## Movement
| scene | who or what moves, and why | verdict |
|---|---|---|
| s1 | slow camera push to the rules, bar runs over rule 5 on the word | ok |
| s2 | you breathe, slow push to the empty doors, receiver in your hand | ok |
| s3 | receiver in your hand, sound lines while Ray speaks | ok |
| s4 | camera goes closer to Ray, he stands on the ground outside | ok |
| s5 | Ray blinks, camera goes back and up to the clock | fault 10: clock cut off |
| s6 | camera push, bar over rule 7, your finger follows the line | ok |
| s7 | radio on the belt, light goes on at the click, lines while the boss talks | ok |
| s9 | your hand turns the receiver, lays it down, lets go, leaves the picture | fault 2: receiver through the log |
| s10 | radio in your hand, Ray stands outside | ok, hand see fault 11 |
| s11 | you sit at the desk with the radio, camera moves slowly closer | fault 2: receiver through the log |
| s12 | radio in your hand shakes a little while you speak, camera closer to Ray | ok, hand see fault 11 |
| s13 | radio in your hand, lines while the boss talks | ok, hand see fault 11 |
| s14 | camera goes down the hall, light flickers at the end | ok |
| s15 | camera closer to Ray, he stands still and looks at you | ok |
| s16 | he shakes his head, camera closer | ok |
| s17 | his hand comes up, open, reaches the bar and closes around it | ok |
| s18 | you walk around the desk to the doors, Ray holds the bar | ok |
| s19 | your two hands and his on the bar, leaf shakes a very little | ok |
| s20 | your finger comes in from below and feels over the plate | ok |
| s21 | your hand pulls the bar, the other one holds the radio | fault 11: wrong hand on the radio |
| s22 | radio in your hand, lines while the boss talks | ok, hand see fault 11 |
| s23 | second hand runs, red part grows to 55 minutes | ok |
| s24 | your hand goes into the pocket, searches, comes out empty; then bar over rule 2 | ok |
| s25 | you look from the dark screen up to Ray (head turn from the chair) | ok |
| s26 | tears run, fist at the glass, arm goes down, camera closer | fault 4: the knock cannot be seen |
| s27 | radio on the belt, lines while the boss talks | ok |
| s28 | you stand at the glass, head moves a little, Ray outside | ok |
| s29 | his mouth opens, breath grows on the glass | fault 6: breath shape, not from the mouth, over the door post |
| s30 | his finger writes, every line grows at the finger tip | fault 6: breath shape (the writing itself is ok) |
| s31 | slow push to the word, he looks at you | fault 6: breath shape |
| s32 | his hand comes up, points at you, then behind you | fault 5: fist with a coin, two first fingers |
| s33 | you turn around to the lift, then a small push | ok |
| s34 | you turn back, Ray is gone, push to the word | fault 6: breath shape |
| s35 | camera goes down to the receiver, lines while Ray speaks | fault 2: receiver through the log |
| s37 | your hand comes in, closes around the receiver, lifts it; you go down behind the desk | faults 2 and 9 |
| s38 | Ray talks in the yard, camera closer | ok |
| s39 | your shadow on the wall with the receiver, head moves while you talk | ok |
| s40 | Ray talks, camera closer | ok |
| s41 | you walk down the hall to the last door, light flickers once | ok |
| s42 | camera low and closer to the light under the door | ok |
| s43 | receiver in your hand, you breathe | ok |
| s44 | Ray talks, camera looks up to the lit window, he looks up too | ok |
| s45 | receiver in your hand, you breathe | ok |
| s46 | Ray talks, camera closer | ok |
| s47 | radio on the belt, lines while the boss talks | ok |
| s48 | receiver in one hand, radio in the other, its light on while you press and speak | fault 11: two right hands |
| s50 | radio in your hand, lines while the boss talks, camera goes down to the log | fault 8: lines across the thumb |
| s51 | your finger comes up from below and runs down the seven names, bars follow | ok |
| s52 | your hand turns the page back, lets go, leaves the picture | ok |
| s53 | Ray talks, lifts the key from below into the picture | fault 7: phone 3:07 turned to us, arm not visible |
| s54 | receiver in your hand, lines stop at "dead", hand sinks a little | fault 12: the lines are at the lamp |
| s55 | you stand still, dust jumps with each step below, light in the floor flickers | ok |
| s56 | radio on the belt, lines while the boss talks | ok |
| s57 | you go down behind the desk | fault 3: things seen through the desk top |
| s58 | radio in your hand, lines while the boss talks | fault 8: lines across the thumb |
| s59 | you walk down the stairs, your hand slides down the rail | ok |
| s60 | Ray walks two steps, stops, hears you, comes toward us | fault 1: no running, slides |
| s61 | you run to the door, your fists go up and down, Ray comes from the other side | fault 1: Ray strolls |
| s62 | camera closer to the gap, your open hand measures it, Ray comes closer | fault 1: Ray strolls |
| s63 | your hands push the door shut, it closes in front of Ray, small hit at the end | ok |
