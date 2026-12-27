# The cartoon look of Last to Know (since `ltk-008`, 28 December 2026)
Full picture 1920x1080, thick ink lines, bright places, people with real faces. Drawn on a canvas by code. World = the wide picture in pixels, floor line of a normal scene y 900, everything is painted far beyond the picture so that the tall window (Reel, teaser) always finds something.
| File | What |
|---|---|
| `base.js` | `ink(c,path,color)`, shapes `sp rr ov poly`, `line tube text put` |
| `people.js` | `CAST` (you gran mom dad gramps friend), `person`, `baby`, faces (`mood`), gestures (`r`, `l_`), `moods(l,[0,'bored'],[1.2,'shock'])`, `arms(l,[0,'down'],[1,'up'])` |
| `death.js` | Mister Thursday, `hourglass` |
| `stage.js` | `shot(id,(S,l,d)=>…)`, `S.cam S.person S.prop S.solid S.over S.hud S.name S.shake`, `walk hop arc said voice` |
| `places.js` | kitchen living bedroom street garden classroom gym shop cellar arena, `chair desk tree house` |
| `fx.js` | dust pow crack bang bubble shine notes stars flash arrow phone book page |
| `guard.js` | checks every frame; `selftest/` holds faults made on purpose. Run through `library/tools/guard.py VIDEO` |
| `cut.py` | voices + `shots.md` + `sound.json` → `timeline.json`, subtitles, `audio/mix.m4a` |
| `film.py` | `sheet`, `strip`, `film`, `tall` |
| `synth.py` | the cartoon sounds `library/sounds/toon_*.mp3` |
**A scene file:** `import{shot,walk,…}from'/library/toon/stage.js'; import{kitchen}from'/library/toon/places.js'; shot('12a',(S,l,d)=>{kitchen(S,{table:1});S.cam([960,540,1],[960,560,1.08]);S.person('you',620,960,{age:6,mood:moods(l,[0,'bored'],[said(S,'fly'),'shock'])})});`
**Rules of the guard:** move people only with `walk` or `hop`; a thing that moves needs `mv` (held by, falls, flies, rolls, slides, hangs); who sits needs a solid with that height; nobody comes or goes in the middle of a shot; hands change with `arms`.
