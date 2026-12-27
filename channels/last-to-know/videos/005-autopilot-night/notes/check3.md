# Check 3: the 32 repaired shots, 27 December 2026
Looked at: 6 moments of every shot, 50 bigger stills, s26a picture by picture around the stop, the counting hands and s101c in fine steps. Stills only, not the running film.

**Result: 1 A left (s26a, made by the repair). No B. 7 C.**

## Movement
| scene | who or what moves, and why | verdict |
|---|---|---|
| s23b | thumb touches finger one, two, three and starts for the fourth; it always comes back between two fingers, no jump | ok |
| s26a | The old fault is gone: back to us, his hand is on the handle and the door goes with the hand. NEW: when he stops walking, he FACES US for 3 pictures (1.58 to 1.71 s), then shows his back again. A flash. Cause: `goer` drops the back view as soon as the walk is over (after 1.59 s), the picture with `back:1` only starts at 1.72 s. Repair: in scenes/a.js line 50 `goer(R,'gus',[4.9,4.95],[6.0,3.55],l,{key:0}` becomes `{key:0,back:1}`. Then look at pictures 36 to 42 of this shot | FAULT A |
| s26b | door falls shut behind him, right after s26a | ok |
| s27a | Gus runs on the open path, whole from the first picture, nothing of him behind the wall | ok |
| s34b | left foot goes back out of the picture, then the right one; shoes and legs whole, shadow goes with them | ok |
| s37a | four fingers and thumb hold the radio, the sleeve comes from his shoulder | ok |
| s53 | whole arm from the shoulder over the elbow to the open hand, goes up behind the bar, never through it | ok |
| s65a | whole hand, one finger points up at the tree, hand runs out of the picture below | ok |
| s66a | Ruth comes along the hedge to the cart and is still before it at the end | ok |
| s66b | goes on in the same direction, passes between hedge and cart, comes out on the other side | ok |
| s71 | his hand goes round your wrist at the left, his face and beard free at the right | ok |
| s73b | thumb touches one, two, starts for three, goes back and stays still | ok |
| s82b | umbrella far left of his head, face free | ok |
| s86 | Gus faces you, your fists are on the bars. A bar runs close to his left eye | FAULT C |
| s88b | paw prints come out of the shadow, wet spot beside them, still | ok |
| s89 | both fists round the two bars, face free between them. The right fist shows no sleeve | FAULT C |
| s97c | thumb touches one, two, three and stops before the fourth | ok |
| s98a | three fingers up, thumb over the little one, sleeve joined to the hand | ok |
| s101c | small ears at the back of the head, tail with a tuft, she puts one front paw forward. Better, but long snout and round back still look a little like a bear | FAULT C |
| s102 | lioness in front of the cart, looks to the right, still. Feet are cut by the lower edge | FAULT C |
| s104 | from above: Ruth, you at the door, lioness clear of both and of the cart, all still | ok |
| s105 | whole hand round the pipe, sleeve joined | ok |
| s106a | same hold of the pipe as in s105, no loose stick any more | ok |
| s111a | no ovals any more, mouth shut, eyes on you | ok |
| s112a | far front leg lifts, goes forward and is set down, feet in the picture | ok |
| s113a | Gus bent down, hand on the mane, legs behind Sultan. A corner of the shirt sticks out under him | FAULT C |
| s113c | paw sinks into the straw and stands, no spikes any more | ok |
| s113d | still bent, the eyes go up | ok |
| s113e | shadow of a lion with mane and muzzle grows on the wall. In the first third the snout is a spike; Gus is upright at once after s113d | FAULT C |
| s114a | sits, sinks down from about 0.8 to 1.4 s, lies. She is down before the narrator says "she lies down, too" (SHE at 2.2 s, LIES at 2.4 s). Repair, one number pair: scenes/b.js line 131 `E(l,.5,1.5)` becomes `E(l,2.3,3.2)` | FAULT C |
| s114b | bun in the picture, pipe at her lips, both hands on it | ok |

Other shots that use the same walk (s27a, s37b, s38, s39a, s66a, s66b, s92a, s116c): by their distance and speed the walk is longer than the shot, so the flash of s26a cannot come there.

## Score
8 of 10 for the pictures of the whole film; it counts as soon as s26a is repaired. The 7 C can stay. The rest of the film was only seen on the sheets (two pictures a shot).
