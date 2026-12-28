---
name: voice-music
description: Narration, music and sound effects through ElevenLabs, for all channels. Use when a script is ready.
---
# Voice and music (15 min)
**Narrator and music are the same in all channels** (owner, 27 December 2026). Nine Doors Deep: also read `channels/nine-doors-deep/rules/voice-music.md` (foreign names, pace).
- **Narrator:** the voice id in `voice.json` at the top of the repo. American, deep, close to the microphone, made for suspense. Same voice in every video of every channel, never search the voice list for him again. Speaks with a normal voice, never whispers to sound scary. Free stand-in for drafts: `am_michael`, speed .95.
**Hard rule (owner, 27 December 2026): no ElevenLabs before his yes to the rough film.** Until then everything is built with free voices. After it nobody asks again: the final voices are recorded as soon as the checkers have nothing open. On autopilot the pass of the team for the rough film stands for his yes (skill `autopilot`).
1. **Draft, 0 credits:** `cast.json` in the video folder holds for each person the free voice, the ElevenLabs voice, color and filter. `python3 library/tools/draft_voice.py VIDEO` records every line in `audio/draft/`. Film, name tags, timing and checks all use these.
2. **He watches once with the free voices:** the rough film, before anything new is drawn. Tell him: judge story, order and pace, not the acting, this is the last stop before the finished video. The drawn film with free voices is only for the checkers.
3. **When the drawn film has passed the check, once and without asking (step 7a):** look at the credits left (free), choose the voices of new people yourself, record with ElevenLabs, one take for each person, `hook_short` too. The lengths change, so run timing again, look at the scenes that became much shorter or longer, guard, render again, listening test. Then the version under 3 minutes (step 7b). He hears the voices for the first time in the finished films: name the chosen ones in that message.
- Voices already chosen are in `cast.json`: never search the voice list again for them, one search answer costs about 10,000 tokens. Music and effects from `library/sounds/`; a missing effect waits for the final voices too, unless a scene cannot be understood without it.
- One film costs about 4,000 credits (9 minutes) to 5,000 (11 minutes) of 131,000 a month, for all channels together. A fixed line costs 20 to 60: record only that line again, never the whole person.
- **Before recording, test the way back (10 seconds):** `curl -sI https://elevenlabsusercontent.com`. Every file ElevenLabs makes comes from that address. If the proxy refuses it, record nothing yet and tell the owner: claude.ai, Settings, Capabilities, Allowed websites, Manage, add `elevenlabsusercontent.com`. Only he can change it, and it counts only for chats started after that.
- **Getting the files:** `creative_get_generations` gives a `full_res_url` for each recording. Download with `curl` into `VIDEO/audio/` at once, because the links run out.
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
- **The final voices, step by step (measured 24 December 2026: 10 min, 3,894 credits, no line had to be done again):** 1. `voice_takes.py` in the video folder writes the texts, one take a person, the narrator in four blocks, lines apart by an empty line, a direction in every third line, then `whispers.py VIDEO` (at most 2). 2. `creative_generate_speech`, eleven_v4, one variation each, all in one flow, ids at once into `sounds.json`, commit. 3. Download with `creative_get_generations`. 4. `creative_transcribe_audio` on every fresh voice node (0 credits) gives the time of every word: `final_words.json`. 5. `python3 library/tools/split_voice.py VIDEO` cuts one file a line and writes `words.json` (`PMAX=.9` in front keeps the speaker's own pauses). 6. `python3 library/tools/listen.py VIDEO` is a free listening test on our own machine: it hears every line and names those that differ from the script, and `whispers.py VIDEO` counts the whispers that can be heard. 7. `python3 library/cut.py VIDEO final`.
- **Record** in blocks of one story part, one line per paragraph, quotes in quotation marks (5 min). Then get word times (1 min) and write `words.json`.
- **Fit the times (10 seconds):** the transcript gives the words with the direction tags in it: leave the tags out of `words.json`. Then `python3 library/tools/fit_words.py VIDEO` (line ends and starts from the real sound) and `python3 library/tools/tighten.py VIDEO` (pauses inside a line over 0.45 s become 0.38 s).
- **Look at every new sound** as a picture (`ffmpeg showspectrumpic`): the first phone ring was one single ding.
- **Numbers like 911** go into the recording text as "nine one one", and back to one word in `words.json`.
- **Timing:** `python3 library/sound.py timing VIDEO` turns the words, `script.json` and `sound_plan.json` (pauses, music, effects) into `timeline.json`. All shots and subtitles follow it.
- **Music:** four pieces of 60-90 s per video: `dread, unease, confront, mother` (unease, dread, confrontation, ending), looped. 18-21 dB under the voice. Full silence before the flip or the last door.
- **Reuse first:** the effects in `library/sounds/` are for all channels, list in `library/INDEX.md`. `sound.py` finds them there by name. Record only what is missing.
- **Effects:** few and close: a cup, a lock, tires on gravel, a phone buzz. They carry what the picture hides.
- **Mix:** `python3 library/sound.py mix VIDEO`. Whispers are lifted so they stay clear on a phone. -15.5 LUFS overall, peaks under -1 dB.
- **Cost of video 1:** voice 3,700, music 2,400, effects 200 credits. The plan has 131,000 a month. Never regenerate a whole block for one word.
- **No ElevenLabs:** `library/synth.py` makes a backup set of music and effects. Only for drafts.
- **Never transcribe a joined or uploaded recording:** the estimate said 177 credits, the run charged 2,891 (24 December 2026). Transcribing the freshly generated voice nodes one by one is free or nearly free, but gives back the text we sent, not what was heard. Do a real listening test only if something sounds wrong, and tell the owner the price first.
- **Lessons of video 3 (25 December 2026, 5 voices, 8 takes, 4,261 credits, 4 min from the first voice search to the last recording):**
  - Voices far apart can be measured, free: download the previews (`preview_url`) and compare them with a speaker model (sherpa-onnx, `wespeaker_en_voxceleb_resnet34_LM.onnx` from GitHub). Under 0.3 = clearly two people, over 0.7 = sounds like the same one. Video 3: all pairs under 0.27, only YOU and narrator 0.37 to 0.46.
  - The word times of the transcript come up to 0.25 s late. `split_voice.py` cuts now in the longest real silence between two lines. Before that ten lines had lost their first sound, and the listening test did not notice, because the words were still understood. So always look at the edges too: nothing loud in the first and last 0.02 s of a line.
  - The listening test sometimes repeats one word without end ("Stop Stop Stop", "You're you're"). That is the recognizer, not the recording: hear that line again alone, without added silence.
  - "11:27. 33 minutes": two numbers next to each other, spoken in more words than written. `split_voice.py` counts the rest from the end now.
  - `cut.py VIDEO final` makes the sound mix too. `sound.py mix` is only for the old way of videos 1 and 2.

**How a voice sounds** (`"fx"` of a line in `script.json`, done by `cut.py`, 26 December 2026): `radio`, `phone`, `door` (muffled, shouting behind glass), `pa` (loudspeaker in a hallway), `memory` (far away), `behind` (a child behind a door), `box` (a child inside a box), `memkid` (a child in a memory). The last three make a free grown-up voice a little higher. Check them again when the final voice of a real child voice is used: then without the higher tone.
**Silence is never empty:** a pause without music and voices gets a very low room hum (`hum`, about -50 dB in the mix), or it sounds like a broken file.

**Lessons of video 4 (27 December 2026, 00:44 to 01:03: 5 voices, 10 takes, 3,971 credits):**
- **Search the voice list with filters, not with a sentence.** "little girl child voice, cute 7 year old kid" finds nothing. `gender`, `age`, `descriptives` and one word find 20 to 40. Preview links on `api.us.elevenlabs.io` are blocked, the others work.
- **A child:** the library has no real child voices, only young women with a high voice. Taken: "Emily, Bright & Energetic" (pitch 280), `cut.py` lifts it 6 % (`KID`), the free voice 15 %. She is LILY only.
- **Directions may have several words** (`[a little strict, not afraid]`): `split_voice.py` leaves them out since this video.
- **A memory is the same recording:** the same words by the same person are recorded once (lines 126, 127) and both lines use the file.
- **Listen to short sentences alone, too.** "Tom saw it." was understood as "Tom's side", in the whole line nobody noticed. Recorded again for 31 credits, with "Tom... saw it."

