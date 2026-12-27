---
name: scenes
description: Turn a script into scenes: shots, pace, camera, movement. For all channels. Use when building a video's scenes.
---
# Scenes (60 min for a full video, 90 with new places)
**Nine Doors Deep: also read `channels/nine-doors-deep/rules/scenes.md`** (doors, map, its own places). Places and people that so far only live in a video: `library/INDEX.md`, at the end.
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
- **Rough film before any new drawing (owner's rule, 24 December 2026, every video).** The whole script with free voices and name tags, over pictures of the new library (`library/flat/`, draw stills with `test.py`), never over pictures of videos 1 and 2 (old look, 25 December 2026). Where nothing fits: a plain dark card with one short sentence of what will be seen. About 9 minutes long, 20 minutes of work. He judges story, order, pace and who is talking. **It is his last stop before the finished video (27 December 2026):** say so when it goes to him, and name under it, in at most 5 short lines, what the plain cards will become, so that he can still object. Only scenes that survive are drawn. Tool: `library/tools/rough.py`; `script.json` has `old` (scene of an old film) or `new` and `base` (card) for each line. Look at one picture for every line before he gets it: does the right person talk, is nobody in two places?
- **Show who talks (24 December 2026).** While somebody talks, the picture shows that person, or the thing the voice comes out of (radio with its red light, receiver with sound lines). Never the face of another person: it looks as if he is the one talking.
- **One thing at a time.** No new action starts while somebody talks. The picture changes in the rest after the line, not on the last word.
## Directing (owner, 25 December 2026, about test 902: "The videography is poor. Characters and all are ok but how the scenes are")
- **No complicated scenes** (owner, 27 December 2026, "Simple for every viewer" in `CLAUDE.md`): one thing happens in a picture, and it is clear at once what to look at. Only people and things the moment needs. Simple is not empty: something still happens in it.
The count of that film: in 116 of 133 scenes the camera only drifted forward, people walked in 7, 47 scenes were only an object (the radio 20 times). That is a slideshow. Example of the better way: `channels/last-to-know/videos/904-night-guard-directed/shots.md` and `scenes/d.js`.
- **A shot list by the main agent comes before any drawing.** For each shot: where the camera stands and why there, what is big in front, what is far behind, what happens in it, what the viewer knows after it that he did not know before.
- **Something happens in every shot:** a hand takes, a head turns, a shadow arrives, a light goes on, a post slides away from a face. A slow push alone is not a shot. Not more than one shot in four with only a camera drift.
- **Never an empty background, close-ups included** (owner, 25 December 2026: "very very plane and basic"). The phone rings on the desk in the real lobby with lamp, counter and street behind it, not on a brown surface. Your shadow falls on the real wall with the notice board, not on a gray one. Example: s1a and s2a in `channels/last-to-know/videos/904-night-guard-directed/scenes/d.js`.
- **The shot list is a file:** `VIDEO/shots.md`, one line a shot, `s9b @BUT | picture` = the cut comes on that word. `python3 library/tools/split.py VIDEO` makes the timeline out of it. About 2.3 s a shot.
- **Three layers:** in at least half of the shots something dark and big stands in front (a shoulder, a door post, a lamp, a hip with a radio), the action behind it, a place behind that.
- **The camera shows it in an order:** first the shadow, then the man. First the name, then the eyes. First the page, then the man the page warns about. Go back or tilt to reveal, do not start with everything in the picture.
- **Change size and height each time:** very close, very wide, from the floor, from the ceiling, from outside through the glass. Never the same camera place twice in 10 shots. Nobody stands in the middle seen straight from the front, unless that is the point.
- **Objects:** at most one shot in six, and the same object at most three times a film. The radio talks: show it small in a picture with people in it, not alone.
- **Light with a shape:** window light on the floor, a man as a black shape with a thin bright edge, one lamp in a dark hall. Lower `amb`, `neon:0`.
- **A cut comes on a word or a sound** (the red light goes on when the radio clicks). One line of the script can have two or three shots: give each its own entry in `timeline.json` (`s1a`, `s1b`).

- **Three artists at once share /tmp:** every one uses only file names with his own letter (25 December 2026: one script overwrote a part of another one's file).

**How to build them**
- One `shot(id, fn, {fi, fo})` per line of `script.json`, in `VIDEO/scenes/*.js`, listed in `parts.json`. Examples of the new look: `channels/last-to-know/videos/000-example/scenes/flat.js`.
- `timeline.json` has every scene's length. `said(id,'word')` gives the second a word is spoken: change the picture on that word.
- Something moves in every scene from the first to the last frame. Ease everything.
- Rooms are shared between scenes: set every light, door and person at the start of each scene.
- Readable on a phone: the one thing that matters is big, bright and in the middle two thirds.
- Under 0.6 s a frame. Hands never look like gloves unless they are.
- Fade in the first scene, fade out at the end of a story part. All other cuts are hard.
- **Every video ends with a closing frame of 1 to 3 seconds** (owner, 25 December 2026): the name of the channel (`channel.json`) and SUBSCRIBE FOR MORE. It is the shot `close`, 2.5 seconds, the last entry of `timeline.json`. `cut.py` writes it, `stage.js` draws it over the last picture, soft and dark. **Nobody draws it for a video, and nothing of the story happens in it.** The last picture before it needs no fade out. No voice, the music goes on to the end.
- Test: `w=640 c=3 python3 library/render.py stills /tmp/x.jpg VIDEO 5@.1 5@.5 5@.95`, and look at the picture.
**Steps:** missing places and people first (20-45 min), then scenes, split by place between at most 3 artists (35 min), one contact sheet each, then fix the weakest eight.
Continuity goes into `VIDEO/notes.md` before the artists start: clothes, clocks, who holds what, from which scene.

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

## Faults the checkers found in test 904 (230 shots, 25 December 2026), the guard sees none of them
- **The cut between two shots of one movement:** a run that stops at the end of a shot and starts again further back in the next, a hand that lies on the counter and is gone one frame later, a handle that looks different. Look at the last picture of a shot next to the first one of the next.
- **Nothing fades in out of nothing.** A thing is there from the first picture, dim, and the light brings it out.
- **Left and right hand:** thumb side, and the same arm as in the shot before.
- **Hand and sleeve touch.** The open end of a sleeve is never inside the picture.
- **Cut by the edge:** what the voice names is whole in the picture, its sound lines too.
- **Tears** are small drops with a thin wet line under one eye, no egg, no bars over the eyes.
- **Passers-by and police have no face**, and nobody stands bigger in front of the person the picture is about.

## Faults the checkers found in video 3 (231 pictures, 25 December 2026), the guard sees none of them
- **Cloth is soft:** a jacket on a chair made of boxes was read as a suitcase, a car cover as a gray blob. Draw sleeves, folds, a hem, and let cloth slide, not fly.
- **The one thing that proves the story** (here a light switch) gets its name written on it and is seen three times before it matters.
- **Every door, lid, drawer, letter, photo and flower is moved by a hand** that is there one moment before and one moment after.
- **You have two hands.** The hand that holds a card and the hand that puts something in are a left and a right one (`holdL`). Two holding hands plus a pointing finger are three.
- **Typing is a closeup of keys** with a finger on the key that lights up, never an arm behind the machine.
- **What was cleared, broken or parked stays so:** the dish without ice, the plow in front of the shop, the jacket on the chair. Keep such states in one place (`clockAt` in video 3), by the number of the line.
- **A camera near a wall:** look for big gray pieces of a roof or an awning that jump in and out.
- **After the film is made:** compare every picture with the one before and list the jumps inside a shot. Every one of them must have a reason (light, flash, cut to black).

## Faults the checker found in the rough film of video 4 (215 pictures, 26 December 2026), the guard sees none of them
- **What the proof needs must fit in every flashback:** the raincoat and the rabbit hang in the locker, so she cannot wear them in the scenes "this afternoon". Before the scenes are written, make a list: what is where at which time.
- **Three hands:** `pov.wheel` draws both hands. If one of them holds a phone, draw the wheel and one arm.
- **Somebody who sits needs `near`** in `R.card` (about .75), or the bench is painted over the legs.
- **Kneeling from behind** shows the soles of the shoes and the seat, never knees (`kneel` in `channels/last-to-know/videos/004-the-school/scenes/common.js`).
- **Who comes in from outside comes from the front door**, with the door behind him, never from the other end of the hallway.
- **The arm never points at the secret** while somebody says "she is in here".
- **A switch, a clock, a sign sits on a wall that is in the picture.** Not over the room.
- **The same door has the same handles** close and from far away.
- **A secret word on a thing:** worn pieces of the letters are there from the first picture, the light makes them whole at the end. Not empty first and full later.
- **Silent pictures** (longer than 1.5 s without a voice) get their own shots: in `shots.md` `s39c @+2.3 | …` = 2.3 seconds after the last word of the line.
- **After the film is drawn, make strips out of the film itself** (8 pictures of every shot) and the list of jumps from picture to picture. They found four faults that stills did not show: a policeman who stopped walking and turned his face to us, a door that shut in one picture, a lid that went from black to coats, a hand that jumped.

## Learned while drawing video 4 properly (26 December 2026)
- **Order that was fast (215 pictures in 23 minutes):** one hallway, one yard, one office and the people first, each looked at in 12 to 16 test pictures at once, then the close pictures, then one picture of every shot, then a picture every 0.7 seconds of every shot. The main agent draws alone, no artists.
- **Shaking is the camera, never the finished picture.** `c.translate` on a whole room uncovers a bright strip at the edge. Add the shake to the point the camera looks at.
- **Nobody appears by getting see-through.** With `globalAlpha` on a person the ears shine through the hair. Draw the person whole and put darkness over it that lifts.
- **Fingers come over an edge from behind:** first the tips, then they bend down in front.
- **Red dots on the floor look like blood.** Paper bits are never red.
- **Letters drawn from strokes** (`letters`) leave out what they do not know, without a word: JUNE became UNE. Read every sign in the pictures.
- **Flags and lamps hang where they cover no sign.** EXIT was behind them.
- **A child's drawing smiles.** The first one looked sad and said the wrong thing.
- **The last picture gets the most time.** Lily in the bench has the same face as in the rest of the film (`girl`), not a simple stand-in.
- **Never `c.filter` over a whole room.** Every shape is blurred alone and one picture takes 10 seconds. Draw the room, then blur the finished picture once (`c.setTransform(1,0,0,1,0,0);c.filter='blur(6px)';c.drawImage(c.canvas,0,0)`, see s113 of video 4). Before a render, time one test picture of every shot: anything over 1 second is repaired first.
- **The checker's list of video 4, the faults that come back:** nobody stays behind when the picture changes (who sits on the bench in one shot sits there in the shot before and after); a chain is outside when it was locked outside; what a line says ("you sit down") is really shown; two hands never melt into one lump; a hand has an arm; nobody's hands are painted on their own back (`behind:1`); a crowd is placed so that no two heads are in one line from the camera; the same video looks the same on a monitor, on a phone and in full screen; the sky through a door has the time of the story.
- **Flicker:** a lamp goes off at most twice. More than three flashes a second are bad for some viewers.
- **People without a head** (crossed arms, cut off at the neck) look like a mistake. Show them from behind, or cut the picture at the shoulders by the edge of the frame.

## Faults the checkers found in video 1 of Nine Doors Deep (26 December 2026)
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
- **A cut to another picture with people in it is a new shot** in `script.json`, never a switch inside a shot: the guard stops it.
- People who stand still in front of a painted picture go through `stands('why', …)` or `man(…)` in `common.js`.
- After the render: `python3 library/tools/jumps.py VIDEO FILM.mp4` lists every moment where a part of the picture changes at once.
- A hand that writes, a scan, a counter: look at every frame where it starts a new line. It must not jump.

**From video 6 (27 December 2026), what the guard does not see:**
- **Two pictures in a row from the same place, and only a hand is different: the hand jumps.** Make the second one a real cut (at least 1.25 times larger, or blurred behind the hand), or let the hand start exactly where it ended.
- **Letters somebody reads aloud must be free in the picture** ("A... M..." with the head in front of A and M).
- **The hand `open` of the library has a thumb that is not joined when it is seen from behind.** Large in the picture: draw it joined (`s95a` in `channels/last-to-know/videos/006-autopilot-night/scenes/b.js`).
- **Everything that ends at the lower edge of the wide picture ends in the air in the tall one:** sleeves need a longer way down when `globalThis.TALL` is set.
