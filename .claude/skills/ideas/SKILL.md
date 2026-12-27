---
name: ideas
description: Find the title wave of the week, fill its blank, test and rank the ideas, for all channels. Use when the owner asks for ideas or a new video.
---
# Ideas: ride a title wave (30 min)
**For a new video the topic comes from the whole team: skill `team`.** This page is for the main agent, who finds the wave, and for each agent, who fills the blank. **`CHANNEL/rules/ideas.md` says what fits the channel.**

## Why (read 28 December 2026, all numbers in `channels/last-to-know/log/results.md`)
- Mirkfall, same channel, same drawings: 7 videos under its own titles got 3K to 21K, the next 5 under a title that had just broken out elsewhere got 155K to 877K.
- The same title on five channels: 1.6M, 240K, 34K, 234 and 80 views. Arrival and execution decide.
- Our own strong titles, outside every wave: YouTube showed the films 195 to 403 times.

## 1. The scan (main agent, 10 min, before anything else)
YouTube search in the built-in browser, sorted by view count, upload date "this week" (`&sp=CAMSBAgDEAE%253D`), then "today" (`&sp=CAMSBAgCEAE%253D`). It is free and shows what no web search shows.
1. Search the words of the waves we know (`CHANNEL/rules/ideas.md`), then 2 wider ones ("what if you", "if your mom ever").
2. **A pattern** = the same sentence with one blank, on several channels.
3. **Proven** = at least three channels **under 50,000 subscribers** passed **100,000 views** with it in the last **7 days**. Subscribers stand on the channel page. A big channel in the list proves nothing for us.
4. **Is it still alive?** Look at "today": uploads of the last 24 hours in this pattern with a new blank must still reach thousands. Only copies of a used blank, all under 1,000: too late, take the next wave.
5. **Read two of the biggest** (transcript on the video page, thumbnail with `vidiq_get_images`, free): what is the joke machine, what does the picture show in half a second?
6. Write it down: `VIDEO/wave.json` (form below) and the list of **used blanks**.
**On autopilot** the scan happens in the first minutes, in the browser that is already allowed. Agents get the list as a file and open nothing.

## 2. Fill the blank (the agents)
- The title keeps the pattern **word for word**. Only the blank is ours.
- The blank is **unused**: not in the list, and one search for exactly this title finds nobody.
- A child of ten knows the thing in the blank, and sees at once what is funny or impossible about it.
- The blank must give **at least 8 different everyday scenes** and one thumbnail that works without the title.
- Never a real brand, a living person, or a figure that belongs to somebody. Folklore is free.

## `wave.json`
```
{"pattern":"What If Your ___ Secretly Trained You ... for N YEARS... and YOU Had No Idea?","read":"2026-12-28 04:15",
 "examples":[{"channel":"","subs":5990,"title":"","views":1600000,"age_days":4,"id":""}],
 "used":["strength","chess"],"title":"our title","blank":"what is new in it","search":{"q":"what was searched","same":0}}
```
`step.py` starts no story when fewer than three examples pass, when `same` is not 0, or when it was read more than 3 days ago.

## After the video
Views, times shown, click rate and share watched after 48 hours (skill `results`). A film under a tenth of the best small channel in the wave: the wave is over for us, scan again. The best ideas that lost go into `CHANNEL/ideas.md` with their date: an old wave is worth nothing.
- vidIQ gives 20 free credits a day for all channels together, and publishing needs them too: the scan needs none.
