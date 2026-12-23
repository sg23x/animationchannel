---
name: story
description: Write the story and script for a Last to Know video. Use after a title is picked.
---

# Story (outline 5 min, script 15 min)
**Length:** 1,250-1,450 spoken words for 8-10 minutes. Second person, present tense. The narrator talks to "you".
**Voice:** calm, close, dry. Short sentences. Concrete things you can see. No "little did you know", no "suddenly", no rhetorical questions in a row, no summing up what a scene meant.
**Shape:**
1. *Hook, 0:00-0:20.* The impossible fact in the first sentence. The clue to the twist is on screen here, unmentioned.
2. *Normal, to 1:15.* The person you love, in one warm and exact detail.
3. *First crack, to 2:30.* Something small that does not fit.
4. *Digging, to 5:30.* Three discoveries, each worse. You make one mistake that matters later.
5. *False answer, to 7:00.* You and the viewer are sure. It is wrong.
6. *Danger, to 8:15.* The false answer puts someone at risk.
7. *Flip, last minute.* One line changes every earlier scene. Then one quiet image. End there, no lesson.
Something changes every 20-30 seconds. End parts of the story on a question at about 1/3 and 2/3: those are the Shorts breaks.
**Dark but earning:** death, betrayal and fear are fine. No gore, torture, child abuse or graphic self-harm. Cut away, let the sound tell it. Mild swearing at most, never in the first 30 seconds.
**Fair twist:** at least 4 clues a second viewing would catch. List them.
**Output `script.json`:** `{title, twist, clues:[], lines:[{id, say, see, place, who, mood, sfx}], shorts:[{from,to,hook,recap,cliff}]}`. One line = one scene of 4-5 seconds = 9-14 spoken words. `see` says what the picture shows, not what the words say.
