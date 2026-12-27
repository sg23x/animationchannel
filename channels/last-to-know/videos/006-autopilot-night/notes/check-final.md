# Check of the finished film with its final voices (27 December 2026, fresh checker)
File: /tmp/v6final.mp4, 395.75 s, 170 shots and the closing frame. Score now: 7 of 10. With the A points repaired: 9.

**How I looked.** From 2:21 to the end: sheets 10 to 26, eight pictures a second. From 0:00 to 2:21 the sheets were lost to me in a restart, so I cut new strips out of the film, three to four pictures a second, plus every frame where something looked wrong. All 9,498 frames were measured for jumps inside a shot, and every cut was compared with the recorded voice. Not judged: the sound mix, the short version, the teaser.

## A, must be repaired
| shot | second in the film | fault | smallest repair |
|---|---|---|---|
| s7 | 25.04, 25.54, 26.08, 26.67, 27.12, 27.67, 28.21 | your right elbow flips from down to up (or back) in one frame. 25.04 and 26.08 seen frame by frame, the other five show the same measured jump | take the sway `s` out of the right hand, or fix the side of the elbow |
| s32a to s32b | 121.25 | the motorbike is twice as big in one frame, while mirror, trees and road stay exactly the same: it jumps | one continuous ride: s32a ends at the distance where s32b begins (17), or s32b closer in the mirror |
| s89b | 353.79 | the two arms change bags in one frame: the hand from the left is suddenly the hand from the right. The code picks the side with `x>960` | each bag keeps its own arm all the time, the front arm crosses over the back one |
| s13a, s58a, s81a | 51.00, 224.29, about 326.4 | the walker's last step: bent legs to straight legs, and in s13a a turn to the front, in one frame | let the last step end over 6 frames |

## B, should be repaired
| shot | second in the film | fault | smallest repair |
|---|---|---|---|
| s96e | 392.5 to 393.25 | the last picture: the name MIA can be read for only 0.75 s before the closing frame covers it | 0.7 s more, or pull the bottle out 0.4 s earlier |
| s59b, s60, s61 | 231.0 to 233.2, 235.8 to 237.7, 239.7 to 241.5 | about 6 s without a word in 11 s. In s59b the woman stands like a doll for 2.2 s, and in s60 her helmet is gone | s59b 1.2 s shorter, or she takes the helmet off there. s60 0.8 s shorter |
| s95b | 380.17 to 383.0 | door, wall and window become bright in one frame, then 2.8 s of an empty yellow square | light over 8 frames, the shot 1 s shorter |
| s36a | 136.2 to 138.5 | "they stepped back": nobody takes a step | the two men in front take one step back on "stepped" |
| s69, s70a | 270.1 to 273.7 | she runs with six steps and hardly comes closer (a fifth bigger): looks like running on the spot. The way itself is right, the lens is too long | wider lens, camera nearer to her |
| s39 (and s3) | 149.96, 150.67 (8.96, 9.71) | the finger springs from letter to letter in 1 to 2 frames | 6 frames for each way |
| s13c, s54b, s82b | 53.33, 204.96, 329.54 | the voice runs on without a gap, the picture changes about 2 frames before the end of the word before (you, seen, hand) | these three cuts 2 frames later |
| s45b | 170.3 to 172.7 | "you search it": both hands only sway above the empty seat | one hand reaches down behind the seat |
| s87 | 346.5 to 348.2 | the slow push moves your head over Anna's face, at the end one eye is half covered | you 0.15 further to the left |

## Looked at closely and fine
s9b pocket, s12c Mia runs, s25b car and bus stop, s33b barrier, s36b they run, s37b and s38a hands, s59a the motorbike passes behind the post, s82b the police car passes in front of the white car, s85b into black, s96d. The last word ends 8 s before the closing frame. The closing frame has 2.5 s, name and "Subscribe for more" are clear. No shot is under 0.8 s (shortest: s37a, 0.83 s).

## State of the files
At 21:24 `timeline.json` had only 97 lines for a while (the sound was mixed again). Now it has the 170 shots of this film again and `guard.py ltk-006 ok?` says OK. Every repair in `scenes/` or `timeline.json` needs a new full guard run.

# Second look (27 December 2026, after the repairs)
File: /tmp/v6final2.mp4, 393.67 s. Score 8 of 10, not a pass yet. With the A points below repaired: 9.

