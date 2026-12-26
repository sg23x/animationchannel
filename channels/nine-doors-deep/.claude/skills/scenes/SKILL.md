---
name: scenes
description: Turn a script into scenes: shots, pace, camera, movement. Use when building a video's scenes.
---

# Scenes (2 hours for a full video, 2.5 with new places)
**Where the pictures of this channel are:** `videos/001-first-emperor/scenes/art.js, place.js, place2.js, place3.js, place4.js` (light, torch, clay army, the map of the tomb, passages, gate, hall, falling pieces, old photographs). `write_script.py` and `make_sound.py` in the same folder write `script.json` and `sound.json`: copy both for the next video.
- **One map for the whole film** (`site()`): the same hill from the side, always the same measures, more of it visible with each door. Nobody gets lost. Nine small doors in the upper right show how deep we are.
- **A cut to another picture with people in it is a new shot** in `script.json`, never a switch inside a shot: the guard stops it.
- People who stand still in front of a painted picture go through `stands('why', …)` or `man(…)` in `common.js`.
- **What the checker found in the first version of video 1, look for it first:** rooms that change their order from shot to shot (draw a plan of the place before the first scene); light where nobody can have lit it; a thing of 30 metres drawn as big as one of 50; carts without horses, chalk without a hand, holes without a digger; tools that never touch the ground; feet that slide when the camera moves (the foot stays on its stone, the camera moves); a light that jumps back and starts again; heads and feet cut off; the same picture longer than 5 seconds.
- `cam()` in `art.js` never shows the edge of a picture. `travel()` in `place3.js`: horses, wheels and ground move at one speed. To pass along, move the camera (`pan`), never the carts.
- After the render: `python3 library/tools/jumps.py VIDEO FILM.mp4` lists every moment where a part of the picture changes at once.
- A hand that writes, a scan, a counter: look at every frame where it starts a new line. It must not jump.
**Nine doors:** every door has its own light and its own color, darker and warmer the deeper you are. At the start of a door the viewer sees where he stands: one short cut through the whole place with the doors behind him lit and the next one dark (this map is the only flat side view that is allowed, at most 3 seconds). A small DOOR 4 OF 9 upper left for the first 4 seconds. What is only written or only believed looks different from what is known: like an old ink drawing.
**About 15 minutes need about 330 shots.** Reuse places with another camera and light.
**THE HARD RULE, above all others (owner, 25 December 2026): "These kinds of mistakes can never happen. At any cost."** Nobody and nothing goes through an object, a wall or a person, glides, floats, walks on the spot, jumps, pops up or moves without a reason. Every frame, every video, every test clip.
- **Everybody and everything has a real place in metres.** People stand in a room with `R.card(x,0,z,…)`, never drawn freely over a picture. A face close-up: `closeup('why',()=>…)`.
- **Somebody moves only with `walk(R,from,to,l)`.** It gives place, steps and view that fit together. Never add seconds to a position by hand. Plan the way around the furniture: several corners `walk(R,[[x,z],[x,z],[x,z]],null,l)`.
- **Sitting:** `pose:'sit', seat:` height of the seat in metres (sofa .57, chair .49), feet at y 0. Getting up or sitting down: cut to a new scene.
- **In a car** everything outside stands at a real place on the road: `things:[{x,z,f,who}]`. The car brakes with `drive(l,{v,brake,stop})`. Whoever stands on the road stands still and only gets bigger.
- **Somebody appears** through a door, from behind something, or with a cut. Never in the middle of a picture. With lightning: cut.
- `ok:'why'` on a person or thing switches the guard off for it (a body that is carried, somebody in a bed). Each one is listed for the checker. Use it only when it is true, never to get a pass.
- **After every scene:** `python3 library/tools/guard.py VIDEO s12`. **A scene with a fault is not finished.** At the end the whole video: 0 faults, or `step.py done scenes` says STOP.
- **Pace:** 4-5 seconds a scene on average. Shock cuts about 2, opening and last shot up to 7. Inside each scene the camera drifts or something moves the whole time.
- **Shots:** vary them. Never three wides or three close-ups in a row. Return to a place from a new angle.
- **"You" have no face, ever** (owner, 25 December 2026). Your own eyes with your hands is the normal way. From behind at most one scene in four, never two in a row.
- **Movement:** breathing, blinking, light changes, steam, dust, a hand doing something. No sliding people, no walking without steps.
- **Reuse is normal.** A 9-minute video needs about 110 shots from 6-8 places. Change angle, light, time of day and what the hands do.
- The picture shows what the words leave out. Hide the twist's clues in plain sight.
- Subtitles sit in the lower black bar: keep it empty.
- At most one scene in five is a screen, a paper or an object.
- **Rough film before any new drawing (owner's rule, 24 December 2026, every video).** The whole script with free voices and name tags, over pictures of the new library (`library/flat/`, draw stills with `test.py`), never over pictures of videos 1 and 2 (old look, 25 December 2026). Where nothing fits: a plain dark card with one short sentence of what will be seen. About 9 minutes long, 20 minutes of work. He judges story, order, pace and who is talking. Only scenes that survive are drawn. Tool: `library/tools/rough.py`; `script.json` has `old` (scene of an old film) or `new` and `base` (card) for each line. Look at one picture for every line before he gets it: does the right person talk, is nobody in two places?
- **Show who talks (24 December 2026).** While somebody talks, the picture shows that person, or the thing the voice comes out of (radio with its red light, receiver with sound lines). Never the face of another person: it looks as if he is the one talking.
- **One thing at a time.** No new action starts while somebody talks. The picture changes in the rest after the line, not on the last word.
## Directing (owner, 25 December 2026, about test 902: "The videography is poor. Characters and all are ok but how the scenes are")
The count of that film: in 116 of 133 scenes the camera only drifted forward, people walked in 7, 47 scenes were only an object (the radio 20 times). That is a slideshow. Example of the better way: `examples/directed/shots.md` and `scenes/d.js`.
- **A shot list by the main agent comes before any drawing.** For each shot: where the camera stands and why there, what is big in front, what is far behind, what happens in it, what the viewer knows after it that he did not know before.
- **Something happens in every shot:** a hand takes, a head turns, a shadow arrives, a light goes on, a post slides away from a face. A slow push alone is not a shot. Not more than one shot in four with only a camera drift.
- **Never an empty background, close-ups included** (owner, 25 December 2026: "very very plane and basic"). The phone rings on the desk in the real lobby with lamp, counter and street behind it, not on a brown surface. Your shadow falls on the real wall with the notice board, not on a gray one. Example: s1a and s2a in `examples/directed/scenes/d.js`.
- **The shot list is a file:** `videos/VIDEO/shots.md`, one line a shot, `s9b @BUT | picture` = the cut comes on that word. `python3 library/tools/split.py VIDEO` makes the timeline out of it. About 2.3 s a shot.
- **Three layers:** in at least half of the shots something dark and big stands in front (a shoulder, a door post, a lamp, a hip with a radio), the action behind it, a place behind that.
- **The camera shows it in an order:** first the shadow, then the man. First the name, then the eyes. First the page, then the man the page warns about. Go back or tilt to reveal, do not start with everything in the picture.
- **Change size and height each time:** very close, very wide, from the floor, from the ceiling, from outside through the glass. Never the same camera place twice in 10 shots. Nobody stands in the middle seen straight from the front, unless that is the point.
- **Objects:** at most one shot in six, and the same object at most three times a film. The radio talks: show it small in a picture with people in it, not alone.
- **Light with a shape:** window light on the floor, a man as a black shape with a thin bright edge, one lamp in a dark hall. Lower `amb`, `neon:0`.
- **A cut comes on a word or a sound** (the red light goes on when the radio clicks). One line of the script can have two or three shots: give each its own entry in `timeline.json` (`s1a`, `s1b`).

- **Three artists at once share /tmp:** every one uses only file names with his own letter (25 December 2026: one script overwrote a part of another one's file).

**How to build them**
- One `shot(id, fn, {fi, fo})` per line of `script.json`, in `videos/VIDEO/scenes/*.js`, listed in `parts.json`. Examples of the new look: `videos/000-example/scenes/flat.js`.
- `timeline.json` has every scene's length. `said(id,'word')` gives the second a word is spoken: change the picture on that word.
- Something moves in every scene from the first to the last frame. Ease everything.
- Rooms are shared between scenes: set every light, door and person at the start of each scene.
- Readable on a phone: the one thing that matters is big, bright and in the middle two thirds.
- Under 0.6 s a frame. Hands never look like gloves unless they are.
- Fade in the first scene, fade out at the end of a story part. All other cuts are hard.
- Test: `w=640 c=3 python3 library/render.py stills /tmp/x.jpg VIDEO 5@.1 5@.5 5@.95`, and look at the picture.
**Steps:** missing places and people first (20-45 min), then scenes, split by place between at most 3 artists (35 min), one contact sheet each, then fix the weakest eight.
Continuity goes into `videos/VIDEO/notes.md` before the artists start: clothes, clocks, who holds what, from which scene.

## Faults the check found in video 2: avoid them from the start
- **A long talk on a phone:** never more than two pictures in a row of a head from behind with a receiver. Show what the other person talks about (where he is, the door he knocked on).
- **Hands close up:** warm light on skin, both arms leave the picture at the edge they belong to, never a hand or arm without a body.
- **An object that carries a scene** (a shoe, a lock, a key) is drawn from the side where everybody recognizes it, about a third of the picture wide.
- **Who runs is seen running:** from behind or toward us, inside the real room, never a standing figure that grows and never a flat side view.
- **A small figure in the dark** has a light on it or it is gone on a phone.
- **A lock turns because a hand turns a key.** Check on which side of the door the lock sits.
- **The word SECURITY** (or any word on clothes) is never cut by the lower edge: `guardBack` moves it up by itself. Other words on screen: whole or not there.
- **Who talks to whom faces him.** Never two people seen from behind who look the same way while they talk.
- **What the words name is in the picture from the first frame** ("he's holding a radio"). What the words reveal at the end is not there before ("a woman's shoe").
- **Closeups of a thing on a body** need a second thing that says "body": a hand, a belt with loops, a pocket. A radio on a green jacket alone was read as a tower in a landscape.
- **An open hand in the air is a wave.** To show feeling along something, use one finger on it.
- **A body is never cut off in the open** (owner, 24 December 2026: "5:42 look at the woman"). `legCard` is only the lower half of a person: her upper half must always be behind a desk, a wall or the edge of the picture, in every moment of the camera move, and at the same spot in all scenes of the room (video 2: `legCard(S,cam,0,0,0,1.15,1.62,-1.3)`). Look at the first and the last picture of the scene in large size.
- **No flat side views** (owner, 24 December 2026: "the stairs, 2d third person, look weird"). No cut through floors or walls, no side-scroller stairs, no door seen from its thin edge. The camera always stands inside the real 3D room, with depth. Something under the floor is shown through a grate, somebody behind a door through the gap or from his side.
- **A door that moves** is clearly open first (a wide gap, light or a person in it), then moves, then is shut with a hit. **A lock** says it in words and colour: OPEN green, LOCKED red, a thick bolt that slides, one hand only at the end of the lever.
- **What the next picture shows is already there in this one** (owner, 24 December 2026: "the back of that page is empty where rule 8 should have been"). To keep a secret, hide it with light, a hand or the edge of the picture, never by leaving it out.

## Faults the checkers found in the first film of the new look (test 902, 25 December 2026)
- **Running is not walking faster:** `walk(…,{run:1})` gives the running pose. Legs stay in the picture, the person starts far enough away.
- **A knock, a pull, a push must be seen:** the hand goes back clearly and hits on the word, small lines at the hit. A fist that stays in the air is no knock.
- **A thing is moved by a hand from the first frame:** a card, a phone, a page never climbs or appears by itself. The hand touches it before it moves.
- **What the voice names is in the picture on that word** ("he's holding a radio"), whole, not under the lower edge.
- **A secret is never readable before the voice says it.** Blurred ink, never empty, each word clear on its word (`page8` in 902).
- **The hand that holds something:** right hand = thumb on the right edge, fingers on the left (`pov.hold` does it). You hold the receiver at the right ear in every scene.
- **Sound lines** start outside the hand, on both sides of the thing that talks, with nothing else behind them (a street lamp seemed to ring).
- **Small things on a table** get `loose:1` and an `id`: the guard then sees when one lies in another, and when the camera looks through the wood from below.
- **Behind an open door there is a floor**, or people seem to hang in the air.
- **The name tag** covers x 0 to 260, y 600 to 804: no word and no face there.

## Faults the checkers found in video 1 (26 December 2026)
- **Count the arms.** A robe or a jacket drawn over `K.person` needs its hanging arms switched off (`hands` with `k:'none'`), else everybody who lifts a hand has four arms. `man` in `scenes/r_b.js` of video 1 does it.
- **An arm always comes from a shoulder or from the edge of the picture.** A sleeve that ends in the middle of the table, a hand on top of a shut curtain: never.
- **When a shot is split in two (`x_2`), take the second half out of the first one.** Leftovers flash for a quarter of a second and look like a cutting mistake (`jumps.py`, a CUT less than 0.7 s before the end).
- **Doors, gates and stones are moved by somebody.** Hands on the ring, hands on the slab, from the first frame.
- **People who dig need room:** three men, one tool length apart, each faces his own ground. Five men look like a fight.
- **Never the same place three times in a row.** The red house came at 7:40, 7:43 and 7:52: there a viewer leaves. Tell the thought with another thing (poison that is still in a sealed bottle).
- **More than 10 seconds of maps and cuts through the earth without a person** is a place where a viewer leaves. Put us among the people who build it.
- **Nothing burns in a room that nobody has opened for 2,200 years,** only in what the old book tells.
- **White eyes without pupils, faces with nothing but lips, round eyes on a door** look funny or insulting. A main person is drawn at least as well as his soldiers.
- **A name on screen never lies over a hand, a sword or a roof.** Free sky or a calm place beside the person.
- **A broken scene file is skipped without a sound** and the old picture comes back: after every change draw one still and look for `PART` in the output.
