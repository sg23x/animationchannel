# Step 4: draw every picture (75 min for 240 pictures)
**In:** `shots.md` with his yes to the rough film. **Out:** `scenes/kit.js`, `a.js` to `d.js`, `guard.json` with 0 faults, no card left.
Everything is drawn by code on a canvas (JavaScript). **Open these examples next to you:** `videos/906-starter/scenes/` (11 simple pictures, every kind of thing once), `videos/905-new-look/scenes/` (34 rich pictures).

## The look (his "yes new look", 28 December 2026; the people new since 29 December 2026)
- **The people are natural, and "you" are Frizzo of the channel pictures** (owner, 29 December 2026, 1:50 am: "we need to match the theme of animation to the channel art (thumbnail and banner)"; 2:09 am: "make the new look a bit more realistic, like this video", MIRKFALL, `W8RMcaNcU10`). In code: the FIRST line of `scenes/kit.js` is `import'/library/toon/frizzo.js';`, nothing else is needed. What it does and what must stay:
  - Head about a third of a child and a quarter of a grown-up, a neck, shoulders as wide as the head, slim arms and legs, small hands and shoes. Never again a head as big as the body.
  - Small eyes with a brown iris and real lids, a nose of two soft lines, a small mouth, thin brows. Calm faces; only a real shock opens the eyes wide.
  - Lines in a dark tone of the thing's own color, not black. Soft light, little shine, quiet colors.
  - Frizzo: frizzy brown hair in locks, freckles, green hoodie with zipper, pocket and two strings, blue jeans, red shoes. **We take the proportions of the other channel, never a figure of it.**
- **A mouth moves only when THIS person speaks, with the real words** (owner, 29 December 2026, 3:38 am: "mouth movement crappy"). `talk:voice(S)` does it by itself: only words inside quotation marks, the shapes from their letters (closed on M, B, P; round on O; teeth on S), opened as far as the real voice is loud. While the narrator talks, every mouth rests. Somebody who talks without being heard: `talk:K.babble(S)`. Never `talk:1`.
- **The picture DOES what its words say** (same message: "it says he looks up but he doesn't"). "Looks up": the head goes back (`pitch:.8`), and we see what he sees. "Puts his hand on": the hand comes and lies there. "Comes past": it moves past. Before the film goes to him: `python3 library/toon/acts.py VIDEO` lists every picture whose words name an action; look at a strip of each.
- **What is said about a thing is seen ON the thing** ("sleeve wet animation not how it should be"): `wet:{r:1}` makes the sleeve dark, heavy and shining, drops grow at its lowest edge, fall to the floor, and `PUDDLE` grows. `roll:{r:1}` pushes a sleeve up.
- The head turns to what the eyes look at, by itself (`look:[x,y]`). `still:1` only the eyes.
- **Close pictures come closer:** the heads are smaller, so after the scenes are drawn run `python3 library/toon/frame.py VIDEO` (writes `scenes/frame.js`, the kit says once `import{FRAME}from'./frame.js';K.LOOK.frame=FRAME;`). A single picture by hand: `scenes/frame_by_hand.json`. Then guard and sheets. Again after every change of the times.
- Things that lie on somebody (snow on the head, a pea on the nose, hands in pockets, a hand at an umbrella) have places measured by hand: look at each one large.
- Full picture 1920x1080, no black bars. Bright cartoon, clear colors, round shapes. **Places with depth, sunlight and real shadows, soft background in close pictures.** A flat place without light is a fault. Day and warm rooms; night only when the story needs it, then blue with warm windows, never black.
- **"You" are always the same kid, the boy of the channel Frizzo** (`channels/last-to-know/brand/BRAND.md`, look at `brand/icon.png` before the first close picture): messy brown hair, green hoodie with a white zipper, blue jeans, red shoes. Age changes size and head, never hair and colors. Nobody else wears green.
- Everybody else has one clear shape and one color. New people: never the same mix of hair, skin and clothes twice within 10 films.
- **Faces do half of the joke:** bored, proud, shocked, suspicious. Change the face on the word.
- Never an empty background, close pictures included. Never like another channel: no ball heads without hair, no black or white blank faces. Nothing may look like a photo.
- **No words are burned into the long film** (subtitles go up as a file). Only the counter top left, a name in big letters once when somebody new comes, and jokes in big letters: few and short.

