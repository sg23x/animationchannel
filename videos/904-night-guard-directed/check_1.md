# Check of 904, first half (s1a to s72b), before the render. 25 December 2026
Looked at: all 115 shots as strips, a picture every 0.35 s with the subtitles, then 389 single pictures in large, close strips of every hand, walk and run. The ten shots that were being repaired (s16a, s23, s32a, s32b, s37b, s39b, s57a, s60a, s65a, s72a) were checked last, in the version of a.js 04:54 and b.js 04:51.
Guard: 230 scenes, every frame, 0 faults (my run 04:52 to 04:56; a.js was saved again at 04:54, `guard.json` of 05:03 also says 0). **The guard sees none of the faults below.**

**Result of the first look: fail. 25 faults, 15 of them against the hard rule.** The number after the shot is film time, then the place in the shot.

## Second look, 05:18 to 05:25 (a.js 05:17, d.js 05:12, e.js 05:17)
Looked at: 37 repaired shots, s27b, and the 8 new ones of e.js, strips every 0.35 s and about 250 single pictures, the cuts before and after them. Guard on these 45 shots alone (05:24): 0 faults. `guard.json` of 05:16 still has one fault for s11b and is older than a.js, b.js, c.js, e.js: run it again for the whole film.
**Result: 36 of 45 ok. 9 still wrong.** All other shots of the table (b.js) were not looked at again, their verdict is still the one of the first look.

| | shot | time | what is wrong | how to repair it |
|---|---|---|---|---|
| A | s127 | 7:46.9 (first frame) | his hand lies big on the counter in the last frame of s126, in the next frame it is gone and both arms hang down | hand still on the counter at the start of s127, he pulls it back in 0.3 s, or it stays |
| B | s20a | 1:18.3 (@.75 to @.85) | the keyhole fades in out of nothing in the glass (my first repair text asked for it after YOUR SIDE, that was wrong) | it is there from the first frame, dim and blurred, only the camera or the light brings it out |
| C | s126 | 7:45.0 (@.39) | his arm changes in one single frame from the flat coat arm to a thick sleeve with folds | the reaching arm from the first frame, hanging, or the change while it is behind the counter |
| D | s103 | 6:18.8, whole shot | the arm is broken: elbow at the right, the cuff is a loose block, its left end is cut open in front of the window | forearm in one line from the elbow to the wrist, cuff on its end |
| E | s35b | 2:19.8 to the end | the hand at the radio is a round ball with a finger, the sleeve goes past it to the lower edge | hand on the end of the sleeve, fingers around the radio as in s48a |
| F | s138b | 8:26 to 8:28 | a stranger with a beard stares at us, bigger than Ray and in front of the stretcher. Skill `story`: police and passers-by have no face | front man from the shoulders down or cut by the edge, the one behind with his head down under the cap, or only his shape |
| G | s42 | 2:44.9 to 2:47 | the handle is a white slab like a label, one frame before it was a silver lever with a plate and your hand on it. For 2 s only a brown door and a red dot | the lever of s41b, your hand lets go of it, then the eyes go down |
| H | s25a | 1:35 to 1:39 | on the word CAMERAS a gray box with slits and a label: a heater or a loudspeaker, no lens. From 1:37.5 on it covers the S of SECURITY and touches your head | box from the side so that the lens shows, 0.3 m more to the left |
| I | s35a | 2:17.7 to 2:18.5 | on "you hear a small voice" the receiver is cut in half by the lower edge, scraps of the lines stand around the red phone | camera 5 degrees lower so that receiver and lines are whole, or no lines at all |

Small, not a must: the shadow in s14a still has a flat hat and a torn edge at the end. Ray has a bald spot from behind in s30a, s53b, s54, s65b, s72b, and none in s138a.

## Third look, s50 to s99, 05:27 to 05:42 (b.js as it is on the disk: 05:23)
Looked at: the 17 shots of s50 to s72b and the 16 of check_2.md that had a fault, and s52a, s53b, s72a: strips every 0.3 s, all frames compared by a program for jumps, every 0.04 to 0.08 s where something is taken, opened or hit, about 150 pictures in large, the cuts before and after them.
**Result: 28 of 36 ok. 8 shots still wrong.**

