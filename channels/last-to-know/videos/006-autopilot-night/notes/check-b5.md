# Picture check B, fifth look: s58a, s74, s81a, s82b, s83a, s83b, 27 December 2026
Seen in this look: `/tmp/sheets4`, every picture of these six shots, then larger stills of all six, s58a and s81a as strips of eight. Because the stripe on the white car moved, also s53a and s53b on the sheet: nothing wrong there. s25b belongs to the other checker.
Nobody changed a scene file while I looked (last change 20:44:29). The pass in `guard.json` is from 20:44:43, newer than the files.

**No A, 2 B, 4 ok.** Both B come from my own numbers of the fourth look, which I had not tried: the stripe moved down onto the word, and the star moved onto the cuff.

This time I tried the repairs, in a copy outside the project (deleted again): both pictures are right there, and the guard says 0 faults in 170 scenes. The project itself is unchanged, so after the repair the guard must run there too.

## Not ok
| shot | how bad | repair, tried |
|---|---|---|
| s83a | B | `R.card(.05,.47,.95,…'AMBULANCE'…)` instead of `.62`: the word stands free below the stripe |
| s74 | B | thumbs `at(c,960+m*196+j,624,…)` instead of `m*188` and `606`; star `star(c,1181+j,562,20)` instead of `1200, 586, 26` |

## Movement
| scene | what was seen in this look | verdict |
|---|---|---|
| s58a | you walk the gate shut, left hand at the top bar, the right arm stays beside your body in every step | ok |
| s74 | MIA, 6, NOT THE PILL can be read; the right thumb still covers the foot of the last L, the star lies half on the cuff | B |
| s81a | you push the gate open, left hand at the top bar, the right arm stays beside your body, no arm across the back any more | ok |
| s82b | the two police cars roll apart onto the grass, the white car behind the right one | ok |
| s83a | the white car, the red block on the hood is gone; but the red stripe now runs through the upper part of AMBULANCE, red on red, the tops of the letters are lost | B |
| s83b | open doors, a bed, nothing red in the doorway | ok |

**Score for the pictures of my half: 8 of 10.** With these two repaired: 9.
