# Library index

Read this first, then open only the file a scene needs.

| Piece | Kind | File | How to call it |
|---|---|---|---|
| Kitchen, morning and night | Room | `kitchen.js` | `kitchen(night)` |
| Living room with blinds and lamp | Room | `living.js` | `living()` |
| "You", from behind | Character | `figs.js` | `youBack(c, {t, rim, r, dim})`. Never show the face |
| Dan at the stove, waist up | Character | `figs.js` | `dadFront(c, {t, arm, smile, look})` |
| Dan from behind | Character | `figs.js` | `dadBack(c, {t, reach, off, rim})` |
| Face, three-quarter view | Character part | `figs.js` | `face(c, palette, {cap, smile, open, look, brow, tash, fed})` |
| Victor Sable, 1998 photo | Character | `figs.js` | `victor(c)` |
| Hand round a mug, crow tattoo | Close-up | `figs.js` | `mugHand(c, {t, cuff})` |
| Laptop with DNA result | Prop | `scenes.js` | `ui(g, l)` |
| 1998 newspaper page | Prop | `scenes.js` | `page()` |
| Palettes: DAY, NIGHT, BEAM, YOUNG | Colors | `figs.js` | Pass to `face` |
| Lights, camera, ink edges, print texture | Engine | `kit.js` | `sun`, `spot`, `cam`, `card`, `render` |

Setup: run `npm install` in `library/`. Test stills: `python3 film.py stills out.jpg dna@5 dna@20`.

## The stage (every video uses it)
`stage.js` holds the shot registry, the timeline and the subtitles. A video's shots live in `videos/<video>/scenes/*.js` (list them in `parts.json`), each written as `shot(id, (c, l, d) => {…}, {fi, fo})`: `c` is a 1920x804 canvas, `l` seconds since the shot began, `d` its length. Three working examples: `videos/000-example/scenes/a.js`.
- Look at shots: `w=900 c=2 python3 render.py stills /tmp/x.jpg 001-dna 12@.2 12@.9` (id@how far through the shot).
- Rooms come lit and furnished from `stage.js`: `nightKitchen()`, `dayKitchen()`, `livingNight()` with `lightRoom(S, l, lampOff)`. Change the camera, not the room.
- `N.cam(fov, x,y,z, lookX,lookY,lookZ)`, `N.card` for drawn people inside a room, `face2(card, cam)` turns them to the camera.
