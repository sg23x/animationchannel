# Picture check A, third look, ltk-006, s1a to s53b, 27 December 2026, film of 20:28
How it was looked at: sheets 01 to 12 again (all pictures, 8 a second), then every one of the 90 shots at least once larger, about 175 pictures, strips where something moves. Scene files of 20:12, unchanged during the look. `guard.json` (20:13, 171 scenes, 0 faults) fits them, I read it and did not run it again.
**7 shots are not ok: s9b (A), s3, s13a, s13b, s19, s40, s51a (B). 83 are ok.**

## Not ok, with the smallest repair
All repairs were tried in a copy under /tmp (nothing in the repo was changed): looked at as pictures, guard on these 7 scenes 0 faults.
1. **s9b, A, new (came with the repair).** A dark patch in the color of the trousers lies over the blue sleeve and the hem of the jacket, and is gone from one picture to the next (at about 0.75 s). | a.js, s9b: delete `if(q<.5){F(c,[[640,434],[790,544],[850,620],[600,520]],YOU.pants,false)}`. Nothing else is needed.
2. **s51a, B, not repaired.** s29 is right now, s51a still has the old numbers: the radio switches on while the fingertip is past the button, at the display. | b.js, s51a: the numbers of s29, `lerp(1700,1530,k)+90*b,lerp(820,592,k)+60*b`.
3. **s19, B, half repaired.** Hat and bear are good. The lower left corner of the sweater still hangs over the front edge of the table. | a.js, `things`: `[sweater,.34,.5,.44]` instead of `[sweater,.3,.62,.44]`.
4. **s40, B, half repaired.** The car is good. The belt is only behind her, nothing goes over her chest while she sits upright (first 0.6 s), in s30 and s43 it does. | a.js, `rearMia`, after `bust(...)`: `if(q.belt2)LN(c,[[(q.x??960)-146,(q.y??330)+207],[(q.x??960)+170,(q.y??330)+604]],52,'#2A2D36');`. It moves with her and goes down with her. (One long belt in front does not work: it runs across her face when she bends.)
5. **s13a, s13b, B, was there before, I missed it in the second look.** The sign is cut: in s13a the upper half of the letters is missing, in s13b "LEMONADE", then "NADE". | `sign:0` in both, as in s2b, s5b, s36a.
6. **s3, B, was there before, I missed it.** Her finger is one letter behind: at M it is left of the M, at A it is still on the M. | a.js, s3: `xs=[866,938,998]` instead of `[796,858,914]`.

## C, taste, no repair needed
s7: seen from behind the thumbs now point down, it reads as open, asking hands. s8b and s9a: 6.4 s nearly the same picture. s15c: the top of the helmet touches the upper edge in the last pictures. s16b: the radio jumps from 11:04 to ON AIR without a finger. s28: the upper end of the belt lies on her arm. s35a, s35b: crossing sign cut above. s46a: the fingertip points past the hat and the sweater. s23a: phone and corn flakes are not on the table in s19 to s21. s34a: "cars", one is seen.