| | shot | time | what is wrong | how to repair it |
|---|---|---|---|---|
| J | s60c, s61, s62 | 3:52.2, 3:54.4, 3:56.9 (last 0.25 s of each) | Ray's run ends in a stand: legs together, arms hanging, he still slides forward, then he runs again in the next picture. The path of `walk()` is at its end before the cut (1.24 of 1.25 s, 2.15 of 2.21 s, 2.54 of 2.62 s). Also: at the end of s60c he is 2.2 m from the door, in the first picture of s61 5.7 m | end point of all three paths 0.6 m further on, so that the cut comes while he runs. s60c: he starts later (about 0.35 s) and is still 3 m or more from the door at the cut, s61 starts there |
| K | s63 | 3:58.0 to 3:58.7 | in the last frame of s62 Ray fills half of the gap. In s63 the open gap is in the picture beside your head and it is empty, only light. The lines of the hit stand around your head, as if you had hit the head | Ray's black shape in the gap until the door is shut. Lines 0.3 m lower, at the shoulder |
| M | s74b | 4:35.7 (@.30) | a green board jumps out of the collar in one single frame, when the hand is still at the chair back (`if(k>.6)`) | the collar grows from its own shape while the hand pulls, only when the hand is at the neck |
| N | s83b | 5:08.3 | the bright gap along the door opens with the green light, 0.45 s before your hand is on the handle: the door opens by itself | `on` for the gap and the light on the floor from 1.0 to 1.2 s, together with `pr`. The green light stays on its word |
| O | s91 | 5:35.4 to 5:38 | wrong hand: your right arm (left in the picture) has a left hand, the thumb is on the wrong side. The sleeve starts with a straight cut edge in the middle of the jacket | mirror the hand, start of the sleeve outside the jacket or under the lower edge |
| P | s79c | 4:58.7 to 5:00 | on HER DOOR a plain brown rectangle on flat green: no handle, no sign, no line of light, no floor. In s82b the same door has all of it | the corridor and the door of s82b behind the lift doors |

Small, not a must: fine lines like graph paper in soft shadows and lights: s76a right of the cuff, s68b around the lock plate, s83b under the handle (`soft` or the tiles of `onto`). s53b: the key is longer than his head and the fist is behind the ring, not around it. s52b: the lines of the white page from s52a are gone.

