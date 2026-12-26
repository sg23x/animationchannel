# Video 1: titles and thumbnails

**Picked: pair 1.** "Your DNA test says your father is a missing mob boss" + "HE'S DOWNSTAIRS".

All three layouts were blocked in with the channel's own figures at 1280x720 and looked at again at 160x90. All numbers below are pixels in the 1280x720 frame, measured from the top left.

## Rules for all three
- Font: League Gothic (`library/fonts/`), capitals. Hard drop shadow #0A0F22, 6 px right and 6 px down, no blur, no outline, no glow.
- Time label: the box x 1060-1280, y 610-720 holds only flat, dark, unimportant surface. No text, face, hand or plate.
- Look: flat colors, hard edges, three tones per surface, print texture on top. The texture must not dull the letters.
- No knife, fork, spatula or gun. No red syrup, it reads as blood. No readable newspaper words.
- Never show: the family tree, the gray gloves, the silver brooch, the phone messages, Dad with the DNA box. Each one gives away part of the ending.
- Export `thumb.png`, 1280x720, under 2 MB.

---

## Pair 1 (picked)
**Title:** Your DNA test says your father is a missing mob boss (52 characters)
**Picture:** One face, cut in two by a hard shadow. The lit half is Dad in his baseball cap with a plate of pancakes. The dark half is the mob boss in his 1998 hat and suit.
**Words:** HE'S DOWNSTAIRS
**Why someone clicks:** The title says missing. The picture says he is in the house, and he made you dinner.

### Drawing brief
- **Camera:** eye level, waist up, three-quarter view, facing screen left, both eyes on the viewer.
- **Big:** the head, from hat top y 40 to chin y 534. Cap peak reaches x 727 on the left, hat brim x 1143 on the right. Eyes at y 300.
- **The cut:** the shadow edge runs (932,0) (928,180) (940,310) (932,410) (950,720). Razor sharp, no blur, no torn paper, no white line. It is a shadow, so it is one man, not two photos.
- **Lit half (left of the cut):** Dan today. Blue cap #2F5D9E, light #4F83C8, dark #1C3B6B, white baseball badge. Skin #F0B07C, light #FFDCA8, shadow #B4664A. Gray moustache, stubble, wrinkles. Red plaid #C94A3A / #8E2A2C / #F0BC62. Closed, warm half smile. Not laughing.
- **Dark half (right of the cut):** Victor, 1998. Hat #33333B with a dark red band, pinstripe suit #3A3A44, straight mouth, no moustache. The whole half is covered with #101846 at 50%. His eye stays visible, white no brighter than #8E93B8.
- **Pancakes:** plate x 600-980, y 654-702, in cream #FFF1D0, shadow #CDB48C. Four pancakes #C9793A, tops #FFD27C, outline #4A2012, butter #FFE27A, stack top y 534. His right hand holds the left rim of the plate, cuff buttoned to the hand. No tattoo visible.
- **Background:** left of the head a dark stairwell wall #0D1730. Bottom left, under the text, four or five stair treads seen from above, #17264A on #0D1730, y 560-720, ending before x 590. Right of the head a plain wall in deep red #A8342C from x 880 at the top to x 950 at the bottom. The red is what makes the dark hat readable.
- **Light:** one warm lamp, out of frame, upper left, about 35 degrees above his eyes. Nothing lights the right half.
- **Text:** two lines, left aligned at x 48. "HE'S" 176 px, #FFF1D0, baseline y 246. "DOWNSTAIRS" 176 px, #FFC95C, baseline y 412, right edge x 669. Capitals are 132 px tall, about 16 px at 160 wide. Keep at least 50 px between the last S and the cap.
- **Time label:** only the dark suit shoulder lies there.
- **Start from:** `dadFront(c,{smile:.35,look:-.1,p:BEAM})` at (950,540) scale 1.06, `victor(c)` at (946,540) scale 1.06, both clipped at the cut, `pancake()` four times.
- **Fix by hand:** cap peak and hat brim must meet at the cut without a step. Eyes, nose and mouth lines must run across the cut. The plate needs its hand.
- **Shrink test:** at 160 px you must see blue cap, black hat, yellow word, pancakes. If the hat melts into the wall, lighten the wall, not the hat.

---

