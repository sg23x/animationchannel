# Check of 904, second half (s73a to s142), before the render

## Second look, 25 December 2026, 05:24 to 05:29 (c.js of 05:21:59)
The 40 repaired shots of c.js: strips every 0.35 s and about 140 larger pictures. **31 are ok, 9 are not (7 faults).** Guard for these shots: 0 faults, it does not see B1 to B7.
Not looked at in this round: s103, s107, s108a, s126, s127, s138a, s138b, s139a (new in e.js, other checker) and s73a to s99 (still in repair). Their lines in the table "Movement" are from the first look.
| no. | shot, second | what is wrong | repair |
|---|---|---|---|
| B1 | s130b 0.87 and 1.2 | **The receiver pops up beside the log at 0.87 s and is gone again at 1.2 s**, with log and phone standing still. Before and after it is missing. | The desk top is painted over it from this camera: `near` of the receiver in `logRec` higher (.4 is too little), or draw it with `R.over`. Visible as long as the space beside the log is in the picture. |
| B2 | s114b all | Same cause: **the phone is sunk behind the corner of the desk**, only its top looks out. Receiver and cord, seen in s112b, are gone. Your forearm goes off sideways as a thin green tube, the wrist looks broken. | `near` as in B1, or a camera without the right end of the desk. Cord from the log to the phone. Sleeve straight down out of the picture, as wide as in s116a. |
| B3 | s128c 0.1 to 1.7 | **The boss has three arms:** both hang at his sides, a third one comes from the upper edge of the picture, joined to nothing. The hand floats in a sleeve opening twice its width. | The pointing arm is his own: leave out the hanging one on that side, upper arm from his shoulder, sleeve closed around the wrist. |
| B4 | s101a to s101b | **Ray pops up in the door:** almost the same picture, the door opening is empty in the last frame of s101a, he fills it in the next one. | Last 0.5 s of s101a: his shadow comes into the light on the floor. Or he steps in from the right at the start of s101b. |
| B5 | s122 all | You stand and the chair is gone. In s119a you sit in it, 2.5 s after s122 (s124) you sit again. | `pose:'sit'` and the back of the chair, low enough for belt and radio. |
| B6 | s113 1.0 to 2.0, s139b 0 to 0.75, s125c all | **The cord ends in the open on the wood.** In s113 it also leaves on the wrong side (toward the log, the phone stands on the other side). In s125c there is no cord and no phone. | s113: cord on the left end, out of the picture. s139b: cord out at the right edge. s125c: cord from the receiver out at the lower right. |
| B7 | s100a 0 to 0.7 | Your hand on the rail shrinks to about half its size while you run: the arm grows longer (1.05 to 1.5 m in front of you). | Keep the distance (`hz`) at 1.05, let the hand leave at the lower edge. |

Solved in these shots: 3, 5, 6, 10, 12 (s123, s134), 13, 20 (s104c), 21, 22 (s118a), 23, 24, 25 (s114d), 26, and from 9 the glass doors, from 11 you in s113, from 4 the broken arm. Small points solved: s106b, s118b, s120b, s121, s122 belt, s129a, s132.

# First look, 04:51 to 05:08 (b.js 04:51, c.js 04:57)
25 December 2026, 04:51 to 05:08. Files as of b.js 04:51, c.js 04:57 (the 15 repaired shots were looked at last, in this state; if they are changed after 04:57 they need a new look).
Every shot as a strip (a picture every 0.3 to 0.35 s), about 260 single pictures larger, the ends of the two runs in steps of 0.04 s.
Guard for the whole film: 230 shots, 0 faults, self-test 29 of 29. **It does not see faults 1 to 7 below:** see the last section.
**Verdict: not ready. 29 must-fix faults.** Good and to be kept as they are: s79b, s82b, s84b, s85, s86, s87b, s89, s90, s94, s95, s105, s111b, s119a, s129b, s133b, s135b, s136 (but see 26), s141b, s142.
Ad rules: pass (no blood, no wound, no dead face; Nora only as foot, card and covered shape). Secret of rule 8: not readable before its words, s140b to s142, pass. "You": no face anywhere, pass.

