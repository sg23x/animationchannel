---
name: publish
description: Upload to YouTube and Instagram, always public, titles and descriptions, for all channels. Use when both films are finished and the owner has picked title and thumbnail.
---
# Publish (10 min)
**First read `CHANNEL/rules/publish.md`:** the accounts, who uploads and how, the description and the category. It counts for that channel only, and where it says something else than this file, it wins.
**Publish means public, at once (owner, 27 December 2026):** "make it always public. when i say publish i always mean public. no video should be ever published as private". Never Private, never Unlisted, never ask. Nothing goes up before his word "publish".
**There is no second look any more, so check before the upload:** right channel ID, right file (length, sound at the start and at the end), title and description letter by letter, thumbnail at 160 px, tags, subtitles.
**The worst mistake here is a film on the wrong channel.** Before every upload read the channel ID back and compare it with `CHANNEL/rules/publish.md`.
0. **First title and thumbnail together (step 8, skill `titles-thumbnails`).** No title and no `thumb.png` that he has said yes to: upload nothing.

## Upload with vidIQ (only where the channel rules say so)
1. `vidiq_video_upload` with `localFile`, run the command it returns, call again with the `uploadId`. `vidiq_upload_image` for the thumbnail.
2. `vidiq_social_post_draft_create` with `privacyStatus: "public"` for YouTube. **Left out, vidIQ uploads as Private**, and a `publishAt` does the same: so always set the first, never use the second. Read `privacyStatus` in the draft and compare the rest with `titles.md`.
3. He has said "publish": `vidiq_social_post_publish`. Read back with `vidiq_social_post_status`.
4. Write title, link, time and privacy to `publish.md`.
**What works (24 December 2026, video 2):**
- The film is over 400 MB: split it on the Mac (`split -b 280m`), stage the parts, join in the cloud, compare the md5, then send it from the cloud (4 seconds).
- The thumbnail link of `vidiq_upload_image` is blocked in the cloud and on the Mac (mcp.vidiq.com). Way around: make a 3-second clip of `thumb.png` with ffmpeg, upload it with `vidiq_video_upload`, take the picture out with `vidiq_edit_media` `extract_thumbnail` (png, 1280x720, 1 credit), give its link to `vidiq_upload_image`.
- No credits: `vidiq_daily_credits_claim` is free, 20 a day.
- The draft has no field for subtitles, "made for kids" and end screen: the owner checks these in YouTube Studio.
- Upload to YouTube took 1 minute. Read back with `vidiq_user_videos` (5 credits). Then look at the thumbnail with `vidiq_get_images` (free, works because the video is public).
- **He names a time ("publish at 7 pm"):** wait, and upload as Public at that time, with one wake-up in the same chat. Not with the schedule of YouTube: it keeps the video Private until then.
- YouTube's question about AI: always No, see `CLAUDE.md` (first make sure that it is true for this film).

