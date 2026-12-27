# Picture check B, sheets 13 to 24 (s53a to s96e and the closing frame), 27 December 2026
Seen: every sheet (drawn 19:38), then about 120 larger stills of the shots with hands, people or movement (19:40 to 19:45). `b.js`, `a.js`, `world6.js` were changed at 19:44, while I looked. Looked at again after that: s53a, s53b, s57b, s58a, s59a, s59b, s60, s61, s69, s70a, s71a, s71c, s77, s79a, s79b, s81a, s82b, s83a, s83b, s96d, s96e, and at 19:46 s64, s65a, s66a, s68b, s70d, s74, s80, s82a, s96a. Repaired by then: the fence beside the gate, the white car whole and with windows, s80 with jacket and Mia. All faults below were still there in those shots; the other shots I saw only before 19:44.
Guard: 0 faults, run at 19:42 and 19:43. **It rewrote `guard.json`. That pass is older than the change of 19:44, so it must run again.** The guard sees none of the faults below.
The repairs are proposals from the code and the pictures. I tried none of them.

## A, must be repaired
| shot | what is wrong | smallest repair |
|---|---|---|
| s57b | The rider has four legs: one bent on the bike, two more standing straight down on the asphalt while she races past. The back wheel is cut off flat on its left side | Switch the standing legs off, make the clip box wider on the left |
| s58a, s81a | "You" has both fists on his own back, at the hips. No hand is on the gate, yet the gate moves with him | `behind:1` for both hands, and one arm that ends on the end post of the gate from the first to the last picture |
| s59a | The motorbike slides 2.5 m to the right, standing upright and facing us the whole time. That is a glide | x stays 2.9 from the start, only z changes: she comes straight at us and stops beside the post |
| s64, s82a | The hands sit the wrong way round on the arms: the cuff is at the finger tips, the fingers point back down the sleeve. In s82a the horn hand, too. The star lies on the fingers, in s81b one cut earlier on the back of the hand | The hand angle of the normal wheel (`wheel` in `world6.js`), star on the back of the hand |
| s65a | At 19:46 there is a hand (before it was a stump), but it is a fist folded back over the arm, finger tips toward the watch, and it has no star. The other end of the arm lies on top of the sleeve, not in it | Turn the hand so that the fingers point away from the watch, put the gold star on its back, arm into the sleeve |
| s66a | No star on the left hand. Both hands lie on each other as one lump over the staple, one does not see that anything is torn | Star on the left hand, hands 120 px further apart, the staple and the tear between them |
| s67b, s68b, s70a, s70b | Two right hands. In s68b the palm with the pill and the hand with the bottle both come from the lower right | Mirror `palm` (`m:-1`) in all four shots: the pill lies in the left hand, its arm comes from the lower left. In s70b Mia's hand then comes from the other side |
| s69 to s70a | She runs to z -10 and starts again at z -14 one cut later: 4 m back. She is also far too near: about 14 m away, but she arrives only in s72a, 14 s after s69 begins (254.9 to 269.4 s). Everybody asks why she does not stop him | Both shots much further away (small red figure deep on the road), s70a starts where s69 ends |
| s70d | Mia's hand lies above its sleeve, with a blunt round wrist, not joined. Thumb and fingers show the palm, so the star is on the palm. In s96a it is on the back | Turn the sleeve so that the wrist comes out of it, put the thumb on the other side |
| s71a, s71b, s71c | Eight fingers on the bottle, no hands, a gap to the sleeves (in s71c grass is seen between them). The star hangs on the dress beside the cuff. In s71c there is no star | Whole hands that touch the cuffs, the star on the back of her left hand in all three |
| s74 | "MIA, 6" is cut in half by the upper edge. The car behind the phone is empty: no Mia, no woman, only fingers | Phone smaller and lower (about .95), header whole, Mia and the woman from s77 behind it |
| s77, s78a, s78b | The arm round Mia is a red roll lying across both, with a cut end over the woman's own sleeve. It comes from no shoulder. Her head is cut off, in s78b right through the eyes | The arm goes behind Mia, only the hand lies on her upper arm. The woman lower in s77 and s78a. s78b on Mia alone, or the whole face |
| s96a | Mia's arm comes from the front, from the lower edge, and the hand is bent back over it. It is not her arm | The sleeve comes from her shoulder over the blanket, the hand lies flat at its end, star on it |
| s96d | Walter does not sit. He stands straight in the middle of the bench, the coat goes down to the ground, the bag hangs beside his hands | A sitting pose (`near` about .75), knees, the bag on them |
| s96e | Last picture of the film: the hands slide together into one lump and cover the staple. Nothing is opened. His own bench stands in front of him | Hands stop left and right of the staple, one finger under it, the paper gives way a little. No bench |

