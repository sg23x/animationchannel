# Faults that came back again and again (read before drawing and before checking)
Found in videos 2 to 8 by checkers, viewers and him. **The guard sees almost none of them.** (H) = he found it himself.

## Hands, arms, bodies
- An arm comes from a shoulder or from the edge of the picture. No hand without an arm, no sleeve that ends in the open, no third hand, no hand painted on somebody's own back.
- Left and right hand stay the same person's left and right from one picture to the next. A hand that lies on the table does not vanish one frame later.
- An elbow never flips, a jaw never comes from behind the head, a hat never lifts alone.
- **A thing is moved by a hand from the first frame,** and the hand is there one moment before and after. A knock, a pull, a push is seen: the hand goes back, hits on the word, small lines at the hit.
- **A thing in a hand never lies in front of somebody else's face or goes through him** (the test of this handbook: a cake went through your head). The guard sees the head at the same depth, the rest only you see.
- **No hand that looks rude.** A thumb or finger straight up in the middle of a fist was read as an insult (found in the test of this handbook; both hands are redrawn since then: the thumb at the edge, the curled fingers seen). Point TO the thing: the angle of the hand goes there, or show it with an open hand. Look at every hand large.
- An open hand in the air is a wave. A fist that stays in the air is no knock.
- A body is never cut off in the open (H, video 2 at 5:42). Nobody without a head. Who sits, sits on something; who kneels is seen as kneeling.
- Running is a running pose with the legs in the picture, never a figure that grows or a flat side view.
- Tears are small drops, no bars over the eyes. No white eyes without pupils.

## From one picture to the next
- **The same people and things are still there, in the same place, with the same things in their hands** (15 close pictures of video 8 had lost Grandpa or the hourglass at the table). Same clothes, same light, same open door, same side of the lock.
- Two pictures in a row from the same place, only a bit different: the figure jumps. Make the second one at least 1.25 times closer, or from another side.
- What was cleared, broken or opened stays so. Keep such states in one place in the kit, by the number of the line.
- What the next picture shows is already there in this one (H, video 2 at 8:39: the back of the page was empty). To keep a secret, hide it with light, a hand or the edge, never by leaving it out.
- Nobody and nothing fades in out of nothing. A thing is there from the first frame, dim, and the light brings it out. No people with see-through heads.
- Who comes in comes from outside the picture or through a door.
- A picture made of two halves: no leftover of the first one flashes for a quarter of a second.

## What is seen and what is said
- **What the voice names is in the picture on that word,** whole, bright, not under the lower edge. What the words reveal at the end is not there before.
- While somebody talks the picture shows him, or the thing the voice comes out of. Never another face.
- Who talks to whom faces him.
- A look ahead is explained by the voice in the same moment (H, video 3 at 0:02: "why that fire?").
- The picture may not say something else than the words (H, video 3 at 1:46: "you say there's more, but in graphics it is clearly this much only").
- The one thing that proves the story is seen three times before it matters, and is drawn from the side where everybody recognizes it, a third of the picture wide.
- Words on things: read every letter. No letter behind a head, no half word, nothing readable too early.
- A name on the screen never lies over a face or a hand.

## Things and places
- Never an empty background (H: "very very plane and basic"), close pictures included.
- Behind an open door there is a floor. A clock or a sign hangs on a wall. Flags and lamps cover no sign.
- Cloth is soft, not a box. Red paper bits look like blood: never red.
- Things on a table: none stands in another, all stand on it.
- A door is first clearly open, then moves, then is shut with a hit. A lock turns because a hand turns a key.
- No cut through floors or walls, no flat stairs from the side (H).
- Never the same place three times in a row without a new angle.
- Everything that ends at the lower edge of the wide picture ends in the air in the tall one: draw sleeves and bodies longer.

## Hands and things (two fresh checkers, `ltk-009`, 29 December 2026: 18 MUST that the guard cannot see)
- A big sleeve that ends in the open air: the `S.glow` box must reach past the picture.
- A fist beside the thing it "holds": `GRIP` puts the fingers on it. The thing in an item just before the hand, never in `S.over` (then it lies over the fingers).
- A key, an oar, a lid that moves before or without the hand. The hand and the thing get their place from the same number.
- A heap that falls from the sky through a man: it grows from the floor.
- Things that circle around a still hand: the hand sets them down, one after the other.
- A suitcase shut in one picture, open before and after. A window with summer in it while it snows (`kitchen` option `win`). A neighbor in class who is another child in the next picture. A water line that jumps at a cut (`layer` in `lit/light.js` melts one place into the other).
- Somebody who sits without legs: `dangle:1` for legs that hang down.
- A thumb that stands up in the middle of a fist: `part:'fingers'` behind the card, `part:'thumb'` in front.

## Movement and light
- Shaking is the camera (`S.shake`), never a thing.
- A camera that moves slowly over people who stand there is a slideshow (H: "The videography is poor"). The people act (page 08, "Acting"), or they hold still on purpose and the camera is locked. In `ltk-009` the camera moved in 187 of 187 pictures and in most of them nobody did.
- "Both bend over the suitcase", and only their eyes go down: `acts.py` warns.
- A lamp goes off at most twice. Never more than three flashes a second.
- `c.filter` over a whole place makes one picture take seconds: blur once, or use `S.set` which does it.

## Words, faces and pictures
- A mouth that flaps while the narrator talks; words that name an action nobody does; a wet sleeve that is dry with drops beside it (H, 29 December 2026: page 08, `acts.py`).

## Sound and cutting
- A voice that cracks into a squeak in the middle of a word: `crack.py`.
- Sounds nobody needs, and a voice pieced together from several recordings (H, 29 December 2026: pages 07 and 10).
- The word times of a recording come up to 0.25 s late: cut only in real silence. `split_voice.py`, `cut.py` and `short.py` do it.
- Never longer than 2 seconds without any sound, never a sound that belongs to the next picture.
- A joke in the picture after its word is dead.

## Working
- A comment (`//`) behind code in one line switches the rest of the line off.
- A broken part file: the pictures of the whole file are missing. Look for `ERR` in the output of the sheet.
- After leaving out lines read the rest in one go: "They go to the government again" made no sense without the first time.
- Numbers and green checks are not eyes: every film was "clean" once before a fresh viewer found ten faults.
