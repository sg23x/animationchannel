---
name: story
description: Pitches, the one-page story and the script for a Last to Know video. Use for steps 0, 1 and 3.
---

# Story
**Three jobs, one at a time:** pitches (5 min), then the story on one page in `story.md` (10 min), then `script.json` (10 min). Never start the next one before `step.py` says OK.
**Never at the same time as the drawing.** The most expensive mistake so far was 115 scenes for a story he had not read.
**Length:** 1,250-1,450 spoken words for 8-10 minutes. Second person, present tense. The narrator talks to "you".
**Writing:** close, tense, plain. Short sentences, said by a narrator who holds back. Concrete things you can see. No "little did you know", no "suddenly", no rhetorical questions in a row, no summing up what a scene meant.
**What the owner rejected (23 December 2026, video 1, first version):** good idea, bad story. Why it failed: the title already said Dad was the mob boss and the video took six minutes to confirm it; almost half the scenes were screens, papers and objects; "you" only read and waited; the clues gave the twist away early; the ending stopped before anything happened. Do not repeat these.
**Second no (24 December 2026):** the one-night mob version was "not gripping" either. Family secrets need explaining, and explaining is not tension.
**Rules from that:**
- **Pitch first, in two sentences.** Offer 3-4 different stories as pitches and let the owner pick before writing an outline. If the danger is not clear by the end of sentence one, drop the pitch.
- **Danger now, not in the past.** Something terrible is happening while we watch. The past gets at most three lines.
- **The title is where the story starts, never what it reveals.** By 0:30 everyone in the story knows it too.
- **One clock.** The story runs through one night or one hour, and something runs out: time, a hiding place, trust.
- **"You" choose.** At least three decisions by you, one of them wrong, one that saves or costs somebody.
- **Two people, two versions.** From minute 3 the viewer must be able to argue for both sides. Every act fits both.
- **People in rooms.** At most one scene in five is a screen, paper or object. Danger arrives by 2:30 and never leaves.
- **Say it plainly.** Someone listening while cooking must follow every step. No clue that needs a second look to understand the plot.
- **Pay it off.** After the flip something happens because of what you did. The last line answers one question and opens a bigger one.
**Shape:**
1. *Hook, 0:00-0:30.* The title's fact, and the moment it becomes dangerous.
2. *The other person knows, to 1:30.* No denying, no slow discovery.
3. *Trapped, to 2:45.* The way out closes.
4. *A second version, to 4:30.* Somebody tells you the opposite story, and it fits.
5. *Your decision, to 6:00.* You act on the wrong version.
6. *Relief, to 7:15.* It looks over. One small thing is wrong.
7. *Flip, then consequence, to the end.*
Something changes every 20-30 seconds. End parts of the story on a question at about 1/3 and 2/3: those are the Shorts breaks.
**Showing it to the owner:** the one page goes into the chat in plain words, at most 8 short points, together with the titles. He reads it on a phone.
**Cold read (3 min):** before the voice is recorded, the checker reads only the `say` lines, once, and tells the story back in five sentences, says where it got boring and when the twist was guessed. If the twist is guessed before the last 90 seconds, or a point is missing, rewrite.
**Dark but earning:** death, betrayal and fear are fine. No gore, torture, child abuse or graphic self-harm. Cut away, let the sound tell it. Mild swearing at most, never in the first 30 seconds.
**Fair twist:** at least 4 clues a second viewing would catch. List them.
**`script.json`:** `{title, twist, clues:[], lines:[…], shorts:[…]}`
- line: `{id, part, say, tag, key, see, place, who:[], mood, sfx}`. One line is one scene of 4-5 seconds, 9-14 spoken words. `part` 1-6. `tag` is how it is said: "", whispers, quietly, tense, slowly, firmly, at most one line in three. `key` is the one red word in the subtitle. `see` says what the picture shows, not what the words say. Speech in curly quotes.
- short: `{ids:[], hook, recap, cliff}`. 105-140 words, makes sense alone. The last one stops just before the flip.
- Check with a script: 100-115 lines, 1,250-1,450 words, no line over 16 words, never more than 4 lines in a row in one place, at most one in five on a screen, paper or object.
