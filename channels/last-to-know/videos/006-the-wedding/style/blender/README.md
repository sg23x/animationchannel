# 3D look, all from code (27/28 December 2026)
The owner dropped generated pictures: people, places, things and movement come from code only. **He has not said yes to this look yet.**
- `sdf.py` sculpting, `daniel.py` head, `hair.py`, `eyes.py`, `body.py` clothes, `hand.py`, `props.py` lace, shoes, dress, `world.py` sky, sea, railing, deck.
- `rig.py` + `actor.py` move the skin, `play.py` springs (fast start, small overshoot), `film3d.py` shots a and c, `shot2.py` shots b and d, `end.py` sound and subtitles.
- Paths point to `/tmp/b3`. First `python3 daniel.py`, `python3 body.py`, then `film3d.py a 0 72 1`. Needs `pip install bpy==5.3.1 scikit-image scipy opencv-python-headless`.
- Measured in the cloud (2 cores, no graphics chip), 1280x536, 14 samples: Daniel 30-35 s a picture, heel and hands 43-53 s. 240 pictures = 2 h 25 min. A 6-minute film is about 8,900 pictures.
- `mac/`: speed test for the owner's Mac (Metal), lies in `Channel Studio/3D speed test`. **Measured 28 December, 00:42, Apple M3 with 8 graphics cores: 4.3 s a picture on average (3.2 to 5.7), the very first one 144 s.** That is 7 to 10 times faster than the cloud. 8,900 pictures = about 11 hours, if the Air does not get too hot (not tested for long). Only 8.5 GB free on the Mac: write small video pieces, not single PNGs (0.85 MB each).
- The movement guard cannot read this 3D. Checked by eye as strips and with a picture-to-picture jump test.

**28 December, 00:46, the owner on the first test clip: "face is very disproportionate. please fix it."** Cause, measured: chin too long, jaw as wide as the cheekbones, forehead too short, ears too big, eyes too close. New head: brow to nose = nose to chin = hairline to brow.
**The Mac draws by itself:** he starts `mac/Draw the film 2.command` once (window stays open), Claude puts lines like `film3d.py a 0 72 1` as `NN.job` files into `3D speed test/queue`, pictures land in `film/`. 1600x670, 14 samples: about 4 s a picture. **Never keep the program on his Desktop: it is synced with iCloud and the Mac is almost full, iCloud takes files away and Python is killed (exit 137).** It lies in `Movies/Channel Studio 3D`.

**Second test clip (28 December, 01:45), drawn on the Mac, 240 pictures in 37 min at 1600x670:** Daniel 4 to 8 s a picture, heel 5 to 6.5, **hands 9 s at the start and 25 s at the end**. Average 8.4 s, so 8,900 pictures = about 21 hours, not 11. Why the hands got slower is not known yet: heat, or old data piling up in `shot2.py` (a new mesh for every picture). Find out before the full film. iCloud also took away finished pictures while drawing: next time write to `Movies/Channel Studio 3D` (needs his permission for that folder).

**28 December, 01:48, the owner on Daniel's second test: "Face ok".** The face is locked.
**`run/`, the bride runs (02:08):** `gait.py` steps (feet stand still on the boards), `cloth.c` cloth solver (`gcc -O3 -march=native -ffast-math -shared -fPIC cloth.c -o cloth.so -lm`), `dress.py` dress and veil (8 s for 100 pictures), `bride.py` body from behind, `runshot.py` deck, light, camera, `endr.py` sound. Drawn on the Mac: 4.4 s a picture for the first minute, then 9.5 to 10 s. **The Air slows down by half when it is warm, so count about 10 s a picture: 8,900 pictures = about 25 hours.** Still to repair: skirt a little darker than the top, a step at the shoulder, small light spots at the waist.

**28 December, 02:10, the owner on the running bride: "Yes".**
**`fall/`, the floor breaks (02:36):** `act.py` step and fall, `sim.py` dress for it, `boards.py` torn boards, splinters, `fallshot.py` shot e (her shoe) and f (her own eyes, rocks 16 m below), `endf.py` sound. On the Mac: e 7 to 10 s a picture, f 3 to 5 s. Shoes: on the floor the toes stay flat (also repaired for `run/`).
Shot e is cut after picture 34: from 36 on the dress goes through itself (the solver has no cloth-against-cloth check). **Build that check before the film.**
