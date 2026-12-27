# The puppet: ink pictures that act (27 December 2026)
He liked the ink stills, not the pushed stills, not the code drawing ("the groom doesn't look handsome. the hands are weird"). This is the way between: the ink picture is the skin, code is the actor.
1. `sr.py` 4 times sharper (RealESRGAN anime 6B, weights from GitHub, 140 s a picture, no torch).
2. `lm.py` 468 points of the face with depth (face_landmark.tflite out of the mediapipe 0.10.21 wheel). They sit right on ink drawings too.
3. `matte.py` + `matte()` in `puppet.py`: cut out with isnet-anime, hair by brightness against the sky.
4. `puppet.py` eyes (iris, white, lids that close), jaw and teeth, turn of the head in 3D, breath. `scene.py` acting() = what he does, only numbers. `hands.py` the grip. `film.py` renders: 0.6 s a picture, two processes at once.
- **A turn needs two pictures of the same person** (three-quarter and front), the change is hidden in a blink.
- **Every new person needs:** front, three-quarter, front with closed eyes. Eye outlines are set by hand (about 5 min a face).
- The big cut-out model (BiRefNet, 1 GB) runs out of memory here.
- The guard cannot read this. Checked by eye on strips and by counting jumps.
- Large files (4x pictures, models) are not in git, `sr.py` and `matte.py` make them again. The paths in the files are still /tmp/rig.
