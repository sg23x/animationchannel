# Step 0b: title and thumbnail, both together, before the story (15 min)
**In:** his pick, `wave.json`. **Out:** `titles.md`, `thumb_prompt.md`, `team.md` (`## title`), later his `thumb.png`. **Then he says yes to both.**
Title and picture are one idea. The film must deliver them. The title may say how the story starts, never what it reveals.

## The title
**The title of the base film with ONE word changed.** The pattern of the wave word for word with our blank. Capitals, dots and numbers exactly as the wave writes them (the person, the thing, YEARS, YOU). At most 100 characters, the point stands in the first 50: a phone shows no more. No swearing, nothing misleading. Write two more in the same pattern as second and third choice.
Test with fresh readers (English as a second language, 13 and 24 years old): title alone first, then with the picture. "What do you think happens in it?" A title that is understood only with the picture is too hard.
**Every word of the title is school English that a child in India or Brazil knows** (owner, 28 December 2026, 7:14 pm: "can we use a simpler word than attic? you know for the global audience"). A hard word in the base film is swapped for an easy one, that does not count as our one change ("attic": unknown in Brazil, half known in India, 5.5 to 6.5; "your room": 8.5 from both).

## The prompt for the thumbnail
**He makes the picture in his ChatGPT, always with our prompt, always in the same form** ("Same style, same everything because whatever you did i really loved the thumbnail"). We draw none and buy none.
1. **Find the picture (5 min):** look at the thumbnail of the base film first (`vidiq_get_images`, free). Keep what makes people click (who is big, what he does, the number, the scared grown-up), with our figures, our changed word and in the style of the form. Five versions in one line each, take the best. What wins:
   - **Danger gives everything, "you" give nothing.** The monster at full force, the child bored, one ordinary thing stops it.
   - **An extreme difference in size** between two things that touch, in the middle, at the brightest point.
   - **One word that asks the question the title answers** ("HOW?!"). Never a word that needs the title, never a repeat of it.
   - **Two big faces with opposite feelings,** a third face small between them, whole face: somebody who knows (finger on the lips) or somebody who cannot believe it.
   - **Two worlds of color:** your side warm yellow and orange, the danger violet and electric blue, a flash between them.
   - Its idea, never its drawing: our kid, our place, our things. It need not be in the script: then the film gets that moment in its first 30 seconds.
2. **Fill the form** `.claude/skills/titles-thumbnails/prompt_template.md`: copy the block, fill every `[blank]`, change no other word. About 880 words, one copy block, no picture from the film attached (the channel picture: point 3). New in every film: the danger, the ordinary thing that stops it, the place, the third figure, the word. **No secret in the story?** The part "BACKGROUND, BETWEEN THEM: THE SECRET" may have its own lines then: a small third figure who cannot believe what he sees, or only the place. Every other part stays word for word. Never twice within 10 films. Example: `videos/008-title-wave/thumb_prompt.md` and the `thumb.png` it gave.
   **"You" are the boy of the channel picture** (`channels/last-to-know/brand/BRAND.md`, `icon.png`; owner, 29 December 2026: "so that new video follow the design pattern"). Under LEFT THIRD always: big round head, big frizzy brown hair that stands in all directions, a few freckles, green hoodie with a white zipper and two white strings (in a whole figure blue jeans and red shoes). Age and face follow the story, hair and colors never. No arrow. One word, huge, yellow, thick black edge. The bottom right corner stays empty (length of the film).
3. Under the block three short sentences with which he can correct the result ("Same picture, make … bigger"). **And one line for him above the block, outside of it, as an offer:** attach the channel picture (`brand/icon.png`, send it to him as a file) and write first "Use the same boy and the same drawing style as in the attached picture." That kept the boy the same in the profile picture and the banner (29 December 2026). The block itself stays as the form says.
4. `python3 library/tools/thumb_prompt.py VIDEO` until it says the prompt has the form he loves.
5. **Three judges** (`checker`), each alone, see the idea in one sentence and a rough sketch between the three biggest pictures of the wave: which one do you click first, what happens in ours, 0 to 10 for the pair. Under 9: picture or title new, at most 4 rounds. `team.md`, `## title`.
6. **He gets title and prompt in one message.** `step.py VIDEO yes title "his words"`. The story may start with the prompt, the upload needs the picture.
7. **When his picture comes:** cut to 1280x720, under 2 MB, save as `thumb.png` in the folder of the film. Look at it 160 pixels wide with the length in the corner: every word right, hands right, no known character, clearly drawn (else "AI use: No" is not true). Tell him in two lines whether it is ready.

**Never:** gore, weapons pointed at the viewer, faces of real people, "18+", fake play buttons, another channel's picture redrawn, a photo look.
**Only if he asks:** a picture from the film attached (he can attach only ONE picture to ChatGPT; ChatGPT also writes the words, never our font). How: `history/skills/titles-thumbnails.md`.
**At the end (step 8)** one look: does the film show what the picture promises in its first 30 seconds?
