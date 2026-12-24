# Video 2: continuity and who builds what
Read this before drawing. `script.json` has every line: `say` is heard, `see` is the picture, `place`, `who`, `mood`. `timeline.json` has the lengths and word times.

## The night
One building, one night, 5:02 to 6:00. Cold navy dark, one warm lamp at the desk, red only for the phone, the radio light and danger. Never bright, never comic. **Readable on a phone screen:** the thing that matters is bright and in the middle two thirds. Dark is fine, muddy is not: every scene needs one clear light and one clear silhouette.
| Place | Light |
|---|---|
| lobby | navy dark, warm brass desk lamp on the left of the desk, thin cold neon strip on the ceiling, street light through the glass doors |
| lobby_door | black glass, one yellow street lamp outside behind Ray, his face lit from the side |
| lift | dark steel doors at the back of the lobby, small arrow lamp; inside the lift cold white |
| stairs | upper half cold light, lower half black |
| basement_door | one bare warm bulb, gray steel door, big old turn lock |
| loading_room | almost black, a strip of street light from the raised gate, crates, hand cart |
| floor4_corridor | sick green-yellow, one lamp of three works, yellow line under the last door |
| floor4_office | one pool of warm desk lamp, rest dark blue, tall windows with the sleeping city |
| from 101 on | the street behind the glass gets a shade lighter; 110 red and blue police light; 111 to 115 first gray and orange morning light |

## People
- **You:** only from behind, over the shoulder, or hands. Never the face, not even in glass. Dark hair as in video 1. **The guard jacket: dark bottle green, too big, cream letters SECURITY across the back, orange lining, long sleeves that reach the knuckles.** On from 1 to 115. Dark trousers. On the belt at the right hip a black radio with one red light.
- **Ray:** day guard, about sixty, broad, tired, honest face, full gray beard, thin gray hair, red eyes, gray uniform with the name tag RAY. No hat, no moustache alone, nothing like Dan of video 1. Bare hands with skin color.
- **Officer Pike:** tall, about 45, clean shaven, sharp cheekbones, friendly smile that stays too long, dark navy uniform, cap pulled low, badge PIKE. No weapon anywhere. Bare hands until 106, then one black leather glove. No radio on him, ever.
- **The woman:** about forty, calm face (only on the key card: NORA HALE, FLOOR 4), long camel coat, dark hair tied up, dark red low shoe. Later one pale hand. On the stretcher (112) a blanket up to the chin, eyes open, holding Ray's hand. No blood, no wound.
- **The radio voice** is never shown. When it speaks, the red light glows.

## Things
- **Red desk phone** with push buttons and a coiled cord, on the right half of the desk. Receiver: 1 to 7 in your hand. 8 to 33 lying behind the log book. 34 to 50 at your ear. 51 to 97 back on the hook. 98, 99 in your hand. 100 to 109 behind the log book, hook empty.
- **Log book:** thick, black, red ribbon, stands closed and upright enough to hide the receiver. Page: times 11:00 PM, 12:00, 1:00, 2:00, 3:00, 4:00, 5:00 AM with the same scrawled signature seven times (never a readable name).
- **Rules sheet,** typed, yellowed, taped to the desk top: 1. Wear the jacket. 2. Leave your phone at home. 3. Sign the log every hour. 4. Every hour, try the last door on floor 4. 5. Never answer the lobby phone. 6. Switch the cameras off at midnight. 7. Never let the day guard in.
- **Ray's cell phone** lit in his hand 3 to 11. After that in his pocket.
- **LEAVE** in the fogged glass, readable for us: 29 to 32, fading in 37, gone from 101.
- **Wall clock** above the desk: 1 to 16 5:02, 17 to 32 5:05, 33 to 50 5:20, 52 and 53 5:30, 68 to 73 5:44, 98 to 100 5:55, 101 to 109 5:58, 111 on 6:00.
- **Flashlight** only in 38. **Key card** from 73, white, her face, FLOOR 4.
- One small camera under the lobby ceiling, its lamp dark.