## First look: must fix, worst first
| no. | shot | time | what is wrong | how to repair it |
|---|---|---|---|---|
| 1 | s68a, s68b | 4:12 to 4:16 | the lock already says LOCKED in red and the bolt is out. You turn it only in s71 (4:24), where it says OPEN again. The decision of the story is given away and then taken back | `lockOn(R,0)` in both shots |
| 2 | s2b, s11a | 0:08, 0:43 | you do not sit: both legs go straight down through the seat, next to the pole, the feet stand in the foot of the chair | legs of somebody who sits: thighs forward under the desk, or the chair back big in front of him so that seat and legs are hidden |
| 3 | s60c, s61, s62, s63 | 3:51 to 3:59 | Ray runs the same way three times. s60c ends with him right at the door, s61 starts 4.7 m behind it, s62 starts at 4.7 m again, s63 at 2.2 m. In s60c the steel door is shut, one cut later it is open a hand wide. Light in the gap: pale blue in s61 and s62, dark blue in s63 | s60c: he starts, ends at least 3 m before the door, door with the gap. s61 z -7.2 to -5.6, s62 -5.6 to -4.2, s63 from -4.2. One color for the gap |
| 4 | s25a to s27b | 1:35 to 1:47 | you walk from the doors to behind the desk (last picture: left of the desk), 8 s later you stand at the glass in front of Ray again, nobody saw you come back | s25a: you stay at the doors and only lift your head to the dead camera |
| 5 | s1a | 0:00.8 (@.64 to @.67) | the red cord is not there, then it pops up from one frame to the next when the hand is on the receiver | draw the cord from the first frame |
| 6 | s19a | 1:13.2 (@.40 to @.41) | his elbow jumps from below to above in one single frame | elbow above from the start, or move it over 0.2 s |
| 7 | s47a | 3:01 to 3:03 | the radio floats: a hand wide beside your body, no belt, nothing holds it | move it to the hip (about 0.2 m to the left), let jacket or belt cover its edge |
| 8 | s39b | 2:34 | the receiver hangs in the air at the right, no hand on it. Your right hand is on the cord | receiver leaves the picture at the upper edge towards your ear, or a hand on it |
| 9 | s9a, s9b, s35c, s39a, s43 | 0:34, 0:36.6, 2:21, 2:32, 2:49 | the red phone. s9a and s35c: its lower half is sunk in the desk top. s9a: the cord ends on the bare wood a hand before the phone. s9b: the cord ends in the open behind the receiver. s35c, s39a, s43: no cord at all, s37a, s37b, s45, s47b have one | phone in front of the desk edge line (as in s37a, there it stands right). Cord always from phone to receiver |
| 10 | s41b, s51a, s35b | 2:44.6 (@.9 to end), 3:11 (@0 to @.35), 2:20.5 (@.5 to end) | arms. s41b: your green arm ends in the open above the lower edge. s51a: a piece of sleeve lies beside the hand with a gap, the arm is not on it. s35b: two sausages next to the radio, no hand | arm longer, out of the picture. s51a: `sleeveArm` from the wrist. s35b: a whole hand taps the radio |
| 11 | s41b to s42 | 2:44.9 | at the end of s41b the line of light is whole, in the next frame two shadows of shoes stand in it. And Nora has been dead since last night: who walks in there? A viewer will ask that at the end | no shoes: the light only flickers or gets brighter on BUT. If the shoes are meant, the main agent decides, and they stand in s41b too |
| 12 | s48b, also s14a | 3:06.7, 0:53 | a shadow comes across the lobby floor while you sit under the desk. The head is flat like a hat, the edges are torn: a stranger thinks the boss walks in | leave the shadow out, let only the word fade. s14a: head rounder, `floorShadow` with more pixels |
| 13 | s37b to s48b | 2:25.8, 3:06.6 | LEAVE is gone in s37b (whole door in the picture) and there again 40 s later | s37b and s43: the word faded (`fog` as in s48b, a little stronger), or no word in s48b |
| 14 | s53a | 3:20 (@0 to @.45) | Ray slides towards us: arm hangs still, no steps to be seen, legs cut above the knee | arm swings with the walk as in s44a, camera lower or farther so that the knees are in the picture |
| 15 | s63 | 3:58.3 | the voice says "throw your shoulder", you stroll to the door, lift both hands like somebody who gives up, the right hand lies on the wall beside the door | the last two steps are a run, body turned sideways, shoulder hits, both hands down, lines at the shoulder |
| 16 | s9b | 0:36.6 | receiver and phone on plain brown wood, nothing else: this is what he called "very very plane and basic" | camera low so that lamp, doors and Ray stand behind them, as in s1a |
| 17 | s20a | 1:16.3 | "no keyhole on your side" and the first thing in the picture is a big keyhole, as sharp and near as the plate. The black smudge around the fingertip looks like a hole in the plate | keyhole only as a dim blurred shape behind the glass, after YOUR SIDE. Shadow of the finger small, below it |
| 18 | s11b, s56a, s69 | 0:45, 3:32.8, 4:16 | your whole back without the word SECURITY, one shot after it was there. s11b: no head, only the neck. Radio: right hip in all shots, middle of the back in s56a, left hip in s69 | word on it, s11b camera a little higher, radio on the right hip |
| 19 | s65b, s26a, s71 | 4:05.9, 1:41.6, 4:24.5 | the lines of the hit hang in the air after the fist has gone back (s26a over his face). s71: they stand between lever and bolt | lines 0.12 s, at the knuckles. s71 where the bolt goes in |
| 20 | s13, s4b, s35a, s19a, s19b | 0:50, 0:16.7, 2:18, 1:13, 1:14 | words. s13: RAY is cut by the upper edge while the boss says "Ray?". s4b: the post covers the phone on PHONE AT HIS EAR. s35a: LEAVE slides out at the top, half letters. s19a and s19b: RAY cut by the lower edge | s13 starts 0.15 m higher, s4b post 0.3 s earlier away, s35a camera 5 degrees up, tag in or out |
| 21 | s50, s56b, s58, s64, s3 | 3:09, 3:34, 3:41, 4:00, 0:12.6 | the boss talks and there is only a wifi sign in the picture, no radio. s3: lines only on one side, right beside the street lamp (known fault: the lamp seems to ring) | radio at the lower edge, lines on both sides of it. s3: both sides, away from the lamp |
| 22 | s28b | 1:52.7 | no chair to be seen, only a faint square around the jacket: a body without a head at a desk | camera higher or to the side: chair back, seat and pole visible, collar over the corners of the back |
| 23 | s55b | 3:30 to 3:32 | the dust is white balls that fly up to the knee, rings on the floor like in water | a tenth of the size, gray, 3 cm high, out of the joints of the tiles, no rings |
| 24 | s46b, s10a | 2:59.5, 0:38 | s46b: the thing in front is a blue wedge, nobody sees a car. s10a: too dark for a phone (mean 30 of 255, the car is gone) and the only lit window is already there, s14b is to find it | s46b: roof, windshield, mirror, black. s10a: amb and moon light up by half, window dark or out of the picture |
| 25 | s32a, s32b | 2:05.8, 2:07 | the fist is as big as his head and looks like a punch with a button on it, sharp and brown while his arm is pale in the fog. s32b uses the same drawing for "behind you". Black scraps of LEAVE at the lower edge of s32a | two thirds of the size, forearm behind it with the same fog. s32b: finger to the side, past your head, eyes too. s32a a little lower or higher |

