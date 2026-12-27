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