## Who builds what (first the pieces, then the scenes)
| Artist | Library file | Scene file | Lines |
|---|---|---|---|
| 1 | `library/lobby.js` | `scenes/lobby.js` | all `lobby` lines |
| 2 | `library/building.js` | `scenes/building.js` | `stairs`, `basement_door`, `loading_room`, `floor4_corridor`, `floor4_office`, `lift` |
| 3 | `library/guards.js` | `scenes/close.js` | all `lobby_door` and `close` lines, then the thumbnail |

These files are modules, exported through `library/stage.js`; everything in `core.js`, `figs.js`, `people.js` is global. Helpers for places: `import{PKIT}from'./places.js'`. Write only in your own files.

### Names the others count on
- `lobbyNight()` returns a kept set `S` with `S.s`. Handles: `S.clock(h, m, s)`, `S.lamp(0..1)`, `S.neon(0..1)`, `S.phone(on)` receiver on the hook, `S.receiver(0..1)` lying behind the log, `S.log(on)`, `S.glass(0..1)` door leaves open, `S.sky(0..1)` night to first light, `S.police(0..1, t)` red and blue, `S.lift(0..1)` lift doors open, `S.arrow(0..1)`, `S.chair(x, z, ry)`. Spots: `S.seat`, `S.deskFront`, `S.doorIn`, `S.doorOut`, `S.liftSpot`, each [x, y, z]. `LOBBY_CAMS`: named, tested cameras, at least `wide`, `desk`, `overDesk`, `door`, `doorClose`, `top`, `clock`, `liftBack`, `floor`.
- `lobbyDoor()` the same doors seen close from inside: `S.street(0..1)`, `S.sky`, `S.police`, `S.open(0..1)`, `S.handle(0..1)`, spot `S.man` for a person card behind the glass, and `S.fog` a live canvas on the glass.
- `stairwell()`, `basementDoor()` (`S.door(0..1)`, `S.lock(0..1)`, `S.bulb(t)`), `loadingRoom()` (`S.gate(0..1)`, `S.cart(0..1)` falls), `corridor4()` (`S.line(0..1)`, `S.led(0 red, 1 green)`, `S.door(0..1)`), `office4()` (`S.lamp`, `S.shoe(0..1)` tips, spot `S.woman`), `liftCabin()` (`S.doors(0..1)`, `S.floor(n)`). Each with a list of tested cameras: `BUILDING_CAMS`.
- People, all `(c, {t, p, …})`, `p` one of the palettes DAY, NIGHT, LAMP, plus `rim`, `rimCol`: `guardBack` (you, waist up from behind; `arm`: down, receiver, radio, reach, both; `turn` -1..1 head), `guardStand` (you, full figure from behind, feet at 0,0, 1000 px = 1 m; `walk`, `run`), `guardSit` (you on the chair from behind), `rayFront` (waist up; `arm`: down, phone, point, palm, handle, knock; `look`, `ly`, `open`, `talk`, `shake` -1..1), `rayFull`, `rayBack`, `pikeFront` (waist up; `smile` 0..1, `look`, `capLow`, `arm`: down, lean, glove, cuffed), `pikeFull`, `pikeBack` (`cuffed`), `womanBack` (long coat, walking), `womanLying` (from behind the desk: shoe, ankle, coat hem; `tip` 0..1, `hand` 0..1), `stretcher` (woman under a blanket, Ray's hand in hers).
- Hands and things, close: `redPhone(c, {t, lift, press})`, `receiverHand`, `radioBelt(c, {t, on})`, `radioHand`, `logPage(c, {n, pen})`, `rulesSheet(c, {finger})`, `keyCard(c, {t})`, `cuffHand` (the long sleeve with your hand).

## Movement
Something moves in every scene from the first to the last frame: camera drift, breath, swinging cord, blinking light, clock hand, dust. Ease everything. Vary size and side from scene to scene, never the same framing twice in a row, also across artists (look at the lines before and after yours).
`{fi, fo}`: fade in on 1 (.4) and 91 (.4), fade out on 32 (.35), 50 (.3), 67 (.4), 90 (.4), 115 (.8). All other cuts are hard.

## How to call the finished pieces (24 December, 1:40 am)
Sheets to look at: `/home/claude/work/lobby-sheet.jpg`, `building.jpg`, `people.jpg`, `things.jpg`. Sets are kept between scenes: **set every handle in every scene** (lobby: call `S.reset()` first).
**Lobby** (`lobby.js`): cameras `N.cam(...LOBBY_CAMS.wide)`: wide desk overDesk door doorClose top clock liftBack floor lift stairs corner lookUp behindDesk fromDoors deskTop phone pikeSide side walk. Extras: `S.stairs`, `S.wallSwitch`, `S.street`, `S.handle`, `S.reflect` (floor mirrors people cards), `S.chair(null)` hides the chair, `S.log(0)` open page, `S.phone(0)` empty hook without cord (draw it with the hand). Back wall z -4.2, street doors z 5, guard sits at z -2.1 facing +z, lamp at x +1, phone at x -.72. Spots are floor points.
**Doors close** (`lobbyDoor`): cameras `DOOR_CAMS`: straight man face low handle fog floor shoulder side high. You at +z, street at -z. `S.man` behind the right leaf, `S.manMid` in the middle. LEAVE: `S.fog.draw(g=>fogLeave(g,{write:1,t:l}))`, clear with `S.fog.draw(null)`, also `fade`. For `side` set `S.cut(1)`.
**Building** (`building.js`): `N.cam(...q.slice(1))` with `BUILDING_CAMS`. stairwell: down1 down4 run up. basementDoor: wide step side lock push over low. loadingRoom: wide floor tilt knock doorSide gate sill. corridor4: cctv low push line door lock handle. office4: doorway step behindDesk desk floorSide window above shoe cuff. liftCabin: wide number buttons low. Extras: stairs `S.view(cam name)`, `S.path(u)`; loading `S.low(1)`, `S.slit(1)`, `S.paper(t)`; corridor `S.shadow(0..1, -1 off)`, `S.prints`, `S.rake(1)`; lift `S.floor(n, up)`, `S.out(1 lobby, else floor 4)`; office `S.body(0)` hides the built-in woman when `womanLying` is used, `S.law(1)` letter and diploma readable, only from line 81 on.
**People** (`guards.js`): feet at 0,0 and 1000 px = 1 m: `guardStand`, `guardSit` (`floor:1` on the ground, `chair:1`), `rayFull`, `pikeFull`, `rayBack`, `pikeBack` (`cuffed` 1 in front, 2 behind), `womanBack`, `stretcher` (x -1060..1060). `womanLying`: origin at the heel, 1600 px = 1 m. `guardBack`: origin base of neck, 1000 px = 1 m, y -300..960, `arm` also hook, desk, close, hold, `low`, `led`, `hx, hy`. `rayFront`, `pikeFront`: origin base of neck, 1560 px = 1 m; `rayFront` `arm` also you, open, or a list; `low:1` lowered lit phone, `knock`, `bar:1`; `p2:LAMP, side:-1|1` lights half the face; flipped: `mir:1`. Lamp light comes from the left, `rimSide:1` turns it, `rim:0` off.
**Things**, 0,0 in the middle: phone 860x640, receiver 1100x760 (`go`, `cut:1, kind:'black'` for 92), log page 1240x1010 (`pen`, `penAt`, `wet`), rules 1240x900 (`finger` 1..7), key card 640x400 (`fingers:1`), `cuffHand` origin at the wrist (`slide`), `radioBelt` whole picture from the top left, `womanHand` 1920x804 for 91, `jacketSleeve`.

## New pieces (24 December, 4 pm): boss and Ray
All take `(c, {t, p, p2, side, rim, rimCol, rimSide})` like the old people. `library/boss.js`, except Ray's face (`guards.js`).
- **Ray's face:** `rayFront`, `rayFull`: `mood` 'worry' (normal, nothing to write), 'grief' (head low, eyes half closed, mouth pressed), 'urgent' (eyes wide). `talk` 0..1 never becomes a grin. `tear` 0..1: red rims, wet lid, one thin line, no drops.
- **`bossFront`**, waist up, origin base of the neck, 1560 px = 1 m. `arm`: 'down', 'radio' (`led` 0..1), 'give' (open palm), 'tap' (one finger, `tapK` 1 lifts it, 0 touches), 'lean' (both hands on a desk).
  Desk or book edge: lean hands rest at y 800 to 910, x -330 and 330; the tapping fingertip is at (-268, 763) with `tapK` 0. Give `desk:(c,p)=>{…}`, it is drawn over his coat and under his hands (same origin); the hand alone looks lost.
- Mood of the boss: `smile` .5 friendly, 0 cold, -1 shocked (or `shock` 0..1). `talk` 0..1, best up to .7. His face looks to the left; flip with `[-1,1]` if needed, he has no letters on him.
- **`bossFull`** feet at 0,0, 1000 px = 1 m, 1880 high, `walk` 0..1, takes every `arm`. **`bossBack`** `walk`, `arm:'pull'` (`pull` 0..1; his hands are hidden in front of him, so put the handle behind him), `cuffed:1` (hands behind his back).
- **`bossShape(c,{k})`** black figure with a rim light, `k` 0 black to 1 fully lit: raise `k` for the moment we see him. `back:1` from behind. Needs a background that is a little lighter than he is.
- **`stretcherCover(c,{t,p,roll,ray,rayX,tear})`** floor at 0,0, x -1060 to 1060, head to the right, so it moves to the left. `ray:1` Ray walks behind it with one hand on the blanket, `rayX` -250..300 where the hand is, `roll:1` turns wheels and legs.
- **`rayRun(c,{t,p,dir,speed,ph})`** side view, feet at 0,0, 1000 px = 1 m, `dir` 1 to the right, -1 to the left. Move him about 2.6 m a second at `speed` 1 or his feet slide. `on:0` phone without glow.
- **`rayPhones(c,{t,p,p2,gap,talk})`** origin and scale of `rayFront`; show him down to y 650 so both hands are in the picture. `gap` 0 together to 1 apart.

## New pieces (24 December, 4 pm): you
All in `library/guards.js`, feet at 0,0 and 1000 px = 1 m unless said otherwise. Pictures: `/home/claude/work/a1/r4.jpg`, `h1.jpg`.
- **Skin:** `skY(p)` is warm in every light and carries `soft: 1`: `fing` and `flatHand` (people.js) then draw full fingers without joint lines. `cuffHand`, `receiverHand`, `radioHand`, `keyCard`, `redPhone` got it for free. Never pass `NIGHTSK` for your hands.
- **`guardBack` `arm:'reach'`**, `hx, hy` = the wrist: back of the hand, fingers to the target, clear elbow. Aim at the thing itself: `hy` 100 to 350 for a desk, a handle or a phone. `hy` below 0 is a raised hand and looks like a wave: only for something high. `point:1` presses a button with one finger.
- **`arm:'knock'`**, `knock` 0..1 moves the fist forward (default `hx` 300, `hy` -70). **`arm:'collar'`**, `pull` 0..1: only shoulder and elbow move; never draw fingers on the shoulder again.
- **`guardLegs(c,{t,p,feet:[{u,r,s},{…}],front,rim,rimSide})`:** only the legs up to the jacket hem, with real shoes. `u` lifts a foot (mm), `r:1` heel up. Use it instead of the old `legsF`. `guardStand` has the same shoes.
- **`guardRun(c,{t,p,dir:1|-1,speed,down,ph,turn})`:** running from the side, dark hair and ear, never the face. Move x by `RUN_V*speed` metres a second (3.1) or the feet slide. `down:1` down a staircase: move x by `RUN_VD` (1.45) and y down by .6 of that. `ph` in whole steps cycles if you time it yourself. Lamp behind him: `rimSide:-dir`.
- **`guardPush(c,{t,p,k})`:** k 0 stands back (hips at x -560), .5 the shoulder hits, .5 to .78 recoil, 1 braced with both hands on the door. The door face is at x 350: put the door edge there and shake the door at k .5. Drive k yourself, about .5 s from 0 to .5.

