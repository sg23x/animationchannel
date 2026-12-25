---
name: publish
description: Upload to YouTube and Instagram, titles, descriptions, schedule. Use after the owner approves the finished video.
---

# Publish (10 min)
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
- YouTube's question about altered or synthetic content is his to answer. Ask it together with the yes.
- Ask the owner first, in chat, with: file, title, description, account, time. Upload as Private, then schedule after the yes.
- **When:** only when the owner says so, at the time he chooses. The times below are suggestions to offer him.
- **Times (US Eastern):** long videos Sunday 10:00, Tuesday 9:00, Friday 12:00. Shorts and Reels 18:00. In India add 10.5 hours in US winter, 9.5 in US summer.
- **Series:** Sunday video: parts Sunday-Monday. Tuesday video: Tuesday-Thursday. Friday video: Friday-Saturday.
- **Description:** as in the skill `titles-thumbnails`: two sentences, chapters, then all sources. Never promise how often videos come. No AI mention.
- **Sources:** `python3 library/tools/facts.py VIDEO` must pass, and every fact that is used has its link in the description.
- Set: not made for kids, English, category Education, subtitle file, end screen to the next video.
- **Reels:** switch on Instagram's AI label, because the narrator is a realistic AI voice.
- After upload read back title, privacy and time, and log the link.
