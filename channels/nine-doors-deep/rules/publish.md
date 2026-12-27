# Publishing of Nine Doors Deep: only for this channel
The shared part is the skill `publish`.
**This way works (27 December 2026, his words: "please post it yourself, without vidiq. i have mac on"): YouTube Studio in the built-in browser on his Mac. 15 minutes, one click from him.**
1. His Mac is on and the Claude app is open. `get_device_info`, then open `studio.youtube.com/channel/UCLKK5XAlu_kXqBSIDhCBsUg/videos/upload`. The ID in the address is the check that it is Nine Doors Deep. Look whether something is there already.
2. Ask for the folder `~/Desktop/Channel Studio/Videos` (`device_request_folder_access`), send the files into the chat (`SendUserFile`, up to 400 MiB), then `device_commit_files` with their ids, one big film per call.
3. Choosing files is the only thing that needs him. Put a white box with a button over the page (an own `input type=file multiple`, files kept in `window.nddFiles`) and ask him to choose all files that start with "NDD 00x" at once. Do not reload the page after that.
4. "Upload videos", then put the film into `ytcp-uploads-file-picker input[type=file]` with a `DataTransfer` and a `change` event. 400 MB take 1 minute.
5. Title and description: `execCommand('insertText')` into `#textbox`. Compare the description with `titles.md` (sha256). Thumbnail: the image input in `ytcp-thumbnail-uploader`. "Show more": tags (type, then Return), language English, category Education. Not made for kids.
6. Video elements, Subtitles, Upload file, With timing: hold back the click on `captions-file-loader` and set `subtitles.srt`. Done.
7. Visibility: **Public**, Publish (always, owner, 27 December 2026; only after his word "publish"). First points 5, 6 and 8, then this one. Then the same for the short version (no thumbnail). Links into `publish.md`.
8. **"AI use" in Studio ("Show more"): No** (owner, 27 December 2026, hard rule in `CLAUDE.md` at the top). First look at the four points of the question: true for this film? Then No, then Save. The files carry Claude's content note, never take it out.
9. **Order:** the long film first, then the Short. Wait for "Changes published" before you leave the page. "Related video" of the Short: under a teaser the long film of the **same** story, under a Short with the whole story that of **another** video (`CLAUDE.md` at the top). It only shows public ones; is there no other one yet, leave it empty.
10. **Reel:** the same white box works on instagram.com, but it needs his click at the Mac. When he is away: send him the Instagram file and the text, he posts it from his phone in 3 minutes (video 1). Afterwards look at the profile in the browser: right account, whole length, AI label. It shows up after about 5 minutes.

**When his Mac is off: the owner uploads himself, from his phone (video 1, 26 December 2026: "Do it without vidiq", "Give me all the material. I will upload myself from phone").** After his word "publish" send into the chat, all at once:
1. Long film for YouTube. **The chat takes files up to 400 MiB**: make it about 395 MB (`ffmpeg … -preset medium -tune animation -b:v 4650k -maxrate 10000k -bufsize 20000k`, sound copied, 14 min for 11 minutes of film). Do this during the last checks, so he does not wait.
2. Short version for YouTube, short version for Instagram, `thumb.png` (under 2 MB), `subtitles.srt`.
3. One text file: title, description, tags of the long film, title and text of the Short, text of the Reel. Names start with "NDD 001".
4. The steps in plain words: right channel first (Nine Doors Deep, not Last To Know), visibility **Public**, not made for kids, "AI use": No (hard rule in `CLAUDE.md` at the top). In the Shorts screen the bar at the bottom must cover the whole film (2:57), or the end is cut off.
5. After his "done": look at both videos in the built-in browser if his Mac is on, and write the links into `publish.md`.
vidIQ below is only for the case that he asks for it again. It connected only Last To Know (tried three times on 26 December).

**How:** vidIQ. YouTube channel `UCLKK5XAlu_kXqBSIDhCBsUg` (@NineDoorsDeep), Instagram @ninedoorsdeep. **Neither is connected to vidIQ yet:** first `vidiq_authorize_with_youtube` and `vidiq_social_account_connect`, he signs in himself. Read the channel ID back before every upload: Last To Know hangs on the same login, and a film on the wrong channel is the worst mistake here.
- **Description:** as in the skill `titles-thumbnails`: two sentences, chapters, then all sources. Never promise how often videos come. No AI mention.
- **Sources:** `python3 library/tools/facts.py VIDEO` must pass, and every fact that is used has its link in the description.
- Category: Education.

**Measured with video 2 (27 December 2026): long film, Short and Reel by Claude in 42 minutes from "Publish now", 20 of them waiting for his two clicks at the Mac.** What helped:
- He allowed the folder at once. He has to choose files **twice** (YouTube Studio, then instagram.com, because files do not cross from one site to the other): put both white boxes up at the start, in two tabs, and ask for both clicks in one message.
- The file input of Instagram's "New post" takes the file by `DataTransfer` like YouTube's. **It cuts the film square: press the crop button and take 9:16 before Next.** Then cover (first frame), text, "Add AI label" on, Share.
- End screen of the long film: first template (1 video, 1 subscribe), then for both boxes the start 5 seconds before the end ("8:04:10"), or they lie over the sad last scene for 20 seconds.
- The box for the Short's related video is under "Video elements". Wait for "Checks complete" before Publish, 3 to 5 minutes, or YouTube warns.
- The description is long: take it out of `titles.md` with its first two sentences (they stand after the line about the chapters), and compare the sha256 of the box.
