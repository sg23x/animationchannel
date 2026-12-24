# Video 904: the test film directed again (never uploaded)
He said about film 902: "The videography is poor. Characters and all are ok but the how the scenes are are shit". About the new opening: "This is fine, but we can add some more definition". About two shots of it: "0:00 and 0:07 look weird already, very very plane and basic". Level of definition: A (light and shade, `DEFN.lvl=1`, already on).
**Read `shots.md`: your picture for every shot is there, and `timeline.json` has the shots with their lengths.** Look at `scenes/d.js` first: the opening (s1a to s7b) is the standard. All of it can be improved by your own better idea if the shot still does what the list says.

## Rules for every shot
1. **Never an empty background.** Close things happen inside the real room (`lobby(…)`, `nora(…)`, `yard(…)` …) with the camera close to them, never on `table(c)`, `wallBg(c)` or one color. A thing: `onDesk(R,x,z,g=>…,scale)` stands on the desk; `R.card(x,y,z,g=>…,{near})` anywhere; `R.over(c=>{const q=R.at(x,y,z);at(c,q.x,q.y,0,q.m/1000*scale,()=>…)})` above everything; `lying(c,R,{hi,hk,draw})` the page flat on the desk. Only exceptions: inside of the jacket, the flat paper, the lock plate; there light and shade must make it rich.
2. **Three layers:** something big in front (often dark), the action, a place behind it.
3. **Something happens in every shot** and it is finished before the cut. The camera moves with it, not only forward: `hold()` for a hand camera, `go()` between two cameras, `E(l,from,to)` eases between two seconds. `said(id,'word')` gives the second of a word.
4. **Hands:** `gripHand(c,{arm:[x,y]})` your hand closed around a bar (receiver, handle, lever), from above. `hand(c,x,y,turn,'open'|'point'|'flat'|'fist',YOU.skin,m,size)` with `sleeveArm(c,x,y,wristX,wristY,width,YOU.sleeve)`. `pov.hold/ear/reach/page/pen`. Never fingers without an arm that leaves the picture.
5. `coil(c,[x,y],[x2,y2],sag,{sway})` the curly red cord. `deskPhone(c,{receiver,ring,t})` in a room with `phone:'none'`. `sil(g,f)` a black figure with a thin bright edge. `lit(c,f,[x,y,w,h])` gives anything flat that you draw yourself light, shade and edges.
6. Your eyes are at 1.25 m when you sit, 1.65 m when you stand.
7. Light: one warm lamp, the rest blue. Never so dark that a phone screen shows nothing: the thing that matters is bright.
8. Two shots that follow each other never have the same size and height. Watch the shots before and after yours.
9. Where the shot needs somebody to walk or run: `walk()`. Legs and feet right, the guard checks.
10. Ideas of film 902 that worked are in `videos/902-night-guard-new/scenes/` (a.js, b.js, c.js): use its people, doors, stretcher and rule 8 code, but never its camera.
Do not change `library/` or `common.js` (three artists work at once): write what you need into your own file, tell the main agent about faults in the library.

## Places (`library/flat/building.js`, cameras `C.lobby.pov` …) and close things (`library/flat/night.js`)
- **lobby** 9 x 8 m. You sit at x 0, z 1.98 and look to the glass doors at z -4 (`C.lobby.pov`). Behind you the lift (z +4). Stairs door in the left wall (x -4.5, z 1.6). States: `clock:[5,2]`, `lamp`, `phone` 'hook' 'off' (lies on the desk) 'hand' (you hold it) 'behind' (behind the log), `log` 'flat' 'open' 'up' (stands), `cams` 1 screens on (never on: rule 6), `chair:0` when you look from the chair, `door` 0..1, `open:1` when somebody walks through, `lift` 0..1, `arrow`, `fog:{k,fade,blow}`, `police`, `dawn`, `shake`, `noclock`.
- **stairs** 12 real steps (`stairY(z)` = height at z), **basement** (steel door z -2.5: `door` 0..1, `lock` 0/1), **loading** (Ray's side of that door, it is at x -.5, z -2.4), **corridor** floor 4 (Nora's door z -4.5: `led`, `door`, `line`), **nora**, **liftCabin** (`floor`, `lit`, `doors`), **yard** (behind the building, the boss's black car), **office** (old place of the new library: the empty office for Ray).
- Whoever stands at a place outside the glass doors, in the lift or behind the steel door is seen only through the opening: just put him there, `R.card(.55,0,-4.62,…)`.
- Close: `table(c)` `wallBg(c)` backgrounds, `deskPhone`, `handset`, `rules(c,{hi,hk})`, `rule8(c,{k})`, `logBook(c,{n,w})`+`penAt`+`pov.pen`, `logShut`, `keyCard`, `beltRadio(c,{t,talk})`, `turnLock(c,{k})`, `clockFace(c,{h,m,s})`, `jacketInside(c,{k,out})`, `cuffs`, `stretcher`, `pov.ear(c,{t,talk})` receiver at your ear, `pov.hold(c,{draw,w,h})`, `pov.reach`, `pov.page`, `waves`, `talkK(l,from,to)` = mouth and sound lines while somebody speaks (from/to in seconds of the line, use `said()`).
- Samples of all of it: names in `library/flat/sheets.js`. See them: `band=1 w=760 c=2 python3 library/flat/test.py /tmp/x.jpg lobby lobby2 night1 …`

## People
Ray `cast(g,'ray',…)`: gray beard, gray uniform, tag RAY, red eyes. He is sad and worried, never evil (only s4 to s17 may look threatening). Boss `cast(g,'owner',…)`: dark coat, dark red scarf, gray temples; **only a voice until s119**. Nora: only on the key card, a foot behind the desk, a covered shape. "You": **no face, ever**; from behind only when you really look away from the camera (at the desk: camera behind you at z > 2.3), at most one scene in four, never two in a row. Police: only blue light and handcuffs.
While Ray talks on the phone show him, or the receiver with sound lines. The boss talks: the radio (belt or in your hand) with its red light and sound lines.

## Continuity
- Clock on the lobby wall: s1 5:02, s18 5:04, s23 5:05, s34 5:10, s51 5:15, s56 5:20, s73 5:44, s75 5:44, s96 5:48, s109 5:52, s110 5:53, s118 5:57, s128 5:58, s134 5:59, s137 6:00.
- Receiver: at your ear s1 to s8 (`phone:'hand'`), lies on the desk s9 to s36 ('off'), at your ear s37 to s54, on the hook s55 to s109, at your ear s110 and s111, hidden behind the standing log from s112 ('behind', log 'up'). s130: the empty hook.
- Log: flat, open in s51 and s52, standing from s112. Lamp on all night. Cameras (screens) dark all night.
- Ray stands behind the glass right of the middle (`RAYP`) s3 to s33. LEAVE on the glass: written in s30, there until s35, faded at s37.
- Steel door: open a hand wide s62, shut s63, locked s71 to s100, open from s101.
- Radio on your belt all night. s114 you hold it in your hand.
- Blue light from s136. First morning light (`dawn`) from s137. Rain: none.

