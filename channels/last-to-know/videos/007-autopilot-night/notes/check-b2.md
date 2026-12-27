# Second look B: s52a to s95c and the closing frame (28 December 2026)
Looked at: /tmp/sheets2, sheets 23 to 46 (all), 50 large stills and strips from the scenes of 04:26. There is no new film and no new `jumps.log` for this state, so single frames between the eighths of a second are not checked.
**Score for the pictures: 7.5 of 10 (first look: 6). Not a pass yet: 1 A, 12 B. Most of them are one number or one line.**

## Of my first list
**Gone:** A1 coat, A2 empty chair, A4 stumps on the backs, A5 Dr. Webb pops up, A6 the jump in the door, A7 bar across both leaves, A8 shut doors, A9 on the water, A10 phone. B1 plate, B2 ears, B3 jacket, B4 lamp, B5 Ben at seven, B6 play sign, B7 open mouth, B8 thumbs in s67b, s79, s82a, s84, B9 ring (now C), B10 belt, B13 knock, B14 raised hands, B15 the two others, B16 glass table, B19 hands in the boat, B21 only s65b.
**Not gone:** A3 (new form), B11 s77a, B12 s77b, B17 s90b (half), B18 sign 7 in s68b and s93b (now C), B20 s95c (new form), B21 s53a.

## A
| No. | Shot | What is wrong | Smallest repair |
|---|---|---|---|
| A1 | s57c (and s17b, the same drawing) | The hands are the right way round now, but they float: between each wrist and its sleeve you see the sink. Hands without arms | in `sinkC` move the ends of the sleeves about 90 px in and 60 px up, until the cuff covers the wrist |

## B
| No. | Shot | What is wrong | Smallest repair |
|---|---|---|---|
| B1 | s80a, s80b, s81, s82b, s83, s83c, s83d, s85, s86, s87b | The river falls. At the end of s78b it covers the lower bar of the door, from s80a on the bar is dry and no water is there, in s83d and s87b it is one board lower | `lv:2` instead of `lv:-2` and `lv:1` in all of them (also `doorBg`), arms drawn after it as now |
| B2 | s78a, s79, s82a, s84, s87a | From far away door eight has no handle, close up a big bright one | one light bar on the right leaf of shed 8 in `quay` |
| B3 | s78a | The plate is cut in the middle of the 8 by the upper edge | look about 0.12 higher |
| B4 | s83 (new) | The thumb is on the wrong side now: her right hand on the wood, seen from behind, has the thumb on the left (s84 is right) | the last `1` before `240` in `arm(...,'open',...)` to `-1` |
| B5 | s84 to s85 | They change places: Ben left, Dr. Webb right, one picture later Dr. Webb left, Ben right (so in s85 and s87a) | swap the two in s84 |
| B6 | s85 | Six hands melt into one row, the last one lies on the door frame, the handle cannot be seen | hands 0.8 as large, a finger's width between the people, all on the handle |
| B7 | s77b | One hand between two sleeves: Ben's sleeve is empty, only one finger sticks out | move Ben's hand 90 px towards his sleeve, so that it fills the cuff and the fist closes round it |
| B8 | s77a | The light strip with its hard line still goes across the whole picture, the car stands behind a wall | front water in the dark color of the water behind, line only at the car |
| B9 | s87c | There is no water in number eight any more, only two light strokes hang in front of the wood | `waterC` over the lowest 90 px, wider than the picture |
| B10 | s95c | The oars lie over the backs of Kate and Leo, and the hands are two balls on her hair and at his neck. It is the last picture | draw the oars before Kate and Leo, Ben's hands in front of his chest, or oars laid into the boat |
| B11 | s90b | The rope hangs loose and the hand stands still while the boat comes out | rope nearly straight, the hand goes back about 80 px while the boat comes |
| B12 | s53a | 0.75 s, the rule says 0.8 | next cut 2 pictures later, measure again with the final voices |

## C, taste
s68b, s93b: the roof still takes the corner of the 7, the eye is on the 8 · s69: a fist lies on the ring, no thumb · s64c: he looks at us, not down at the phone · s77c: Dr. Webb stands exactly above Ben's head · s83d: at the end the 8 touches the upper edge · s60a: strip of a plate at the upper edge of s60a · s87b: only Ben's hand, "it takes three" · s90b: number eight is brown inside, in s90a and s93b black · s89b: sandbank under the car · s95b: Leo without the jacket.

