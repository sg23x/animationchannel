---
name: publish
description: Upload to YouTube and Instagram, titles, descriptions, schedule. Use after the owner approves the finished video.
---

# Publish (10 min)
**This way works (27 December 2026, his words: "please post it yourself, without vidiq. i have mac on"): YouTube Studio in the built-in browser on his Mac. 15 minutes, one click from him.**
1. His Mac is on and the Claude app is open. `get_device_info`, then open `studio.youtube.com/channel/UCLKK5XAlu_kXqBSIDhCBsUg/videos/upload`. The ID in the address is the check that it is Nine Doors Deep. Look whether something is there already.
2. Ask for the folder `~/Desktop/Channel Studio/Videos` (`device_request_folder_access`), send the files into the chat (`SendUserFile`, up to 400 MiB), then `device_commit_files` with their ids, one big film per call.
3. Choosing files is the only thing that needs him. Put a white box with a button over the page (an own `input type=file multiple`, files kept in `window.nddFiles`) and ask him to choose all files that start with "NDD 00x" at once. Do not reload the page after that.
4. "Upload videos", then put the film into `ytcp-uploads-file-picker input[type=file]` with a `DataTransfer` and a `change` event. 400 MB take 1 minute.
5. Title and description: `execCommand('insertText')` into `#textbox`. Compare the description with `titles.md` (sha256). Thumbnail: the image input in `ytcp-thumbnail-uploader`. "Show more": tags (type, then Return), language English, category Education. Not made for kids.
6. Video elements, Subtitles, Upload file, With timing: hold back the click on `captions-file-loader` and set `subtitles.srt`. Done.
7. Visibility: **Private**, Save. Then the same for the short version (no thumbnail). Links into `publish.md`.
8. **"AI use" in Studio ("Show more"): No** (owner, 27 December 2026, hard rule in `CLAUDE.md`). First look at the four points of the question: true for this film? Then No, then Save. The files carry Claude's content note, never take it out.
9. **Public:** only after his yes. Edit page, Visibility, Public, Done, Save. The long film first. Then in the Short: "Related video", choose the long film (it only shows public ones), then public.
10. **Reel:** the same white box works on instagram.com, but it needs his click at the Mac. When he is away: send him the Instagram file and the text, he posts it from his phone in 3 minutes (video 1). Afterwards look at the profile in the browser: right account, whole length, AI label. It shows up after about 5 minutes.

**The owner uploads himself, from his phone (since video 1, 26 December 2026: "Do it without vidiq", "Give me all the material. I will upload myself from phone").** After his yes to both films send into the chat, all at once:
1. Long film for YouTube. **The chat takes files up to 400 MiB**: make it about 395 MB (`ffmpeg … -preset medium -tune animation -b:v 4650k -maxrate 10000k -bufsize 20000k`, sound copied, 14 min for 11 minutes of film). Do this during the last checks, so he does not wait.
2. Short version for YouTube, short version for Instagram, `thumb.png` (under 2 MB), `subtitles.srt`.
3. One text file: title, description, tags of the long film, title and text of the Short, text of the Reel. Names start with "NDD 001".
4. The steps in plain words: right channel first (Nine Doors Deep, not Last To Know), visibility **Private**, not made for kids, the question about altered content is his. In the Shorts screen the bar at the bottom must cover the whole film (2:57), or the end is cut off.
5. After his "done": look at both videos in the built-in browser if his Mac is on, and write the links into `publish.md`.
vidIQ below is only for the case that he asks for it again. It connected only Last To Know (tried three times on 26 December).

**How:** vidIQ. YouTube channel `UCLKK5XAlu_kXqBSIDhCBsUg` (@NineDoorsDeep), Instagram @ninedoorsdeep. **Neither is connected to vidIQ yet:** first `vidiq_authorize_with_youtube` and `vidiq_social_account_connect`, he signs in himself. Read the channel ID back before every upload: Last To Know hangs on the same login, and a film on the wrong channel is the worst mistake here.
1. `vidiq_video_upload` with `localFile`, run the command it returns, call again with the `uploadId`. `vidiq_upload_image` for the thumbnail.
2. `vidiq_social_post_draft_create`, privacy private. Show the owner the exact draft.
3. After his yes: `vidiq_social_post_publish`. Read back with `vidiq_social_post_status`.
4. Write title, link, time and privacy to `publish.md`.
**What works (24 December 2026, video 2):**
- The film is over 400 MB: split it on the Mac (`split -b 280m`), stage the parts, join in the cloud, compare the md5, then send it from the cloud (4 seconds).
- The thumbnail link of `vidiq_upload_image` is blocked in the cloud and on the Mac (mcp.vidiq.com). Way around: make a 3-second clip of `thumb.png` with ffmpeg, upload it with `vidiq_video_upload`, take the picture out with `vidiq_edit_media` `extract_thumbnail` (png, 1280x720, 1 credit), give its link to `vidiq_upload_image`.
- No credits: `vidiq_daily_credits_claim` is free, 20 a day.
- The draft has no field for subtitles, "made for kids" and end screen: the owner checks these in YouTube Studio.
- Upload to YouTube took 1 minute. Read back with `vidiq_user_videos` (5 credits). The thumbnail of a private video cannot be seen from here: ask the owner to look.
- Publishing time afterwards: `vidiq_update_video` with `privacyStatus` private and `publishAt` in UTC (5 credits).
- YouTube's question about AI: always No, see `CLAUDE.md`.
- Ask the owner first, in chat, with: file, title, description, account, time. Upload as Private, then schedule after the yes.
- **When:** only when the owner says so, at the time he chooses. The times below are suggestions to offer him.
- **Times (US Eastern):** long videos Sunday 10:00, Tuesday 9:00, Friday 12:00. Shorts and Reels 18:00. In India add 10.5 hours in US winter, 9.5 in US summer.
- **Series:** Sunday video: parts Sunday-Monday. Tuesday video: Tuesday-Thursday. Friday video: Friday-Saturday.
- **Description:** as in the skill `titles-thumbnails`: two sentences, chapters, then all sources. Never promise how often videos come. No AI mention.
- **Sources:** `python3 library/tools/facts.py VIDEO` must pass, and every fact that is used has its link in the description.
- Set: not made for kids, English, category Education, subtitle file, end screen to the next video.
- **Reels:** switch on Instagram's AI label, because the narrator is a realistic AI voice.
- After upload read back title, privacy and time, and log the link.
