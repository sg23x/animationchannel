# Thumbnail of video 2 with ChatGPT
The owner makes this thumbnail himself in ChatGPT (24 December 2026). He uploads four pictures from the film (no subtitles, cut to 1920x804): 1 red phone (0:02.9), 2 guard at the desk (0:13.0), 3 Ray (2:11.6), 4 word on the glass (2:25.1). Never use: jacket pocket, key card, floor 4, the policeman.

## CHOSEN: one picture only, "2 guard at the desk.jpg", words HE'S OUTSIDE
He can upload only one picture to ChatGPT, so everything else is described in words.

Create a YouTube thumbnail for an animated thriller. Landscape, 16:9.

Use my picture as the exact reference for the style, the guard, the red phone and the lobby: flat 2D illustrated thriller, clean dark ink outlines, hard-edged shadows, fine paper grain, deep navy night, one warm light. Not photorealistic, not 3D, not anime. Same place and same moment, but closer and more dramatic.

Left side: the guard from my picture, seen from behind, close, cut off by the left edge, about one third of the width. Dark hair, dark green jacket with the word SECURITY on the back, the bright red phone receiver pressed to his ear. Never show his face.

Middle: the glass entrance door, much closer than in my picture. Right behind the glass stands an old man, large, from the chest up, his face as big as the guard's head. He is about sixty, broad and tired: thin gray hair combed back, high forehead, thick gray eyebrows, deep wrinkles, full gray beard and moustache, plain gray uniform shirt. He holds a lit cell phone to his ear and stares straight at us, serious and tense. One half of his face is in warm orange light from a street lamp, the other half in deep blue-violet shadow. His breath fogs the glass a little.

Text: only the words HE'S OUTSIDE, exactly once, in two lines, on the right side in the upper half. Very large, tall, bold condensed capital letters. HE'S in cream white, OUTSIDE in warm yellow, with a hard dark shadow. Remove the house number above the door. Apart from SECURITY on the jacket no other text, no logo, no watermark.

Layout: only three things matter: the red receiver, the old man's face, the words. The text must not cover the face or the receiver. Keep the background dark and simple. Strong contrast, so everything is clear when the picture is as small as a stamp. Keep the bottom right corner empty and dark, because YouTube puts the time there. Keep important things away from the top and bottom edge. No blood, no weapons.

## Prompt A, "DON'T ANSWER" (recommended)
Create a YouTube thumbnail for an animated thriller. Landscape, 16:9.

Use my 4 pictures as reference for the style and the characters: flat 2D illustrated thriller, clean dark ink outlines, hard-edged shadows, fine paper grain, deep navy night, one warm light. Not photorealistic, not 3D, not anime. Make one single new scene. Do not make a collage of the pictures.

Scene: a dark office lobby at night. In front, very large, the red push-button desk phone from picture 1. The hand with the dark green jacket sleeve has just lifted the receiver. Behind it, a tall glass door. Outside the glass, very close, stands the old man from picture 3: thin gray hair, full gray beard, gray uniform. He holds a lit cell phone to his ear and stares straight at the viewer. His face is clearly lit from one side, serious and tense, no tears.

Text: only the words DON'T ANSWER, exactly once, in two lines, on the left side. Very large, tall, bold condensed capital letters. DON'T in cream white, ANSWER in warm yellow, with a hard dark shadow. No other text in the picture, no logo, no watermark.

Layout: only three things matter: the phone, the man's face, the words. The text must not cover the face or the phone. Strong contrast, so everything is clear when the picture is as small as a stamp. Keep the bottom right corner empty and dark, because YouTube puts the time there. Keep important things away from the top and bottom edge. No blood, no weapons.

## Prompt B, "LEAVE"
Same first two paragraphs. Scene: the old man's face, very large and close, behind a dark glass door at night. His breath has fogged the glass. With one finger he has written the word LEAVE into the fog, with thin water drops running down, like in picture 4. His eyes look straight at the viewer, wide and afraid, his hand flat on the glass. Hard warm light from the left, deep navy shadow on the right. Text: only LEAVE, written in the fog, not over his eyes.

## Prompt C, "HE'S OUTSIDE"
Same first two paragraphs. Scene: from behind the guard in picture 2, close over the shoulder: dark hair, dark green jacket with SECURITY on the back, the red receiver at the ear. In front of him the dark lobby and a brightly lit glass door. Behind the glass stands the old man from picture 3 with a lit cell phone at his ear, much larger and closer than in picture 2, staring at us. Text: HE'S OUTSIDE.

## After that
He sends the result here. We cut it to 1280x720, under 2 MB, check it at 160 pixels and next to the title, and save it as `thumb.png` (the drawn one stays as `thumb_drawn.png`).

**Result, 24 December 9:41:** the one-picture prompt worked on the first try: 1672x941, right words, empty corner. Tested at 460, 246 and 160 pixels with the time stamp: phone, face and words are readable. Used as it came, only cut to 1280x720 (1.2 MB). The man looks sterner and has a shorter beard than in the film.

**9:45, the better way:** he also sent a version without text. Face about a third bigger, beard as in the film. Our letters on it (League Gothic, bold, dark edge) are readable at 160 pixels. So always ask for the version without text and set the words here.

**6:32 pm, second round:** he asked for the prompt and the base image again. Sent: "2 guard at the desk.jpg" (this picture is still in the final film, 0:12) and the chosen prompt in the version without words. The words are set here with `thumb_text.py`.

**6:36 pm, his new picture:** better face and phone light, but the red receiver was almost cut off. Cause: our prompt said the guard is "cut off by the left edge". Next time write: "the whole red receiver and the hand are inside the picture". Three versions: A `thumb_a.png` (new man, guard with the red phone from this morning, joined at the door frame, `scenes/thumb_base3.png`), B `thumb_b.png` (his new picture as it is), C `thumb.png` (this morning). A is in the YouTube draft.
