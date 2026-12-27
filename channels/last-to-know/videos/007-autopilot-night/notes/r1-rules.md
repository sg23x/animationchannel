# Reader "rules", round 1 (script.json and story.md, version 1)
**Scores:** page under the rules 8.0 · hook long film 8.8 · hook_short 8.4 (its others: "Your husband doesn't know you..." 7.0, nine words, over the limit; "The nurse can know. My wife can't." 6.5, needs an explanation).

## Eight points, the most important first
**1. Parts 3 to 7, lines 18 to 60: 43 lines in a row in one room (only two looks out of the window, 35 and 53). Allowed: 4.** Later 63 to 76 (14) and 82 to 91 (10). `place` is missing in every line, so no tool counts it. Repair with pictures only, no new word:
- 21: a narrow side room, the glass runs over under the tap, he does not notice.
- 26 "He's so cold.": the dark street of last night, Leo on his bicycle gets small in the drizzle.
- 35: from outside, a long row of wooden sheds on the brown river.
- 36 "Tonight, when it's dark...": inside a dark shed, water creeps in under the door. Nobody is seen.
- 39: the kitchen sink at midnight again, blue water.
- 42: a street in the rain, people carry sandbags, phones at their ears.
- 46 "But Leo is somewhere out there.": the empty river road in the rain.
- 53: from the street, the car drives past you into the rain.
- 55 "Somebody is looking for Leo.": Dr. Hall's car on that road, water at the wheels.
- 64: the shed door at night, Leo rides off, ring, ring.
- 74 "He's in the boat shed.": a wooden door with an 8, night, rain.
Longest row then 8 (27 to 34, the nurse; 65 to 73, the flip; 82 to 91, the door; counted after point 2). Still over 4, but I would leave those three, they are the best scenes.

**2. Lines 48, 66, 86, 87: the narrator tells what picture and sound already show, and 48 points at the guilty man more than a minute before the flip.** Rules: "a clue may be seen, but no line points at it", "reduce narration", no summing up. Take all four out, keep their pictures and pauses. Ring. Ring. in full silence is stronger than "Two rings." Line 20: the glass does not shake, he only holds it. With this 98 lines become 94 (allowed 75 to 95).

**3. Part 8, lines 70 to 74: the most important sentence never comes out of Dr. Hall's mouth, and line 73 has 17 words.** The notes promise "every one of his strange sentences comes again, word for word". The first sentence of the film does not. And Dr. Hall's wife and his shed exist nowhere before the end ("what the ending needs has been seen before"). Repair:
- 70 BEN: "Open wide, Ben. That's good."
- 73 DR. HALL: "I hit a boy last night, with my car. I did his leg myself."
- 74 DR. HALL: "He's so cold. He's in the boat shed. Tonight, when it's dark, I'll move him."
- new, after 74, DR. HALL: "Don't tell my wife where the boy is." Now it really is the last thing Ben heard. 95 lines.
- Seen before, nobody speaks of it: a wedding ring on Dr. Hall's hand (picture 3), a photo on his wall, he holds a fish in front of a wooden door with an 8 (picture 18).

**4. hook_short is the first line of the long film without "You're nice."** Rule: "never simply the first line of the long film". Repair, BEN: "He's so cold. Don't tell my wife." (7 words, he says both in the film), in gold above it: YOU ARE HIS WIFE. Long film: the first sentence must be the impossible fact, "You're nice." is not. Begin with "Don't tell my wife where the boy is." Both to a blind reader.

**5. Line 37: the jacket slides off the chair by itself and the key falls out.** Rule: nothing that helps the plot happens by luck. Repair: "You search his jacket. Something heavy is in the pocket." Picture: your hand in the pocket, your eyes on his closed eyes. It is also a decision of yours, and "in the other pocket" (40) fits better.

**6. Part 1: the danger right now (water) comes at about 1:10, the rules want it at 0:10 to 0:30. And Dr. Hall's background (ten years) comes only in line 44.**
- 4: "Dr. Hall has been his dentist for ten years. He called this morning: a free hour." The tooth is in the picture.
- 8: "Leo. Your little brother. Fourteen. Gone all night, and the river is rising."
- 44: "Ben? He carries spiders out of the house."

