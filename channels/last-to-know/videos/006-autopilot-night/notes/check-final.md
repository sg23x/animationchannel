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