## Order that is fast
1. **Missing places first** (main agent, 4 min each), then the kit of the film (`scenes/kit.js`: things, the table, the picture that comes back), then a brief for the artists (`scenes/BRIEF.md`: story in three lines, who looks how, what stands where from which line on, what must be the same; example `videos/008-title-wave/scenes/BRIEF.md`).
2. Four part files, four `artist` agents at once, each about 60 pictures. Each changes only its own file, writes scratch files with its own letter in the name. (Two processors: more than four only wait for each other.)
3. Groups of 6 to 8 pictures: write, `guard.py VIDEO 12a 12b`, look at the sheet, look at a strip of everything that moves, repair, go on. The file is saved after every group.
```
python3 library/tools/guard.py VIDEO [12a 12b …]                       every frame. Without names: the whole film, writes guard.json
python3 library/toon/film.py VIDEO sheet /tmp/a1.jpg 12a 12b w=640 c=3   three moments of each picture. LOOK at it
python3 library/toon/film.py VIDEO strip /tmp/a2.jpg 12a n=12 w=320      one picture as twelve moments. LOOK at it
```
4. At the end the main agent looks at a sheet of the whole film in order: who stands where before and after each cut, size and place change, nothing empty.
`step.py VIDEO done scenes MIN TOKENS` stops while a picture is missing or the guard has not passed for exactly these files. **A change in `library/toon/` makes the pass of every film old:** run the guard again.

## The smallest picture
```js
import*as K from'./kit.js';const{shot,you,mom,said,voice,moods,arms,walk}=K;
shot('12a',(S,l,d)=>{                      // l = seconds since the picture began, d = how long it lasts
 K.kitchen(S,{table:1});                   // 1. the place
 mom(S,1330,960,{t:-.3,mood:'happy',talk:voice(S),look:[-.9,.3]});   // 2. people: x, y of the feet
 you(S,640,960,11,{mood:moods(l,[0,'bored'],[said(S,'list'),'shock']),r:arms(l,[0,'down'],[1,'up'])});
 S.cam([900,600,1.3],[920,600,1.42])});    // 3. the camera from … to: x, y of the middle, zoom
```
**These are there without `K.`:** `P(l,a,b)` = 0 to 1 between second a and b, `ss(x)` soft start and end, `lerp(a,b,k)`, `clamp`, `back(x)` a little too far and back, `outc`, `hsh(i,j)` a fixed random number, and `sin cos abs max min floor hypot`. Everything else comes from `K`.
**The world** is the wide picture in pixels: x 0 to 1920, y 0 to 1080 at zoom 1 with the middle at 960,540. Everything is painted from x -260 to 2180, y -320 to 1680. **Floor line** (feet) y 760 to 1040, normal 950. A grown-up is about 620 high there, a kid of eleven about 500. Who stands further down is in front.
**Camera:** wide 1 to 1.15 only when the place is new. Two people 1.3 to 1.5, one person 1.6 to 2.1, a detail 2 to 2.8. A slow push in every picture (last zoom 1.06 to 1.12 times the first). A face is seen at about y 420 to 560 (kid 560 to 640). `S.shake(second, strength, how fast it dies)`.
All cuts are hard. Only the first picture may come out of the dark and the last one of a part go into it: `shot('1a',(S,l,d)=>{…},{fi:.3})`, `{fo:.3}`.
**Free on the screen:** top left to x 520, y 130 (counter). The middle 600 pixels matter most.