## Small things
- s26b, s29: the tears look like a spoon and like two matches. Thin line, one drop, no white oval under the eye.
- s15a, s15b: Ray without the phone at his ear, before (s13) and after (s16a) it is there. He has to hear the boss: phone at the ear. s22b starts with the phone at the ear, in s21 it hangs in his hand: let him lift it.
- s15b: his head is cut by the upper edge all the time and he stands beside the handles, not between them.
- s53b: he shows the key and the door behind him is already open and black.
- s52b: the hours 11 PM to 5 AM and the lines on the left page (last picture of s52a) are gone.
- s58, s27a, s25b: an open raised hand is a wave. s58: fist or fingertips on the door.
- s7b: your right hand hangs at the hip, it holds the receiver at the right ear in s2b and s3.
- s56a, s56b: in s56a you face the stairs door already, s56b starts with a look at the glass and turns to it.
- s35a: "you hear a small voice" and you do not move at all. Turn the head on VOICE.
- s60c, s53b, s54, s65b, s72b: the bald spot with its dark rim looks like an open skull (library: no rim, softer edge, smaller).
- s72a: the shadow of the hand is a round dark plate beside it. s66b: his mouth leaves the picture while he speaks. s44a (@.12, @.5): his right hand looks out under the jacket without an arm.
- s40, s14b: the same window, once with curtains and lamp, once empty yellow.
- s1c, s24b, s51a, s51b: a cut line of text at the edge (rule 6, NIGHT GUARD, NIGHT LOG).
- Same picture again: only the eyes in s16b, s22b, s26b, s44b, s66b. s30b, s31, s32a, s32b: four times straight on at Ray from inside.
- Dark at the end: s59b, s54 (both meant, but the last half second shows nothing), s60a: the shoes are hardly to be seen.

## Good
s4a, s5a, s6, s10b, s12, s16a, s17, s20b, s21, s22a, s23, s30a, s34b, s38a, s43, s44b, s45, s52a, s57a, s59a, s70: clear, something happens, deep rooms.

