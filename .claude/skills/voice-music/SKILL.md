---
name: voice-music
description: Narration, music and sound effects through ElevenLabs. Use when a script is ready.
---

# Voice and music (15 min)
**Hard rule (owner, 24 December 2026): no ElevenLabs before he has said yes to the finished video.** Until then everything is built with free voices.
1. **Draft, 0 credits:** `cast.json` in the video folder holds for each person the free voice, the ElevenLabs voice, color and filter. `python3 library/tools/draft_voice.py VIDEO` records every line in `audio/draft/`. Film, name tags, timing and checks all use these.
2. **He watches twice with the free voices:** first the rough film, before anything new is drawn, then the finished film. Tell him: judge story, pictures and pace, not the acting.
3. **After his yes, once:** record with ElevenLabs, one take for each person. The lengths change, so run timing again, look at the scenes that became much shorter or longer, render again (2.5 min and one click), listen to his answer, then upload.
- Voices already chosen are in `cast.json`: never search the voice list again for them, one search answer costs about 10,000 tokens. Music and effects from `library/sounds/`; a missing effect waits for the final too, unless a scene cannot be understood without it.
- One film of 11 minutes costs about 5,000 credits of 131,000 a month. A fixed line costs 20 to 60: record only that line again, never the whole person.
- **Before recording, test the way back (10 seconds):** `curl -sI https://elevenlabsusercontent.com`. Every file ElevenLabs makes comes from that address. If the proxy refuses it, record nothing yet and tell the owner: claude.ai, Settings, Capabilities, Allowed websites, Manage, add `elevenlabsusercontent.com`. Only he can change it, and it counts only for chats started after that.
- **Getting the files:** `creative_get_generations` gives a `full_res_url` for each recording. Download with `curl` into `videos/VIDEO/audio/` at once, because the links run out.
- **The narrator is Cedric** (owner, 26 December 2026), ElevenLabs `VvVVKaa2nHZpbZdtSRSX`, British, documentary, `eleven_v4`. The same voice in every video, never the one of Last To Know (`n1PvBOwxb8X6m7tahp2h`), never search the voice list for him again. He speaks with a normal voice and never whispers to sound scary. Free stand-in for drafts: `bm_george`, speed .94. Sima Qian in video 1 was Eldrin, `LvmvHEBEmMJBJw9UuhwO`.
- **Cedric is about 10 % quicker than the free voice.** The owner approves the film with the free voice, pace included, so after the final voices: `cut.py VIDEO final`, `rest.py VIDEO OLD_timeline_lines.json`, `cut.py VIDEO final` gives every picture back at least 90 % of its time as rest between the lines (video 1: 10:12 became 10:41).
- **Foreign names stay in their real spelling** (Xiang Yu, Sima Qian, Wanli): the model says them right. Spelled out by sound they came out garbled (tested, 73 credits). Years are written in words ("two thousand and two").
- **HARD RULE: at most 2 whispered lines in a whole video, all people together, the narrator included** (owner, 25 December 2026: "not use whispering sound very often ... max 1-2 times"). Video 2 had 12 directed and 9 heard, all in the narrator's voice, because YOU was the narrator in a whisper.
  - A whisper is only for a line that somebody must not hear in the story, or the one biggest shock. 0 is fine too.
  - **YOU has a voice of its own**, not the narrator's voice in a whisper. That is how the viewer tells them apart.
  - Use instead: `[slowly]`, `[tense]`, `[calm]`, `[cold]`, a pause before the word, a shorter sentence. `[quietly]` is allowed, but a rough voice comes close to a whisper with it.
  - Count before recording and measure after it, 10 seconds, free: `python3 library/tools/whispers.py VIDEO`. It reads the directions and hears every recording. STOP means: change the direction, or record those lines again. `step.py` runs it too.
