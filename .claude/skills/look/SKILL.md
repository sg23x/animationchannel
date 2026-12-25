---
name: look
description: The visual style of Nine Doors Deep: colors, light, characters. Use before drawing anything new.
---

# Look: the mix (picked by the owner on 25 December 2026 for Last To Know)
**Here with its own colors, so that nobody takes the two channels for one:** outside near black and deep red (`#0E0509`, `#1B0A12`, `#B3261F`), inside gold (`#FFC14D`, `#FFE7A8`). The deeper, the warmer. The sign of the channel is the keyhole at the end of nine frames (`brand/`). Not used here: the green, plum and navy night walls of Last To Know as the main color. **He has not seen a picture of this look yet: show him three stills before the drawing starts.**
Flat shapes without lines, dark light, tired eyes, gritted teeth. Simple 2D made with code. Never try to copy professional animation, never copy another channel's characters.
**Everything is in `library/flat/`. The list is `library/INDEX.md`: read it first.** The old drawings are in `library/old/` and are never used in a new video.

**Rules**
- **Everything stands in a real room in metres and the guard checks every frame** (`library/tools/guard.py`, see skill `scenes`). After a change in `library/flat/`: `guard.py library` must say 0 faults.
- **Definition: level A (owner, 25 December 2026, "Also go with A").** No outlines, but every thing has light and shade: soft light from the upper left, dark lower right, a thin bright edge (`DEFN.lvl=1`, on by itself). Not chosen: B (hair, wood grain, folds) and C (dark lines). New flat things get it with `lit(c,f,[x,y,w,h])`, hands and sleeves with `skinBox`, `gripHand`, `sleeveArm`.
- **Never an empty background, close-ups included** (owner, 25 December 2026, about 0:00 and 0:07: "very very plane and basic"). A close thing stands in its real room, with the room behind it. Not on a plain table, a plain wall or one color.
- **The face of "you" is NEVER shown** (owner, 25 December 2026), not in glass, a mirror, a photo or a phone. Show you in turn: your own eyes with your hands in the picture (`pov`), from behind (`youBack`), your shadow (`youShadow`), your feet (`youFeet`). **From behind at most one scene in four, never two in a row.** Your own eyes is the normal way.
- **Everybody else shows feelings with the face:** `fear`, `angry`, `sad`, `smile`, `talk`, `turn`, `look`. Big eyes, small pupils, heavy brows. Fear is the only time the eyes are huge.
- **Light tells the mood.** One main lamp a scene, warm. The rest is blue and dark. The big pale circle on the wall behind a lamp belongs to the look. Danger: the lamp goes out, only the moon, a phone or a torch is left.
- A small figure in the dark has light on it, or it is gone on a phone.
- **Rooms have real depth.** They are boxes in metres and the camera may stand anywhere: use another corner each time (`CAM`), never the same flat front view twice in a row.
- Night walls: green `#56766F`, plum `#6B5560`, blue `#4D5C7A`, olive `#6E6A52`, gray `#5C6B74`. Warm things stand out: orange `#D9763A`, red `#C5302B`, yellow `#D0A23E`. Red is for the thing that matters.
- New person: change skin, hair, age, clothes in `CAST`. Never the same mix twice within 10 videos. New place: copy the closest one in `places.js`.
- Film frame as before: 1920x1080, black bars, 804 px of picture, subtitles in the lower bar.
**Test:** `python3 library/flat/test.py OUT.jpg NAME …` (names in `sheets.js`), about 0.1 s a picture.
Time (measured 25 December): the whole starter set 10 min of drawing; a new place about 1 min, a new person seconds, a new thing seconds.
