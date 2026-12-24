# Check of 902, first half (s1 to s63), before the render. 25 December 2026
Round 1: every half-second picture of all 60 scenes, close strips of every hand and every walk: 12 must-fix faults.
Round 2, after the repair: s1, s5, s6, s9 to s13, s19, s21, s22, s26, s28 to s35, s37, s48, s50, s51, s53, s54, s57 to s63 again, a picture every 0.4 s, close strips of s19, s26, s29, s32, s60 to s63, and s60 and s61 frame by frame where the run starts and ends. The other scenes were not changed and not looked at again. Guard: `guard.json` of 02:42 read, 0 faults (not run again).

**Result: 11 of the 12 faults are solved. 4 are left: one old one (s32), three found in round 2.** Time = minute:second in the film.

## Must fix, worst first
| no. | scene | time | what a stranger sees | fix |
|---|---|---|---|---|
| 1 | s32 | 2:06 to 2:07 | the coin and the two fingers are gone, but "He points at you" is still not to be seen: the hand hangs down from the raised wrist and the long finger points down at the word LEAVE. "Behind you" (finger to the side, eyes too) can be read now | finger toward the camera: hand at shoulder height, forearm behind the hand, finger only about half as long and the tip clearly the biggest part, aimed at the middle of the picture. No bent wrist |
| 2 | s60 | 3:51.3 (@.767 to @.775) | he jumps from standing into the full running pose from one frame to the next: fist from the thigh to the chest, foot from the floor to knee height | blend standing to running over 0.2 to 0.25 s in `walk` (arms and legs grow from 0), speed grows with it. The guard counts `run` as `walk` and does not see this |
| 3 | s54, also s10, s11 | 3:24 to 3:27, 0:38, 0:43 | the desk lamp stands on your side of the raised counter (z 1.1), but its shade is drawn behind the counter: cut off by it, the stem in front of it. In s57 the same lamp is in front. Big and bright in s54 | draw order: lamp after the desk whenever the camera is on your side (`near` on the three lamp parts in `building.js`), then look at s10, s11, s54, s57 |
| 4 | s61 | 3:54.6 (last frame) | Ray stands still with hanging arms for exactly one frame, then runs again in s62. Hardly anybody will notice, but it is a jump | end point of his run 0.5 m further (the run ends at 2.14 s, the scene at 2.21 s). s62 has only 0.003 s to spare: also a little further |

## Solved
- s60, s61, s62: he runs now: elbows bent, fists up, knee up, feet in the picture, name RAY on the shirt (left over: no. 2 and 4)
- s9, s11, s35, s37: the receiver lies free between log and phone
- s57: the camera stays above the desk top
- s26: three knocks can be seen, fist goes back and forward, lines at each hit
- s29 to s31, s34: soft breath, starts at his mouth, not over the door posts
- s53: dark back of the phone, same hand as before, the arm with the key can be seen
- s50, s58: sound lines on both sides, outside the hand
- s37: the word is gone when the doors come into the picture
- s5: the whole clock is in the picture
- s10, s12, s13, s21, s22, s48, s58: thumb and fingers fit the arm
- s54: the lines are at the ear piece and stop at "dead"
- small things: s1 fade, s6 finger, s13 lamp shade, s19 he leans back and pulls, s22 street lamp, s28 wet lines, s33 and s34 same light, s51 last bar, s59 dark at the bottom

## Nice to have
| scene | time | what | fix |
|---|---|---|---|
| s50 | 3:09 | right hand on the radio, but the arm comes from the left | `from` about 900 instead of 420 |
| s60 | 3:51 | he runs very upright | body a little forward |
| s2 | 0:09 | half a clock at the top edge | in or out |

