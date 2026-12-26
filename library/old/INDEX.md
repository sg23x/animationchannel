# Library index

Read this first, then open only the file a scene needs.

| Piece | Kind | File | How to call it |
|---|---|---|---|
| Kitchen, morning and night | Room | `kitchen.js` | `kitchen(night)` |
| Living room with blinds and lamp | Room | `living.js` | `living()`. Photo wall with one pale empty patch on the right wall; `S.arm` is the armchair, move it next to the lamp for a sitting Dan |
| "You", from behind | Character | `figs.js` | `youBack(c, {t, rim, r, dim})`. Never show the face |
| Dan at the stove, waist up | Character | `figs.js` | `dadFront(c, {t, arm, smile, look})` |
| Dan from behind | Character | `figs.js` | `dadBack(c, {t, reach, off, rim, cap, apron, pose: 'wash', head})` |
| Face, three-quarter view | Character part | `figs.js` | `face(c, palette, {cap, smile, open, look, brow, tash, fed})` |
| Victor Sable, 1998 photo | Character | `figs.js` | `victor(c)` |
| Hand round a mug, crow tattoo | Close-up | `figs.js` | `mugHand(c, {t, cuff})` |
| Laptop with DNA result | Prop | `scenes.js` | `ui(g, l)` |
| 1998 newspaper page | Prop | `scenes.js` | `page()` |
| **People and props of video 1** | | `people.js` | `p` takes DAY, NIGHT, BEAM or LAMP (warm lamplight) everywhere |
| Dan, waist up, no apron | Character | `people.js` | `danFront(c, {t, p, cap, apron, open, look, ly, brow, talk, smile, nod, arms})`. arms: down, table, raise, open (both palms), point (left), tin, tie (chin up, two fingers on the knot), lap (cap in his lap, `lapY` lifts it), cuff (`cuff: 0..1` rolls the right sleeve down over the crow), switch (hand on the lamp chain), right (one arm). `tilt` leans the head, `mir: 1` keeps the apron text readable when you flip him. `open: 0` shuts his eyes |
| Dan standing, facing us | Full figure | `people.js` | `danFull(c, {…danFront})`, feet at 0,0, 1000 px = 1 m |
| Dan in an armchair | Full figure | `people.js` | `danSit(c, {…danFront, apron, arms: lap or table})`, feet at 0,0 |
| Dan leaning forward, cap in his hands | Character | `people.js` | `danLean(c, {t, p, apron, open, ly, talk, brow})`, origin at his hands |
| Moonlight palette | Colors | `people.js` | `MOON`: the lit side of a face over NIGHT. See `dual()` and `blinds()` in `videos/001-dna/scenes/people.js` |
| Skin at night | Colors | `people.js` | `NIGHTSK` (shadow side) and `MOONSK` (moonlit side): brown-pink skin with blue shadow, cloth stays as in NIGHT and MOON. Use them for Dan and you at night: silver hands read as Eleanor's gray gloves. `danFront` takes `hs` for a larger head |
| Talking mouth | Character part | `figs.js` | `face(…, {talk: 0..1})`, 0 is the old look |
| Eleanor, waist up | Character | `people.js` | `eleanorFront(c, {t, p, open, look, ly, smile, talk, nod, hands})`, face alone `elFace(c, EP.get(p), {…})` |
| Eleanor from behind | Character | `people.js` | `eleanorBack(c, {t, p, rim, rimCol, turn})` |
| Eleanor's gray gloves on the table, brooch blurred above | Whole picture | `people.js` | `eleanorHands(c, {t, p, pen})` |
| She draws a glove off | Close-up | `people.js` | `gloveOff(c, {t, k, p})` |
| Two men in coats and hats | Full figures | `people.js` | `twoMen(c, {t, only: 0 or 1, rim, rimCol})` |
| "You" at 8, number 7 | Full figure, behind | `people.js` | `kidBack(c, {t, p, num, rim})` |
| "You" standing | Full figure, behind | `people.js` | `youStand(c, {t, p, rim, rimCol, cap})`. `youBack` also takes `cap: 1` |
| Victor in 1998 | Full figure, behind | `people.js` | `victorStand(c, {t, p, baby, walk, rim})` |
| Your hand with the phone | Close-up | `people.js` | `phoneHand(c, {t, p, screen: (g, 620, 1240) => …, type, glow})`. Display at x 838 to 1122, y 56 to 624 |
| Hands with the biscuit tin | Close-up | `people.js` | `tinHands(c, {t, open, p})`, put it on `tableTop` |
| Hand on a door knob | Close-up with door | `people.js` | `knobHand(c, {t, turn, p, sleeve: hoodie, plaid, suit or coat, door, wood})` |
| Young Dan signs | Whole picture | `people.js` | `penHand(c, {t, sign, p, glove, name, crow})`. `glove: 1` adds her hand on the paper |
| Gray glove knocks | Close-up with door | `people.js` | `gloveKnock(c, {t, k, p, wood})`, k 1 touches |
| Dan rolls up the wet cuff, crow | Whole picture | `people.js` | `sinkCuff(c, {t, roll, p})` |
| Dan's old phone at his side, crow | Whole picture | `people.js` | `oldPhone(c, {t, msg, typed, p, crow, bg})` |
| Pancake with syrup stitches | Whole picture | `people.js` | `pancakePlate(c, {t, k, run, p, bottle, cloth})` |
| Props from above, origin in the middle | Props | `people.js` | `passports(c, {thumb})`, `cash(c)`, `hospitalBracelet(c, {cover, loop, name, date, mother})`, `cutPhoto(c)`, `razor(c, {finger})`, `dnaBox(c, {bin})`, all take `p` |
| Dark tabletop | Backdrop | `people.js` | `tableTop(c, p)` |
| Hand building kit | Parts | `people.js` | `fing`, `flatHand`, `thumbHand`, `folded`, `sleeveC` |
| Chat | Screen 620x1240 | `people.js` | `chatUI(g, {msgs: [{me, text, at}], l, name, kind: warm or cold, typing, draft, size, time})` |
| One alarming message, lock screen | Screen 620x1240 | `people.js` | `textUI(g, {l, text, name, at, time})` |
| Family tree on the phone | Screen 620x1240 | `people.js` | `treeUI(g, {l, mom: 0..1, dot, dad})` |
| Victor's profile page | Screen 620x1240 | `people.js` | `profileUI(g, {l})` |
| Palettes: DAY, NIGHT, BEAM, YOUNG | Colors | `figs.js` | Pass to `face` |
| Front hall at night, from inside, clock at ten to nine | Room | `places.js` | `hallNight()`: `S.lamp(0..1)`, `S.glow(0..1)` headlights through the arched window, `S.door(0..1)` opens on the street |
| Garage at night | Room | `places.js` | `garageNight()`: `S.swing(t)` bulb and shadows, `S.lamp(0..1)`, `S.tinSpot` [x,y,z] on the top shelf |
| Your old bedroom, moonlight | Room | `places.js` | `bedroomNight()`: `S.closet(0..1)` door, `S.string(0..1)` string lights |
| The Harper house from the street, night | Place | `places.js` | `streetNight()`: `S.lampWin(0..1)`, `S.kitWin(0..1)`, `S.carX(i, x)` two sedans, `S.beams(0..1)` |
| Riverbank with the empty car, 1998 | Place | `places.js` | `river1998()`: `S.water(t)`, `S.smoke(t)` exhaust, `S.lights(0..1)` headlights |
| Long table, eight chairs, 1998 | Room | `places.js` | `table1998()`: `S.smoke(t)` ashtray, `S.lamp(0..1)`, `S.head` [x,y,z] for a person card in the big chair |
| Little League field, late afternoon | Place | `places.js` | `fieldDay()`: `S.stand` three spots for person cards |
| Tested cameras for the seven places | Cameras | `places.js` | `N.cam(...PLACE_CAMS.hallNight[0].slice(1))`; pictures: `000-example` shots 101 to 166, moving ones 107, 117, 137. Sets are kept between shots: set every handle in every shot |
| **Building of video 2: lobby at night** | Place | `lobby.js` | `lobbyNight()`, cameras `LOBBY_CAMS`, call `S.reset()` first. Clock, lamp, red phone, receiver behind the log, lift, stairs door, first light, police light |
| Glass doors to the street, close, with fog and LEAVE | Place | `lobby.js` | `lobbyDoor()`, `DOOR_CAMS`, `fogLeave(g,{write,fade,t})` |
| Stairwell, basement door, loading room, office corridor, lawyer's office, lift cabin | Places | `building.js` | `stairwell()`, `basementDoor()`, `loadingRoom()`, `corridor4()`, `office4()`, `liftCabin()`, `BUILDING_CAMS` |
| "You" as a guard, green SECURITY jacket | Character | `guards.js` | `guardBack`, `guardStand`, `guardSit`, `guardLegs` (legs and shoes), `guardRun` (running, side view), `guardPush` (shoulder against a door) |
| Ray, day guard, gray beard | Character | `guards.js` | `rayFront`, `rayFull`, `rayBack` |
| The boss: long charcoal coat, dark scarf, gray temples | Character | `boss.js` | `bossFront`, `bossFull`, `bossBack`, `bossShape` (black figure before we see his face) |
| Ray running from the side, Ray with receiver and cell phone | Character | `boss.js` | `rayRun`, `rayPhones`; `mood` worry, grief, urgent in `rayFront` |
| Stretcher with a blanket over the whole body, Ray beside it | Thing | `boss.js` | `stretcherCover` |
| Officer Pike | Character | `guards.js` | `pikeFront`, `pikeFull`, `pikeBack` |
| Woman in a camel coat: walking, lying, on a stretcher | Character | `guards.js` | `womanBack`, `womanLying`, `stretcher`, `womanHand` |
| Red desk phone, receiver, radio, night log, rules sheet, key card | Things | `guards.js` | `redPhone`, `receiverHand`, `radioBelt`, `radioHand`, `logPage`, `rulesSheet`, `keyCard`, `cuffHand` |
| Lights, camera, ink edges, print texture | Engine | `kit.js` | `sun`, `spot`, `cam`, `card`, `render` |

