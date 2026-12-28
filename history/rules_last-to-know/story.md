# Story of Last to Know: only for this channel (since `ltk-008`, 28 December 2026)
The shared part is the skill `story`: words, simple language, no lesson, the tests. Its clock and its rules for voices and thrillers do not count here, this file does.
**Times:** the page 10 min, `script.json` 10 min.

**Built like TOI and Miko (his word, 28 December 2026, 3:09 pm: "We can be super inspired by toi or miko"):** read `library/makers.md` before the page, most of all points 1 to 8. Never their figures, jokes or scenes.

## The story
- **"You" are a kid**, second person, present tense. We see you grow: a baby, 5, 8, 11, now. You think all of it is normal.
- **Somebody who loves you has a secret**, and everybody watching knows it from the title. The fun is that you do not. Never explain a joke, never let "you" wonder too early.
- **The machine:** something ordinary → a little stranger every year → somebody from outside who cannot believe it → you think he is the strange one.
- **One reason for the secret** that touches the heart, seen early without anybody pointing at it, told near the end in three sentences.
- **A real test at the end:** in one situation with something at stake you need everything from before, each thing once, and only then you understand.
- **One moment that is not a joke**, 15 to 25 seconds, just before or after the reveal.
- **The last line** is a joke that starts everything again, or turns the first line around.

## The clock (8 to 9 minutes, 1,400 to 1,560 spoken words)
| When | What |
|---|---|
| 0:00-0:10 | The whole idea in one picture and one or two sentences: the strange thing happens, "you" find it normal |
| 0:10-0:35 | What is at stake later, or the first big laugh. The viewer knows what he will get |
| 0:35 to about 5:00 | The years, 5 to 7 things. **Something to count on the screen** (LESSON 3 OF 6, a notebook, an age). Each one another place and another joke |
| about 5:00-7:30 | The big situation. Everything comes back, each thing once |
| to 8:20 | The reveal, the reason, the quiet moment |
| the last 15 s | The last joke. Then one question from the viewer's own life for the comments, in the voice of the story. Or a hunt: something was hidden in the pictures the whole time and the question sends the viewer back (`ltk-008`: the brother Sleep stands in the picture at every yawn). Then the question about his life stands in the pinned comment |
- **Every 10 to 20 seconds a new joke, picture or turn.** A stretch without one is cut.
- Each part works alone: who looks away for a minute can come back.

## What still counts from before (the owner's words)
- "very confusing" (24 December): at most four people who matter, "you" included. Everybody else is what he is ("the gym teacher").
- "not gripping", "not very interesting": explaining is not fun, and what was seen too often is out.
- What saves the day in the end is seen working early. The one with the secret has something to lose. A warm moment early shows what can be lost (26 December).
- His five hole questions (skill `story`): how did they hide it, why did nobody notice, why today?
- No real tragedies, no real people, no brands. Nobody is hurt, nothing a child should copy: no knives, no fire, no poison, no strangers' cars.

## Cold read, the questions
Somebody who only hears the lines tells the story back in five sentences and answers: What was the secret? Why was it kept? Which things came back in the end? Where did you smile, line by line? Where were you bored? Fewer than 12 smiles in the film, or one wrong answer: rewrite.

## `script.json`
`{title, secret, reason, lines:[…], full:[…], hook_short:{…}}`. A line: `{id, part, say, tag, see, place, who:[], count, sfx}`. **`speaker` is always empty: the narrator.** One line is one or two short sentences, at most 22 words, one or two pictures. `count` = the words of the counter on the screen from this line on.