## People
`you(S,x,y,age,{…})`, `mom dad gran gramps friend (S,x,y,{…})`, or `S.person(id,x,y,{as:'mom',…})`. **Joy with both arms:** `r:'up',l_:'up'` with `mood:'laugh'`. `yawn` covers the mouth and `eyes` the eyes: they read as crying when the face is sad.
Own people: `Object.assign(K.CAST,{teacher:{hair:'bun',hairCol:'#C96B3F',skin:'#F9CDA2',top:'cardigan',col:'#2FA7A0',under:'#FFF1D6',pants:'#5A6B8C',shoe:'#7A4E3A',age:40,h:420,glasses:'round'}})` in the kit, then `S.person('teacher',x,y,{…})`; everything that asks for a name takes it: `walk(S,{as:'teacher',id:'teacher'},…)`, `K.holds(S,'book','teacher',…)`, `on`, `by`. A second person of the same kind: `S.person('teacher2',x,y,{as:'teacher'})`. Words on the chest: `word:'ZOO'`. A picture on the chest: draw it with `held:[{h:'b',f:c=>…}]` (0,0 = the middle of the belly), then it moves with the body.
| | |
|---|---|
| `mood` | ok bored happy laugh proud shock sus sad cry angry yawn yawny scared sleep focus smirk soft wow talk puff. Change: `moods(l,[0,'ok'],[1.2,'shock'])` |
| `r`, `l_` | the hand on the right / left side of the picture: down hip up wave shush chin cheek front cross back yawn eyes out shrug pray head, or `[x,y,angle,'fist'\|'open'\|'point'\|'thumb']`. Angle: 0 = to the right, -1.57 = up, 3.14 = to the left. Change: `arms(l,[0,'down'],[1,'up',.25])`, never in one frame |
| `look` | [-1..1, -1..1] where the eyes go · `t` -1..1 turn of head and body · `tilt`, `nod`, `lean` · `back:1` from behind · `noBlink:1` |
| `talk` | `voice(S)` moves the mouth while the narrator speaks. Only for who is speaking |
| `pose` | stand, `sit` with `seat:` height (needs a thing of that height under it), crouch, lie |
| hair | messy long bun pony tufts curly short bald buzz · top: hoodie tee jersey dress vest cardigan shirt suit · hat: cap night chef helmet police band · `glasses`, `mus`, `beard`, `apron`, `scarf`, `cape`, `word` on the shirt |
| walking | only `const w=walk(S,{as:'you',id:'you',age:11},[[300,950],[900,950]],{t0:.2});you(S,w.x,w.y,11,{...w.p,mood:'ok'})`, `run:1` runs. Who comes or goes in the middle of a picture comes from outside the picture or through a door |
| jumping | `up:hop(l,t0,seconds,height)` · hand to a place: `r:[...K.toHand(S,x,y,px,py),-1.2,'fist']` |
**Sitting down, getting up, lying down: with a cut.** Somebody who sits is seen as sitting only when the seat is seen: a chair wider than the body (`K.chair` has the back behind him, sofa and bed are clear), or turned to the side (`t:.6`), or a table in front of him.

## Things
- `S.solid(id,x0,x1,y,h,draw,{dep})` stands there all the time (table, bed); people cannot go through it, things can lie on it. `K.chair(S,'chair',x,y,{h})`, `K.stool`, `K.gtable`, `K.desk`.
- `S.prop(id,x,y,z,draw,{…})` = a thing, z = height above the floor line. It lies: `{on:'table'}` with z = height of the table. It moves only with `mv`: `held` + `by`, `falls`, `flies`, `rolls`, `slides` + `by`, `hangs`.
- A thing in a hand (hand and thing are at the point px, py): `you(S,x,y,11,{...K.holds(S,'spoon','you',x,y,'r',px,py,c=>spoon(c))})`.
- `lit:[left,up,right,down]` gives a thing the same light as the people. `S.glow(y,[x0,y0,x1,y1],draw,{foot:[x,y]})` = any large drawing with that light (a big hand: `K.bigHand(c,'thumb',{th:.2})`).
- Drawing: `ink(c,shape,color,{lw,hi,sh})` draws a shape with outline and shade; shapes `sp([[x,y],…])` round, `poly` with corners, `rr(x,y,w,h,r)` box, `ov(x,y,rx,ry)` egg; `line`, `tube`, `text(c,'WORD',x,y,size,color,{f:'Lucky'})`, `put(c,x,y,turn,scale,c=>…)`.
- Ready: jar bigJar onion tulip cake icecream card hatK balloon wrench pillow towel scythe hourglass; effects `K.fxAt(S,x,y,c=>K.pow(c,l-1,'BONK'))`, dust crack bang bubble shine notes stars arrow phone book page; on the screen `K.WORD(S,'4 SECONDS',{t:.2,y:200})` (y on the screen; 200 lies on the hair of a close face: look, or take 930), `K.score`, `K.dim`, `S.name('AUNT MO',x,y)`.
- Very close pictures of things: `K.deskFront` = a table right in front of us, in the real room (`3a` in `906-starter`).