## Pair 2
**Title:** Your DNA test matched a mob boss missing since 1998 (51 characters)
**Picture:** You hold an old newspaper photo of the mob boss in front of Dad's face. It fits his body exactly. His apron says "#1 DAD".
**Words:** #1 DAD (on the apron, no other text)
**Why someone clicks:** A gangster's face on a dad's body is wrong at first sight, and a little funny.

### Drawing brief
- **Camera:** your eyes, straight on, about one meter away. Dad fills the width, waist up.
- **Big:** the photo, 392 x 480, centered at (640,262), tilted 2 degrees left. It covers his whole head, cap included.
- **Photo:** paper #DCD2BE, picture ground #8F8775, Victor in gray tones, black hat, eyes at about y 230. Two gray bars #8A8170 below stand for a caption, not readable.
- **Your hand:** from the bottom left, plain mustard hoodie sleeve #D9962E / #9A5E1E, fingers on the photo's left edge near (440,436). It must not cover his chin.
- **Dad:** red plaid #C94A3A / #8E2A2C / #F0BC62, cream apron #F6E8C8, shadow side #D3BD93, tea towel on the shoulder at the right.
- **Background:** left navy #0D1730 and #17264A, right a lit kitchen wall #CE5E38 with one hard diagonal edge from (820,0) to (980,720).
- **Light:** one warm lamp from the upper left. The photo throws a hard shadow, 10 px, on his chest.
- **Text:** "#1 DAD" printed on the apron, 190 px, #C4402F, centered at x 640, baseline y 705, about 400 px wide.
- **Time label:** only his plaid elbow and wall. The apron ends at x 850.
- **Start from:** `dadFront`, `victor`, `fist`, the apron lettering redrawn larger.

---

## Pair 3
**Title:** Your DNA test says the man who raised you is a mobster (54 characters)
**Picture:** Dad's hand round his coffee mug, the cuff pushed back, a small black crow on the wrist.
**Words:** OLD MISTAKE
**Why someone clicks:** You want to know what the mark means and who is making the excuse.

### Drawing brief
- **Camera:** close-up from the other side of the table, level with the hand.
- **Big:** the right hand and wrist, from the left edge to the cuff at x 1000, y 280-700. The crow is the center, about (740,485), 300 px wide, #26344C on skin #F0B07C.
- **Left:** cream mug #F3E7CC, cut by the frame. **Right:** red plaid cuff #C94A3A with one cream button.
- **Background:** empty navy wall #0D1730, dark red table #3A1426 from y 560 left to y 470 right. No face.
- **Light:** one warm lamp from the upper left, light #FFDCA8, shadow #B4664A, hard shadow line along the wrist.
- **Text:** one line. "OLD" x 56, #FFF1D0, "MISTAKE" x 290 to 743, #FFC95C, both 190 px, baseline y 196. At least 50 px of clear navy above the hand.
- **Time label:** only plaid sleeve and table.
- **Start from:** `mugHand(c,{cuff:1,p:BEAM,steam:0})` at (-650,-90) scale 1.16.

---

## Ranking
1. **Pair 1.** Title and picture each hold half of the shock, "missing" against "downstairs", and the video's first two lines say exactly the same, so the click is kept in five seconds.
2. **Pair 2.** The strongest single image and the most original, but it raises no danger, and the title never says he is your father.
3. **Pair 3.** Clean and easy to read, but it shows the crow, which is the cliffhanger of Shorts part 1, and the test names a stranger, not "the man who raised you".

**Why "mob boss" and not "mobster":** the first line of the video and the 1998 newspaper both say "mob boss". "Missing" is what makes the thumbnail text hit.
**If the first 48 hours are weak:** change the thumbnail to pair 2 and keep the title. It still fits.

---

## YouTube description
Your DNA test was a joke birthday present. It came back with a mob boss who has been missing since 1998.
The man who raised you is downstairs, making pancakes. You have never once seen his right wrist.
Then a number you don't know texts you: "You should not have taken that test."

What would you do: go down to dinner, or call the police?

New stories every week.

## Search tags (12)
dna test story, dna test results, dna test father, animated thriller, animated story, animated mystery, mob boss story, mafia story, family secrets, suspense story, plot twist story, last to know stories

Written from the story. Search volume was not checked.

## Shorts and Reels series
**Your DNA test says your father is a mob boss (Part 1 of 3)** (58 characters)
Parts 2 and 3 use the same title with the number changed. "Missing" is left out so the part number still fits.
