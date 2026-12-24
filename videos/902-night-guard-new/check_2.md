# Check of 902, second half (s64 to s142), before the render
Looked at: a picture every half second of all scenes, then strips of 0.05 to 0.15 s for every hand, walk and turn (s65, s68, s71, s74, s76 to s79, s82 to s89, s95, s99, s100, s103, s105, s107, s108, s110, s112, s118 to s121, s123, s126 to s128, s130, s133 to s142). Guard: still valid for these files, 0 faults.
**Verdict: not ready. 14 must-fix faults.** The guard cannot see any of them: they are things that appear, hands that touch nothing, and pictures that say something else than the voice.
Time = minute:second in the film, then the second inside the scene.

## Must fix, worst first
| no. | scene, time | what is wrong | fix |
|---|---|---|---|
| 1 | s140 8:38.8 (3.3 s), s141 all 6 s, s142 first 0.4 s | **The last twist is given away.** When the page turns, "8. Hire someone nobody will believe." can be read in full light, 9 seconds before the voice says it, and it stays readable in the shadow of s141. | Draw `rule8` with k 0 (no text at all) in s140 and s141. At most the red "8." may show at the end of s141. The words come only with the light in s142. |
| 2 | s136 8:17.0 (0.1 s), also s137, s138 | **The police car pops up from one frame to the next**, and nobody would know it is a car: a black box with a blue ball floating above it. | In `street()`: a real side view (body, windows, two wheels, a flat light bar on the roof). It rolls in from the left edge of the glass in s136, or it stands there from frame 1. The blue light grows with it. |
| 3 | s78 4:47.8 (0 to 0.8 s) | **The card climbs out of the pocket by itself.** The hand is a fist on the outside of the pocket, a hand's width below the edge, and touches the card only when it is already out. | Thumb and fingers pinch the top edge of the card above the pocket from frame 1 and go up with it, at the same speed. |
| 4 | s108 6:35.8 (1.93 s) | **The phone pops into Ray's hand** from one frame to the next when he stops. | He holds it during the whole run (same `cellIn` hand in the walk), then only lifts it. |
| 5 | s126 7:45.5 (from 1.5 s), forearm from 0 s | "Give me the note": the hand is bigger than his face, hangs down with the fingers to the side and the forearm lies across his chest. A stranger sees a man looking at his watch. Before that the forearm is a lighter tube stuck to the elbow. | The arm comes straight from the shoulder to us, palm up, fingers towards us, hand at most 1.3 times normal. Sleeve in the color of the coat. |
| 6 | s128 7:52.6 (3.8 s) | "Your name is in the book": the hand hangs from the elbow without a forearm, the finger points at the counter next to him, not at the book. | Whole arm visible, stretched over the counter to our right, finger towards the standing log. |
| 7 | s118 7:17.4 (2.2 s) | He is coming **down**, but a dark down arrow turns into a bright **up** arrow. The arrow flips. | Keep the down arrow and let the same one light up (new state in `building.js`, `arrow:-1`, also for s119 to s121). |
| 8 | s120 7:25.0 to 7:26.2 (1.0 to 2.2 s) | "He's holding a radio": exactly then the radio is below the edge of the picture, no radio to be seen. | Hold it at belly height from the start (y about -980) or start the camera lower and wider. Then lift it 10 cm higher than now, to the mouth: it stops at the scarf. In s121 it is even at the shoulder. |
| 9 | s123 7:32.9 (0.1 to 1.0 s) | The boss walks in with his arms crossing over each other in front of his belly, then both far out like an ape. | Smaller arm swing, hands stay on their own side of the body (or one hand in the coat pocket). |
| 10 | s87 5:19.2 (all) | Your fist is held in the empty air in front of the door frame, 70 cm away from the door and beside the handle. | Stand closer (z about -4.1), hand on the handle (screen point of the handle as in s82), or both arms down. |
| 11 | s138 8:24.1 (all) | "They carry Nora out": the stretcher looks as if it rolls by itself. Nobody is at its end, and Ray's right hand is hidden behind the sheet. | Put his hand on top of the sheet where we see it, better: he pushes at the near end. |
| 12 | s65 4:05.0 (3.5 to 4.6 s), s82 5:04.6 (4.1 to 4.6 s) | "Two soft knocks" and "you knock": the fist goes up and then stands still, the knock is 1 cm. It looks like a raised fist. | Two clear hits: 5 to 6 cm to the door and back, on the words. In s65 the fist beside the head, on the door, not in front of his shoulder. |
| 13 | s89 5:30.0 (2.8 s to the end) | "Seven times": the seventh name (5 AM) is never fully in the picture, it is cut in half by the lower edge. Only six can be counted. | Zoom 1.35 instead of 1.62, or move the book up by 60, so that 11 PM to 5 AM are all in. |
| 14 | s95 5:51.1 (all) | Your shadow is a ball on a body without a neck, with a darker lens where the two overlap. It looks like a gray ghost or a user icon, in the line that has to hurt. | One single shape with a neck, darker (.75), soft edge. |

