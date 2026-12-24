# Check of 902, second half (s64 to s142), before the render
**Second look, 25 December 2026**, after the repair: strips every 0.4 s of the 32 changed scenes, plus frame-by-frame strips of the ends of the runs and of the arm moves (s60, s65, s82, s108, s119, s123, s126, s128, s134) and large pictures of s78, s87, s95, s98, s103, s121, s136 to s138, s140 to s142. The other scenes were looked at in the first round only. Guard: valid for these files, 0 faults.
**Verdict: all 14 faults are solved. One new must-fix fault, from the new running pose, in three scenes of this half (and s60 in the other half).**

## Must fix
| no. | scene, time | what is wrong | fix |
|---|---|---|---|
| 15 | s108 6:35.8 (between 1.92 and 1.96 s): worst, seen from the front | **The body jumps from running to standing in one frame.** The phone is at his chest, one frame later at his hip, then it goes up to the chest again. | The phone hand stays where it is when he stops, and goes from there to the reading position. |
| 15 | s65 4:02.8 (between 1.25 and 1.29 s), s134 8:12.0 (between 1.63 and 1.67 s) | Same jump: both arms are bent, one frame later they hang straight down. In s134 they go up to the handles directly afterwards. | In `walk()`/`person()` (`library/flat/people.js`): blend the running pose into the standing pose over the last 0.2 s (arms, lean, height). In s134 straight from the run to the handles. |
| 15 | s60 (between 3.83 and 3.88 s, other half) | Same jump at the start: he stands, one frame later one leg is up and a fist at his chest. | Blend the running pose in over the first 0.15 s. |

The guard does not see this: it writes the pose 'run' down as 'walk' and does not compare the arms from frame to frame. Idea for `guard.js`: a hand that moves more than about 25 cm against the body within one frame is a fault.

## Nice to have
| scene | what | fix |
|---|---|---|
| s99 (also s38, s44) | The house has two floors, she is on floor 4. | Two more rows of windows, light in the top one. |
| s87 | The hand is a little to the right of the handle, the handle can be seen beside it. | Hand 10 px to the left. |

## Solved
1 rule 8 (s140, s141, s142: blurred ink, unreadable at 400 and 800 px, each word comes with the voice) | 2 police car (a real car, there from the first frame) | 3 card (fingers hold it from the first frame) | 4 phone no longer appears from nothing (but see 15) | 5 open hand of the boss | 6 he points at the log | 7 down arrow lights up | 8 radio visible on "holding a radio", then at his mouth | 9 arms of the boss in s123 | 10 hand at her door | 11 Ray's hand lies on the stretcher | 12 knocks in s65 and s82 | 13 seven names in the picture | 14 shadow with a neck.
Also: s136 hands on the hips, buckle on Ray's back, cord and ribbon in s130, hand in s110, light in s108, car in s99, fingers in s103, your shoulders in s124, light in s142.

