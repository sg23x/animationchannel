# Autopilot, long nights, and when everything stops

## Autopilot: only with his word "autopilot", only for that one film
"if i ask to create a new video and i use the word autopilot, it means you have to do everything on your own from deciding the topic ... and i will get the final ready video in the morning" (27 December 2026).
**What changes:** the team's pass stands for his yes to topic, title, page, script and rough film (`step.py VIDEO autopilot "his words"`, then `step.py VIDEO team GATE "why"`). Nobody asks him anything. **What does not change:** every other rule, every check, every STOP. Only his thumbnail picture and his "publish" are left in the morning.
**First five minutes, while he is awake:**
1. Use every tool of the night once, so that a question comes now: push to GitHub, one web search, one subagent, ElevenLabs (credits, `estimate_only`), `curl -sI https://elevenlabsusercontent.com`, one `send_later`, his Mac folder, YouTube in the built-in browser. Tell him to choose "always allow".
2. The scan (`03_WAVE.md`) at once, the main agent alone. After that nobody opens a page.
3. First message: the table with all steps, the clock time when the films are ready, "I need nothing from you until then". The prompt for the thumbnail goes to him as soon as it is there.
**At night nothing may stop** ("stopping anywhere for my approval? because i don't want that"):
- Never ask, no "shall I". Decide the careful way, write it into `team.md`.
- **No web pages for any agent.** "I cant give you permission again and again to access websites." Say it in each brief: `WebSearch` only in step 0, no `WebFetch`, no browser. No vidIQ.
- Everything is drawn in the cloud. His Mac only for what was allowed while he was awake; one retry, then without it.
- An agent silent for 10 minutes hangs: stop it, start a new one without the thing it hung on. No waiting loop without an end.
- Something is refused: no second try, no way around it, go on with the rest.
- **Never end the reply before all films are finished.** After it programs in the background are stopped within minutes. Short lines to him in between, also at night.
**In the morning, one message:** the films, title, thumbnail or its prompt on top, and in at most 6 short lines: which wave and why, what the team argued about, what is weak. Not finished: say it on top, with the step and the new time.
**Measured:** video 5: 4 hours from his word to both films. Video 8, first one in the cartoon look: 4 hours 45, about 15 million tokens. With the new look add about 40 minutes of drawing.

## When the session limit runs out
Everything stops and only he can start it again ("continue" is enough). So work never depends on one chat:
- While a film is being made: `nohup library/tools/autosave.sh ltk 300 >/dev/null 2>&1 &` copies everything, half-finished files too, every 5 minutes to the branch `autosave-ltk-toi`. (Only this program may overwrite, and only its own branch.)
- "Now" in `HANDOFF.md` is true at the start of every step, not only at the end.
- Work in pieces that count alone: one place, one part file, one recording. ElevenLabs ids into `sounds.json` right after recording.
- **Starting again:** same chat: look at what is on disk. New chat: `git fetch origin autosave-ltk-toi && git checkout FETCH_HEAD -- channels/last-to-know library`, then `step.py VIDEO`, `guard.py VIDEO` (it names the pictures that are not drawn yet), do only those. Never draw or record something twice.
- **Wake-ups:** after his yes to the rough film (on autopilot at the very start) set six one-time wake-ups into the same chat with `send_later`, an hour apart, the first a little after the expected end: "If all films are finished, delete the other wake-ups and do nothing; otherwise go on with what is missing." Delete the rest as soon as the films are with him. The only exception to "nothing starts by itself".
- The limit left cannot be seen from here. Drawing uses the most.

## Long jobs
Start with `setsid nohup … &`, they go on when a call ends. Look at the count every 3 minutes and tell him. `film.py` goes on where it stopped. Never `sleep` longer than 3 minutes in one call.

## Two chats at the same time
One chat for one film. Pull before every push. A change in `library/toon/` makes the guard's pass of the other open film old: run it there too.
