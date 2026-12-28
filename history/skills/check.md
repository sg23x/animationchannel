---
name: check
description: Check a finished video against YouTube's ad rules and the quality bar, for all channels. Use before the owner sees it.
---
# Check (10 min)
**Nine Doors Deep: first read `channels/nine-doors-deep/rules/check.md`** (facts, doors, the automatic check of the cuts).
**THE HARD RULE, above all others (owner, 25 December 2026): "These kinds of mistakes can never happen. At any cost."** Nobody and nothing goes through an object, a wall or a person, glides, floats, walks on the spot, jumps, pops up or moves without a reason. Every frame, every video, every test clip.
**"Viewer must never be confused or bored" (owner, 25 December 2026).** The checker sees the film once without the script and says at every sheet: what am I looking at, and would I stay? One place where he would leave is a fault like a glide.
**Simple for every viewer, and still gripping (owner, 27 December 2026, `CLAUDE.md`).** Page, script and film: which word would a child of twelve not know? Which name did you have to remember, and why? Where did it feel like a lesson, where did you have to think back? Where did it lose its pull? Each place found is a fault and is made simpler, not explained longer.
**First, always:** `python3 library/tools/guard.py VIDEO`. It must say 0 faults. It cannot see everything, so your eyes come after it:
1. **Every scene as a strip**, a picture every half second (`look.py … step=.5`). For each scene answer: Who or what moves, and why? Does it stand on something? Does it touch only what it should? Does it get bigger or smaller only because it or the camera really comes closer? Are the hands on the thing they hold? Would a stranger ask "why is that moving"?
   Also: is anything missing that was there in the scene before (a steering wheel, a lamp, what somebody held)?
2. Everything the guard lists under "look with your own eyes" and "from scene to scene".
3. Write it down in `check.md`, one line for **every** scene, no exceptions:
```
## Movement
| scene | who or what moves, and why | verdict |
|---|---|---|
| s1 | boss walks to the door | ok |
| s2 | nobody moves, rain outside | ok |
```
Verdict is `ok` or the fault. `step.py done check` counts the lines: one scene without `ok` is a STOP. Never write `ok` for a scene you have not looked at. **A small fault of this kind is never "only a small thing": it is a fail.**
**A new kind of mistake?** The main agent adds it to `library/flat/faults.js`, teaches `guard.js` to catch it, then fixes the scene.

**No AI label on YouTube (owner, 27 December 2026).** So the answer "No" must be true: go through the film and make sure that nothing looks like a photo or real footage, that no real person seems to really say or do something, and that no voice copies a real one. One of these found: STOP, change it.

**THE HARD RULE of cutting (owner, 26 December 2026): no poor cuts, no sound cut off.** "Make sure this never happens."
- Both films: hear every line in the finished file (`listen.py`, for the short version `short_listen.py`), look at the last and the first picture at every cut.
- What a machine does not judge, you do: read the lines of the short version aloud in one go. Does every sentence follow from the one before, although lines in between are gone? A jump in the story is a poor cut too.

Look with fresh eyes: read the script, then frames across every scene, then the sound levels.
**Ad rules (YouTube advertiser-friendly guidelines):**
- Full ads: drama with little or no blood, injuries not visible, death implied.
- Fewer ads: serious injury or its aftermath visible. No ads: gore, torture, focus on crime scenes.
- Strong swearing or slurs: never. Mild words: never in the title, thumbnail or first 30 seconds.
- What is said about real people and real deaths: the rules of the channel. No child abuse, no graphic self-harm. No misleading title.
**Quality:**
- **The hook, both versions** (owner, 26 December 2026): look at the first 5 seconds alone, then the first 30. Score 0 to 10 for each version, under 8 is a fail. Skill `story`, "The hook".
- Any scene over 7 seconds or under 1.5? Anything bare, cut off, floating or sliding? Any rude-looking hand?
- Subtitles match the voice, fit the bar and have no typos.
- Voice clear over music. No clicks, no clipped words.
- **At most 2 whispered lines in the whole video, the narrator included** (owner, 25 December 2026): `python3 library/tools/whispers.py VIDEO`, STOP is a fail.
- Nothing repeats from `CHANNEL/log/episodes.md`.
**The closing frame** (every video, owner, 25 December 2026): the last 1 to 3 seconds say subscribe or follow for more, the right word for each platform, and the last line of the story is over before it comes.
**The version under 3 minutes** (every video, owner, 25 December 2026) gets the same check: strips of the tall pictures, nothing important cut off at the sides, words clear of faces and of the app's buttons, under 3 minutes. Watch it without knowing the long film and tell it back in three sentences. Findings go into `check.md` under "Short version".
**The story comes first:** would a stranger still be watching at 0:30, at 3:00, at 6:00? Name the moment you would leave.
Write `check.md`: time, fault, fix. At most 12, worst first. Say "pass" when only small things are left.

## Check before the render (since video 2)
`python3 library/tools/look.py VIDEO OUTDIR` draws contact sheets of every scene without a film (115 scenes in 3 minutes). Give them to the checker, fix, look again, and only then do the one render that needs the owner's click. For movement draw strips: eight moments of one scene with `render.py stills`.
**The whole film, every half second** (owner, 24 December 2026: "make sure visuals are not stupid in any frame"): `python3 library/tools/look.py VIDEO OUTDIR w=400 step=.5` (980 pictures on 18 sheets, 8 minutes). Two checkers, half the sheets each, with the script next to it (tell them: no web, nobody may be there to allow it; the facts have their own step). Per fault: scene, second, what a stranger would think it is, fix. The usual ones: a hand without an arm or one that waves by accident, a head cut by the frame, a body without a head (jacket on a chair), a lying body that ends in the open (both checkers and the main agent missed it at 5:42 of video 2: look at every person on the floor in large size), somebody running on the spot, a white collar that looks like a beard, a thing nobody recognizes, half a word on the jacket, blur that can still be read and gives the ending away, a word on screen cut by the edge, empty dark pictures. Fix, then look again at everything that changed.

## The last look, in motion (since `ndd-002`, 27 December 2026)
**Cartoon look (Last to Know since `ltk-008`): `library/toon/motion.py VIDEO FILM OUTDIR`, two checkers, half the sheets each, BEFORE anybody calls the film finished.** In `ltk-008` the guard had 0 faults and three critics had passed it; these strips showed elbows that flipped, a jaw that came from behind the hood, the hourglass and Grandpa missing at the table in 15 close pictures. At every cut inside one scene ask: are the same people and things still there, in the same place, with the same things in their hands?
Before a finished film goes to him, two checkers (half the film each) look at every shot with a moving person or hand in **strips of at least 8 pictures a second**, cut out of the finished file. In `ndd-002` the guard had 0 faults and stills were clean, and the strips still showed nine: an elbow that flips, a turn in one frame, a walker who stops in mid-step, a shadow that slides, a foot that slips on stairs, a light in one room that changes at once. `jumps.py` found the last one. Repair, draw only those pieces again, then the same two look a second time.