## Movement
Letters A to I: second look, J to P: third look. All faults of the first look (numbers) were looked at again.
| shot | who or what moves, and why | verdict |
|---|---|---|
| s1a | your hand comes from below, lifts the receiver, the cord hangs from it from the first frame | ok |
| s1b | camera goes back through the glass, Ray's black head comes in at the left | ok |
| s1c | camera falls to the page, bar runs over rule 5 | ok |
| s2a | camera rises, your shadow with the receiver on the wall | ok |
| s2b | you sit, legs under the desk, slow camera from the ceiling | ok |
| s3 | your eyes turn from the wall to the door, receiver in your hand, lines on both sides | ok |
| s4a | camera follows the shadow up to Ray | ok |
| s4b | camera slides past the post to his face, phone free on the word | ok |
| s5a | camera goes past the bars to the tag, then up to his face | ok |
| s5b | camera from the clock down to Ray | ok |
| s6 | bar over rule 7, eyes go up to Ray | ok |
| s7a | camera closer behind Ray, he stands | ok |
| s7b | radio light and lines | ok |
| s9a | your hand lays the receiver down, cord follows from the phone | ok |
| s9b | camera slides over the lying receiver, phone and Ray behind | ok |
| s10a | camera tilts from the roof down to the street | ok |
| s10b | your fist with the radio in front of the lift, camera slides | ok |
| s11a | light of a passing car turns over the floor, you sit | ok |
| s11b | red light goes out, camera slides, chair back in front | ok |
| s12 | you lift the radio to your mouth, Ray in front stands | ok |
| s13 | camera up from the tag to his face, he looks down | ok |
| s14a | shadow of a man grows towards the door | ok |
| s14b | camera climbs the wall to the lit window | ok |
| s15a | he lifts his head into the light, phone at his ear | ok |
| s15b | camera goes back from the handles, Ray stands | ok |
| s16a | camera from your hip to Ray, he shakes his head | ok |
| s16b | camera slides from the phone to his eyes | ok |
| s17 | his hand comes in and closes around the bar | ok |
| s18a | you get up, page goes down out of the picture | ok |
| s18b | you walk to the doors | ok |
| s19a | he pulls the bar, leaf shakes, elbow stays above | ok |
| s19b | your hands go flat on the glass and push | ok |
| s20a | your finger slides over the plate | fault B: a keyhole appears out of nothing |
| s20b | camera goes back, Ray's back comes in | ok |
| s21 | your hand lifts the radio, light goes on | ok |
| s22a | camera turns to clock and lock box, radio lines | ok |
| s22b | eyes get wide, the phone sinks | ok |
| s23 | second hand runs, red part grows, camera turns level | ok |
| s24a | hand into the pocket and out, empty | ok |
| s24b | camera falls to line 2, bar runs | ok |
| s25a | camera of the film sinks behind the dead camera, you stand at the glass | fault H: not to be recognized as a camera, SECURITY cut |
| s25b | eyes from the dark screens up to Ray | ok |
| s26a | he knocks twice, lines gone with the fist | ok |
| s26b | camera up to the eyes, one tear runs | ok |
| s27a | your eyes turn away to the wall | ok |
| s27b | your hand pulls the collar shut | ok |
| s28a | other hand pushes the sleeve back, it falls over the hand again | ok |
| s28b | your shadow comes up over the jacket on the chair | ok |
| s29 | he breathes, the fog grows | ok |
| s30a | he writes L and E on the glass | ok |
| s30b | his finger finishes the word, camera back | ok |
| s31 | slow push, he looks through the word | ok |
| s32a | his hand comes up and points | ok |
| s32b | his arm goes up, finger turns to behind you, eyes follow | ok |
| s33 | you turn around fast, then slowly closer to the lift | ok |
| s34a | you turn back fast, the word stands there | ok |
| s34b | camera goes back from the word to the empty light on the ground | ok |
| s35a | camera sinks, you stand still | fault I: receiver and its lines cut by the lower edge |
| s35b | camera closer, your hand taps the radio | fault E: a ball with a finger, not joined to the sleeve |
| s35c | you come in from the right behind the desk | ok |
| s37a | your hand takes the receiver to your ear, cord follows | ok |
| s37b | your eyes go down behind the desk, the word stays on the glass | ok |
| s38a | Ray talks, breath in the cold | ok |
| s38b | camera turns past the pillar, nobody there | ok |
| s39a | you sit on the floor and talk, slow push | ok |
| s39b | your hand closes around the cord and pulls it tight | ok |
| s40 | Ray talks, camera goes up to the window | ok |
| s41a | you walk along the corridor, light flickers | ok |
| s41b | your hand presses the handle twice, it stops | ok |
| s42 | eyes go from the red light down to the light under the door | fault G: other handle than in s41b, 2 s almost empty |
| s43 | your eyes go up from the desk edge to the ceiling | ok |
| s44a | Ray walks from the dark into the light and stops | ok |
| s44b | he shuts his eyes | ok |
| s45 | slow turn from above, you sit on the floor and talk | ok |
| s46a | he nods and talks | ok |
| s46b | camera slides behind the car, Ray stands | ok |
| s47a | radio light and lines, radio at the hip | ok |
| s47b | left hand comes and closes over the mouth cup | ok |
| s48a | thumb on the radio, light off | ok |
| s48b | the word on the glass fades | ok |
| s50 | your hand comes up and lies down on the log, radio light and lines | ok |
| s51a | the pen signs the last line, arm on the hand | ok |
| s51b | finger runs down along the names, bars follow | ok |
| s52a | your hand turns the page back | ok |
| s52b | camera slides over the empty page | ok |
| s53a | Ray comes along the wall, steps and arm to be seen | ok |
| s53b | his hand lifts the key, it glints | ok |
| s54 | he goes into the dark, light goes out | ok |
| s55a | second hand runs, nothing else, this is meant | ok |
| s55b | four steps from below, a little dust out of the joints | ok |
| s56a | radio light and lines, your hand comes to the radio | ok |
| s56b | your eyes turn to the stairs door, two steps | ok |
| s57a | you creep back under the desk | ok |
| s57b | your shadow stands still, second hand runs | ok |
| s58 | black figure lifts its fist to the door | ok |
| s59a | the door opens, you stand in the light | ok |
| s59b | you go down the stairs, hand on the rail | ok |
| s60a | your legs come down step by step, feet on the steps | ok |
| s60b | Ray turns his head | ok |
| s60c | Ray runs to the steel door | fault J: stands still at the end, then starts 3.5 m further back |
| s61 | you run to the door, fists swing, Ray in the gap | fault J: Ray stands still at the end |
| s62 | your hand next to the gap, Ray comes | fault J: Ray stands still at the end |
| s63 | you run and hit the door with your shoulder, it goes shut, dust falls | fault K: Ray is gone from the open gap |
| s64 | your hand on the lever, light flashes, radio lines | ok |
| s65a | his shoes come and stop at the steel | ok |
| s65b | he knocks twice, lines at the fist, gone at once | ok |
| s66a | he talks, eyes down | ok |
| s66b | he lifts his eyes | ok |
| s68a | your eyes go down, hands go into the sleeves, lock says OPEN | ok |
| s68b | shadow lifts one arm, the sleeve hangs, lock says OPEN | ok |
| s69 | camera from your back to the red light on the right hip | ok |
| s70 | camera creeps to the line of light | ok |
| s71 | hand turns the lever, bolt slides over and hits | ok |
| s72a | your hand lies on the steel, eyes go up a little | ok |
| s72b | his fist opens and sinks | ok |
| s103 | he holds the frame, head sinks, eyes close | fault D: arm broken at the cuff |
| s107 | Ray lifts his finger, you listen, radio light comes on | ok |
| s108a | Ray runs in through the open door, stops, lifts the phone | ok |
| s126 | the boss reaches over the counter | fault C: arm changes in one frame |
| s127 | you lift both hands | fault A: his hand is gone after the cut |
| s138a | two helpers and Ray walk, the stretcher rolls between them, camera follows | ok |
| s138b | the same from the street, Ray's hand stays on the cover | fault F: helpers with faces |
| s139a | a hand in a blue sleeve closes the second cuff and leaves | ok |
