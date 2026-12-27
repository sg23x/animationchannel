# s1-rules: the script, rule by rule (script.json, first version)

## Counted
| Rule | Found | Verdict |
|---|---|---|
| No line over 16 words | longest is 16 or less | kept |
| No "he says" | none in the narrator. Line 58 "Ask her what's in the case" and 61 "I told Gus" are people talking | kept |
| Four people | YOU 9 lines, GUS 33, RUTH 18, GIRL 2, narrator 67. Daniel is only named | kept |
| Whispers, at most 2 | 0 directed (`whispers.py`). But ten lines "quietly", one "very quietly", one "quietly, not mean", one "quietly, warm": a recording can come out as a whisper | doubtful, see below |
| Directions on at most one line in three | 38 of 129 | kept |
| One line, one speaker; nobody new at the end | yes | kept |
| 100-115 lines, 1,250-1,450 words | 129 lines, 923 words | broken on paper. Video 4 had 132 lines and 1,079 words and was good. Do not fill up. Only the length matters, point 5 |
| `place`, `who`, `key`, `sfx`, `full` | not in the file | video 4 had no `full` either. But without `place` nobody can check "four lines in one place", see point 6 |
| Silent pictures | 158 s of rest in all, 13 s for the roar | kept, the best part of the script |
| episodes.md | no repeat | kept |

## Seven points, worst first
1. **Line 28, the most important clue is missing.** The picture note only says "A heavy door falls shut", and the narrator speaks in the same moment. Line 121 "One click" then has nothing to come back to.
   Repair: say line 28 first, then the picture, with 2.5 s of rest before line 29: "He goes round the corner. A heavy door falls shut. ONE click. Then nothing. Only birds." (The birds also make "No birds" in line 68 work.)
2. **Line 129, the last picture is lost.** "One eye opens" stands only as a remark in `write_script.py`. In `script.json` Sultan lies "eyes shut, exactly as last Friday", and after the needle that looks dead. The drawer will build it that way.
   Repair, add to `see`: "After her line, 1.5 s of nothing. Sultan opens one eye. Cut."
3. **Line 93, "Lock it! Now!": why do I obey?** Locking my grandfather in with lions is the hardest act of the film, and nobody gives a reason. People will write "just open the door".
   Repair, GUS: "Lock it! Or they'll all get out!"
4. **Lines 39 and 59 contradict each other.** GUS: "He's had his dinner. I think." RUTH: "Sultan doesn't eat." It is a nice joke, but it makes one of them a liar in a film where nobody lies.
   Repair, line 39, GUS: "He doesn't like surprises."
5. **Length: probably under 8:00.** `write_script.py` counts 2.75 words a second and gets 8:20. Video 4 was spoken faster, about 2.95 by my count (1,085 words, 186 s of rest, about 9:12 to the last picture). At that pace this film is about 7:55, and 8 minutes is a rule that never bends.
   Repair: no new words. About 15 s more rest where it is strongest: 28 (2.5), 49 after "Your father died two years ago" (1.5), 92 (2), 95 (2.5), 106 (2), 116 (2), 125 (4). Measure again with the free voices.
6. **Too many lines without a picture of their own.** 78 of 129 have no `see`. The longest runs: lines 4 to 11 (inside the first 30 seconds) and 49 to 58 (the trap). As it stands that is one cage and two talking heads.
   Repair: 4 your hands on the bars, Gus's back · 5 the path through the bars, empty · 7 a lunch box in the straw, tipped over · 9 the lion house, dark, right next door · 10 Sultan's paw, as big as your shoe · 49 the empty bench · 50 the path, the bars open in the middle · 51 the hatch from the floor, the meat in front · 52 the shadow of the bars, closer to the hatch · 54 the clock behind the small window · 56 Ruth's watch.
7. **Line 33, "four" once more.** It is said at about 0:40 and then not again until 6:30, "The fourth is out here". Somebody who cooks has lost it.
   Repair, GUS: "Nothing. Nobody will come through there. All four are outside." It is also his mistake, said out loud, so "I only saw one" hits harder. It gives nothing away: he claims it, he does not count.

**Small, one word each:** 27 "Lately, Gus forgets things." out, line 26 has just shown it (1.5 s of rest instead) · 54 "The clock is in the lion house. With the lions." ("inside" could be the cage) · 70 "Nothing happens to her." out, the picture shows it · 110 "very quietly" → "tense, low" · 104 "quietly" → "flat" · 105 → "calm" · 120 → "calm". That leaves fewer lines that can turn into a whisper.

## Lost from the page
Only the one eye (point 2) and the single click (point 1). Dropping the winter picture was right, the painted sign does it.

## Where I disagree with `team.md`
- "The clicks are only seen and heard" is right for the thumb, but the click must then really be heard alone: point 1.
- The short hook "Grandpa locked you in with a lion." is close to the long film's first line, the rule wants its own. It is clear at once, so I accept it.

**Do not change:** 1 to 3, 48 to 52, 74 to 77, 85 to 89, 95 ("You just locked your grandfather in the lion cage": the first line turned round, the best new idea), 97 to 106, 118 to 125, 127 to 129.

## Score
| What | 0 to 10 |
|---|---|
| Script under my question | 8 (about 9 with points 1 to 5) |
| Page, version 3 | 8.5 |
| Hook, long film | 9 |
| Hook, under 3 minutes | 8.5 |
