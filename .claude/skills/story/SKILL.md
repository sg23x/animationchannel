---
name: story
description: Pitches, the one-page story and the script, for both channels. Use for steps 0, 1 and 2.
---
# Story
**First read `CHANNEL/rules/story.md`:** the shape, the length, what a pitch and a story need, what the owner has rejected. It counts for that channel only, and where it says something else than this file, it wins.
**One job at a time:** pitches, then the story on one page in `story.md` (a channel with true stories: `facts.md` before it), then `script.json`. Never start the next one before `step.py` says OK.
**Never at the same time as the drawing.** The most expensive mistake so far was 115 scenes for a story he had not read.
**Writing:** close, tense, plain. Short sentences, said by a narrator who holds back. Concrete things you can see. No "little did you know", no "suddenly", no rhetorical questions in a row, no summing up what a scene meant.

## The page is tested, then he approves it
**The one page is tested before he sees it (owner, 25 December 2026: "make sure script is mistake free and gripping and not boring").** Two readers at once: a `checker` who hunts for plot mistakes and a `checker` who reads blind for boredom. Repair, then read again, until only things are left that one line in the script can settle. About 2 minutes a round. The same two read the script before the voices.
**He approves the one page before script, voices and rough film. Always** (25 December 2026: "how did you forget this step?").
**A blind reader is only blind if** (26 December 2026) the page lies there in one small file for each part, he writes his guess after every part before he opens the next, and the questions never name a solution ("when did you guess the bench?" ruined the first reader of video 4). A reader started from this chat sees the owner's last message: after a message with the ending in it nobody is blind any more, for the rest of this chat (tried four times on 26 December). A really blind score for hook and ending comes only from a new chat or from somebody outside. Every round needs a new blind reader; the plot checker stays the same. Four rounds took 12 minutes.

## The script
**The script before the animation (owner, 26 December 2026, 18:37: "Reduce narration where the animation can communicate the emotion"):** in every draft go through the narrator line by line: does the picture, a sound, a face or a spoken line of a person already carry it? Then the narrator is silent. Tears, a shaking hand, a door, a chain, faces, somebody who runs: never told, always shown, with 2 to 6 seconds of silence written into the script as a picture note. Video 4: narrator from 1,082 to 770 words, 24 silent moments, about 90 seconds. The narrator keeps only what cannot be seen: time, thoughts, what somebody knows, names, and what a listener without the picture would miss (test with a listener). **And two questions for every script:** why does each search miss her, the second one too? What does the guilty one gain in the moment of the worst decision, not only what does she lose? **And (18:47):** why does she do it today, at this minute (urgency)? Does what somebody does at the end fit what we saw him do before (Lily answers through the bedroom door, so hiding needs a rule of its own)? Picture notes stand in the order in which they happen: first the lid opens, then it falls.
**The script gets three readers at once (26 December 2026, 2 minutes):** the plot checker (page against script, clock, objects), a viewer (spoken lines and pictures), and **a listener who gets only the spoken lines** ("listens while cooking"). The listener found two places nobody else saw: a thing that is pointed at but was never named, and a person who suddenly speaks. All proofs of the flip stand as a picture note in the part where they are shown first.

## The hook
**The hook (owner, 26 December 2026: "the hook should be good so that the viewer is hooked retained both in long form and short form"). Two versions, two hooks, both written and tested:**
- **First sentence = the impossible fact**, finished within 4 seconds, at most 12 words, understood without anything before it. No name, no weather, no greeting, no "imagine". The first picture shows that same fact and something moves in it.
- **Hold them:** one question is always open. Before it is answered, the next one is there. Something changes every 20 to 30 seconds. Write the list of open questions with their times into `story.md`: a hole in it is a boring place.
- **The version under 3 minutes gets its own first line**, never simply the first line of the long film: the strongest moment in at most 8 words, over within 2 seconds, with the words big on the screen from the first frame. No second without a new picture or a new fact until 0:15. After that a new turn every 15 to 20 seconds.
- **Never a trick:** what the hook promises really happens in the film, and a look ahead is explained in the same line.
- **Write three first lines for each version**, a blind reader picks. He says where he would leave at the first sentence, 0:30, 1:20 and in the middle. **Hook under 8 of 10, or any part under 7: write it again before the owner sees the page.**

## Showing it to the owner
**Showing it to the owner:** the one page goes into the chat in plain words, at most 8 short points, without titles (they come last, step 8c). He reads it on a phone. **What he has praised or asked for is named in the short version every time** (26 December 2026: he asked to "restore" the kneeling and the candy, both were in the page and only missing in the chat). What is not in the chat is gone for him.

## Cold read (3 min)
Before the voice is recorded, the checker reads only the `say` lines, once, tells the story back in five sentences, says where it got boring, and answers the questions in `CHANNEL/rules/story.md`. One wrong answer means rewrite.

## `script.json`
- line: `{id, part, speaker, say, tag, key, see, place, who:[], mood, sfx}`. One line is one scene of 4-5 seconds, 9-14 spoken words. `part` 1-6. `tag` is how it is said: "", quietly, tense, slowly, calm, cold, firmly, at most one line in three. `whispers` at most twice in the whole video, the narrator included (owner, 25 December 2026). `key` is the one red word in the subtitle. `see` says what the picture shows, not what the words say. `speaker` is empty for the narrator, else the name (YOU, BOSS, RAY …). No quotation marks: the name tag shows who talks.
- full: the ids of about 55 lines (480 to 500 words) that tell the whole story with flip and ending in under 3 minutes. Every video has this version (skill `shorts`).
- hook_short: the first line of the version under 3 minutes, at most 8 words, with speaker and tag like a line. Recorded together with the long film.
- short: only when he asks for parts. `{ids:[], hook, recap, cliff}`. 105-140 words, makes sense alone. The last one stops just before the flip.
- **A look ahead in the opening is explained at once** (owner, 25 December 2026, video 3 at 0:02: "why that fire?"). If the first picture shows a danger from the end, the voice says in the same line what it is and when it happens ("In 40 minutes, somebody will hold it over a fire"). A picture the voice does not name is only a question mark.

**Rules from his notes on the drawn film of video 4 (26 December 2026, 22:45):**
- **A secret the viewer may not know yet is still used on screen.** Do not only talk about it. Someone says it, muffled, the subtitle shows one dot for each letter, and at the end the same dots turn into the word (skill `subtitles`, "Dots"). Small things in the pictures may show it (blueberries on a door sign), nobody mentions them.
- **Nobody asks the question that solves the story before the reveal.** "Was this today?" at minute 2:45 gave away that the video is from yesterday. A clue may be seen (a clock without a day), but no line points at it. The sentence that explains it belongs into the reveal.
- **Real names, not "the gas".** Look up what is really used (one search, an official page) and say its name once or twice with half a sentence on why it is dangerous. Also on signs and tanks. Never amounts, never how to make or use it. Shouted lines stay simple ("Stop the gas!").