**How I looked.** All 26 sheets (8 pictures a second), the shots of the list again larger, some frame by frame. All 9,448 frames measured for jumps inside a shot. New this time: all 169 cuts measured for "the background stays, one thing jumps". Voice against picture: in step in all 19 places tested. Not judged: sound mix, short version, teaser.

## Repaired and good
s7 (no elbow flip left), s32a/b (one ride), s58a and s81a (no snap at the end), s13b, s13c, s54b, s82b (cut on the word), s45b (hand reaches forward), s60, s69 and s70a (she really comes closer), s87 (Anna's face is free), s89b (each bag keeps its arm), s95b (light over about 9 frames), s96d, s96e ("MIA" can be read for about 1.5 s), closing frame 2.5 s.

## A, must be repaired
| shot | second | fault | smallest repair |
|---|---|---|---|
| s9b | 37.8 to 39.0 | the white lining of the pocket is a long pointed triangle under the fist: it looks like a knife in your hand. **I passed this in the first look, that was wrong** | draw it as a short, wide, round flap of cloth, or an empty open hand |
| s13a | 50.95 to 51.45 | new with the repair: the man in yellow walks on, his far arm crosses his belly and both hands meet in front of his crotch | hands fixed at his sides, or the phone up like the others |
| s39, s3 | 149.96, 150.67, 8.96, 9.71 | not repaired: the finger still makes most of the way in one frame. The move begins at `w-.2`, but `i` changes only at `w`, when about 80 percent of the way is over | `i=l<w[1]-.2?0:l<w[2]-.2?1:2` |
| s51b | 192.00 | same picture as s51a, the hand on the radio is gone in one frame. Missed in the first look | the hand draws back out of the picture in the first 8 frames of s51b |
| s55a | 208.29 | same picture as s54b, the left hand jumps from the wheel to a big open hand. Missed in the first look. The light of the motorbike in the mirror is gone too, in s56b it is back | the hand rises from the wheel in 8 frames, or a closer picture of the hand; put the light into the mirror |
| s82a | 326.33 | same picture as s81b, the right hand jumps from the rim to the middle. Missed in the first look | start on the rim (fist, x about 1300), reach the horn in 6 to 8 frames |

## B, should be repaired
| shot | second | fault | smallest repair |
|---|---|---|---|
| s70d, s71a | 275.33, 276.88 | Mia changes her size in front of exactly the same trees, twice in a row | move or enlarge the background of s70d |
| s85a, s85b | 336.96, 338.92 | Mia appears and disappears in front of the same letters in the same place | letters larger or shifted in s85a |
| s59b, s60 | 232.21 | she stands with the helmet on for 2.7 s without moving, then it is off | she lifts her hands to the helmet in the last second of s59b |
| s36a | 137.6 | hands go up on "stepped", better, but nobody takes a step | only if the shot is touched anyway |
| s72b | 287.0 to 288.7 | the name tag RIDER stays on although nobody speaks and your hand is in the picture | tag off after "her?" |

`guard.py ltk-006 ok?`: passed (21:36, 170 shots, 0 faults). The guard does not see these points: it does not compare one shot with the next. Worth adding: a check of all cuts for "same background, one thing jumps".

# Third look (27 December 2026, after the second repair)
File: /tmp/v6final3.mp4, 393.67 s, same length and same cuts as before. Score 8.5 of 10, not a pass yet: three small jumps of a hand at a cut are left. With them repaired: 9.

**How I looked.** The ten redrawn shots and the cuts before and after them, in strips cut out of the film itself (8 to 24 pictures a second), the hands frame by frame. Jumps measured over all frames, all 169 cuts measured for "same background, one thing jumps". Compared with the second film frame by frame: outside the ten shots nothing visible has changed. The rest of the film was not looked at again.

## Good now
s3 and s39 (the finger needs about 6 frames for each way), s13a (hands apart, no snap), s59b (hands go up to the helmet behind the bars of the gate, and touch it), s70d (other trees before and after it), s85b (letters larger than in s85a). No jump inside any of the ten shots.

## A, must be repaired (each much smaller than before)
| shot | second | fault | smallest repair |
|---|---|---|---|
| s51b | 192.00 | the finger has already left the button at the end of s51a, at the cut it is back on it in one frame (90 px left, 60 px up), then it leaves again: a twitch | start where s51a ends: hand at `1620+370*k, 652+360*k` |
| s55a | 208.29 | same picture, and the hand on the wheel is gone in one frame. Then another hand, twice as big, comes up from below | make it a real cut: background about 1.3 times larger and blurred, the hand is up from the first frame |
| s82a | 326.33 | same picture, and both hands change place (the left one about 55 px), size and form in one frame | the whole picture of s82a about 1.25 times larger, centered on the wheel, so that it is a real cut |

## B, should be repaired
| shot | second | fault | smallest repair |
|---|---|---|---|
| s9b | 37.0 to 39.0 | no knife any more. But the black line of the pocket lies on top of the fingers, the star and the white cloth, like a stick | draw this line before the cloth and the arm, not after them |
| s84, s85a | 336.96 | Mia appears in front of the same letters in the same place (the other side, 338.92, is repaired) | shift the letters in s85a |
| s72b | 287.0 to 288.7 | tag RIDER stays on while nobody speaks (open since the second look) | tag off after "her?" |
| s36a | 137.6 | "they stepped back": hands go up, nobody takes a step (open since the second look) | only if the shot is touched anyway |

`guard.py ltk-006 ok?`: passed. It does not compare one shot with the next, so it does not see the three A points.

# Fourth look (27 December 2026, after the third repair)
File: /tmp/v6final4.mp4, 393.67 s. **Score 9 of 10: pass.** No A point left. One new B point.

**How I looked.** The five redrawn shots and the cuts before and after them, in strips cut out of the film (8 to 24 pictures a second). Jumps measured over all frames and all 169 cuts. Compared in small fields with the third film: the other 165 shots and the sound are the same. They were not looked at again.

| shot | verdict |
|---|---|
| s9b | good: hand on the pocket, white cloth comes out, no line over the fingers |
| s51b | good: the hand goes on exactly where s51a ends, then leaves the picture |
| s55a | good: a real cut, closer and blurred, the hand is up from the first frame |
| s82a | good: a real cut, closer. The hand goes from the rim to the horn |
| s85a | good at both cuts, nothing pops up any more. **New, B:** at 336.96 to 338.92 Mia reads "A... M...", but exactly these two letters are now outside the picture, one reads "BUL" and "E". Repair: `c.scale(1.6,1.6);c.translate(-752,-420)` instead of 1.35 and -1230. Tried on a still: A and M then stand free on the left of her head, only a braid touches the M |

Known and left open, B: s72b (tag RIDER in the silence, 287.0), s36a (nobody steps back, 137.6).
`guard.py ltk-006 ok?`: passed. After the repair of s85a it has to run again.

# Fifth look (27 December 2026, after the fourth repair)
File: /tmp/v6final6.mp4, 393.67 s. **Score 8.5 of 10, not a pass yet.** One A point, at the cut into s95a. **My "pass" in the fourth look was wrong:** this cut was the same in all films, it stood in my own measurement since the second look, and I let it go although it is the same kind of fault as s55a and s82a. With it repaired: 9.

**How I looked.** s85a and s95a and the cuts around them, in strips out of the film (8 to 24 pictures a second). Jumps measured over all frames and all 169 cuts. Against /tmp/v6final4.mp4 only s85a and s95a have changed, the sound is the same. Because of s95a I looked at 11 other cuts with a similar background again, frame by frame.

| shot | second | verdict |
|---|---|---|
| s85a | 336.96 to 338.92 | good: A and M stand free left of her head while she reads them, both cuts are clean |
| s95a, Anna's new hand | 374.92 to 377.46 | good: thumb, four fingers, wrist, sleeve. It comes from the edge, lies down on yours and stays, no jump inside the shot |
| **s94 to s95a** | 374.92 | **A:** the corridor stays the same, and in one frame your hand is 80 px further left and a tenth smaller, and Anna's hand is there at the edge, where it waits for 0.3 s |

**Smallest repair of s95a** (worked out from the code, not drawn): your hand starts where s94 ends and moves over: `const q=E(l,0,.5);at(c,lerp(940,860,q),430,.12,lerp(1.76,1.6,q),…)`. Anna's hand starts below the picture: `x=lerp(1620,1080,k),y=lerp(1020,560,k)` (its upper edge is then at 822, the picture ends at 804). Look at the tall version of it too.

## B, found late, not changed by the repairs
| shot | second | fault | smallest repair |
|---|---|---|---|
| s48, s49, s50 | 184.17, 186.08 | the car door behind her stays exactly the same, Mia is large, small, large, and you are there and gone | the door in s49 about 1.3 times smaller, or in s48 and s50 about 1.3 times larger |
| s37b, s38a | 144.88 | the people at the window stay in place, two pointing arms are gone and an open hand is there in one frame. Loud, fast place, few will see it | s38a about 1.2 times larger |

Known and left open, B: s72b, s36a.
`guard.py ltk-006 ok?`: passed. After a repair it has to run again.

# Sixth look (27 December 2026, after the fifth repair)
File: /tmp/v6final7.mp4, 393.67 s. **Score 9 of 10: pass.** No A point left. Four cuts of kind B would still disturb an attentive viewer. All four were in the film from the start, I name them only now.

**How I looked.** The changed shots and the cuts into and out of them, in strips out of the film (6 to 24 pictures a second). Jumps measured over all frames. All 169 cuts measured in two ways: background exactly the same, and background the same after a small shift or up to 10 percent larger or smaller (so a slightly moved camera does not hide a jump). Every cut high on both lists looked at frame by frame. Against /tmp/v6final6.mp4 only s38a, s48, s50 and s95a have changed, the sound is the same.

| cut | second | verdict |
|---|---|---|
| s37b to s38a | 144.88 | good: a real cut, closer |
| s48 to s49, s49 to s50 | 184.17, 186.08 | good: close, wider with you, close |
| s94 to s95a | 374.92 | good: no difference at the cut, your hand moves over slowly, Anna's hand comes in from below |

**A or B?** A: the same moment goes on, and a hand or a person is somewhere else in one frame. B: time has passed between the two shots, but the camera stands so exactly the same that it looks like a jump.

## B, cuts that would disturb a viewer, the strongest first
| cut | second | what one sees | smallest repair |
|---|---|---|---|
| s56b to s57a | 218.04 | car, wheel and both hands stay exactly the same, and outside the hill with the blue lights is a forest in one frame. He turns the wheel only after that | s57a 1.25 times larger around the wheel, as in s82a |
| s66a to s66b, s66b to s66c | 254.88, 256.54 | same bench: the bag hops 400 px to the left and a hand is gone, then bag and bottle are gone and the sheet of stars is there | only s66b 1.25 times larger, that repairs both cuts |
| s37a to s37b | 141.88 | the same men at the window, three flat hands turn into two pointing arms in one frame | s37a 1.25 times larger, as in s38a |

## Same background too, but hardly anybody will see it
s46a to s46b (175.17, the bear is already packed), s20 to s21 (81.54, the backpack is there), s35a to s35b (135.04, ten percent closer), s65a to s65b (250.46, watch, then Mia before the same trees). s8b to s9a, s10 to s11, s71a to s71b, s77 to s78a: fine.

Known and left open, B: s72b, s36a.
`guard.py ltk-006 ok?`: passed. After a repair it has to run again.

# Seventh look (27 December 2026, after the sixth repair)
File: /tmp/v6final8.mp4, 393.67 s. **Score 9 of 10: pass.** No A point.

**How I looked.** Only s37a, s57a, s66b and the cuts into and out of them (141.04, 141.88, 218.04, 220.12, 254.88, 256.54): two frames before and two after every cut, and strips with 8 to 12 pictures a second. Against /tmp/v6final7.mp4 only these three shots have changed, the sound is the same. The rest was not looked at again.

| shot | verdict |
|---|---|
| s37a | good: close to the faces, then the window with the pointing arms. A real cut. The two quick changes inside (0.25, 0.54) are hands that hit the glass |
| s57a | good: a real cut, hill and forest no longer look like one picture that changes. **New, small B:** the upper edge now cuts off the sky, between the tips of the forest only white teeth are left, like icicles |
| s66b | good: closer, both cuts are real cuts |

Smallest repair of the white teeth: `ZZ` 1.15 instead of 1.25, or a lower forest in this one shot. Not tried. Not worth a new film on its own.
Known and left open, B: s72b, s36a.
`guard.py ltk-006 ok?`: passed.
