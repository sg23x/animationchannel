# Step 8: one message, "publish", public (15 min)
**In:** the finished film, title, his `thumb.png`. **Out:** the link in `publish.md`. Only the long film on YouTube, nothing else anywhere (28 December 2026, 7:17 pm).

## 1. Before the message
Title letter by letter, thumbnail at 160 pixels, texts, tags, length, sound at the start and at the end, subtitles. Does the film show the thumbnail's moment in the first 30 seconds? `step.py VIDEO start publish` must say OK.

## 2. One message to him
The film as a file · title · thumbnail (or, if his picture is missing, the prompt on top) · what we decided on the way, one line each · what is still weak, honestly. Last line: say "publish" and it goes live. Nobody asks a second question. **Before that word nothing is uploaded, not even hidden.**

## 3. Who uploads
**At the moment he does it by hand** (28 December 2026: "Now give me everything i need for upload"), because vidIQ had no credits. (28 December, 7:22 pm: 18 are there. An upload costs 0, the thumbnail 1: he was told that I can do it after "publish". Ask nothing, offer it in the last message.) So give him everything in copy blocks:
**The film:** file, title, description, tags, thumbnail, `subtitles.srt`, settings: **Public · not made for kids · English · Film and Animation · AI use: No** · end screen (best for viewer + subscribe) · pinned comment.
Ask him for the link, write it into `publish.md` and `log/episodes.md`.
**With vidIQ (when it has credits):** `vidiq_user_channels`: compare the channel ID (YouTube `UCK201-JXMg7D45JzKon43Zg`): **a film on the wrong channel is the worst mistake.** `vidiq_video_upload` with the file, `vidiq_social_post_draft_create` with `privacyStatus:"public"` (left out it becomes Private; never `publishAt`, it does the same), `vidiq_social_post_publish`. Uploading as public costs no credits, a thumbnail 1. **Only 3 YouTube uploads a day through vidIQ on this plan, all channels and tries together; the count starts new at midnight Pacific time (13:30 in India, 12:30 in US summer). Look BEFORE you promise a time** (29 December 2026: film 9 was ready at 5:02 am and refused). Details and traps: `history/skills/publish.md`. Not in vidIQ: made for kids, related video, subtitles, end screen: in YouTube Studio in the built-in browser on his Mac, or by him.
**Time:** at once when he says it. Asked for the best time: Sunday 10:00, Tuesday 9:00, Friday 12:00 US Eastern. He names a time: upload then, as public, with one wake-up; never with YouTube's schedule (it keeps the film private).
Right after going live YouTube shows a low quality for a while: normal, never upload again because of it.

## 4. Texts
- **Description:** two sentences that make you click, without the twist. Then one question what the viewer would have done. Three hashtags. No AI mention, no promise how often films come.
- Tags: the words of the title, the pattern, "animated story", "what if story", the name of the channel: "frizzo" (never the old name any more).
- The number of a film may be shown. The texts of the channel stay as they are (`brand/bios.md`: Frizzo, his since 29 December 2026). The account is `@HeyFrizzo`, the same channel ID as before.
- He answers the comments. Offer him a pinned comment as text.

## 5. Other languages: automatic dubbing, a test for six long films
**He switched it on, 28 December 2026, 5:47 pm** (on a computer: YouTube Studio, Settings, Channel, Advanced settings, "Allow automatic dubbing"). Free, the English film stays as it is. YouTube writes "auto-dubbed" into the description by itself, allowed by him. About a day after an upload look in Studio, Content, the film, Languages: which dubs are there? After six films (first: `ltk-009`): share of views in other languages under 10 % and worse watch time: off again.

## 6. After it
**First: is the RIGHT file online?** (29 December 2026: video 8 went up as the older file, without the spoon scene of its thumbnail; we saw it five hours later and did not say it clearly.) Within minutes after his upload open the public page: length to the second as our file, and the picture at three moments that only the final version has (write these three into `publish.md` BEFORE the upload). Wrong file: tell him at once in the first line. He gets only ONE file with one name, the older ones are never left beside it.
`step.py VIDEO done publish MIN TOKENS` (needs `titles.md`, `thumb.png`, `publish.md`). Lines in `log/episodes.md` (title, wave, the impossible thing, twist, clues, places, ending, links) and `log/costs.md`. Commit, push. Say what he can ask for next: "results" after 48 hours.
