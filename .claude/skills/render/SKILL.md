---
name: render
description: Turn scenes into a video file. Use when scenes and sound are ready.
---

# Render (cloud about 55 min for 9 minutes of video, no clicks; Mac page about 3 min with one click)
1. **Cloud, the normal way when the owner is away.** Two at once: `python3 library/render.py work SEG VIDEO f0 f1` on the first and the second half of the frames (24 a second). It fills the folder SEG with small pieces and can be stopped and started again.
2. **Mac to help, no clicks:** `library/pack.sh`, copy the pack to `Desktop/Channel Studio/Work`, unpack in the Mac's own Linux side and run `electron … library/render_mac.js work` with four workers, 160 s a round. About as fast as one cloud worker each round. It drops off when the Mac sleeps, so copy the pieces back after every round.
3. **Mac page, not ready:** it still draws only the first test clip and must be updated to the stage before use. The Render room page (artifact slug `765c503d-65d6-4dd3-9d37-75a3df2e30f2`), when the owner is there to click "Save file".
4. **Subtitles** are a separate strip: `render.py subs BAR.mp4 VIDEO` (2.5 min). **Join:** `render.py join FILM.mp4 VIDEO SEG`, it checks every piece. Lay the strip over the film at y 942 in the last encode (7 min).
5. Add or change sound with `-c:v copy`. Never draw anything again for a sound change.
6. A change in one scene: delete that scene's pieces, run `work` again, join.
7. Helpers in `library/tools/`: `strip.py` (frames of chosen scenes over time), `sheets.py` (contact sheets for the checker), `redo.py` (delete the pieces of changed scenes).