Setup: run `npm install` in `library/`.

**Sounds:** 4 music pieces and 45 effects in `sounds/` (buzz, ping, whoosh, knocks, sizzle, water, idle, tires, lamp, plate, hit, clock, heart, keys, tin, paper, glove, handle, latch, field, pen, snip, crickets, river, mat, chair, riser; new for video 2: phone (old bell, one long ring), receiver, radio, hum (loops), steps (from below), bolt, firedoor, lift, lockeddoor, glass (finger on wet glass), cuffs, siren (far), breath (on glass), dial, lockkey (will not turn), run (on stairs), crash, wind (loops); `keys` is a computer keyboard, not door keys; music: unease, dread, confront, mother).

**Scripts:** `render.py`, `sound.py`, `synth.py` (backup sounds), `render_mac.js` with `pack.sh`, and in `tools/`: `step.py`, `fit_words.py`, `tighten.py`, `autosave.sh`, `strip.py`, `sheets.py`, `redo.py`, `draft_voice.py` (free voices), `rough.py` (rough film from old pictures), `look.py` (contact sheets of all scenes without a film).

## The stage (every video uses it)
`stage.js` holds the shot registry, the timeline and the subtitles. A video's shots live in `VIDEO/scenes/*.js` (list them in `parts.json`), each written as `shot(id, (c, l, d) => {…}, {fi, fo})`: `c` is a 1920x804 canvas, `l` seconds since the shot began, `d` its length. Three working examples: `channels/last-to-know/videos/000-example/scenes/a.js`.
- Look at shots: `w=900 c=2 python3 render.py stills /tmp/x.jpg ltk-001 12@.2 12@.9` (id@how far through the shot).
- Rooms come lit and furnished from `stage.js`: `nightKitchen()`, `dayKitchen()`, `livingNight()` with `lightRoom(S, l, lampOff)`. Change the camera, not the room.
- `N.cam(fov, x,y,z, lookX,lookY,lookZ)`, `N.card` for drawn people inside a room, `face2(card, cam)` turns them to the camera.

How to call the pieces of video 2 in detail: the end of `videos/002-night-guard/notes.md`.