## Every shot
| shot | what I saw | verdict |
|---|---|---|
| s52a | the clock, 10:20, the second hand moves on | ok |
| s52b | the mask falls, turns, lies still, its shadow under it | ok |
| s52c | your left hand with the ring comes up in front of Ben, hook empty | ok |
| s53a | Ben opens his eyes and says Kate; 0.75 s | B |
| s53b | his arm reaches to the pocket of the brown jacket | ok |
| s54 | you from behind before Ben, no coat | ok |
| s55 | Ben turns red to the ears, looks away | ok |
| s56 | calendar, Sunday 27, KATE, slow push in | ok |
| s57a | the blue boat on two trestles, KAT, a pot of blue | ok |
| s57b | the hand paints the E, it grows behind the brush | ok |
| s57c | blue water, both hands float beside their sleeves | A |
| s58a | Leo, blue nose, his fingers round the lamp | ok |
| s58b | two heads in the hallway, Leo nearly laughs | ok |
| s59 | you left, Ben in the chair, hook empty | ok |
| s60a | Ben in the brown jacket at the door, his arm in front of him | ok |
| s60b | Leo rides past Ben at seven and past eight, legs and wheels turn | ok |
| s61a | Ben's smile goes away | ok |
| s61b | closer, frightened eyes | ok |
| s62 | you bend over him, hand on his chest | ok |
| s63 | Ben, dazed, speaks | ok |
| s64a | the phone comes up in your hand, Ben behind it, a finger taps the play sign | ok |
| s64b | Ben speaks on the phone, large | ok |
| s64c | Ben hears himself, eyes wide, light from below | ok |
| s65a | Ben speaks slowly | ok |
| s65b | the photo and the empty hook, 1.2 s | ok |
| s65c | Ben understands, hook still empty | ok |
| s65d | the lamp, warm light, the coat hangs there one hour ago | ok |
| s66a | Dr. Webb leans to sleeping Ben, Ben's mouth open | ok |
| s66b | Dr. Webb close, tired | ok |
| s67a | dark back, the light grows, gray hair, bicycle | ok |
| s67b | the bandage goes round the leg, both thumbs right | ok |
| s68a | Leo under the blanket, breath in the cold | ok |
| s68b | number eight at night, a line of light in the gap | ok |
| s68c | Dr. Webb leans over sleeping Ben | ok |
| s69 | one hand on the wedding ring of the other, small movement | ok |
| s70a | a white sleeve, the finger comes to Ben's lips and stays | ok |
| s71a | the photo of the two, hook empty | ok |
| s71b | Ben as in the first picture | ok |
| s72a | your empty right hand | ok |
| s72b | Dr. Webb in the dark coat nods, key and cork in his hand | ok |
| s73a | your car drives round the post of the barrier, touches nothing | ok |
| s73b | wheel, wipers, brown water, the phone on the dashboard | ok |
| s74 | the same, the phone says BUSY, wipers go on | ok |
| s75 | Ben fights against sleep, belt goes up to the post | ok |
| s76a | Ben thinks | ok |
| s76b | Ben understands | ok |
| s77a | the car stands in the water, hard line across the picture | B |
| s77b | your fist between two sleeves, Ben's hand is missing | B |
| s77c | you two in the water, Dr. Webb at eight, seven a hand open | ok |
| s78a | Dr. Webb's back, plate cut in half, no handle | B |
| s78b | the water climbs over the lower bar, plate and handle in place | ok |
| s79 | Dr. Webb with both hands up, thumbs right; no handle behind him | B |
| s80a | scratched hands pull at the handle; the water is gone | B |
| s80b | Dr. Webb close, desperate; door dry | B |
| s81 | your fist goes back and hits, lines at the hit; door dry | B |
| s82a | you and Ben at the door, Dr. Webb turned to us; no handle | B |
| s82b | Ben listens; door dry | B |
| s83 | your hand on the wood, thumb on the wrong side; door dry | B |
| s83b | rain on brown water | ok |
| s83c | Dr. Webb shuts his eyes; door dry | B |
| s83d | two rings go out from the wood; water one board too low | B |
| s84 | you at the door, Ben left, Dr. Webb right: sides swapped, no handle | B |
| s85 | six hands in one lump, one on the frame | B |
| s86 | his face, trembling; door dry | B |
| s87a | three backs pull, arms in front of them; no handle | B |
| s87b | the right leaf opens, black gap, Ben's hand goes with it; water too low | B |
| s87c | black, then Leo on the bench, leg up; no water, two loose strokes | B |
| s88a | Leo speaks, bell in his hand, leg on the bench | ok |
| s88b | the bell in his open hand | ok |
| s88c | Leo holds you, eyes nearly shut | ok |
| s89a | only water, trees far away | ok |
| s89b | the roof of your car in the water | ok |
| s90a | Dr. Webb with the cork in the open door of eight | ok |
| s90b | seven open, the boat comes out on a loose rope, hand still | B |
| s91a | the boat drifts past, KATE, light on the letters | ok |
| s92a | two small rescue boats, blue lights take turns, calm | ok |
| s92b | Leo under the brown jacket in the boat | ok |
| s92c | Ben in the boat | ok |
| s93a | Dr. Webb in the open door, speaks | ok |
| s93b | the view moves away, he stands in the water, seven and eight open | ok |
| s94 | Ben, cheek like an apple, small smile at the end | ok |
| s95a | blue nails, your hand goes over his, a shadow between them | ok |
| s95b | Ben and Leo smile | ok |
| s95c | the boat gets smaller, rings from Leo; oars over two backs | B |
| close | the boat goes dark and soft, name, SUBSCRIBE FOR MORE, 2.5 s | ok |
