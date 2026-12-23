---
name: check
description: Check a finished video against YouTube's ad rules and the channel's quality bar. Use before the owner sees it.
---

# Check (10 min)
Look with fresh eyes: read the script, then frames across every scene, then the sound levels.
**Ad rules (YouTube advertiser-friendly guidelines):**
- Full ads: drama with little or no blood, injuries not visible, death implied.
- Fewer ads: serious injury or its aftermath visible. No ads: gore, torture, focus on crime scenes.
- Strong swearing or slurs: never. Mild words: never in the title, thumbnail or first 30 seconds.
- No child abuse, graphic self-harm, real tragedies or real people. No misleading title.
**Quality:**
- Does the first line stop you? Is the clue on screen early? Does the flip surprise and still make sense?
- Any scene over 7 seconds or under 1.5? Anything bare, cut off, floating or sliding? Any rude-looking hand?
- Subtitles match the voice, fit the bar and have no typos.
- Voice clear over music. No clicks, no clipped words.
- Nothing repeats from `log/episodes.md`.
**The story comes first:** would a stranger still be watching at 0:30, at 3:00, at 6:00? Name the moment you would leave.
Write `check.md`: time, fault, fix. At most 12, worst first. Say "pass" when only small things are left.

## Check before the render (since video 2)
`python3 library/tools/look.py VIDEO OUTDIR` draws contact sheets of every scene without a film (115 scenes in 3 minutes). Give them to the checker, fix, look again, and only then do the one render that needs the owner's click. For movement draw strips: eight moments of one scene with `render.py stills`.