## Table for check.md
| scene | who or what moves, and why | verdict |
|---|---|---|
| s1a | the phone shakes from the alarm on the table, helmet beside it, last lines are gray bars | ok |
| s1b | Mia talks, people behind her hold phones | ok |
| s2a | three hands lift phones from below, arms at all of them | ok |
| s2b | all stand with phones, only the camera moves, no cut sign | ok |
| s3 | Mia's finger moves under the name, but one letter behind: at A it is still on the M | B |
| s4a | Mia smiles and talks, nobody else moves | ok |
| s4b | Mia from behind at the counter, finger toward the sign, sign whole | ok |
| s4c | your left hand with the star, her hand at your fingers, small movement | ok |
| s5a | rest stop from above, everybody stands, camera moves slowly | ok |
| s5b | heads come up to you, nobody walks | ok |
| s6 | big man holds Mia at the shoulder, both stand, heads whole | ok |
| s7 | you from behind, arms open, star on the left hand | ok |
| s8a | the man's hand lifts his phone, he stands | ok |
| s8b | your finger comes to the keys, his ochre sleeve holds the phone | ok |
| s9a | your finger hangs still over the keys | ok |
| s9b | your hand pulls the lining out of the pocket, but a dark patch lies over sleeve and jacket and vanishes in one picture | A |
| s10 | camera goes down the phone to the last line | ok |
| s11 | REPORTED BY HER MOTHER, camera slowly closer | ok |
| s12a | Mia turns her head, his arm at her | ok |
| s12b | his arm goes to the side, the hand opens | ok |
| s12c | Mia runs to us, arms and legs move, he stays | ok |
| s13a | two people step aside with real steps, you two wait, but the sign is cut through the letters | B |
| s13b | four phones come up on arms, but the sign is cut: LEMONADE, then NADE | B |
| s13c | people stand with phones, camera slowly closer | ok |
| s14a | your hand comes to her belt and closes it | ok |
| s14b | hands on the wheel, star left, 11:00, the car stands, rest stop outside | ok |
| s15a | the rider stands at the table, helmet in her hand | ok |
| s15b | both hands put the helmet on, they stay on it | ok |
| s15c | she sits on the motorbike, hands on the bar, light on, camera closer | ok |
| s16a | road and trees go past, 11:04, star left | ok |
| s16b | the radio in the dashboard goes to ON AIR | ok |
| s17 | your car drives away in its lane and gets smaller | ok |
| s18 | left hand with the star, right hand on the wheel, road goes past, 11:09 | ok |
| s19 | Anna moves her hands, Mia looks, but the sweater hangs over the front edge of the table | B |
| s20 | Anna's finger goes from hat to teddy to sweater, bag stapled | ok |
| s21 | your hands lift the teddy into the backpack, no star yet | ok |
| s22a | Mia's hand brings the star and presses it on your hand | ok |
| s22b | Mia laughs, stars on the refrigerator | ok |
| s23a | nothing moves, dark phone half under the box | ok |
| s23b | Anna looks to the side and blinks | ok |
| s24 | Anna talks in the lit kitchen | ok |
| s25a | Anna closer, listens to you | ok |
| s25b | the car passes the bus stop on the road, the old man on the bench waves after it | ok |
| s26a | the old man waves, his brown bag whole on the bench | ok |
| s26b | hands on the wheel, star left, road goes past, 11:12 | ok |
| s27 | the red light at the radio glows, ON AIR | ok |
| s28 | Mia, hands at her ears, eyes close | ok |
| s29 | your finger comes to the button, the radio goes off with the fingertip on it, 11:14 | ok |
| s30 | Mia in the mirror talks, belt over the chest | ok |
| s31 | your car passes from right to left, wheels on the road | ok |
| s32a | in the mirror a small light, road goes past | ok |
| s32b | the motorbike comes closer in its lane | ok |
| s33a | the car rolls to the crossing, the barrier begins to fall, 11:20 | ok |
| s33b | the barrier comes down in front of your car, the car stands | ok |
| s34a | the blue car stands behind you in the mirror | ok |
| s34b | the train passes behind barrier and signal, 11:20 | ok |
| s34c | from above: the train passes, your car and the blue car stand, signal in front | ok |
| s35a | a woman with a phone between the cars, the train passes behind | ok |
| s35b | she looks up to you, camera closer | ok |
| s36a | two people with raised hands, nobody walks, no cut sign | ok |
| s36b | five people run beside the row of cars, real steps, nobody through a car | ok |
| s37a | three hands hit the glass one after the other, all with sleeves, mouths open | ok |
| s37b | two hands point to the back seat, three mouths shout | ok |
| s38a | two hands on the glass, mouths shout | ok |
| s38b | the train passes, hands on the wheel, 11:21 | ok |
| s39 | Mia's finger moves along the phone at the window, a hand holds it, blurred on purpose | ok |
| s40 | Mia bends down, but the belt does not go over her chest while she sits upright | B |
| s41a | the woman with the helmet at the window, small movement | ok |
| s41b | the black glove pulls the handle twice, the train passes behind | ok |
| s42a | last wagon leaves, the barrier goes up, 11:22 | ok |
| s42b | your car drives over the rails, blue and yellow car stay, no cap on the roof | ok |
| s43 | Mia talks, belt over the chest, trees go past | ok |
| s44a | your car drives away from above in its lane | ok |
| s44b | Mia listens, trees go past | ok |
| s44c | left hand with the star, right hand on the wheel, 11:23 | ok |
| s45a | you and Mia stand at the car, back door open | ok |
| s45b | your two hands feel along the seat, star left | ok |
| s46a | your finger goes from hat to teddy to sweater, all lie on the seat, bag stapled | ok |
| s46b | your hands put the sweater into the backpack, star left | ok |
| s47a | trunk with suitcase, pillow, blanket, camera slowly closer | ok |
| s47b | your right hand comes to the pillow | ok |
| s48 | Mia in the open door talks, both hands on the backpack | ok |
| s49 | over your shoulder, Mia sits there with both hands on the backpack | ok |
| s50 | Mia talks, both hands on the backpack | ok |
| s51a | your finger comes to the radio, but it switches on while the fingertip is past the button | B |
| s51b | MUSIC, small notes go up from the radio | ok |
| s51c | far away on the road the motorbike comes closer | ok |
| s52 | road goes past, hill with the house, 11:55, star left | ok |
| s53a | two police cars and the white car stand, lights blink, tree behind the white car | ok |
| s53b | the police cars closer, lights blink | ok |

**Score for the pictures: 8.5 out of 10** (first look 6, second look 8).
**Verdict: pass as soon as the 7 shots are repaired.** Then only these 7 again, and the guard in full.
