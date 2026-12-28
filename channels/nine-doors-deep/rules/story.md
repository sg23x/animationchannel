# Story of Nine Doors Deep: only for this channel
The shared part is the skill `story`.
**Four jobs, one at a time:** pitches (5 min), facts in `facts.md` (12 min), the nine doors on one page in `story.md` (8 min), then `script.json` (20 min). Never start the next one before `step.py` says OK. Nothing is drawn for a story he has not read.

## The shape: nine doors
**Length:** that of the skill (`ndd-003` to `ndd-005`: 6 to 8 minutes, so about 40 seconds a door, 25 to 60 instead of 35 to 80). "You" are the one who walks toward the place.
1. *Opening, 0:00-0:30.* You stand in front of the place. What is inside, and one fact that makes it impossible. In the first ten seconds the viewer knows what the title promised is true. No history, no greeting.
2. *Nine doors, about 55 seconds each.* The screen says DOOR 4 OF 9. Every door has the same bones, never the same words: what you see, why you think you can pass, what stops you, and the person who tried or the way we know it.
3. *The end, about 30 seconds.* What is behind door nine, as far as anybody knows. The last line answers the title and leaves one bigger question.
- **Each door is harder or stranger than the one before.** The two strongest are 6 and 9. Never open with the best and never put two of one kind next to each other (wall, wall).
- **Door nine is another kind of door.** Eight are things. The ninth is a reason, a promise, a fear or a person. The viewer should not guess it before door eight.
- **At least three doors carry a real person who tried.** People, not walls, keep somebody watching.
- **A question stays open across a door.** End a door on what comes next, not on a summary. After doors 3 and 6 the biggest questions: those are the breaks for the Shorts.
- **Something is lost at each door:** light, air, time, the way back, somebody you came with. The viewer feels how deep he is.

## Facts first
- `facts.md` before `story.md`. One line for each fact with its kind and links; `python3 library/tools/facts.py VIDEO` counts. Best sources first: the place itself, a study, an official body, then good newspapers. Never a list site or another YouTube video as the only source.
- Look for the false version that is going around and write it under "False or bent". Our video says it right, and that is a reason to click.
- **A legend is called a legend,** in plain words: "the story goes", "a historian wrote a century later". That is stronger than pretending.
- What nobody knows is said as "nobody knows". Never fill a hole.
- **Never a manual:** see `CLAUDE.md`. Old and public is fine (a crossbow of 210 BC). What protects a place today only as far as the place itself tells it.

## Writing
Close, tense, plain. Short sentences by a narrator who holds back. Concrete things you can see, hear, smell. Somebody who listens while cooking must follow. No "little did you know", no "suddenly", no rhetorical questions in a row, no summing up. Numbers only when they can be felt: "a hall as long as a football field" beats three measurements. At most one number a sentence.
**The owner's old noes count here too** (from Last To Know): "he says" after every line (only for what somebody claims about himself), scenes that are only objects and papers, an ending that has to be explained, a story that reads what the title already said.
**What people say is spoken in their own voice** with a name tag, and only if they really said or wrote it (a fact with a source). Invented talk never goes to a real person. "You" may think and speak.

**Never confused, never bored (owner, 25 December 2026).** What the cold read of video 1 found, so look for it first:
- "He" and "it": after another person was named, say the name again.
- Never walk past a door without saying how ("Say you get past it").
- No "so" that proves nothing, and no "probably" that turns into a fact one line later.
- The nine doors are promised in the first half minute, before anybody's life story.
- The name everybody knows (Terracotta Army) must be said once.
- A door that turns out harmless needs a new danger in the same breath.
- Never tell things in an order that did not happen. If the sources give no year, do not suggest one.
- The same thing said three times: two go out. Engineering: one picture, two lines.
- Tight beats long: video 1 had 1,640 words and lasted 11:20, from video 2 on 10 minutes are the limit. A door that needs more than 80 seconds loses a detail, not its danger.

## The common rules, seen from here
- **Background:** everybody who tried a door gets one short line: who, what job, when.
- **Nobody new in the last third:** what or who door nine is about has been named once before door six, without pointing at it. The viewer still should not guess it before door eight.
- **Clues:** the 4 clues lead to door nine. In the cold read the checker says at which door he guessed it: before door eight means rewrite.
- **The question that gives it away** is any line before door nine that asks why really nobody goes in.
- **Secret word:** a name or a word behind door nine can stand as hidden letters until then (skill `subtitles`, "Boxes").
- **No music** before the answer behind door nine.
- **The hole questions** become: How does anybody know that? Where did it come from? Does it really prove it, or is it only a guess? Why is it still there after so long? Why did nobody do it before?

## Pitches (step 0)
3-4 places, each: the place, two sentences, the title of the wave with our blank filled (title and picture come right after his pick, before the story), door six and door nine in half a line each, and the numbers that show people want it. If the first sentence does not make you want to see door one, drop it. The place must be known or understood at once anywhere in the world.

## Showing it to the owner
The one page goes into the chat in plain words, one short line a door. He reads it on a phone. The title he said yes to stands on top: title and thumbnail come before the story (step 0b, since 28 December 2026).

## Cold read, the questions
Before the voice is recorded the checker reads only the `say` lines, once, and answers: What is in there? Name the nine doors in order. Who tried, and what happened? What is behind door nine, and why does nobody open it? What is legend and what is measured? Where did it get boring? One wrong answer means rewrite.

## `script.json`
`{title, clues:[], lines:[…], shorts:[…]}`
- line: `{id, part, door, speaker, say, src, tag, key, see, place, who:[], mood, sfx}`. 9-14 spoken words, one or two pictures. `part` 1-6 (for the voice blocks). `door` 0 for the opening, 1-9, 10 for the end. `src` the facts it stands on (`["F3"]`), or `free:"why"` when it states none. `tag`: "", quietly, tense, slowly, calm, cold, firmly, at most one line in three; `whispers` at most twice in the whole video. `key` is the one red word in the subtitle. `see` says what the picture shows, not what the words say. `speaker` is empty for the narrator, else the name.
- short: `{ids:[], hook, recap, cliff}`. 105-140 words, makes sense alone.
- Check with a script: the counts of the skill, and all nine doors between 35 and 80 seconds, `facts.py` without STOP.
- `full` and `hook_short` as in the skill: which lines make the version under 3 minutes, and its own first line, at most 8 words, recorded together with the long film.