## Places in the new look (`library/toon/lit/places.js`, `places2.js`; pictures of the second file: `film.py ltk-907 sheet /tmp/p.jpg u=.5 w=760 c=2`)
| Place | What stands there |
|---|---|
| `kitchen(S,{table:1,tx0,tx1,ty})` | table = solid "table", x 620 to 1300, y 930, height 176 |
| `living(S,{sofa,sx,sy})` | sofa = solid "sofa", x 620 to 1180, y 890, height 120: `{pose:'sit',seat:120}` at y 892 |
| `hall(S,{door:0..1,time,stand,clock:[4,0]})` | front door with garden behind it, umbrella stand = solid "stand" 1216 to 1304. time: day eve snow spring storm |
| `babyroom(S,{crib,cx})` | baby bed = solid "crib", height 150 |
| `yard(S,{time,party,house:0,shed:0,wall:0})` | garden, floor 740 to 1060; shed = solid "shed" x 60 to 340, y 744, height 300; garden wall = solid "wall" x 430 to 790, y 742, height 92 (somebody can sit on it: `seat:92`, y 744) |
| `bedroom(S,{night,eve,bx,cover:0,bump,poster})` | your room; bed = solid "bed", 120 to 760, y 900, height 130; `bump` = somebody under the blanket |
| `classroom(S,{board:['MATHS TEST'],bs:70})` | board, windows on the left; desks with `K.desk(S,'d1',x,960)` |
| `street(S,{time,houses,hx})` | houses, fence, pavement; time: day eve night snow |
| `attic(S,{night,lamp})` | beams, round window over the town, boxes; the middle is free for something big |
| `gym(S,{banner})` | basket, wall bars, mats |
| `shop(S,{sign,counter:1})` | full shelves; counter = solid "counter", x 1180 to 1660, y 930, height 170 |
| `cellar(S,{shelf,key})` | stone, 12 jars on shelves; `shelf(c,i,x,y)` draws other things on them (then give `key` a word), stairs |
| `arena(S,{banner,cheer:1,gasp:1})` | a stage in front of a crowd that moves |
`{depth:1}` = people get smaller further back. The table is a solid: nobody walks through it.
The flat places of before (`K.OLD.…`) are not allowed in a finished film. **A new place (4 min):** copy the closest one in `lit/places.js`: `base(S,'name',o)` · `S.set('key',c=>{const G=room(c,{W,D,H,wall,panel,floor:'wood'|'tile',f1,pat:'stripe'|'dots'}); … })` paints it once: windows `winB`, `winS` with the sun on the floor `sunS`, `pic3`, `plant3`, `books3`, `curtain3`, boxes in depth `G.box(x0,x1,y0,y1,z0,z1,color)`, their shadow `G.shade` · then the things people can stand at as `S.solid`. Outside: `sky3`, hills, `tree3`, `bush3`. Look at it alone with a kid in it, wide and close, and tall (`film.py … tall`). Add it to this table and to `lit/README.md`.

## The rules of the guard, in words
Move people only with `walk` or `hop`. A thing that moves needs `mv`. Who sits needs a solid of that height. Nobody and nothing comes or goes in the middle of a picture. Hands change with `arms`. The camera never jumps: a jump is a new picture. A word in `said(S,'…')` must be spoken in that picture. `ok:'reason'` only when the picture really is right; every one is shown to the checkers.
**Before drawing read `16_KNOWN_FAULTS.md`.**
