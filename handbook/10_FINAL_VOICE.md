# Step 7a: the real voice, once (25 min, about 4,800 credits)
**Only after his yes to the rough film, and when the checkers have nothing open.** Nobody asks him again. One narrator, one recording for the whole film. All later films (Reel, teaser) use it.
**The voice:** `voice` in `channels/last-to-know/channel.json` = `zfc8CJQpe8Kqyl0vvCzo` ("Mike - 2D & 3D POV/Storytime YT Voice"), model `eleven_v4`. Never search the voice list again. He speaks everything, also what people say, with a small change of tone, never an imitation. Lively, warm, quick, a little dry. **170 words a minute or more** in the finished film.

**The voice has one job: keep people watching** (his rule, 23 December 2026). The first line is firm and quick, no pause before it. Slower before a reveal, half a second of silence, then the reveal lower and calmer. Another energy every 20 to 30 seconds, never one tone for a whole minute. Each part ends unfinished, so that the next one is needed. Never shouted, never like a film trailer, never whispered.

1. **Money and way back, free, 1 min:** `account_get_usage` (enough credits?), `curl -sI https://elevenlabsusercontent.com` must answer. Refused: record nothing, tell him: claude.ai, Settings, Capabilities, Allowed websites, add `elevenlabsusercontent.com` (counts only for new chats).
2. **The texts:** copy `handbook/forms/voice_takes.py` into the film's folder, run it: `voice_takes.json`, takes of about 25 lines. A direction ("dir") in every second or third line, more makes the voice jump. Numbers as they are spoken (`rec`). Read the texts once: what sounds different when only heard? `python3 library/tools/whispers.py VIDEO` = 0.
3. **Record:** `creative_create_flow` once, then `creative_generate_speech` for each take: its text, the voice id, `eleven_v4`, one variation, the `flow_id`. **Never repeat a call because it seems slow: it costs again.** Write flow, node and generation ids into `sounds.json` at once (form: `videos/008-title-wave/sounds.json`), commit, push.
4. **Download:** `creative_get_generations` gives a link for each take: `curl -o VIDEO/audio/final_a.mp3 "link"` at once, links run out. `audio/` is not in git, the ids in `sounds.json` bring it back.
5. **The second of every word:** `creative_transcribe_audio` on each fresh voice node (0 credits). Write `final_words.json`: `{"a":[["word",start,end],…]}`. Never transcribe a joined or uploaded file (2,891 credits once).
6. **One file a line:** `python3 library/tools/split_voice.py VIDEO` → `audio/final/ID.wav`, `words.json`.
7. **Listen:** `python3 library/tools/listen.py VIDEO` hears every line and names those that differ. A recognizer that repeats one word without end is wrong itself: hear that line alone. `whispers.py VIDEO` again.
8. A wrong line is recorded alone (20 to 60 credits), never the whole take. A changed line goes in the same way.
9. **New times:** `python3 library/toon/cut.py VIDEO final`. Every picture now follows the real voice. Look at pictures that became much shorter or longer (under 0.8 s: change `shots.md`), at every `said('word')`, then guard. A calm take is made a little quicker with `tempo` up to 1.06, never more.
Then `11_FINAL_FILM_AND_SHORTS.md`.
**If ElevenLabs cannot be reached:** everything else can be finished with the free voice; tell him at once, the film waits only for the voice.