**7. From episodes.md: "one hour until ..." would be the fourth time in a row** (4: gas, 5: hatch, 6: noon, 7: water). Keep the water at eleven, but do not say "an hour":
- 3: "That's the anesthetic. Right now, he doesn't even know his own name."
- 22: "Soon, Ben will know you again. And he doesn't want his wife to know."
Echoes, not copies, for the main agent to decide: the kind helper is the guilty one and you hand him the decisive thing yourself (3, June and the ticket) · a missing child, a trusted adult who lies, the child shut in nearby the whole time (4) · a sound that is counted (5, one click or two clicks; here two rings). The core, a numbed man who repeats a confession, is new.

**8. 50 of 98 lines have a `tag`, allowed is one in three (32).** Take it out at 3, 11, 12, 14, 20, 24, 31, 33, 34, 36, 44, 47, 58, 61, 62, 63, 64, 68, 78: 31 stay. Ben's dreamy voice belongs into his voice for parts 1 to 4, not into every line. "quietly" stands at 12, 18, 25, 94, 98, "hoarse" at 56 and 92: if more than two of them sound like a whisper in the recording, `whispers.py` stops. Better "slowly" or "calm" at 18, 94, 98.

## Do not change
Two rings as sign (14, 64, the door, the last picture) · the potato and the warm evening · "I'm only the nurse." · "Thank you." and line 76 · the birthday boat as the way out · "I rang all night, Kate." · "Did I say anything stupid?" "No, Ben. I did."

## script.json in numbers
| What | Rule | Now | |
|---|---|---|---|
| lines | 75 to 95 | 98 | broken, 95 after points 2 and 3 |
| words | 900 to 1,150 | 789 | broken on paper. Do not fill up: the film has about 6:25 and he wants less narration (video 6: 762 words). Reason into `team.md` |
| length | 6 to 8 minutes | about 6:25 | kept |
| longest line | 16 | 17 (line 73) | broken, point 3 |
| lines in a row in one place | 4 | 43 | broken, point 1 |
| screen, paper, object | one in five | 12 to 16 of 98, by my count of the picture notes | kept, 37 to 40 are four in a row (39 repaired in point 1) |
| tags | one in three | 50 of 98 | broken, point 8 |
| whispers | 2 | 0 directed (`whispers.py`) | kept |
| says, asks, tells (narrator) | 0 | 0. Line 69 "he talks in a voice that isn't his" is at the edge | kept |
| fields | key, place, who, mood, sfx, `full` | missing | to do before the script is passed. `full` is also missing in 5 and 6 |

## The rules one by one
| Rule | |
|---|---|
| four people, each with name; mother without a voice | kept |
| background for everybody at the first line | broken for Dr. Hall, point 6 |
| simple words, few names | kept. "anesthetic" is the only hard word, the picture explains it |
| real name of a drug | not kept on purpose (notes, Limits). I would leave it |
| clock of the story: 0-10, 30-60, every 45-60 seconds | kept |
| 10 to 30 seconds the danger now | half, point 6 |
| the twist in the last minute | half: it starts at about 4:50 of 6:25. The last minute has the rings, the door, the boat, "I did". I would leave it |
| hook: first sentence is the fact, at most 12 words | half, point 4 |
| own hook for the short version | broken, point 4 |
| one question always open, teaser clue in the first half | kept |
| nothing by luck | broken, point 5 |
| at least 4 fair clues, no line points at them | 10 clues, but line 48 points, point 2 |
| the guilty one says in two short sentences what and why | kept (73, 88) |
| nobody new in the last third | kept. Shed eight and the wife are new, point 3 |
| last line understood at once, somebody innocent asks | kept |
| three decisions, one wrong | kept |
| two versions from minute 3 | kept, short (43, 44) |
| warm moment early, sign that comes back | kept |
| one line, one speaker; no quotation marks | kept |
| no real people, no real tragedy, Second person, present tense | kept |
| no music before the most important line | belongs into the sound plan: silence before the rings (87) and before "No, Ben. I did." |
| title, thumbnail last, only a working name | kept |

## YouTube's ad rules (skill check)
Full ads, as far as a script can show it: no blood, no crash, nobody dies, no swearing. Watch in the drawing: the tooth in picture 4 clean, no red · the bandage white · Leo calm and not in pain in a close picture · the wine stays one sentence. No real person, nothing that looks like a photo: the answer "No" to AI use stays true.
