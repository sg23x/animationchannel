# Acting: examples, comparison, tests (no episode, no list of videos sees this folder)
How to use it: `handbook/08_DRAWING.md`, "Acting". Library: `../act.js`.
| | |
|---|---|
| `videos/example` | six performances that run: scheme, grab, flinch, bend, double take, conversation. `python3 library/toon/film.py library/toon/acting/videos/example strip /tmp/e.jpg e2 n=12 w=480 c=4` |
| `videos/reel` | five pictures of `ltk-009` again with acting, and a quiet reaction. `python3 library/toon/acting/compare.py OUTDIR` = before and after side by side, strips, phone size. `ltk-009` is only read |
| `videos/evidence` | promises kept and broken, for `acts.py` |
| `test.py` | after every change in `library/toon/`: `python3 library/toon/acting/test.py` |
**Switch it off for one picture:** use `S.cam` and the old options, nothing else changes. **Take it back completely:** `git revert` of the merge; old films do not use it.
