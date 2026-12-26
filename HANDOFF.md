# Handoff, 25 December 2026, 8:00 am India time
Read this after `CLAUDE.md` when you start in a new chat. Rewrite "Now" at the end of every session.
## Now
- **Video 1, the tomb of China's First Emperor. He said yes to the rough film ("Continue", 26 December 2026, 5:58 am).** The normal order counts again.
- **He has three titles with thumbnails since 6:05 am and picks one** (1 "DON'T.", 2 "HE'S STILL INSIDE", 3 "SEALED 2,200 YEARS", see `titles.md`). Recommended: 1. When he answers: write it into `titles.md` and `status.json`/`log/decisions.md`, copy the picture to `thumb.png`, then `step.py 001 start scenes`.
- **Then step 4, the final pictures** (about 2 h): the open list at the end of `check.md` (too many pictures of the hill cut open and of the red doors, faces of the men in the tent, the rebel army). Start `autosave.sh` and six wake-ups first.
- Facts are finished: F12, F17, F19 have better sources, F32 is new. Three lines of the script changed since the film he saw (list in `check.md`), free voices and timing are done again: 11:25, 16,444 frames. No new film was drawn from it.
- Thumbnails: `library/tools/thumbs.py 001` draws `scenes/thumbs.js`.
- **Narrator not chosen.** The rough film uses the free voice bm_george (British). It must not be the narrator of Last To Know.
- To change something: `write_script.py`, then `facts.py`, `draft_voice.py`, `cut.py 001 draft`, `make_sound.py`, `balance.py 001`, `guard.py 001`, `cloud_film.py` (delete the pieces in the folder when the timing changed), `jumps.py`.
- **YouTube** @NineDoorsDeep, channel ID `UCLKK5XAlu_kXqBSIDhCBsUg`, under his Google account next to Last To Know Stories. Phone verified. Picture, banner, description and link are up. **Instagram** @ninedoorsdeep: picture, bio and link are up. Open: professional account, vidIQ for both accounts, no dashboard for this channel.
- The built-in browser on his Mac is now switched to Nine Doors Deep on YouTube. For Last To Know Stories switch back first.
## The owner
In India, often on the phone. Short plain answers, no jargon. Stops you when he has a question: answer it and go on. Gives the command for every video. Nothing goes public without his yes. More: `HANDOFF.md` of `sg23x/lasttoknowstories`.
## Lessons
- **Rough film of video 1:** the first version was finished after 75 minutes, a checker found 38 faults, the second version took another 35 minutes. Plan both rounds.
- A comment behind code in one line switches the rest of the line off: seven minutes of recording were lost that way. Test one line first.
- The free British voices (`bm_`, `bf_`) need British sounds (`en-gb`), `draft_voice.py` does it now. Print the sounds of names and years before recording.
- **YouTube Studio:** after "Publish" wait for "Changes published" (up to 20 seconds with pictures). Leaving the page earlier throws everything away.
- Chrome is not connected, and the built-in browser has no tool to upload files. Pictures were drawn by code inside the page and put into its file field.
- YouTube searches in the built-in browser are free and good enough to test an idea. vidIQ gives 20 credits a day for both channels, and making a video public costs 5.
- The name "Nobody Gets In" belongs to a big animated channel (76,000 subscribers): do not use those words as a title or a series name.
