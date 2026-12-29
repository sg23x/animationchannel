# The cartoon look of Last to Know (since `ltk-008`, 28 December 2026)
Full picture 1920x1080, thick ink lines, bright places, people with real faces. Drawn on a canvas by code. World = the wide picture in pixels, floor line of a normal scene y 900, everything is painted far beyond the picture so that the tall window (Reel, teaser) always finds something.
**Handbook: `handbook/08_DRAWING.md`.** **The same figures with depth, light and shadow: `lit/`, read `lit/README.md`** (28 December 2026, his yes at 5:49 pm: every film from `ltk-009` on).
| File | What |
|---|---|
| `base.js` | `ink(c,path,color)`, shapes `sp rr ov poly`, `line tube text put` |
| `people.js` | `CAST` (you gran mom dad gramps friend reaper sleep), `pale(cast,k)` = somebody loses his color, `red` eyes, `person`, `baby`, faces (`mood`), gestures (`r`, `l_`), `moods(l,[0,'bored'],[1.2,'shock'])`, `arms(l,[0,'down'],[1,'up'])` |
| `frizzo.js` | **THE LOOK since 29 December 2026:** natural people, Frizzo as "you", soft lines (`SKIN.*` in people.js are its hooks). First line of a film's `scenes/kit.js`: `import'/library/toon/frizzo.js';` |
| `frame.py` | brings the camera closer in close pictures: writes `scenes/frame.js` |
| `act.js` | **ACTING since 30 December 2026** (`K.ACT`): keys in seconds, a clock with cues, hands that reach real places, ready performances. Examples, comparison reel and tests: `acting/` |
| `evidence.js`, `acts.py` | promises without a trace: warnings for the review, not the guard |
| `death.js` | Mister Thursday (works like a person: walk, sit, gestures; `band` = bandage, `cross` eyes, `tongue`), `skull`, `bhand`, `hourglass` |
| `props.js` | pickle, jar, bigJar, scythe, onion, tulip, cake, icecream, card, hats, balloon, wrench, pillow, towel, `gtable`, `stool` |
| `stage.js` | `shot(id,(S,l,d)=>…)`, `S.cam S.person S.prop S.solid S.over S.hud S.name S.shake`, `walk hop arc said voice` |
| `places.js` | kitchen living bedroom street garden classroom gym shop cellar arena hall babyroom, `chair desk tree house` |
| `fx.js` | dust pow crack bang bubble shine notes stars flash arrow phone book page |
| `guard.js` | checks every frame; `selftest/` holds faults made on purpose. Run through `library/tools/guard.py VIDEO` |
| `cut.py` | voices + `shots.md` + `sound.json` → `timeline.json`, subtitles, `audio/mix.m4a` |
| `film.py` | `sheet`, `strip`, `film`, `tall` |
| `short.py` | the tall versions: plan → `p1.json` and sound, stops when a cut breaks the hard rule |
| `motion.py` | the finished film as strips of 8 pictures a second, for the last look. Two checkers, half each |
| `hear.py` | hears every line in a finished file, long film, Reel or teaser |
| `draft.py` | the free draft voice of the narrator (Kokoro), only new or changed lines |
| `synth.py` | the cartoon sounds `library/sounds/toon_*.mp3` |
| `music.py` | our four own loops `library/sounds/music_toon_tiptoe, bounce, clock, heart.mp3` |
**A scene file:** `import{shot,walk,…}from'/library/toon/stage.js'; import{kitchen}from'/library/toon/places.js'; shot('12a',(S,l,d)=>{kitchen(S,{table:1});S.lock(960,540,1.05,'the whole kitchen');S.person('you',620,960,{age:6,mood:moods(l,[0,'bored'],[said(S,'fly'),'shock'])})});`
**Rules of the guard:** move people only with `walk` or `hop`; a locked camera (`S.lock`) never moves; a hand sent with `ACT.at` arrives; a thing that moves needs `mv` (held by, falls, flies, rolls, slides, hangs); who sits needs a solid with that height; nobody comes or goes in the middle of a shot; hands change with `arms`. Elbows turn softly by themselves (`elbow` in people.js), the guard stops when one jumps (`flips`).

**A film in this look, in order (measured with `ltk-008`):** `script.json` → `draft.py` → `shots.md` (a picture about every 2 seconds) → `cut.py VIDEO draft times` → a kit for the video (`scenes/kit.js`: the table, the garden, the picture that comes back after every game) and a brief for the artists (`scenes/BRIEF.md`) → scenes in four part files, four at the same time → `guard.py` → sheets and strips → `sound.json` → `cut.py VIDEO draft` → `film.py VIDEO film`. A good example for the next video: `channels/last-to-know/videos/008-title-wave/scenes/`.