- **The voice has one job: keep people watching** (owner's rule, 23 December 2026).
  - Hook: the first line is firm and quick, with no pause before it.
  - Tension: slow down before a reveal, stop for about half a second, then say the reveal lower and slower, with a normal voice. Secrets and threats are calm and cold, not whispered.
  - Change the energy every 20-30 seconds: quick for danger, slow for dread, plain for normal life. Never one tone for a whole minute.
  - End each story part on a rising or unfinished note, so the next part feels needed.
  - Never shout, never sound like a movie trailer. Fear comes from holding back.
  - Direct it with short tags in the text, such as `[tense]`, `[slowly]`, `[cold]`, at most one every three lines. `[whispers]` at most twice in the whole video. Tags never reach the subtitles.
- **Every person has their own voice** (24 December 2026, after "I can't tell who said what"). Choose with `creative_list_voices`, far apart in age and sound, and write name, voice id and color into `story.md`. Record each person alone, one take with all their lines.
- **The place is in the sound:** radio = thin, a little rough, with static and a click before the first word. Phone = thin and clean. In the room = no filter.
- **Rest after speech:** 0.4 s after every spoken line, 0.6 s when the speaker changes and before the next action starts.
- **The final voices, step by step (video 1 here, 26 December 2026: 12 min, 5,021 credits for 175 lines, no line had to be done again. Last To Know: 10 min, 3,894 credits):** 1. `voice_takes.py` in the video folder writes the texts, one take a person, the narrator in four blocks, lines apart by an empty line, a direction in every third line, then `whispers.py VIDEO` (at most 2). 2. `creative_generate_speech`, eleven_v4, one variation each, all in one flow, ids at once into `sounds.json`, commit. 3. Download with `creative_get_generations`. 4. `creative_transcribe_audio` on every fresh voice node (0 credits) gives the time of every word: `final_words.json`. 5. `python3 library/tools/split_voice.py VIDEO` cuts one file a line and writes `words.json`. (`PMAX=.9` in front keeps the speaker's own pauses. Since 26 December it cuts at the real silence, the word times alone gave seven lines a piece of the next one.) 6. `python3 library/tools/listen.py VIDEO` is a free listening test on our own machine: it hears every line and names those that differ from the script, and `whispers.py VIDEO` counts the whispers that can be heard. 7. `python3 library/cut.py VIDEO final`.
- **Record** in blocks of one story part, one line per paragraph, quotes in quotation marks (5 min). Then get word times (1 min) and write `words.json`.
- **Fit the times (10 seconds):** the transcript gives the words with the direction tags in it: leave the tags out of `words.json`. Then `python3 library/tools/fit_words.py VIDEO` (line ends and starts from the real sound) and `python3 library/tools/tighten.py VIDEO` (pauses inside a line over 0.45 s become 0.38 s).
- **Look at every new sound** as a picture (`ffmpeg showspectrumpic`): the first phone ring was one single ding.
- **Numbers like 911** go into the recording text as "nine one one", and back to one word in `words.json`.
- **Timing:** `python3 library/sound.py timing VIDEO` turns the words, `script.json` and `sound_plan.json` (pauses, music, effects) into `timeline.json`. All shots and subtitles follow it.
- **Music:** four pieces of 60-90 s per video (unease, dread, confrontation, ending), looped. 18-21 dB under the voice. Full silence before the flip.
- **Our own sounds and music, free:** `library/tools/synth.py` calculates them: gong (door cards), stone, slam, fire, drip, twang, drum, shimmer, crumble, and four pieces: `deep` (plucked strings, wonder), `still` (awe, grief), `dark` (slow heart), `drums` (the rebels). The four pieces `dread, unease, confront, mother` belong to Last To Know, do not use them. `library/tools/balance.py VIDEO` says where something covers the voice.
- **Reuse first:** 4 music pieces and 45 effects are in `library/sounds/`. `sound.py` finds them there by name. Record only what is missing.
- **Effects:** few and close: a cup, a lock, tires on gravel, a phone buzz. They carry what the picture hides.
- **Mix:** `python3 library/sound.py mix VIDEO`. Whispers are lifted so they stay clear on a phone. -15.5 LUFS overall, peaks under -1 dB.
- **Cost of video 1:** voice 3,700, music 2,400, effects 200 credits. The plan has 131,000 a month. Never regenerate a whole block for one word.
- **No ElevenLabs:** `library/synth.py` makes a backup set of music and effects. Only for drafts.
- **Never transcribe a joined or uploaded recording:** the estimate said 177 credits, the run charged 2,891 (24 December 2026). Transcribing the freshly generated voice nodes one by one is free or nearly free, but gives back the text we sent, not what was heard. Do a real listening test only if something sounds wrong, and tell the owner the price first.
