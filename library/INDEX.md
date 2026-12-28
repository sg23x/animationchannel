# Library index (new look, 25 December 2026)
Read this first, then open only the file a scene needs. In a scene file: `import{kitchen,CAM,cast,…}from'/library/flat/index.js'`. Four working examples: `channels/last-to-know/videos/000-example/scenes/flat.js` (n1 to n4).
Old drawings: `library/old/` with their own `INDEX.md`. Only videos 1 and 2 of Last to Know use them, and the engine still loads them. Never use them in a new video.

## Places, `flat/places.js`: `place(c, CAM.place.name, {states}, R=>{…people…})`
| Place | Cameras | States (besides `t`) |
|---|---|---|
| `kitchen` | wide table sink door high | night, lamp, fridge 0..1, rain, steam, back 0..1 (door), chairs:0 |
| `living` | wide sofa window tv high | night, lamp, tv, rain, blinds, door 0..1 |
| `bedroom` | wide bed closet low lying | night, lamp, closet 0..1, rain, door 0..1, gap (light under the door), empty |
| `hallway` | long low door back | lamp, lamp2, openL 0..1, openR 0..1, glass (color), behind:g=>… (who stands behind the front door), glow, chain |
| `street` | wide door car window high | lit [down left, down right, up left, up right], lit2 (neighbor), beams, car, carX, door, rain, inCar |
| `carInside(c,{…})` | your own eyes only | v (metres a second) or drive:drive(l,{v,brake,stop}), things:[{x,z,f,who}] (z metres ahead), beams, rainOn, behind 0..1 (lights in the mirror), mirror:g=>…, clock, turn (the wheel), wheel:0 only when you are not the driver |
| `office` | wide desk window aisle high | lamp, ceiling, others, rain, door 0..1, screen (color), chair:0 |
| `interview` | wide across mirror camera side | lamp, mirror:g=>… (who stands behind the glass), door 0..1, chairs:0 |
**The office building of video 2, `flat/building.js`, cameras `CAM_B.place.name`** (25 December 2026):
| Place | Cameras | States |
|---|---|---|
| `lobby` | wide over pov front desk door doorClose lift liftClose side high low floor fromLift | clock:[h,m], lamp, door, open:1, lift 0..1, arrow, phone hook off hand behind none, log flat open up, cams, chair:0, fog:{k,fade,blow}, police, dawn, rain |
| `front` (the lobby seen from the street, x mirrored) | wide glass shoulder | people in front of the glass z above -4, inside z below -4 |
| `stairs` | down mid up | lamp, doorUp. Real steps: height at z is `stairY(z)` |
| `basement` | wide run close low lock | door 0..1, lock 0/1, lamp |
| `loading` | wide door face | gate, lamp |
| `corridor` | long low door lock back | led, door 0..1, line (light under the last door), lamp |
| `nora` (an office at night) | door behind floor desk window high | lamp, body:0 |
| `liftCabin` | panel doors up | floor, lit, doors 0..1, down, out:q=>… |
| `yard` | wide ray gate car | gate, car:0, rain |
`R.opening('back',x,y,w,h,{bg,over,shut})` makes a real hole in a wall: whoever stands behind the wall is seen only through it.
All: `amb` = color of the dark. Inside `R=>{…}`: `R.card(x,y,z,g=>cast(g,'cop',{…}),{sh:1})` puts a person there (metres, feet at y; `near:.5` draws it before things at the same depth), `R.light(x,y,z,reach,color,strength)`, `R.box`, `R.cyl`, `R.at(x,y,z)` = where a point is in the picture, `R.over(c=>…)` = on top of everything.

## People, `flat/people.js`: feet at 0,0, 1000 units = 1 m
`cast(c,name,{…changes})`. Names: ray (day guard), owner (dark coat, scarf), oldman, boss, cop, mother, friend, agent, neighbor, kid, stranger. Everything can be changed for one scene:
- body: `pose` stand walk sit, `ph` step, `back:1` from behind, `hands:[{x,y,k,r},{…}]` (k: fist open point flat none), `out` shirt hoodie suit coat uniform dress tee, `col`, `pants`, `tie`, `lean`, `word` on the back
- head, in `h:{…}`: `turn look ly` -1..1, `fear angry sad` 0..1, `smile` -1..1, `talk` 0..1, `teeth`, `sweat`, `tilt`, `nod`, `skin`, `hair` short part bald long bun curly buzz cap hood, `hairCol`, `beard` 0..3, `age` 0..1, `glasses`