## Must fix, worst first
Seconds count from the start of the shot.
| no. | shot, second | what is wrong | repair |
|---|---|---|---|
| 1 | s108a 0.70 | **Ray goes through the partition.** Until 0.65 s he stands behind the low blue wall (1.15 m, z -1.85), one picture later his belt and legs are in front of it, although he is still behind it (z -2.5). | The wall is painted behind everybody (`near:-1.6` in `office`, places.js). Paint Ray first, then the wall over him, or a camera on his side of the wall (z below -1.9, as in s108b). |
| 2 | s78a 0.3 to 2.9 | **The card climbs out of the pocket by itself** from 0.9 s: the fingers lie outside on the cloth, under the edge, and touch it only at 1.2 s. The thumb is a loose sausage beside the hand with a gap. The fingers cover HALE. | Fingers go over the edge into the pocket, close on the card, then hand and card move up together. Thumb joined to the palm. Hold the card at its lower right corner. |
| 3 | s110b 0 to 0.7 | **The phone is sunk in the desk:** the desk top is painted over its lower half, in a point over the keys. The cord lies in front of the wood and ends in the air. | Phone in front of the desk top (`near` in `onDesk`), cord ends in the side of the phone. |
| 4 | s100a 0 to 1.8 | **Broken arm:** the hand on the rail has its own torn green cuff to the right, a second sleeve comes from below and does not touch it. | One arm: the sleeve ends at the wrist, in the direction of the hand. |
| 5 | s135a 0 to 1.2 | **Arm without a body:** both arms hang down into the picture from above, at 1.1 s the cut end of the left sleeve lies open in the picture. | Arms from below left and right (his own eyes), thumbs up. They stay outside the edge while the camera tilts to the red light. |
| 6 | s119b 1.7 to 2.3 | **The radio floats at the sleeve,** no hand holds it (0.1 s later, in s120a, a hand does). | The same hand and radio as in s120a. |
| 7 | s139a 0 to 0.5 | **The cuffs close by themselves,** both at once, nobody there. He is also seen from behind (back seam), in s139b he looks at us, both times with the police car behind him. | Begin with closed cuffs that pull tight, or a dark blue sleeve closes them. Same side in both shots. |
| 8 | s138a, s138b all | **The stretcher rolls by itself.** Ray only walks beside it with one hand on the strap, "THEY carry". In s138b from 2.2 s his hand hangs above the cover. In s138a the pink spot on the back of his head looks like a hole. | A dark figure with a cap, cut by the edge of the picture, pushes at the end. Ray's hand lies on the cloth. No spot, or a flat one. |
| 9 | s83b 0.6, s137b 1.5 | **Doors that open by themselves.** Her door goes open a hand wide while your only hand holds the card. The glass doors swing open, nobody touches the handles. | s83b: the free hand presses the handle, or the door stays shut and lamp light comes out under it. s137b: green light, a jerk of the leaves, then a dark blue arm pushes them. |
| 10 | s140b 0.3 to 0.9 | **The page turns by itself** around its own middle, the hand does not move at all. | The wrist turns with the page and the hand is seen from its other side afterwards. |
| 11 | s113 all, s74a 0 to 0.6 | **You and your chair are gone.** The camera looks from the counter over the desk to the lift: you sit exactly there. In s74a "sit down" and there is no chair at the desk, in s74b there is one. | s113: `youFront` (up to the shoulders, dark) and the chair, or the camera so far left that the log covers you. s74a: chair turned away beside your way, camera goes around it. |
| 12 | s102a 0, s123 0, s134b 0 | **Jumps in the cut.** Ray sits on the crate (s101b, the list says he gets up), one picture later he stands 2.2 m nearer in the door. The boss stands at the lift, next picture he is 3.5 m on, around the whole desk. The boss stands still at the door (last 0.2 s of s134a), then runs at it again. | s101b: he gets up, end on that. s122: he starts to walk at the end, or s123 starts with him at the lamp, coming around the corner. s134a: cut while he still runs. |
| 13 | s114a from 1.2, s114b, s116a from 3.1, s116b | **A gray figure stands in the lift doors.** It is meant as your shadow and reads as somebody waiting in the lift, before the boss comes. It does not lift its arm when you lift the radio. Four times the same picture, s114a and s114b directly after each other. | Take it out. s114b from the side or from below instead. |
| 14 | s92b all | **A second man stands behind the desk:** your shadow is a full upright figure over the window glass, head cut, nowhere joined to you. | Shadow on the right wall next to you, starts at your feet, head in the picture, no glass under it. |
| 15 | s127 0.4 to 1.9 | **Wrong hands:** palm lines toward us and thumbs inside. From your own eyes you see the backs of your hands. | Backs with nails, no lines, thumbs inside. |
| 16 | s126 1.7 to 3.0 | "Give me the note": the open hand hangs down with the fingers on the counter, twice as big as the arm, the sleeve opening sits beside the wrist. Reads as a rubber glove. | Palm up, fingers toward us, sleeve over the wrist, not bigger than his head. |
| 17 | s107 all | The two black bodies run into each other (arms one behind the other), nobody can tell Ray from you: a couple arm in arm. | 40 cm between them, heads in profile toward each other, Ray's beard in the outline, his hand points up. |
| 18 | s103 all | "Grips the door frame": a brown block with four loose fingers in front of the post, like the handle of a mug. RAY cut in half until 1.6 s. | Palm behind the post, fingers around its edge, forearm in line. Tag whole or not there. |
| 19 | s76b all | The jacket from above is a green cushion on the floor: no legs, no sleeves, no chair, a white line all around it. | Thighs in dark trousers, both sleeves at the edges, the seat of the chair under it. |
| 20 | s99 0 to 1.3 | A blue surface with drops and a bright rhombus. Nobody sees a car, and the car is what the shot is for. s104c makes the same rise to the same window 21 s later. | Start with windscreen, mirror and roof edge in the picture. s104c: another way up, or end on a dark window. |
| 21 | s130b 2.0 to 2.96 | On "THE HOOK IS EMPTY" the phone slides out of the picture, at "EMPTY" only a red strip is left. | Hold on the two empty forks until 2.6 s, the cord only then. |
| 22 | s118a all, s73a all | s118a: the 12 is cut from the first picture, at the end the tip of the minute hand too, 5:57 cannot be read. s73a: the clock is a tenth of the picture wide and turned, 5:44 is lost on a phone, the rest is dark glass. | s118a: whole dial, end at two thirds of the height. s73a: twice as close. |
| 23 | s112a 0.6 to 1.3 | "You don't hang up": the receiver lies on the forks for 0.7 s, that is hanging up. | Stop a hand's width above them, forks clearly free. |
| 24 | s102b 0.7 to 1.3 | Ray's mouth speaks exactly your words "SO SORRY". | Mouth shut until 1.35 s, then it opens. |
| 25 | s74a 0.5 to 1.7, s79c, s114d | s74a: the boss's sound lines stand over the log book and the red phone, the phone seems to talk. s79c and s114d: lines come out of your radio while YOU speak. | s74a: a piece of the radio at the lower edge and the lines on it. s79c, s114d: only the red light. |
| 26 | s112b 0, s136 | Things that moved by themselves: the log lay flat in s110c, now it stands. No cord on the receiver. In s136 the receiver is hidden behind the log again, in s133a you held it up. | s112b: the left hand sets the log up first, cord in the picture. s136, s137b: receiver open on the desk. |
| 27 | s88 all | The page is in your hands on floor 4, with its tape, and lies on the lobby desk in s89, s94 and s110c. The thumbs cover the number 5 and "phone", the rule that matters most. | Your eyes in the lobby are not possible here: let the seven lines light up on the page in the lobby, or take it out of s94. Thumbs at the lower corners. |
| 28 | s91 1.1 to 3.6 | The arm comes from outside the picture and is not joined to the jacket's shoulder: a second person puts the card in. | Arm from the jacket's own sleeve, elbow in the picture, or your own view down. |
| 29 | s76a 0.3 to 1.5, s74b 0.2 to 1.1 | s76a: "hand lies on the desk", but it stands up in front of the screen and seems to press on it, the cuff is not too long. s74b: a closed fist beside the ear holds nothing, a white hole under the elbow. | s76a: hand flat on wood in the lamp light, sleeve to the knuckles. s74b: fingers on the edge of the collar, fill the hole. |

