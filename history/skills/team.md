---
name: team
description: How many subagents fill the blank of a title wave together, judge title and thumbnail, and argue about the page and the script. Every new video of every channel, steps 0, 0b, 1 and 2, with the owner's yes in between or on autopilot.
---
# The team: topic, title with thumbnail, page, script
**The owner, 27 December 2026.** 4:54 am, for autopilot: "many subagents will work together to find optimal topic for max views", "many subagents will argue with what should be there, how can it be better for our use case, where it gets boring, what could be better, how can the viewer be more gripped, is the script following the rules or not, etc.". 4:59 am: "these steps should be present for manual workflow also. my approval will make the process go forward, or else will repeat this process".

**So in every video:** first the team, then he. He never gets a topic, a page or a script the team has not passed.
| | The team is done | Then |
|---|---|---|
| Topic | sends him the 3-4 best, the winner first, two sentences each with its numbers | his pick: `step.py VIDEO yes pitch "his words"` |
| Title with thumbnail | sends him the title and the picture | his yes: `step.py VIDEO yes title "his words"` |
| Page | sends him the page (skill `story`, "Showing it to the owner") | his yes: `step.py VIDEO yes story "his words"` |
| Script | sends him the script to read (Claude Doc) | his yes: `step.py VIDEO yes script "his words"` |

**He does not say yes:** `step.py VIDEO no pitch "his words"` (also `story`, `script`). Then the whole step again, not only a repair: his words go to every agent as the first point, the team works through new rounds, and he gets it again, with one line on what is different. A topic he turned down does not come back. That goes on until he says yes.
**He names the topic himself:** no search, the page starts at once.
**On autopilot** (skill `autopilot`) the pass of the team stands for his yes: `step.py VIDEO team pitch "why"`.
**A video that was open on 27 December 2026** goes on as it is. From his next "no" on, the team works on it.

## 1. The topic (about 30 min)
- **First the main agent finds the wave** (skill `ideas`, "The scan": our own, the earliest one that is proven) and writes `wave.json`: the pattern, its proof, its stage, the used blanks, how its biggest films work. No agent invents a pattern.
- **Five `ideas` agents at once,** each fills the blank from another side and knows nothing of the others: things children do every day, jobs and professions, school and friends, fears and secrets, and one free to look where nobody looks. They get the file and open no page.
- Each brings 3 titles in the exact pattern: the title, the thumbnail in one line, 8 scenes in half a sentence each, how it ends, what is against it. `CHANNEL/rules/ideas.md` and `CHANNEL/log/episodes.md` count for all.
- **Three judges, each alone,** put all of them in order and score them: would a stranger click it next to the three biggest of the wave, is the blank really new, does it give 8 different funny scenes, is it simple, can we draw it. Then they see the lists of the others, and each attacks the first place of the others. The main agent decides and writes down why. The best that lost go into `CHANNEL/ideas.md`.
- A channel with true stories: before the topic is final, one agent proves that there are enough good sources.

## 1b. Title and thumbnail (about 15 min)
Skill `titles-thumbnails`. **The picture itself is made by the owner in ChatGPT with our prompt (28 December 2026, all videos).** So the judges see our idea as a rough sketch and in one sentence. Three `checker` agents, each alone, see a sheet: our sketch between the biggest pictures of the wave, 320 and 160 pixels wide, with the titles under them; they judge the idea, not the drawing. Each says which one he clicks first, what he thinks happens in ours, and gives the pair 0 to 10. Under 9: the picture or the title is made new, at most 4 rounds. Rounds under `## title` in `team.md`, then `step.py VIDEO team title "why"` on autopilot.

## 2. The one page and 3. the script (each about 20 min)
The story-writer writes. Then the readers, all at once, each alone, each with one question only:
| Reader | His question |
|---|---|
| what is missing | What should be there and is not? What should go? |
| our channel | How can it be better for this channel, its viewers and its length (skill `story`)? Can we draw it? |
| boredom | At which line would you leave, and why? |
| grip | How is the viewer held more strongly, minute by minute? |
| rules | Every rule of `CLAUDE.md`, the skill `story` and `CHANNEL/rules/`, one by one: kept or broken? Anything in it from `CHANNEL/log/episodes.md`? |
| holes | Plot, clock, objects, reasons. With true stories every fact at its source |
| blind viewer | Knows nothing. Is it simple, or did you have to think? Tell it back. Hook and every part from 0 to 10. For the script he gets only the spoken lines, like somebody who listens while cooking |

1. **They argue.** Each gets the notes of the others and says where he disagrees and why. Two readers want the opposite: the viewer decides, simple and gripping, not the majority.
2. The main agent decides point by point. The writer changes the page. "No" to a note needs a reason.
3. **Again with a new blind viewer** (he is only blind once) until nobody finds a broken rule or a hole, **every reader, every part and both hooks have 9 or more** (owner, 27 December 2026, 18:01: "Increase the threshold for idea and script. Last one was just okayish and didn't really work. If last threshold was 8 then make it 9"; before: hook 8, the rest 7). **At most 2 rounds for the page and 2 for the script** (28 December 2026: the wave does not wait; before: 4). Still not there after the second: the weak part is written new and only this part is scored once more. Never lower the bar.
4. **The topic has the same bar:** all three judges give 9 or more, after they attacked each other. No topic gets there: the agents search again, with what was missing.
5. **A 9 must be real.** Every reader gets this scale: 10 = I would send it to a friend, 9 = I would not leave anywhere, 8 = good, but there is a place where I might leave, 7 = okay. Under 9 he names the place and the repair. Nobody is told which score is needed, nobody is asked to raise a score, and the main agent copies the scores as they are.

## Written down, so that it is real
`VIDEO/team.md`, with the parts `## pitch`, `## title`, `## story`, `## script` (on autopilot also `## rough`). In each the rounds, newest last:
```
### Round 2
| reader | score | what he wanted | what we did |
|---|---|---|---|
| boredom | 8 | minute 4 drags | two lines out |
```
`step.py VIDEO done story` and `done script` stop without a good newest round: at least four readers (topic, title and rough film: three), no score under 9 for topic, title, page and script (rough film: 7, its hook 8), nothing empty in the last column. The hook of each version gets its own row. His "no" is written in there too, and only a round after it counts.

**Afterwards:** real minutes and tokens into `CHANNEL/log/costs.md`. Measured in video 5 of Last to Know (27 December 2026): topic 17 min, page 13 min with three rounds, script 6 min with two rounds, about 2.5 million tokens for the three together.