## B, should be repaired
| shot | what is wrong | smallest repair |
|---|---|---|
| s54a | The shoe is a brown oval without laces, the leg is as dark as the car. Read as a loaf | Laces, lighter trouser leg |
| s55a, s94, s95a | The raised open hand looks like a palm and like "stop". The star seems to be on the inside. In s94 a finger tip touches the upper edge | Nails and knuckles, fingers a little bent, 40 px lower |
| s55b, s56a, s61, then s63 | The backpack is beside her in s40, s43 and s63, but gone in s55b, s56a and s61. The belt begins in the middle of the seat with a round end | Backpack in all, belt up to the edge of the seat |
| s59b | The helmet is cut off by the frame of the mirror | Camera a little higher |
| s61 | The hand lies on her chin, the red mouth is open to see. The gesture is the clue | Hand 60 px higher |
| s66c | The sheet of stars stands on its edge by itself | A hand at the edge, or lying flat |
| s67a | A big tree grows in the middle of the road behind her (tree at 0, -15). Her arm hangs out sideways, one does not see that she asks for something. She is darker than in s65b | Take the tree out, both hands in front with the palms up, light as in s65b |
| s68b, s71a to c, s72b | The lid is on after the pill was taken out, and on in Mia's hands. In s72b the bottle is suddenly open | Without the lid from s68b on |
| s70b | The pill keeps its shadow while it is in the air, and a dark spot stays on the empty palm | Shadow off as soon as she takes it |
| s72a, s73a, s77, s78, s80, s96b | Very small pupils in huge white eyes. It looks funny in the most serious minute | `fear` at most .5 |
| s75b | The hands on the glass and the brown sleeves do not touch, there is no wrist | Sleeve 40 px higher. The same in s37a |
| s79a, s79b | "Your own chain": no chain on the gate, only a gray dot, no slanting bar as in s58a. The motorbike is not there, in s81a it is | Chain, slanting bar and the motorbike behind the right post in both |
| s83a to s84 | The side of the white car is empty, then the whole picture is AMBULANCE | The word on the car in s83a |
| s88, s89a, s89c, s90a, s92a, s93b, s96b | Seven times nearly the same Anna from the front. From s88 to s89a the picture only jumps a little | s88 and s89a as one shot, one of the others from the side or on the closed door. s96b in Mia's room, not in the corridor |
| s93a | They talk, but she looks at us and he looks at the back wall | Turn both to each other |
| s96c | The crowd of the rest stop, the same people and cars as in s76b and s92b, hours later | Corridor or street behind the phones |

## C, taste
s57a, s64, s79a: the mirror shows an asphalt road without trees in the middle of the forest. s60: one does not see "no, no, no", the head hardly moves. s72b: the name tag of the woman stays 1.7 s over a silent picture. s82b: the right police car stops right in front of the white car. s87: his head covers a part of Anna. s91: he stands in front of an empty corner. s92b: the third phone is still coming up in the first picture. s95b: 3.4 s of a bare square, a shadow walking past would help. Part A: the radio says 11:14 in s51a, but the second alarm (s35a) comes at 11:20 in the story, and s52 is already 11:55.

