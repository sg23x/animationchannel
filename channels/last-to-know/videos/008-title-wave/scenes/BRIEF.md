# How to draw the scenes of ltk-008 (for everybody who draws)

A bright, funny cartoon. "You" (a kid) play a silly game with the Grim Reaper every Thursday and always win. Read `../story.md` once (the whole film), then `../shots.md` (every picture), then `kit.js` (what we share), `/library/toon/README.md` and the head lines of `/library/toon/stage.js`, `people.js`, `props.js`, `places.js`, `fx.js`.

## One picture = one `K.shot('12a',(S,l,d)=>{…})`
`l` = seconds since the picture began, `d` = how long it lasts. `K.said(S,'word')` = the second at which a word is spoken. Order: place first, then people and things, then `S.cam`.
```js
import*as K from'./kit.js';const{shot,you,gramps,him,TABLE,TURN,said,moods,arms}=K;
shot('25a',(S,l,d)=>{TABLE(S,{set:'kitchen',age:5,sand:.3,pale:.5,you:{mood:'focus',r:'front'},him:{mood:'strain'}});S.cam([760,560,1.5],[760,560,1.62])});
```
- World: 1920 x 1080 at zoom 1, floor line about y 900 to 960. People are about 430 to 690 px high. **Go close: zoom 1.35 to 2.4 for one or two people, wide only when the place is new.** Faces fill at least a quarter of the picture height whenever somebody speaks or reacts.
- **Every picture lives:** a slow push of the camera (`S.cam([x,y,z],[x,y,z*1.06])`), a face that changes (`moods(l,[0,'ok'],[1.2,'shock'])`), hands that change (`arms(l,[0,'down'],[1,'up'])`), one small joke. No two pictures after each other with the same size and angle.
- The spoken word decides when something happens: use `said`.
- **The place of the subtitles is y 900 to 1060 on the screen, the counter is top left (to x 520, y 130).** Nothing important there. The middle 600 px of the screen matter most, because the tall version cuts the sides off.
- Text in pictures: big, short, `text(c,'…',x,y,size,col,{f:'Lucky'})` or `K.WORD(S,'4 SECONDS',{t:.2,y:200})`.
- Sound comes later. Do not touch `sound.json`, `shots.md`, `kit.js`, the library or another part file. If something is missing in the kit, write it at the top of your own part file.

## How everybody looks (never change it)
You: brown messy hair, green hoodie, blue jeans, red shoes, the age as given. Grandpa: bald, white curls and beard, thin gold glasses, mustard vest. He is on your side, always worried, always hiding it. While the sand runs he gets gray (`pale` 0..1), after the win pink. He is in every picture in which the game is wide enough to see him. Mister Thursday: violet robe, round skull, light blue pupils, white socks and sandals, polite, tired, childlike, never evil (only the work face in 15a). His scythe stands in the umbrella stand of the hall or leans at the house wall.
- **From line 31 to line 111 he has the bandage on his thumb: `band:1` in every picture** (also TURN and the big hands). From 112a on without it.
- Grandpa wears the good suit (`suit:1`) in lines 98 to 101 and 102 to 138.
- **SLEEP** stands in the picture in 2a, 6a, 36a, 40a, 63a, 76b, 85c, always while you yawn, from the first to the last frame, without any movement, seen but not in the center, never named. In no other picture before 139b. And: **you never yawn in any other picture.** `sleeper`, `sleepWin`, `wallSleeper`.

## THE HARD RULE (the owner: "These kinds of mistakes can never happen. At any cost.")
Nobody goes through a thing, a wall or a person, glides, floats, walks on the spot, jumps or pops up. A guard looks at every frame:
- People move only with `walk` (or `hop`): `const w=K.walk(S,{as:'you',id:'you',age:9},[[300,950],[900,950]],{t0:.2});you(S,w.x,w.y,9,{...w.p,mood:'ok'})`. Who comes or goes in the middle of a picture comes from outside the picture. Sitting down, getting up, lying down: with a cut.
- Who sits needs a solid of that height (`TABLE` does it; else `stool`, `chair`, `sofa`, `S.solid(id,x0,x1,y,h,draw)`).
- Things: `S.prop(id,x,y,z,draw,{on:'table'})` lies on a solid of that height; `mv:'held',by:'you'` must be within reach of a hand of that person; `mv:'falls'|'flies'|'rolls'` when it moves. Small things that belong to the hand: `held:[{h:'r',front:1,f:c=>…}]`.
- Hands change with `arms`, never in one frame. The camera moves softly, never jumps.
- Very close pictures (hands, eyes, hourglass) are drawn with `S.item`/`S.over` on a simple background: there you are the guard yourself. Things grow or move with easing, nothing pops up without a reason, hands touch what they hold.
- `ok:'reason'` switches the guard off for one person or thing. Only when the picture really is right, for example hanging on an arm.

## Check, again and again
- `python3 library/tools/guard.py ltk-008 25a 25b …` until 0 faults (from the root of the repo).
- `python3 library/toon/film.py ltk-008 sheet /tmp/NAME.jpg 25a 25b …  w=640 c=3` and **look at it with Read**. Then a strip of everything that moves: `… film.py ltk-008 strip /tmp/NAME.jpg 25a n=12 w=320`.
- Look for: a face covered by a hand or a thing, somebody cut off at the top, hands that hold nothing, somebody standing in a table, an empty background, tiny people, the joke not readable in one second. Repair, look again.
- Write 6 to 8 shots, look, repair, go on. The file is saved after every group, so nothing is lost.
