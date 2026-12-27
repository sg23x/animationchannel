# 3D look, all from code (27/28 December 2026)
The owner dropped generated pictures: people, places, things and movement come from code only. **He has not said yes to this look yet.**
- `sdf.py` sculpting, `daniel.py` head, `hair.py`, `eyes.py`, `body.py` clothes, `hand.py`, `props.py` lace, shoes, dress, `world.py` sky, sea, railing, deck.
- `rig.py` + `actor.py` move the skin, `play.py` springs (fast start, small overshoot), `film3d.py` shots a and c, `shot2.py` shots b and d, `end.py` sound and subtitles.
- Paths point to `/tmp/b3`. First `python3 daniel.py`, `python3 body.py`, then `film3d.py a 0 72 1`. Needs `pip install bpy==5.3.1 scikit-image scipy opencv-python-headless`.
- Measured in the cloud (2 cores, no graphics chip), 1280x536, 14 samples: Daniel 30-35 s a picture, heel and hands 43-53 s. 240 pictures = 2 h 25 min. A 6-minute film is about 8,900 pictures.
- `mac/`: speed test for the owner's Mac (Metal), lies in `Channel Studio/3D speed test`. Not started yet. Result goes to `result/times.json` there.
- The movement guard cannot read this 3D. Checked by eye as strips and with a picture-to-picture jump test.
