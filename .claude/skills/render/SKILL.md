---
name: render
description: Turn scenes into a video file on the owner's Mac. Use when scenes and sound are ready.
---

# Render (about 10 min for 9 minutes of video, one click)
**Where:** "Always on mac if mac available. If not then proceed with cloud" (owner, 25 December 2026). First ask `get_device_info`. Mac connected: the Render room on the Mac, one click. Not connected: do not wait and do not ask, `python3 library/tools/cloud_film.py VIDEO DIR OUT.mp4 "why not the Mac"` (about 20 minutes, new look only, stops without the guard's pass). Say in one line which one it was. Test stills (`render.py stills`) are always made in the cloud.

**Mac asleep and he is away:** ask him with a short choice for one exception. Only with his yes for that one film: `library/tools/tall_cloud.py` for Shorts (3 pictures a second, about 22 minutes for three parts). Without a yes: wait.

**The normal way: the Render room page.** Measured on 24 December: all 12,987 frames of video 1 in 2 min 27 s, 537 MB, subtitles included. New look with full detail, 25 December: 73 frames a second, so about 3 minutes for 9 minutes of film.
1. **Load the page (1 min):** `npm install` in `library/` once per chat. `python3 library/tools/room.py VIDEO` prints the file list. Send it with `publish_files` to artifact `765c503d-65d6-4dd3-9d37-75a3df2e30f2`, mode `replace`, `base_version` from `get_artifact`.
2. **Queue the job:** `db_write` a new document `jobs/VIDEO-1` (then -2, -3): `{status:"queued", video:"002-night-guard", file:"Video 2 silent.mp4"}`. For a test add `save:false` and `t0`, `t1` in seconds. `peek:[11,120]` puts small pictures of those seconds in the document: read it with `as_file`, never into the chat.
3. **Open the page** in the Mac's built-in browser: `https://claude.ai/artifact/Fci7t2GBnS72cnokuNSTbX`. The job starts by itself and writes `status` and `fps` into its document every 8 seconds. `failed` says why, also when a scene is missing.
4. **He presses "Save file" once.** The film lands in Downloads. This window is Claude's own security question ("Let this artifact download a file?"): Claude must never confirm it, also not with his yes (tried on 24 December 2026). So use **one click only, for the final version**: check from stills first (`library/tools/look.py`), fix, then render. Tell him the time of the click before the render starts. **Tell him how to find the button:** the browser panel in the Claude app on the Mac is often hidden. Cmd + Shift + B or the globe icon brings it back. Never through a link: that opens a new, empty page without the film.
5. **Sound:** `sound.py mix VIDEO` in the cloud, then `ffmpeg -i mix.wav -c:a aac -b:a 256k mix.m4a` (under 25 MB) and copy it to `Desktop/Channel Studio/Work`. Ask for the Downloads folder once (read only is enough). On the Mac: `ffmpeg -i film -i mix.m4a -map 0:v -map 1:a -c copy -movflags +faststart "Videos/Video 2.mp4"`.
6. **Copy for the phone (1 min):** 1280 wide, crf 25, maxrate 1400k, 46 MB for 9:31. Send it in the chat, so that he can watch it anywhere. (The ffmpeg on the Mac is old: `ebur128` with `framelog=quiet` shows 0 LUFS there although the sound is fine; use `volumedetect`.)
7. **Check:** `ffprobe` must show 1920x1080, 24 fps, the right number of frames and `color_range=tv`, `color_space=bt709`.
8. **A change in one scene or a subtitle:** render the whole film again, it takes 3 minutes. A sound change only repeats point 5.

**No click possible (he is away, the Mac is awake):** `library/pack.sh`, copy the pack to `Desktop/Channel Studio/Work`, unpack it on the Mac's Linux side, then `library/mac.sh setup`, `round` again and again, `join`. About 75 minutes, 3 frames a second, 150 seconds a round; nothing keeps running between rounds. Subtitles are included.

**Known traps:** the page reloads and the job stays on "rendering" when the graphics memory is full. Since 24 December `kit.js` gives the memory of unused sets back and `room.js` moves finished pieces out: video 2 has eight big sets and runs at 90 frames a second. If it happens again, queue the film in two halves with `t0`, `t1`, reload the page between them, and join them with ffmpeg. the Mac's disk is nearly full (13 GB free on 24 December) and a film needs 1.1 GB on the way, so look first and tell him which silent films he can throw away. Files on his Desktop can be in iCloud only ("Resource deadlock avoided"): stage them once to bring them back.
Helpers in `library/tools/`: `strip.py` (frames of chosen scenes over time), `sheets.py` (contact sheets for the checker), `redo.py` (delete the pieces of changed scenes, only for the way without a click).

**Film in the cloud (25 December 2026):** `cloud_film.py` needs 8 to 11 minutes for 9 minutes of film when nothing else runs, draws scene by scene and goes on where it stopped. After a repair delete only the pieces of the changed scenes (name = first frame number) and start it again. Draw the film only when the checkers have nothing open. Then look at the real film: a picture every half second.

## Only a few shots changed (25 December 2026)
No new render and no click. 1. Guard on the whole video. 2. `python3 library/tools/pieces.py VIDEO SHOT SHOT` draws only these shots (100 pictures in 14 s) and prints first and last picture number. 3. Copy the pieces to `Channel Studio/Work` on his Mac. 4. There with ffmpeg: `trim` the film before, between and after, `concat` with the pieces, sound `-c:a copy`. No `fps` filter, it swallows the last picture. Full-HD phone copy (`veryfast -crf 25 -maxrate 1300k`) 91 s, big version (`veryfast -crf 17 -maxrate 9000k`) 111 s, each in its own `device_bash` call: a job left in the background there is killed. 5. Compare old and new film picture by picture: only the changed shots may differ.
**Second render page:** "Render room 2", slug `4c10e774-af5c-4ab8-aef4-7b66dc6a65c5`, same page, for a second chat. Measured: 12,778 pictures in 103 s (124 a second).
**After the render look at the finished film itself**, two pictures a second on sheets of 12 x 12. That found two ugly tears nobody had seen in the strips.

**Mac, lessons of video 4 (27 December 2026):** 1. `room.py` sends every file in `scenes/` now, also those that only other files import. 2. After new files are sent, an open Render room page loads itself again. A job queued in that moment stays on "rendering" for ever: open the page, wait until it says "Ready", then queue the job. 13,363 pictures in about 110 seconds. 3. The window "Save file" waits. When he is on the phone, say so before, and give him the choice "cloud" (one word, no click, 10 minutes).