## Small, when there is time
| shot | what | repair |
|---|---|---|
| s75 | Your head without shoulders is a black ball on the counter, the door handle covers the lamp from 1 s on. | Camera 20 cm higher, handle beside the lamp. |
| s84a, s87a | Same lamp, same window, same camera, flat walls: "very plain and basic". | s87a from the empty chair, or along the glass. |
| s121, s125b, s129a | Boss from the front, hair cut off: he looks bald, another man than in s123. | Hair in the picture or much closer (eyes to mouth), one of them from the side. |
| s125c | The receiver should be big, it is a red tip, later under the lower edge. s123, s125c and s128c are the same picture. | Low, close to the receiver, his coat behind it. |
| s122 | No belt in the picture on the word BELT, green shape at the edge unclear. | Belt with loops and buckle beside the radio. |
| s118b | The light is on at 0.3 s, "goes on" comes at 1.4 s. The arrow leaves the picture at 1.2 s. | Light on `said('s118b','GOES')`, arrow stays in. |
| s93b | Ray's hands are folded between his legs, looks rude. | Elbows on the knees, as the list says. |
| s98a, s114b | The thumb on the radio is not joined to the hand. | A bit of palm at its root. |
| s120b | "To his mouth": the radio stops at his chest and is cut by the lower edge. | 15 cm higher. |
| s128c | The boss's finger comes from the upper edge without a sleeve. | Dark cuff in the picture. |
| s138b | Desk and lift are there twice, once behind the glass leaf, once in the opening. | Leave out the one behind the glass. |
| s106b, s132 | RAY and NIGHT LOG cut in half by the lower edge. | Whole or not there. |

