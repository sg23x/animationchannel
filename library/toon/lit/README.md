# The new look: the same figures in places with depth, light and shadow (28 December 2026)
His question: "can we make 100% inspired content with similar or even better quality with claude here?" His yes to one minute of film: 5:11 pm. Test film: `channels/last-to-know/videos/905-new-look` (first minute of video 8, same voice, same scenes, 0 credits). **"yes new look", 5:49 pm: every film from `ltk-009` on.**
| File | What |
|---|---|
| `light.js` | `Lit`, the stage with light: every figure gets a shade side, a warm edge and a shadow on the floor. `S.set(key, paint, light)` = the place, painted once; it goes soft by itself when the camera is close (zoom 1.4 to 2.1). `S.near` things in front of the camera, `S.air` light added on top, `beam`, `motes`, `S.glow(y, box, f, {foot})` = any drawing gets the same light, `S.prop(…, {lit:[left,up,right,down]})`. Importing it switches the look on and the words burned into the long film off (`LOOK`) |
| `geo.js` | depth: `geo(c,{vx})` → points `p(x,y,z)`, `face box boards tiles rug sun shade dirt`, `room(c,{W,D,H,wall,panel,floor,pat})`. A grown-up is 470 high, floor line 950 = distance 909 |
| `things.js` | window (back wall, side wall), curtain, tree, bush, cloud, sky, picture, plant, books |
| `kit.js` | everything a scene file needs from one import: figures, places, things, effects, big hands, `holds`, `toHand`, `WORD`, `score`. The kit of a film begins with `export*from'/library/toon/lit/kit.js'` |
| `places.js` | `babyroom hall kitchen living yard`, `deskFront` = a table right in front of us. **Same names, floor lines and solids as `../places.js`**, so old scenes and the guard work unchanged. `{depth:1}` = people get smaller further back |
**An old scene in the new look:** in the kit take the places from here instead of `../places.js`. Then look at: big hands and jars (use `glow`), flat tables (use `deskFront`), words on the wall, night (`time:'storm'`).
| `places2.js` | `bedroom classroom street attic` (28 December, evening; pictures: `videos/907-places`) |

**Missing:** gym, shop, cellar, arena. **A new place** (about 4 minutes): `handbook/08_DRAWING.md`.
**The guard** checks this look with the same rules (`guard.py` counts these files in its print).
**Speed, one minute = 1,497 pictures:** here 3 min 15 with two processors, about 8 a second. His MacBook Air, page `render-room/speed/`, panel hidden: 3 min 35, 7 a second. So the cloud draws. The old look ran at 70 to 120 a second on the Mac, because it was made for the graphics chip: worth a try later, not needed now.