## For every upload
- Ask the owner first, in chat, with: file, title, description, account, time. All of it stands in the one message with the finished films (step 8), so his pick with "publish" is the yes to everything, and nobody asks a second time. A pick without "publish": make the picture, upload nothing, say "Say publish and it goes live".
- **When:** at once when he says "publish". The times below are only for his question when it would be best.
- **Times (US Eastern):** long videos Sunday 10:00, Tuesday 9:00, Friday 12:00. Shorts and Reels 18:00. In India add 10.5 hours in US winter, 9.5 in US summer. Viewers are anywhere in the world: 10:00 there is the afternoon in Europe and the evening in India.
- **Every video goes out three times** (owner, 25 and 27 December 2026): the long film, then the teaser of 25 to 45 seconds as YouTube Short (`teaser/publish.md`), then the version under 3 minutes as the Reel. The whole story does not go to YouTube Shorts while the test runs (skill `shorts`, "The teaser"). Long film first, because the last card says it is already on the channel. That is 2 of the 3 YouTube uploads a day. Texts and links: `shorts_full/publish.md`.
- **Series in parts, only when he asks:** Sunday video: parts Sunday-Monday. Tuesday video: Tuesday-Thursday. Friday video: Friday-Saturday.
- **Description:** as `CHANNEL/rules/publish.md` says. Never promise how often videos come. No AI mention.
- Set: not made for kids, English, the category of the channel, subtitle file, end screen to the next video. YouTube allows its clickable end screen only in the last 5 to 20 seconds, so it begins about 2.5 seconds before our closing frame (2.5 s): place the boxes left and right, not over the words.
- **Reels:** switch on Instagram's AI label, because the narrator is a realistic AI voice.
- After upload read back title, privacy and time, and log the link.
- **Public from the first upload costs no vidIQ credits** (a draft with `privacyStatus` public), switching later costs 5 for each video. One upload for each film, 3 a day are allowed. So upload only when title and thumbnail are final.
- **Right after going live YouTube shows a low quality** until it has worked through the big versions. That is normal: never upload again because of it.
- Order that worked: long film public, look at its picture with `vidiq_get_images` (free, only public videos show one), then Short, then Reel. 4 minutes for all three.
- **Sending big files (27 December 2026, video 4):** the command of `vidiq_video_upload` is long; what counts in it are the file, the size and the link (`printf '%b'` turns `\0077`, `\0045`, `\0046` into `?`, `%`, `&`). `curl -X POST` with the headers `x-goog-resumable: start`, `x-upload-content-type`, `x-upload-content-length` gives a `location`, `curl -X PUT -T file location` sends it. 708 MB went in 27 seconds, whole files, no splitting. Then call the tool again with the `uploadId`.
- **Pictures for the thumbnail go into `thumbs/`, never into `scenes/`:** a new file in `scenes/` makes the guard's pass old, and `start publish` stops.
- With 0 credits read it back for free: `vidiq_get_images` shows the picture only when the video is public.
- **vidIQ credits:** publishing as Public needs none. 1 is needed for the thumbnail, 5 to read back. Free ones come at 5:30 am India, once a day. The built-in browser on his Mac is signed in for all his channels, but only one is active; Studio says "no permission" for the others.
- **Related video of the Short:** a teaser gets the long film of the same story, a Short with the whole story the long film of another video (owner, 27 December 2026). Skill `shorts`.
- **We set it ourselves in YouTube Studio when his Mac is reachable** (owner, 28 December 2026: "link it with long form video. use mac if you want"), 4 minutes, no click of his:
  1. `tabs_context`: is a tab open, another chat may be working there. Then wait or ask.
  2. `https://www.youtube.com/channel_switcher`, wait until the channels stand there (10 to 15 seconds), look which one has the tick, **remember it**, click the channel of the video.
  3. `https://studio.youtube.com/video/ID/edit`. Read title and channel. Related video: pencil, choose the long film by its picture. "Not made for kids" must be answered, or Save stays gray. Save.
  4. Load the page again and read it: Public, Related video, not made for kids, under "Show more" AI use: No.
  5. Switch back to the channel that was active, close the tab. Never open the Short itself there: it plays aloud on his Mac.
  Mac not reachable: he sets it in the Studio app, tell him title and link.
- **vidIQ credits:** publishing as Public needs none. 1 is needed for the thumbnail, 5 to read back. Free ones come at 5:30 am India, once a day. The built-in browser on his Mac is signed in to his other channel, YouTube Studio of this one gives "no permission" there. Do not switch the account, another chat works with it.
- **Related video of the Short:** a teaser gets the long film of the same story, a Short with the whole story the long film of another video (owner, 27 December 2026). He sets it in Studio, tell him title and link. Skill `shorts`.

**From video 6 (28 December 2026):**
- **vidIQ leaves the question "made for kids" unanswered.** Answer No in Studio for the long film and the Short right after the upload.
- **The built-in browser on his Mac can open Studio of Last to Know now:** `studio.youtube.com/video/ID/edit` works (wait 15 seconds, the page is black at first), the address with the channel ID gave "no permission" before. Kids question and related video: 2 minutes. It cannot choose a file, so no thumbnail and no subtitles that way.
- **Keep 1 vidIQ credit for the thumbnail** (or 6 when it comes after the upload). At 0 credits the film goes up without our picture.
