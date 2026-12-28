# Step 8: one message, "publish", public (15 min)
**In:** three finished films, title, his `thumb.png`. **Out:** links in the three publish files.

## 1. Before the message
Title letter by letter, thumbnail at 160 pixels, texts, tags, length, sound at the start and at the end, subtitles. Does the film show the thumbnail's moment in the first 30 seconds? `step.py VIDEO start publish` must say OK.

## 2. One message to him
The three films as files · title · thumbnail (or, if his picture is missing, the prompt on top) · what we decided on the way, one line each · what is still weak, honestly. Last line: say "publish" and it goes live. Nobody asks a second question. **Before that word nothing is uploaded, not even hidden.**

## 3. Who uploads
**At the moment he does it by hand** (28 December 2026: "Now give me everything i need for upload"), because vidIQ has no credits until 22 January 2027. So give him everything in copy blocks, in this order:
1. **Long film:** file, title, description, tags, thumbnail, `subtitles.srt`, settings: **Public · not made for kids · English · Film and Animation · AI use: No** · end screen (best for viewer + subscribe) · pinned comment.
2. **Teaser as a Short,** when the long film is public: file, title, text, Related video = the long film, same settings.
3. **Reel on Instagram:** file, text, AI label **on**.
Ask him for the three links, write them into the publish files and `log/episodes.md`.
**With vidIQ (when it has credits):** `vidiq_user_channels`: compare the channel ID (YouTube `UCK201-JXMg7D45JzKon43Zg`, Instagram account `29896234073378026`): **a film on the wrong channel is the worst mistake.** `vidiq_video_upload` with the file, `vidiq_social_post_draft_create` with `privacyStatus:"public"` (left out it becomes Private; never `publishAt`, it does the same), `vidiq_social_post_publish`. Uploading as public costs no credits, a thumbnail 1. Details and traps: `history/skills/publish.md`. Not in vidIQ: made for kids, related video, subtitles, end screen: in YouTube Studio in the built-in browser on his Mac, or by him.
**Time:** at once when he says it. Asked for the best time: long films Sunday 10:00, Tuesday 9:00, Friday 12:00 US Eastern; Shorts and Reels 18:00 US Eastern. He names a time: upload then, as public, with one wake-up; never with YouTube's schedule (it keeps the film private).
Right after going live YouTube shows a low quality for a while: normal, never upload again because of it.

## 4. Texts
- **Description:** two sentences that make you click, without the twist. Then one question what the viewer would have done. Three hashtags. No AI mention, no promise how often films come.
- Tags: the words of the title, the pattern, "animated story", "what if story", the name of the channel.
- The number of a film may be shown. The bios stay as they are (`brand/bios.md`, approved by him).
- He answers the comments. Offer him a pinned comment as text.

## 5. Other languages: automatic dubbing, a test for six long films
**He switched it on, 28 December 2026, 5:47 pm** (on a computer: YouTube Studio, Settings, Channel, Advanced settings, "Allow automatic dubbing"). Free, the English film stays as it is. YouTube writes "auto-dubbed" into the description by itself, allowed by him. About a day after an upload look in Studio, Content, the film, Languages: which dubs are there? After six films (first: `ltk-009`): share of views in other languages under 10 % and worse watch time: off again.

## 6. After it
`step.py VIDEO done publish MIN TOKENS` (needs `titles.md`, `thumb.png`, `publish.md`, `shorts_full/publish.md`, `teaser/p1.json`). Lines in `log/episodes.md` (title, wave, the impossible thing, twist, clues, places, ending, links) and `log/costs.md`. Commit, push. Say what he can ask for next: "results" after 48 hours.