**Moving somebody: only `walk(R,[x,z],[x,z],l,{t0,speed,run})`** or with corners `walk(R,[[x,z],…],null,l)`: `const w=walk(…);R.card(w.x,0,w.z,g=>cast(g,'boss',{t:l,...w.p}),{sh:1})`. `run:1` gives a real running pose. Sitting: `pose:'sit',seat:.49`. Close-up without a room: `closeup('why',()=>…)`.

## "You", `flat/you.js`: never a face
`YOU` holds your skin, hair and clothes for the video. `youAre('guard')` for a ready outfit. `youBack(c,{…like cast})`, `youShadow(c,{…},dark)`, `shadowOf(c,g=>…,dark)` for anybody, `youFeet(c,{t,step})`, and your own eyes: `pov.phone` `pov.reach` `pov.torch` `pov.page` `pov.up` `pov.wheel`.

## Things, `flat/things.js`: 0,0 in the middle, size with `at(c,x,y,turn,size,()=>…)`
cell (with `chat([...],name)` or `calling(name)`), paper (with `note([lines])`), envelope, key, mug, torch, alarm, photo, handle (turn, keyIn), laptop, pills, radio, suitcase, `text`.
`flat/night.js` (guard story): deskPhone, handset, rules, rule8, logBook, logShut, keyCard, beltRadio, turnLock, clockFace, jacketInside, cuffs, stretcher, `waves` and `talkK` (sound lines and mouth while somebody speaks), `pov.hold` (anything in your hand), `pov.ear` (receiver at your ear), `pov.pen`, backgrounds `table` `wallBg` `shade`.

## Engine
**The guard:** `flat/guard.js` with `tools/guard.py` checks every frame, `flat/world.js` knows where everything is, `flat/faults.js` are the faults made on purpose that it must catch.
`stage.js` shots, timeline, subtitles, name tags, and the closing frame of every long film (shot `close`). `flat/room.js` the rooms: boxes, round things, walls, light, shadows. `flat/base.js` shapes and colors. `DEFN.lvl` in it says how much definition a video has: 0 flat, **1 light and shade (his choice, the normal level)**, 2 plus detail, 3 plus dark lines. `lit(c,f,[x,y,w,h])` gives any flat drawing light, shade and edges; `skinBox` a finger, `sleeveArm` an arm with cuff, `gripHand` (you.js) your hand around a bar, `coil` (night.js) a curly cord. `tools/split.py` makes a timeline from a shot list. `tools/pieces.py` draws only a few shots again. Setup once per chat: `npm install` in `library/`.
**Sounds:** 8 music pieces and 73 effects in `sounds/`, list in `library/old/INDEX.md` under "Sounds". New from video 4, made with numpy, free: `knock2` (two knocks on hollow wood), `chime` (school loudspeaker, four tones), `thump` (dull, soft), `chain`, `padlock`, `motorstop` (a motor dies), `crackle` (loudspeaker on). From Nine Doors Deep, calculated by `tools/synth.py`, free: `gong`, `stone` (grinding), `slam` (stone gate), `fire`, `drip`, `twang` (crossbow), `boom`, `drum`, `dig`, `flies`, `shimmer`, `crumble`, `sweep`. **Effects and music are for all channels:** `dread, unease, confront, mother`. `deep, still, dark, drums` belong to video 1 of Nine Doors Deep. From video 2 of Nine Doors Deep, made with `tools/synth_meter.py`, free: `meter1`, `meter2`, `meter3` (a radiation meter, slow to fast), `shot` (a rifle in a corridor), `linedead` (a telephone line dies), `drill`, `peel` (a skin comes off), `sub` (deep hum).
**Scripts:** `render.py`, `sound.py`, `cut.py`, `shorts.py`, `synth.py`, and in `tools/`: `step.py`, `fit_words.py`, `tighten.py`, `autosave.sh`, `strip.py`, `sheets.py`, `redo.py`, `draft_voice.py`, `rough.py`, `look.py`, `cloud_film.py` (film in the cloud when his Mac is not connected), `room.py`, `tall_*.py`, `where.py` (finds a video, reads `channel.json`), `short_check.py` (hears and sees the finished short version), `short_listen.py`, `jumps.py`, `balance.py` (what covers the voice), `rest.py` (gives the pictures their time back), `match_paper.py`, `srt.py`, `thumbs.py`, `facts.py` (sources, Nine Doors Deep). In `library/`: `short_full.py` cuts the version under 3 minutes, `shorts.py` the parts.

