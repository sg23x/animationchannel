# Notes, video 2 (main agent, 27 December 2026)
He first picked Kailash, then asked which place gets more views globally, and chose Chernobyl at 2:09 am. His words: "Make sure the research is solid, and the viewer is gripped to the very end". What was found on Kailash waits in `videos/_later-kailash/`.
**Aim: viewers all over the world, in English.** The name Chernobyl needs no explaining, the Elephant's Foot does.
Working order of the doors, to be tested against the sources: the empty zone, the arch, the sarcophagus, the dark maze, the flooded cellar (three men, 1986), the radiation, machines that die, the stone too hard for a drill (the rifle), the decision nobody makes.
- People HAVE been in that room. Never "nobody got in". True is: nobody can stay.
- Never a manual: no ways in, no holes, no guards, no state of the damage of 2025, no word on how to get at nuclear material.
- An expert channel (That Chernobyl Guy) has corrected the famous story. Every famous number needs a good source: the first measurement, the deadly minutes, the photo of the man beside it, the three "divers" who are said to have died.
- Living people get no voice and no face like theirs. The narrator says what they said.
- War: no pictures of fighting, no taking sides, at most one plain sentence.
## The owner's brief (27 December 2026, 2:52 am, "If you want"), whole text in `brief.txt`
Taken in: danger in 10 seconds, the missing worker in 30, inside after 90 seconds, a descent with one cutaway, three men who are never mixed up, eight big moments with room around them, sound and three silences, the exact last line, no outro, 11 to 14 minutes.
Bent, because of a rule of ours:
- **The famous photograph is drawn anew in our style, as a shape,** never shown itself and never copied: the rights are not clear, and real-looking pictures would mean YouTube's AI label, which he does not want.
- **"Realistic, cinematic" means light, proportions and movement.** The film stays clearly drawn, same reason.
- **The cutaway is simplified on purpose:** it is a place that is guarded today, so no real plan.
- **Doors 1 and 2 are about 25 seconds long,** not 60 to 130: this video only, for the 90 seconds.
- **The film ends in silence.** The clickable videos of YouTube may lie over the black, without a word and without music. "Subscribe" stands only in the description. The tall version keeps its last card.
- The guide's death moved from door 8 to door 9, so that the rifle, the picture and the loss do not come in one breath, and door nine gets a person.
- **"3D cross-section":** a cutaway with real depth, built from the rooms of our own engine, seen from one corner. No computer model of the real building.
- **"Radiation readings increase":** no steady climb. The highest readings we have (9,000 to 11,500 an hour, F20) were not at the Foot, and a man who was there says the Foot is not the worst place (F18).
- "Of course for love": the words went from The New Yorker into Russian and back. Take the wording from the English article before the final voices, and leave it as told ("she remembered").
## His second note (27 December, 3:12 am, "Use any of this if you want")
Taken in after a check at the source: the swapped shift (door 3), the guide's habits and the empty doorway (door 9), the buried shirt and the order of the last minute, no telephone in the ending (it moved to door 3, where the call belongs), "could have been enough", "almost empty", rifle against glue, time as a quiet thread.
Not taken as he wrote it: "18 months was Checherov's absence" (both exist, see "Careful" in facts.md) and "1992, gauze" (the source says 1990 and a wad with glue).


## Continuity for the final pictures (27 December 2026, simple script). Every artist reads this first
**The look of this film:** muted colors, grey concrete, near black and deep red outside, warm gold the deeper you go. No green glow, no radiation signs, nothing that shines by itself. Calm camera. The big moments get room.
**Light, the first question for every picture:** who or what makes it? Torches (yours, his), a lamp on a helmet, a work lamp that stands there, daylight through a door, the moon. In 1986 pictures inside the ruin: torches only. No light: dark.
**Three times, never mixed up:**
| When | Color | Where |
|---|---|---|
| today, "you" and the guide | grey concrete, warm torch light, the deeper the warmer | all doorways, b4 to c4, c11, d1, d6, d7, e1, e2, e8 to e11, f1, f4 to g2, g5, g8 to g11, h6 to h8, h16, door nine |
| 1986, 1987 inside | cold blue-black, torch light pale | c5 to c9, d2 to d4, g3 (its own glow), h1 to h5 |
| 1986 outside, the flat | warm lamp light, faded | o1 to o5, a2 to a4, d5 (a canteen), d5b, d5c, z4 to z10 |
**"You":** dark red jacket and gloves (`#8E2F22`), hood, never a face. A torch in the right hand. A small grey meter, a watch over the left sleeve.
**Konstantin, the guide:** `W.suit(g,{guide:1})`: stiff white plastic suit with hood, white mask over nose and mouth, dark gloves and boots, a bunch of small meters at the belt, torch in his right hand. Only his eyes are seen, never the whole face. He walks two quick steps, one long one. He always walks in front of you.
**Others:** the three men of the cellar: dark overalls, only dark shapes, knee-deep. The two with the meters: grey work suits and grey caps (`W.suit(g,{cap:1})` in grey), masks. The marksman: grey-blue suit, a dark police cap. **Artur:** only a dark shape with a lamp on his helmet (`W.shape`), the lamp hides his face, also at h10 to h13.
**Valery:** dark hair, blue-grey coat over a light shirt, always from behind or in the dark. His wife: shoulder-long brown hair, a green cardigan at home, a dark coat later, from behind or with her face half hidden. The shirt: light blue with small white stripes. The children: a girl of 13, a boy of 9.
**The flat in Pripyat:** `K.kitchen`, `K.living`, `K.hallway` with 1986 colors, no modern things (no microwave, no flat screen, no mobile phone). The shirt over the back of a chair is in the living room in o3 and z4. **After the evacuation (d5b_2, d5c, z6, z7) nobody is in this flat any more:** she lives in another, strange room: bare walls, a suitcase, another chair, another bed. The same shirt hangs there.
**The room with the stone:** one place for the whole film: `W.ruin(c,cam,{seed:5,door:0,w:4.2,d:5.4,h:2.3})`, the stone at x .5, z -1.6, the man of the photo at x -1.15, z -1.5. The photo is seen from `[0,1.45,2.5,.35,.75,-2,56]`: this view belongs to o7, g11, h7 and the photo only.
**The stone in the photo (o7, o8):** only a flat black shape, no folds, no shine: the viewer must not know yet how big it is. **At h6 your light and Konstantin's light are both on the wall.**
**The stone:** `W.foot`: black, hard, folded, .9 m high. Never glows. 1986 and 1987: black and glassy. 1996: `dull:.6`. Today: at g9 and g10 black in the torch light, from h6 on `dull:.8` with cracks.
**The gate** (e3 to e7, i3): one place: a passage with a table, a tin table top, a lamp above it, a steel frame to walk through, daylight from outside on the left. Two small meters lie on the table since e5.
**One hook** (i2 only): a tiled wall, one hook, a lamp above it. No row of hooks anywhere.
**Nobody:** faces of real people are never drawn like portraits. No blood, no wounds: d5_2 is only red skin.