## Movement
| scene | who or what moves, and why | verdict |
|---|---|---|
| s1 | slow camera push to the rules, bar runs over rule 5 on the word | ok |
| s2 | you breathe, slow push to the empty doors, receiver in your hand | ok |
| s3 | receiver in your hand, sound lines while Ray speaks | ok |
| s4 | camera goes closer to Ray, he stands on the ground outside | ok |
| s5 | Ray blinks, camera goes back and up to the clock | ok |
| s6 | camera push, bar over rule 7, your finger follows the line | ok |
| s7 | radio on the belt, light goes on at the click, lines while the boss talks | ok |
| s9 | your hand turns the receiver, lays it down, lets go, leaves the picture | ok |
| s10 | radio in your hand, Ray stands outside | fault 3: lamp shade cut off by the counter (small, at the left edge) |
| s11 | you sit at the desk with the radio, camera moves slowly closer | fault 3: lamp shade cut off by the counter (small) |
| s12 | radio in your hand shakes a little while you speak, camera closer to Ray | ok |
| s13 | radio in your hand, lines while the boss talks | ok |
| s14 | camera goes down the hall, light flickers at the end | ok |
| s15 | camera closer to Ray, he stands still and looks at you | ok |
| s16 | he shakes his head, camera closer | ok |
| s17 | his hand comes up, open, reaches the bar and closes around it | ok |
| s18 | you walk around the desk to the doors, Ray holds the bar | ok |
| s19 | your two hands and his on the bar, he leans back and pulls, leaf shakes a little | ok |
| s20 | your finger comes in from below and feels over the plate | ok |
| s21 | your hand pulls the bar, the other one holds the radio | ok |
| s22 | radio in your hand, lines while the boss talks | ok |
| s23 | second hand runs, red part grows to 55 minutes | ok |
| s24 | your hand goes into the pocket, searches, comes out empty; then bar over rule 2 | ok |
| s25 | you look from the dark screen up to Ray (head turn from the chair) | ok |
| s26 | tears run, fist knocks three times on the glass, arm goes down, camera closer | ok |
| s27 | radio on the belt, lines while the boss talks | ok |
| s28 | you stand at the glass, head moves a little, Ray outside | ok |
| s29 | his mouth opens, breath grows on the glass | ok |
| s30 | his finger writes, every line grows at the finger tip | ok |
| s31 | slow push to the word, he looks at you | ok |
| s32 | his hand comes up, points at you, then behind you | fault 1: he points down at the word, not at you |
| s33 | you turn around to the lift, then a small push | ok |
| s34 | you turn back, Ray is gone, push to the word | ok |
| s35 | camera goes down to the receiver, lines while Ray speaks | ok |
| s37 | your hand comes in, closes around the receiver, lifts it; you go down behind the desk | ok |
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
| s48 | receiver in one hand, radio in the other, its light on while you press and speak | ok |
| s50 | radio in your hand, lines while the boss talks, camera goes down to the log | ok |
| s51 | your finger comes up from below and runs down the seven names, bars follow | ok |
| s52 | your hand turns the page back, lets go, leaves the picture | ok |
| s53 | Ray talks, lifts the key from below into the picture | ok |
| s54 | receiver in your hand, lines at the ear piece stop at "dead", hand sinks a little | fault 3: lamp shade cut off by the counter behind it |
| s55 | you stand still, dust jumps with each step below, light in the floor flickers | ok |
| s56 | radio on the belt, lines while the boss talks | ok |
| s57 | you go down behind the desk, eyes stay above the desk top | ok |
| s58 | radio in your hand, lines while the boss talks | ok |
| s59 | you walk down the stairs, your hand slides down the rail | ok |
| s60 | Ray walks two steps, stops, hears you, runs toward the door | fault 2: jumps into the running pose in one frame |
| s61 | you run to the door, your fists go up and down, Ray runs from the other side | fault 4: Ray stands for the last frame |
| s62 | camera closer to the gap, your open hand measures it, Ray runs closer | ok |
| s63 | your hands push the door shut, it closes in front of Ray, small hit at the end | ok |
