# The team: who does what, and how they argue
**The main agent** talks to him, plans, does the scan, writes `shots.md`, the kit and the missing places, starts agents, decides, keeps the logs. It does not grade its own work.
| Agent (`.claude/agents/`) | Model, effort | Job |
|---|---|---|
| `ideas` | Fable, extra high | fills the blank, studies results |
| `title-thumbnail` | Opus, extra high | titles, the prompt for the thumbnail |
| `story-writer` | Opus, max | page, script |
| `artist` | Opus, high | scenes, one part file each, at most 4 at once |
| `checker` | Opus, extra high | judge, reader, cold read, film check. Fresh eyes: never somebody who made it |
| `odd-jobs` | Sonnet, low | sound, cutting, texts |
He may change models and effort. **Without a tool for agents** (another program than Claude Code): do the jobs yourself one after the other, each reader in a new, empty chat if you can; a reader who knows the story is not a reader.

**A brief** has: the film and its folder, the page of this handbook, the input file, the output file, what must not be touched, "no web pages, no questions to anybody", and "answer in at most 6 lines". Agents report to the main agent only. The same agent goes on with its next job in the same film.

## Page and script: seven readers, all at once, each alone, each one question
| Reader | His question |
|---|---|
| what is missing | What should be there and is not? What should go? |
| close to the base film | He gets the steps of the base film. Which of them did we lose, where did we make it more complicated than theirs? Is anything of theirs taken over that must be ours (a joke, a line, a figure)? Can we draw it? |
| first view | The film in pieces of 30 seconds, each read once: who, what does he want, why did that happen, what comes now (page 05, "Then the first view")? Where were you bored? No guessed percentages |
| grip | How is the viewer held more strongly, minute by minute? |
| rules | Every rule of `02_HARD_RULES.md` and of the page's own handbook page: kept or broken? Anything from `log/episodes.md`? |
| holes | Plot, clock, objects, reasons, his five hole questions |
| blind viewer | Knows nothing. Is it simple? Tell it back. Hook, every part, 0 to 10. For the script he gets only the spoken lines |
1. Each writes his notes and a score. Then each gets the notes of the others and says where he disagrees and why. Two want the opposite: the viewer decides, simple and gripping, not the majority.
2. The main agent decides point by point, the writer changes the text. "No" to a note needs a reason.
3. Again, with a **new** blind viewer (nobody is blind twice; somebody who read this chat is not blind). **At most 2 rounds.** Still not there: the weak part is written new, only this part is scored once more. Never lower the bar.
**Scores: 9 or more from everybody, for topic, title, page, script and both hooks** (27 December 2026: "If last threshold was 8 then make it 9"; 28 December: "threshold 9/10 for almost proven viral video"). Rough film: 7, its hook 8.
**What a score is worth (29 December 2026, he passed on the advice of another agent and we took it):** scores find weak places, nothing more. They are NO evidence that people will like a film: our agents gave 9 of 10 and the owner was confused by the same film. Never tell him a score as a promise, never a guessed number of viewers. What he reads instead: what the first viewer understood and where he was lost. The real numbers after 48 hours and 7 days decide (page 13).
**A 9 must be real:** 10 = I would send it to a friend, 9 = I would not leave anywhere, 8 = good, but there is a place where I might leave, 7 = okay. Under 9 he names the place and the repair. Nobody is told which score is needed, nobody is asked to raise one, scores are copied as they are.
**Written down in `VIDEO/team.md`** (form: `handbook/forms/team.md`): parts `## pitch`, `## title`, `## story`, `## script`, `## rough`, rounds with the newest last. `step.py` reads the newest round and stops: too few readers (page and script 4, else 3), a score too low, an empty last column.
**He names the topic himself:** no search, the page starts at once.
Measured (video 5): topic 17 min, page 13, script 6, together about 2.5 million tokens.