## Every shot
s53a | two police cars across the road, the white car (whole since 19:44) | ok
s53b | the same, closer, blue lights | ok
s54a | shoe on the brake | B
s54b | wheel, hill, blue lights, 11:56, star left | ok
s55a | open hand with the star before the windshield | B
s55b | Mia with the teddy in the mirror | B
s56a | Mia, closer | B
s56b | the hands do not move, 11:57 | ok
s57a | the wheel turns right, the forest road comes to the middle | ok
s57b | the motorbike races past | A
s58a | he pulls the gate shut | A
s58b | right hand, chain onto the hook | ok
s59a | mirror: the motorbike comes to the gate | A
s59b | mirror: the child's seat, the woman behind the gate | B
s60 | she puts the hand on her mouth | ok
s61 | Mia lifts her hand | B
s62a | empty forest road | ok
s62b | the car stands on the forest road | ok
s63 | Mia smiles, backpack beside her | B
s64 | the hands leave the wheel, 11:59 | A
s65a | watch 12:00 | A
s65b | Mia laughs | ok
s66a | the paper bag | A
s66b | right hand lifts the bottle, torn bag beside it | ok
s66c | sheet of stars | B
s67a | Mia holds out her hand | B
s67b | yellow pill in the palm | A
s68a | Mia, puzzled | ok
s68b | the bottle turns, W | A
s69 | the woman runs, one arm up | A
s70a | she runs, the hand with the pill | A
s70b | Mia takes the pill | A
s70c | Mia drinks | ok
s70d | the star onto her own hand | A
s71a | Mia reads | A
s71b | Mia looks up | A
s71c | WALTER | A
s72a | the woman, out of breath | B
s72b | open bottle in your right hand | B
s73a | she shouts | B
s73b | the car races along the forest road | ok
s74 | NOT THE PILL | A
s75a | Anna at the microphone | ok
s75b | hands on the glass | B
s76a | the hand on the mouth, once more | ok
s76b | three phones come up, NOT THE PILL | ok
s77 | Mia leans on the woman | A
s78a | the woman shouts | A
s78b | Mia's eyes close | A
s79a | the gate comes closer, 12:09 | B
s79b | the hand slips off the hook three times | B
s80 | the woman in the car window, Mia asleep beside her (jacket and Mia since 19:44, before a head without a body) | B, eyes
s81a | he pushes the gate open | A
s81b | wheel, hill, 12:12, star left | ok
s82a | the hand on the horn | A
s82b | the police cars roll apart | ok
s83a | the white car (windows since 19:44) | B
s83b | open doors, a bed | ok
s84 | AMBULANCE, whole | B, see s83a
s85a | Mia's tired eyes before the letters | ok
s85b | the letters go soft, black | ok
s86 | black, then the corridor, Anna at the door | ok
s87 | over your shoulder, Anna | ok
s88 | Anna | B
s89a | Anna | B
s89b | two bags change places, one passes in front of the other | ok
s89c | Anna looks away | B
s90a | Anna | B
s90b | the phone beside the corn flakes lights up | ok
s91 | you from behind | ok
s92a | Anna | B
s92b | three phones, STOLEN | ok
s93a | both in the corridor | B
s93b | Anna | B
s94 | the hand with the star | B
s95a | Anna takes the hand | B
s95b | the light behind the small window goes on | ok
s96a | Mia in bed | A
s96b | Anna, frightened | B
s96c | three phones, WALTER, 81 | B
s96d | Walter at the lake | A
s96e | his hands on the bag | A
close | the last picture goes dark, @LASTTOKNOWSTORIES, SUBSCRIBE FOR MORE, 2.4 s, whole | ok

**Score for the pictures: 5 of 10.** Places, light, words and faces of Mia are good. The turning point (s64 to s71c) and the last two pictures fail on hands and arms. With the A list repaired: 8.