**Places and people that so far only live in a video (video 4, `channels/last-to-know/videos/004-the-school/scenes/`):** school hallway, school yard with tent and gas truck, school office, classroom, family home hallway, shopping street with a bus, inside of a bus, police car window (`rooms.js`, `common.js`); a child's head `girl`, a person sitting `lap`, badges and name tags on clothes `ON` (`people4.js`). Copy from there when a new video needs one, and change it: never the same place again within 10 videos.
**Video 5 (`channels/last-to-know/videos/005-autopilot-night/scenes/`):** a small zoo at sunset with every hour of light (`zoo.js`: cage with bars and a door that swings, steel hatch, lion house, ice cream cart, bench, hedge, `m` = minutes, `'day'`), **lions** (`lion.js`: `lion(c,'sultan'|'lioness'|'lioness2'|'male',{pose:'sleep|lie|sit|stand|prof'})`, `prof` = from the side with a step, `lionHead` with roar), hands that really hold (`common.js`: `onto` puts a point of the room on somebody's card, `grips` both hands round two bars, `reach` a forearm with its hand, `armHeld`), a key along the bars, a lock, a case with a dart.
**New sounds from video 5** (free, made with numpy; `roar` is mixed from one ElevenLabs effect, 8 credits, and our own): `roar`, `growl`, `keybars`, `hatch`, `hatchshut`, `blow`, `click1`, `click2`, `gravel`, `scratch`, `puff`, `creak`, music `birds`, `crickets`.
**From Nine Doors Deep, video 1 (`channels/nine-doors-deep/videos/001-first-emperor/scenes/`):** torch light, clay army, map of a tomb, passages, stone gate, hall, falling pieces, old photographs (`art.js`, `place.js` to `place4.js`), a bronze beast (`r_d.js`), people of 210 BC (`man` in `r_b.js`). Last to Know does not use its colors.
- `library/tools/nudge.py VIDEO OLDCOMMIT`: after a few lines changed, keeps the finished pictures of all other lines usable (less than one picture of extra rest after each changed line).
- `library/tools/tall_cuts.py VIDEO FILM OUTDIR`: both sides of every cut of the short version side by side. `library/tools/tall_again.py VIDEO OLD NEW [shots]`: after a repair draw only what changed.
- `library/tools/new_channel.py ID "Name" @handle "what it is"`: a new channel out of `channels/_template/`, with everything common from the start.
- `library/tools/bring_ndd.py [FOLDER] [look]`: brings over what is still being made in the old repo of Nine Doors Deep (video 2). Not needed any more after that.

**New from video 6** (free, made with numpy, `library/tools/synth_alert.py`): `alarm` (forty phones at once), `alarm1` (one phone), `train`, `crossing` (bell), `barrier`, `horn`, `drive`, `motorbike`, `motorstop`, `beep`, `handglass` (hands on a window), `crowd`, `song` (car radio). **Places and things of video 6** (`channels/last-to-know/videos/006-autopilot-night/scenes/world6.js`, `people.js`): rest stop, cockpit from your eyes, train crossing with wagons, farm track and gate, hill with police, hospital corridor and room, phone screens (`alertScreen`), six-year-old Mia, rider with helmet, motorbike, old man with hat.

**New from video 7** (free, made with numpy, `library/tools/synth_river.py`): `sfx_bell2` (bicycle bell, two rings), `bellfar`, `bellwood` (the same far away and behind wood), `rain`, `rainroof`, `flood`, `busy` (phone), `wade`, `gate`, `brush`, `oars`. Rain covers voices quickly: measure the finished mix, voices at least 12 dB above the gaps. **Places and things of video 7** (`channels/last-to-know/videos/007-autopilot-night/scenes/world7.js`, `road.js`, `people.js`): dentist's room and corridor, kitchen at supper, river road with barrier, boat sheds seven and eight in the flood, rowing boat, bicycle, Ben with a thick cheek, Dr. Webb, Leo.
