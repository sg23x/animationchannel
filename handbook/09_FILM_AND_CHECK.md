# Steps 5 and 6: draw the film, check it, repair it (90 min)
**In:** all scenes drawn, guard 0 faults. **Out:** `check.md`, a film without faults (still with the free voice).

## Drawing the film
```
V=$(python3 library/tools/where.py VIDEO)
python3 library/toon/cut.py VIDEO draft
python3 library/tools/guard.py VIDEO
nohup python3 library/toon/film.py VIDEO film ~/render/VIDEO ~/out/film.mp4 $V/audio/mix.m4a > ~/render/film.log 2>&1 &
```
- It must end with `FILM DONE`. **The film has 60 pictures a second** (owner, 29 December 2026, 1:50 am: "need to have the final video in 60 fps"; `channel.json`, `fps60`: 9): about 6 min 40 for a minute of film in the cloud (two processors), 40 minutes for a film of six minutes. With `cards=1` (rough film with plain cards) 30 a second, half the time. **The cloud draws, his Mac stays free** (tried on 28 December 2026: the Mac is not faster, and it would need his click). Nothing in this work waits for him or his Mac.
- Never one long call in the foreground: background, and every 3 minutes a line to him with the real count.
- It draws picture by picture into the folder and **goes on where it stopped.** After a repair: `film.py VIDEO redo ~/render/VIDEO 12a 12b` throws away the pieces of these pictures (and the closing frame when it was the last one), then guard, then start it again. **When the times change (other voice), everything is drawn again into a new folder.**
- Then look at the file: `ffprobe` (1920x1080, **60 frames a second** from `ltk-009` on, right length), sound with `ffmpeg -i FILM -af volumedetect -f null -` (peak under -1 dB).

## The check (`checker`, two at once, each half of the film)
You are the last eyes before the owner. **When you are not sure, it is a fault.** Nobody who drew it checks it.
1. `python3 library/tools/guard.py VIDEO` = 0 faults. It cannot see everything.
2. `python3 library/toon/motion.py VIDEO FILM.mp4 OUTDIR`: every picture of the film as strips of 8 moments a second, the first one of each picture red. **This look found in video 8 what the guard and three critics had missed.** For each: Who or what moves, and why? Does it stand on something? Does the hand touch what it holds? Would a stranger ask "why is that moving"? Elbows, jaws, hats? **And the other way round:** does he really do what the words say, do we see the contact and what comes of it, without sound? A still face that is meant to be still is no fault (`python3 library/toon/acts.py VIDEO` lists promises without a trace, and the pictures that are still on purpose with the reason).
3. **At every cut inside one scene:** are the same people and things still there, in the same place, with the same things in their hands? Same clothes, same light, same open door?
4. The list "look with your own eyes" of the guard.
5. `16_KNOWN_FAULTS.md`, line by line.
6. Story: would a stranger still be watching at 0:30, 3:00, 6:00? Name the moment you would leave. The hook: first 5 seconds alone, then the first 30, 0 to 10. Under 8 is a fail.
7. Simple? Which word would a child of twelve not know, where did you have to think back?
8. Ad rules (`02_HARD_RULES.md`, 17), AI answer "No" is true (4), whispers 0, nothing from `log/episodes.md` repeated, the thumbnail's moment is there, no word on the screen cut off or wrong.
9. The closing frame: 1 to 3 seconds, the last line is over before it comes.
Tell the checkers: no web, change nothing, for each fault: picture, second, what a stranger would think it is, the repair. MUST or NICE.
**A small fault of movement is never "only a small thing": it is a fail.**
**A new kind of mistake?** Put a picture with that fault into `library/toon/selftest/videos/001/`, teach `library/toon/guard.js` to catch it, then repair the scene.

## Repair, then the same two look once more
All MUST, most NICE. Guard again, `redo` for the changed pictures, draw, `motion.py` again: only the pictures that changed. Then `check.md` (form: `handbook/forms/check.md`) with the table **Movement: one line for every picture**, verdict `ok`. `step.py done check` counts the lines. Never write `ok` for a picture you have not looked at.
**A film with a known fault is never called finished.** What stays (small things) is written down and told to him in one line.