## Movement
| scene | who or what moves, and why | verdict |
|---|---|---|
| s64 | belt radio, waves only while the boss talks, small sway of the running body | ok |
| s65 | Ray runs the last meter to the closed door, stops, knocks twice | FAULT 15: arms jump from running to hanging in one frame when he stops |
| s66 | Ray stands and talks to the door, camera a little closer | ok |
| s68 | you look down, both arms come up, sleeves slide over the hands | ok |
| s69 | radio in your hand, waves while the boss talks | ok |
| s70 | camera goes low to the line of light | ok |
| s71 | your hand turns the lever, the bolt slides with it | ok |
| s72 | you step back from the shut door | ok |
| s73 | the second hand ticks | ok |
| s74 | you walk around the end of the desk to the chair, past it, not through it | ok |
| s75 | you sit, the head turns a little | ok |
| s76 | left arm with the long sleeve, right hand comes and takes the cuff | ok |
| s77 | your finger slides over the lining to the flat thing in the pocket | ok |
| s78 | your fingers pull the card out of the pocket | ok |
| s79 | the lift goes up 1 to 4, doors slide open, waves while the boss talks | ok |
| s82 | your hand on the handle, shakes it twice, goes up and knocks twice | ok |
| s83 | your hand brings the card to the lock, red turns green | ok |
| s84 | camera goes from the desk around its corner to the shoe | ok |
| s85 | nobody moves, camera a little closer | ok |
| s86 | nobody moves, camera a little closer | ok |
| s87 | you stand at her door, hand at the handle, camera comes closer from behind | ok |
| s88 | light bars run over the seven rules | ok |
| s89 | bars run over the seven names | ok |
| s90 | light passes, four prints appear on the handle | ok |
| s91 | your hand brings the card up in front of the jacket | ok |
| s92 | nobody moves, camera closer to the dark screens | ok |
| s93 | Ray stands in front of the locked door, blinks, lowers his head | ok |
| s94 | empty lobby, only the camera glides down | ok |
| s95 | you step in, your shadow with you | ok |
| s96 | the radio light goes on with the click, waves while the boss talks | ok |
| s98 | radio in your hand, quiet | ok |
| s99 | nobody moves, camera a little closer to the house and the car | ok |
| s100 | your hand comes, turns the lever back, the bolt slides in | ok |
| s101 | Ray stands in the open door, you come closer | ok |
| s102 | you and Ray stand, his face falls | ok |
| s103 | Ray holds the frame, lowers his head, closes his eyes | ok |
| s104 | Ray talks, looks to the side on "car" | ok |
| s105 | you hold up the card, Ray looks at it | ok |
| s106 | Ray talks, camera closer | ok |
| s107 | Ray nods, you stand | ok |
| s108 | Ray runs in from the door with the phone in his hand, around the desks, stops, lifts it | FAULT 15: the phone hand jumps from chest to hip in one frame when he stops |
| s109 | you sit and wait, the head turns a little | ok |
| s110 | the phone rings, your hand takes the receiver off, ringing stops at the touch | ok |
| s111 | Ray talks with a phone at each ear | ok |
| s112 | your hand puts the receiver behind the standing log and comes back empty | ok |
| s113 | receiver behind the log, listening waves, slow push | ok |
| s114 | radio comes up in your hand, thumb presses, light goes on | ok |
| s116 | static on the display, then waves while the boss talks | ok |
| s118 | camera goes up to the arrow, the down arrow lights up | ok |
| s119 | doors slide open, the boss walks out, steps match the way | ok |
| s120 | the boss holds the radio at his belly, lifts it to his mouth | ok |
| s121 | the boss talks into the radio | ok |
| s122 | belt radio, waves with his words | ok |
| s123 | the boss walks to the middle of the counter and stops | ok |
| s124 | the boss waits, you sit in front of him | ok |
| s125 | the boss talks, turns to you on "this morning" | ok |
| s126 | the boss holds out his open hand | ok |
| s127 | your two open hands over the desk | ok |
| s128 | the boss stretches his arm over the counter and points at the log | ok |
| s129 | the boss leans in and talks | ok |
| s130 | nobody moves, slow push to the empty hook | ok |
| s131 | the boss looks from the phone to you, eyes wide | ok |
| s132 | bar on rule 5 | ok |
| s133 | you hold up the receiver, waves while Ray talks, the boss stares at it | ok |
| s134 | the boss runs from the counter to the glass door, takes the handles | FAULT 15: arms jump from running to hanging in one frame when he stops |
| s135 | he pulls, the handles shake with his hands | ok |
| s136 | blue light comes from the police car, he lets go of the handles | ok |
| s137 | the clock reaches six, camera goes down, the doors open, the boss stands aside with his hands up | ok |
| s138 | Ray walks beside the stretcher with his hand on it, out through the open doors, nothing is touched on the way | ok |
| s139 | cuffed hands, blue light flickers and fades | ok |
| s140 | a hand takes the page and turns it over, light goes down | ok |
| s141 | light creeps to the page, the red 8 appears | ok |
| s142 | light runs over rule 8, each word gets sharp with the voice, slow push, fade out | ok |
