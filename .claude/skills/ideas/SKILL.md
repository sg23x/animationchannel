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

## 1. The scan (main agent, 10 min, before anything else): OUR OWN, AND EARLY
**Owner, 28 December 2026, 2:34 pm:** "we should't rely on my friend's channel. We should be able to do our research and hop on the trends early". Until then the scan searched for sentences we already knew, so it could only find a wave after somebody had shown it to us, and it asked for three proofs, so it found it late.
Tool: `library/tools/wave_scan.js`, pasted once into the built-in browser on youtube.com (free, about 5 minutes, how to call it stands on top of the file). **Three looks, in this order:**
1. **Where waves start:** the newest films of the channels that had ideas first (`library/makers.md`), then TOI and Miko (`W.latest`), and the same question in eight other languages (`W.langs`): "mafia boss as a student" went English, Portuguese, Spanish, French within nine days. A new sentence with half a million views in its first day is the earliest sign there is.
2. **Films that run away on a small channel** (`W.alone`): one film with 20 times more views than subscribers. Nobody copies it yet.
3. **Sentences that several channels share** (`W.scan` with ordinary words, `W.waves`). No word in this search comes from a title somebody told us about.
**The order (measured on 495 films, `library/makers.md`):** a small channel's hit that TOI and Miko do not have yet beats everything. Their newest film counts within 2 to 4 days and only with our own idea in it. Never the same title, never after a week.
Then **every candidate is measured** (`W.check`), twice: the narrow sentence and its whole family (its first three words). The more crowded answer counts.
| Stage | Means | What we do |
|---|---|---|
| **EARLY** | 2 to 7 small channels over 100,000 views, the first at most a week ago, no film over 5 million | **take it first** |
| **OPEN** | an older sentence that still worked this week for two small channels, at most 12 uploads a day | good, few people are in it |
| **SEED** | one big film, no small channel has proved it | the greatest chance and the greatest risk: watch it, look again the next day. A film from it only with his word, also on autopilot (`"seed_yes"`) |
| **MIDDLE** | a giant is in it, or it is older and people pour in | only when there is no EARLY or OPEN one (`"why_middle"`), with a blank nobody has |
| **LATE** | more than 25 uploads a day or more than 7 small channels | never |
Small = under 50,000 subscribers. The limits come from ten sentences measured on one day, 28 December 2026: correct them in `wave_stage.py` and `wave_scan.js` when our own results say something else.
4. **Read two of the biggest** (transcript on the video page, thumbnail with `vidiq_get_images`, free): what is the joke machine, what does the picture show in half a second?
5. **Write it down:** all candidates into `library/waves.md`, the chosen one into `VIDEO/wave.json` (form below) with the list of **used blanks**.
6. **The film is public at most two days after the scan.** Older than a day and a half when the story starts: scan again.
**On autopilot** the scan happens in the first minutes, in the browser that is already allowed. Agents get the list as a file and open nothing. **He says "scan":** only this part, then the list with one sentence for each channel.

## 2. Fill the blank (the agents)
- First `library/makers.md`: how the channels that start waves build title, picture and film.
- The title keeps the pattern **word for word**. Only the blank is ours.
- The blank is **unused**: not in the list, and one search for exactly this title finds nobody.
- A child of ten knows the thing in the blank, and sees at once what is funny or impossible about it.
- The blank must give **at least 8 different everyday scenes** and one thumbnail that works without the title.
- Never a real brand, a living person, or a figure that belongs to somebody. Folklore is free.

## `wave.json`
```
{"pattern":"What If Your ___ Secretly Trained You ... for N YEARS... and YOU Had No Idea?","read":"2026-12-28 04:15",
 "examples":[{"channel":"","subs":5990,"title":"","views":1600000,"age_days":4,"id":""}],
 "check":{"small_hits_7_days":3,"first_small_hit_days":4.5,"giants":0,"uploads_24h":9},
 "used":["strength","chess"],"title":"our title","blank":"what is new in it","search":{"q":"what was searched","same":0}}
```
`check` = the numbers of `W.check`. From `ltk-009` and `ndd-003` on `step.py` starts no story when the stage is LATE, when it is a SEED without his word, when fewer than two examples pass, when `same` is not 0, or when it was read more than a day and a half ago.

## After the video
Views, times shown, click rate and share watched after 48 hours (skill `results`). A film under a tenth of the best small channel in the wave: the wave is over for us, scan again. The best ideas that lost go into `CHANNEL/ideas.md` with their date: an old wave is worth nothing.
- vidIQ gives 20 free credits a day for all channels together, and publishing needs them too: the scan needs none.
