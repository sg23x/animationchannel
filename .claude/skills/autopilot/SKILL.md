---
name: autopilot
description: A whole new video without the owner, over night. Use only when he asks for a new video and says the word autopilot. All channels.
---
# Autopilot
**The owner, 27 December 2026, 4:54 am:** "if i ask to create a new video and i use the word autopilot, it means you have to do everything on your own from deciding the topic (many subagents will work together to find optimal topic for max views), creating the one page and script (many subagents will argue with what should be there, how can it be better for our use case, where it gets boring, what could be better, how can the viewer be more gripped, is the script following the rules or not, etc.). and i will get the final ready video in the morning". 4:55 am: "thumbnail and title, along with publishing steps will only remain after that".

**What the word changes:** his three yeses (pitch, story, rough film) are given by the team, and nobody asks him anything until both films are finished. With the word he has also asked for the subagents, the final voices and the wake-ups of this one video.
**What it does not change:** every other rule, every check, every STOP of the tools. The team can pass its own work, never a fault: guard, facts, whispers, cuts and the closing frame count as always. Nothing goes public before his "publish".
**It counts for the one video he asked for.** The next one needs the word again.

## Before he sleeps (first 5 minutes)
1. Which channel? His words say it. If not, this is the only question, at once.
2. `git pull`, is another video of this channel open? Say it in the first message and start the new one anyway.
3. Try everything that could stop at night because it wants a click: push to GitHub, read the ElevenLabs credits, one web search, one subagent, one `send_later`. What does not go: tell him now, he is still awake.
4. `step.py new`, then `step.py VIDEO autopilot "his words"`. Start `autosave.sh`. Set the wake-ups (`CLAUDE.md`) from now until two hours after the expected end.
5. First message: the table with every step, the clock time in India when both films are ready, and "I need nothing from you until then". Is that later than the morning, say it now.

## 1. The topic (about 30 min)
- **Five `ideas` agents at once,** each looks somewhere else and knows nothing of the others: what broke out in the last three months in our kind of video, small channels with a video over 100,000 views, other languages and countries, our own results and `CHANNEL/ideas.md`, and one free to look where nobody looks. Free searches only, the vidIQ credits stay for the upload.
- Each brings 3 topics: two sentences, the numbers with links, what is against it. `CHANNEL/rules/ideas.md` and `CHANNEL/log/episodes.md` count for all.
- **Three judges, each alone,** put all of them in order: most views possible, grips from the first sentence, simple to tell, right for this channel, can be drawn from the library. Then they see the lists of the others, and each attacks the first place of the others. The main agent decides and writes down why. The four best that lost go into `CHANNEL/ideas.md`.
- A channel with true stories: before the topic is final, one agent proves that there are enough good sources.

## 2. The one page and 3. the script (each about 40 min)
The story-writer writes. Then the readers, all at once, each alone, each with one question only:
| Reader | His question |
|---|---|
| what is missing | What should be there and is not? What should go? |
| our channel | How can it be better for this channel, its viewers and 8 to 10 minutes? Can we draw it? |
| boredom | At which line would you leave, and why? |
| grip | How is the viewer held more strongly, minute by minute? |
| rules | Every rule of `CLAUDE.md`, the skill `story` and `CHANNEL/rules/`, one by one: kept or broken? Anything in it from `CHANNEL/log/episodes.md`? |
| holes | Plot, clock, objects, reasons. With true stories every fact at its source |
| blind viewer | Knows nothing. Is it simple, or did you have to think? Tell it back. Hook and every part from 0 to 10 |

1. **They argue.** Each gets the notes of the others and says where he disagrees and why. Two readers want the opposite: the viewer decides, simple and gripping, not the majority.
2. The main agent decides point by point. The writer changes the page. "No" to a note needs a reason.
3. **Again with a new blind viewer** (he is only blind once) until nobody finds a broken rule or a hole, the hook has 8 or more and every part 7 or more. At most 4 rounds. Still not there: take the next topic or write the weak part new, never lower the bar.

## 4. The rough film
Free voices, as always. A `checker` who does not know the script watches it as the owner would: understood, bored, gripped, too many names, a lesson? Together with the readers for boredom and grip. Repair, then their pass stands for his yes.

## 5. The rest
Steps 4 to 7 as in `CLAUDE.md`, with the final voices and the version under 3 minutes, drawn in the cloud when the Mac wants a click. **Autopilot ends there.** Title, thumbnail and publishing (step 8) come afterwards, with him. Until then the video has only a working name.

## Written down, so that it is real
`VIDEO/autopilot.md`, with the parts `## pitch`, `## story`, `## script`, `## rough`. In each the rounds, newest last:
```
### Round 2
| reader | score | what he wanted | what we did |
|---|---|---|---|
| boredom | 8 | minute 4 drags | two lines out |
```
Then `step.py VIDEO team pitch "why"` (also `story`, `rough`). It stops when the newest round has fewer than four readers (pitch and rough film: three), a score under 7, a row with "hook" under 8, or an empty last column. The hook of each version gets its own row. The step `script` asks for its part, too.

## In the morning
One message: both films, and in at most 6 short lines: which topic and why (with its numbers), what the team argued about most, what is still weak. Last line: only title, thumbnail and publishing are left. He watches, says what should change, or goes on with step 8.
**Not finished in the morning?** Say it at the top, with the step it is on and the new time. A film with a known fault is never called finished.
**Afterwards:** real minutes and tokens into `CHANNEL/log/costs.md`. This page has no measured times yet: put them here after the first one.