## For the guard
1 a thing with a minus `near` is painted behind a person who stands behind it (s108a). 2 a hand and its sleeve that do not touch, the open end of a sleeve inside the picture (s100a, s135a). 3 something painted freely with `R.over` that a box of the room covers (s110b). 4 `chair:0` or no "you" while the camera looks over the desk to the lift (s113). 5 a person who sits in one shot and stands somewhere else in the next (s102a).

## Movement
Shots with an entry only in "Small" are ok here: nothing moves wrongly in them.
| shot | who or what moves, and why | verdict |
|---|---|---|
| s73a | second hand runs, camera comes closer, whole dial, 5:44 | ok |
| s73b | nobody moves, camera backs off from the building | ok |
| s74a | you walk around the desk past the chair and sit down | ok |
| s74b | your hand goes up to the collar | FAULT M (check_1.md): collar pops up in one frame |
| s75 | you nod a little, camera backs off through the door frame | ok |
| s76a | right hand comes and pulls at the left cuff | ok |
| s76b | your hand opens the jacket, you sit, thighs and chair to be seen | ok |
| s77a | one finger slides over the lining to the pocket | ok |
| s77b | the finger follows the edge of the card, its shape comes out in the cloth | ok |
| s78a | fingers go into the pocket and come out with the card | ok |
| s78b | your hand lifts the card in front of the lift | ok |
| s79a | finger presses 4, doors close | ok |
| s79b | the lift goes up 1 2 3, light of the floors passes in the gap | ok |
| s79c | doors open, your hand lifts the radio | FAULT P (check_1.md): her door is only a brown rectangle |
| s82a | your hand comes and lies on the handle | ok |
| s82b | you lift the fist and knock twice, camera closer | ok |
| s83a | your hand brings the card to the lock | ok |
| s83b | light turns green, your left hand presses the handle | FAULT N (check_1.md): door opens before the hand is there |
| s84a | nobody moves, camera slides along the lamp | ok |
| s84b | nobody moves, camera over the desk | ok |
| s84c | camera goes around the desk to the shoe | ok |
| s85 | nobody moves, you stand in the door | ok |
| s86 | you stop in the door, hand goes to the frame | ok |
| s87a | nobody moves, camera slides, the mirrored lamp with it | ok |
| s87b | two shadows of shoes come from the left and stop | ok |
| s88 | page on the lobby desk, lines light up one after another, camera turns | ok |
| s89 | signatures light up one after another, camera turns | ok |
| s90 | light passes, prints appear on the handle | ok |
| s91 | your hand pushes the card into the pocket | FAULT O (check_1.md): wrong hand |
| s92a | camera turns around the dead camera | ok |
| s92b | you stand and breathe, shadow from your feet up the wall, camera slowly closer | ok |
| s93a | camera backs off from the lock | ok |
| s93b | Ray sits, blinks, lifts his eyes to the door | ok |
| s94 | camera turns over the desk | ok |
| s95 | your shadow comes in from the door and lies down beside her foot | ok |
| s96a | the radio light goes on, your hand hangs beside it | ok |
| s96b | your eyes turn from the desk to the open door | ok |
| s98a | radio in your hand, the thumb rests | ok |
| s98b | your eyes go up to the lamp, it flickers once | ok |
| s99 | camera rises over the car to the window | ok |
| s100a | you run down the stairs, hand slides down the rail | FAULT B7 |
| s100b | hand turns the lever, bolt slides back | ok |
| s101a | hand pulls the door open and lets go | ok |
| s101b | Ray stands in the open door, turns his head to you | FAULT B4 |
| s102a | Ray stands in the door, you in front | ok |
| s102b | Ray's face falls, mouth opens after your last word | ok |
| s103 | knuckles get white, head sinks | FAULT 18 |
| s104a | Ray lifts his face, a tear runs, he talks | ok |
| s104b | nobody moves, camera along the car | ok |
| s104c | nobody moves, camera down along the dark windows | ok |
| s105 | your hands with the card shake | ok |
| s106a | Ray talks, the bulb swings and its light with it | ok |
| s106b | his hand lifts the phone into the picture | ok |
| s107 | two figures stand, the bulb swings | FAULT 17 |
| s108a | Ray runs from the door to the window | FAULT 1 |
| s108b | the bars of the signal fill, his eyes get wide | ok |
| s109a | you walk to the chair, steps fit the way | ok |
| s109b | the light of a car passes over the front | ok |
| s110a | the phone rings, your hand takes hold of it | ok |
| s110b | the hand lifts the receiver, camera goes up with it | ok |
| s110c | shadow of hand and receiver passes over the page | ok |
| s111a | Ray walks two steps, a phone at each ear | ok |
| s111b | he holds the second phone up, the seconds run | ok |
| s111c | you sit with the receiver, breathing | ok |
| s112a | the hand brings the receiver down, stops above the forks, takes it away again | ok |
| s112b | left hand sets the log up, right hand lays the receiver behind it and comes back empty | ok |
| s113 | camera slides past the log to the lift, you sit behind | FAULT B6 |
| s114a | your eyes turn from the desk to the lift | ok |
| s114b | the radio comes up, the thumb presses | FAULT B2 |
| s114c | nobody moves, camera to the empty pad | ok |
| s114d | you talk into the radio, red light | ok |
| s116a | static runs, the light flickers, your eyes turn to the lift | ok |
| s116b | radio in your hand, waves while the boss talks | ok |
| s118a | second hand runs, camera closer | ok |
| s118b | light of the lift goes down in the gap, arrow goes on, red light runs down | ok |
| s119a | the lift doors open, the boss stands in front | ok |
| s119b | black shoes step out, camera climbs up the coat, radio in his hand | ok |
| s120a | the boss walks, the lobby passes behind | ok |
| s120b | he lifts the radio to his mouth, camera goes up to his face | ok |
| s121 | the boss talks into the radio | ok |
| s122 | he talks, waves at your belt radio, he lowers his and starts to walk | FAULT B5 |
| s123 | the boss comes around the end of the counter and walks along it | ok |
| s124 | he tilts his head, you sit | ok |
| s125a | he walks along the counter, his hand on the wood | ok |
| s125b | he talks, camera closer | ok |
| s125c | nobody moves, camera closer to log and receiver | FAULT B6 |
| s126 | his hand comes over the counter | FAULT 16 |
| s127 | you lift both hands | FAULT 15 |
| s128a | he talks, then laughs without a sound | ok |
| s128b | nobody moves, camera around the handle | ok |
| s128c | his finger taps twice on the log, the log shakes | FAULT B3 |
| s129a | he leans in and talks | ok |
| s129b | shadow bars of the door frames pass over your back | ok |
| s130a | his eyes go to the side, the smile goes | ok |
| s130b | camera goes down over the log to the phone and stays on the empty forks | FAULT B1 |
| s131 | his eyes open wide, sweat, he talks | ok |
| s132 | your hand takes the receiver from behind the log and lifts it | ok |
| s133a | he steps back and lifts his hands, waves at the receiver | ok |
| s133b | Ray talks, a phone at each ear, first blue light on the ceiling | ok |
| s134a | the boss runs to the doors, cut while he still runs | ok |
| s134b | he runs against the glass and grabs the handles | ok |
| s135a | his hands tear at the handles, camera tilts up | ok |
| s135b | he stands at the doors, camera backs off | ok |
| s136 | blue light turns, his shadow swings over the floor | ok |
| s137a | minute hand jumps to twelve | ok |
| s137b | light turns green, camera goes down, a policeman pushes the doors open, the boss stands aside with hands up | ok |
| s138a | Ray walks beside the rolling stretcher | FAULT 8 |
| s138b | Ray and the stretcher come out into the street | FAULT 8 |
| s139a | the cuffs close, the chain swings | FAULT 7 |
| s139b | camera goes up from the receiver to the boss, blue light passes over him | FAULT B6 |
| s140a | a hand comes, takes the page at its edge and lifts it | ok |
| s140b | the hand turns over and the page with it | ok |
| s141a | the hand lets go, a shadow covers the page | ok |
| s141b | light creeps over the edge of the page | ok |
| s142 | light passes over rule 8, each word gets sharp on its word, fade out | ok |
