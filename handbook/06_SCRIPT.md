# Step 2: the script (40 min)
**In:** the page he said yes to. **Out:** `script.json` (form: `handbook/forms/script.json`), `team.md` (`## script`). **Then he reads it and says yes.** No voice before that.

## The form
`{title, rule, reason, lines:[…], full:[…]}`. `rule` = the impossible thing in one sentence, `reason` = why, what touches the heart. A line:
| Field | What |
|---|---|
| `id` | "1", "2", … A line added later gets a new number ("1007"), the order in the file is the order of the film |
| `part` | a word for the part of the story |
| `speaker` | always `""`: the narrator speaks everything |
| `say` | one or two short sentences, at most 22 words, good for one or two pictures of 2 to 4 seconds. Speech of people in quotation marks, "says Grandma" is allowed |
| `dir` | how it is said for the final voice, two to four words ("dry, amused"), in every second or third line. Never whispered |
| `see` | what the picture shows, not what the words say |
| `gap` | rest before the line in seconds: .12 to .25, before a punch line up to .5, between parts .5 |
| `count` | the words of the yellow counter top left from this line on ("DAY 12"). Short |
| `read` / `rec` | only if the free voice / the final voice needs other letters than the subtitles ("nine one one") |
**Size:** as long as it holds, never stretched (rule 13); usual are 1,300 to 1,500 words, 110 to 150 lines. The last pass before he sees it only takes out: what two readers call long or a repeat goes, not only gets nicer words. **Length:** words / 3.3 + all gaps in seconds (measured in film 8), for example 1,525 words and 85 seconds of gaps = 9:07.

## How it is written
- Short sentences, lively, warm, quick, a little dry. Present tense. Things you can see. No "little did you know", no "suddenly", no rhetorical questions in a row, no summing up what a scene meant.
- **The narrator says only what cannot be seen:** thoughts, time, names, what somebody knows, and what a listener without the picture would miss. Tears, a shaking hand, a door, a face: shown, with 1 to 3 seconds of silence (`gap`) written in. ("Reduce narration where the animation can communicate the emotion", 26 December 2026.)
- **A line with two sentences usually gets two pictures.** People answer each other in three words. A joke every 6 to 8 seconds is what the big channels do.
- Picture notes stand in the order in which they happen.
- After lines were taken out, read what is left in one go: does every sentence still follow from the one before?
- For the automatic dubbing: short clear sentences, names every language can say, no puns that only work in English, a small pause between two speakers. Few words on the screen.
- Words on the screen are big, short and never needed to understand the story.

## Cold read
Somebody who only hears the `say` lines, once (a `checker`), tells the story back in five sentences and answers: What is impossible here, and by which rule? What did "you" want? Why did it happen? Which things came back in the end? Where did you smile, line by line? Where were you bored, where would you have clicked away? **Fewer than 12 smiles, or one wrong answer: rewrite.** "Keep the viewer retention in mind obviously" (28 December 2026): the places where he would leave are cut or written new before anything is drawn.

## Then
The team, at most 2 rounds, all scores 9 or more. `python3 library/tools/whispers.py VIDEO` (0). `step.py VIDEO done script MIN TOKENS`. The script goes to him as a Claude Doc with the title on top. `step.py VIDEO yes script "his words"`.
**Changes he sends for the script are always suggestions, usually from another AI agent:** take the good, drop the rest, do not ask (`01_OWNER.md`). Then the same document is updated, no new one.