## Nice to have
| scene | what | fix |
|---|---|---|
| s136 from 1.0 s | The boss stands with his hands on his hips, as if he enjoys the view, while the police arrive. | Arms hang (default hands), or he stays at the handles, one step back. |
| s65, s138 | From behind Ray has a gold belt buckle on his back. With the bald spot he looks like a man without a face for a moment. | No buckle when `back:1`. |
| s130 | Only here the receiver has a cord (missing in s110, s112, s127, s133). A red ribbon hangs out under the log, in s113 it is at the top. | Leave out cord and ribbon, or draw the cord everywhere. |
| s110 2.1 s | The hand comes in as four fingers on a stick, no palm. | Closed hand until it is on the receiver. |
| s108 | A light spot runs along the wall with Ray. | Fixed light in the room. |
| s99 (also s38, s44) | The house has two floors, she is on floor 4. The black car sinks out of the picture while the voice says "he's the one who did it". | Two more rows of windows, light in the top one. Camera tilts less, car stays in. |
| s103 | The fingers lie on the wall next to the frame. | 25 px to the left, on the dark frame. |
| s124 | Only your head, it seems to lie on the desk. | Camera a bit lower, so that the shoulders are in. |
| s142 1.0 s | All words are readable while the voice is still at "Rule 8". | Light on the 8 first, on the words from "hire". |

## Movement
| scene | who or what moves, and why | verdict |
|---|---|---|
| s64 | belt radio, waves only while the boss talks, small sway of the running body | ok |
| s65 | Ray runs the last meter to the closed door, stops, lifts his fist | FAULT 12: the two knocks cannot be seen |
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
| s78 | the card comes out of the pocket | FAULT 3: it moves by itself, the hand is outside the pocket |
| s79 | the lift goes up 1 to 4, doors slide open, waves while the boss talks | ok |
| s82 | your hand on the handle, shakes it twice, goes up to knock | FAULT 12: the knock cannot be seen |
| s83 | your hand brings the card to the lock, red turns green | ok |
| s84 | camera goes from the desk around its corner to the shoe | ok |
| s85 | nobody moves, camera a little closer | ok |
| s86 | nobody moves, camera a little closer | ok |
| s87 | you stand still, camera comes closer from behind | FAULT 10: the fist touches nothing |
| s88 | light bars run over the seven rules | ok |
| s89 | bars run over the names | FAULT 13: the seventh name is cut off |
| s90 | light passes, four prints appear on the handle | ok |
| s91 | your hand brings the card up in front of the jacket | ok |
| s92 | nobody moves, camera closer to the dark screens | ok |
| s93 | Ray stands in front of the locked door, blinks, lowers his head | ok |
| s94 | empty lobby, only the camera glides down | ok |
| s95 | you step in, your shadow with you | FAULT 14: the shadow does not look like one |
| s96 | the radio light goes on with the click, waves while the boss talks | ok |
| s98 | radio in your hand, quiet | ok |
| s99 | nobody moves, camera tilts up to the lit window | ok |
| s100 | your hand comes, turns the lever back, the bolt slides in | ok |
| s101 | Ray stands in the open door, you come closer | ok |
| s102 | you and Ray stand, his face falls | ok |
| s103 | Ray holds the frame, lowers his head, closes his eyes | ok |
| s104 | Ray talks, looks to the side on "car" | ok |
| s105 | you hold up the card, Ray looks at it | ok |
| s106 | Ray talks, camera closer | ok |
| s107 | Ray nods, you stand | ok |
| s108 | Ray runs in from the door, around the desks, stops, lifts the phone | FAULT 4: the phone pops into his hand |
| s109 | you sit and wait, the head turns a little | ok |
| s110 | the phone rings, your hand takes the receiver off, ringing stops at the touch | ok |
| s111 | Ray talks with a phone at each ear | ok |
| s112 | your hand puts the receiver behind the standing log and comes back empty | ok |
| s113 | receiver behind the log, listening waves, slow push | ok |
| s114 | radio comes up in your hand, thumb presses, light goes on | ok |
| s116 | static on the display, then waves while the boss talks | ok |
| s118 | camera goes up to the arrow, the light goes on | FAULT 7: the arrow flips and points up |
| s119 | doors slide open, the boss walks out, steps match the way | ok |
| s120 | the boss lifts the radio | FAULT 8: the radio is out of the picture when it is named |
| s121 | the boss talks into the radio | ok |
| s122 | belt radio, waves with his words | ok |
| s123 | the boss walks to the middle of the counter and stops | FAULT 9: arms cross and spread |
| s124 | the boss waits, you sit in front of him | ok |
| s125 | the boss talks, turns to you on "this morning" | ok |
| s126 | the boss holds out his hand | FAULT 5: giant hand, wrong arm |
| s127 | your two open hands over the desk | ok |
| s128 | the boss lifts his hand to point | FAULT 6: no forearm, points at the wrong thing |
| s129 | the boss leans in and talks | ok |
| s130 | nobody moves, slow push to the empty hook | ok |
| s131 | the boss looks from the phone to you, eyes wide | ok |
| s132 | bar on rule 5 | ok |
| s133 | you hold up the receiver, waves while Ray talks, the boss stares at it | ok |
| s134 | the boss runs from the counter to the glass door, takes the handles | ok |
| s135 | he pulls, the handles shake with his hands | ok |
| s136 | blue light comes, he lets go of the handles | FAULT 2: the police car pops up |
| s137 | the clock reaches six, camera goes down, the doors open, the boss stands aside with his hands up | FAULT 2: the car is a box with a ball (the doors and he are ok) |
| s138 | Ray walks beside the stretcher, out through the open doors, nothing is touched on the way | FAULT 11: nobody visibly pushes it (and the car of fault 2) |
| s139 | cuffed hands, blue light flickers and fades | ok |
| s140 | a hand takes the page and turns it over | FAULT 1: rule 8 can be read |
| s141 | light creeps to the page | FAULT 1: rule 8 can be read |
| s142 | light runs over rule 8, slow push, fade out | FAULT 1: readable before the voice (first 0.4 s) |
