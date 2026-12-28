---
name: autopilot
description: A whole new video without the owner, over night. Use only when he asks for a new video and says the word autopilot. All channels.
---
# Autopilot
**The owner, 27 December 2026, 4:54 am:** "if i ask to create a new video and i use the word autopilot, it means you have to do everything on your own from deciding the topic (many subagents will work together to find optimal topic for max views), creating the one page and script (many subagents will argue with what should be there, how can it be better for our use case, where it gets boring, what could be better, how can the viewer be more gripped, is the script following the rules or not, etc.). and i will get the final ready video in the morning". 4:55 am: "thumbnail and title, along with publishing steps will only remain after that".

**Since 28 December 2026 (branch `title-waves`):** title and thumbnail idea are made at the beginning by the team, too. **The picture is always his, from ChatGPT with our prompt (owner, 28 December 2026, 9:32 am):** the prompt goes to him in the very first message; if he is asleep it stands on top in the morning, and the film already shows its moment. So in the morning only his picture and his "publish" are left. His words, 4:06 am: "so that i can sleep and get finished product in the morning".

**What the word changes:** his yeses (topic, title with thumbnail, page, script, rough film) are given by the team, and nobody asks him anything until both films are finished. With the word he has also asked for the subagents, the final voices and the wake-ups of this one video.
**What it does not change:** every other rule, every check, every STOP of the tools. The team can pass its own work, never a fault: guard, facts, whispers, cuts and the closing frame count as always. Nothing goes public before his "publish".
**It counts for the one video he asked for.** The next one needs the word again.

## Before he sleeps (first 5 minutes)
1. Which channel? His words say it. If not, this is the only question, at once.
2. `git pull`, is another video of this channel open? Say it in the first message and start the new one anyway.
3. **Use every tool of the night once while he is awake,** so that a question comes now and not at 3 am: push to GitHub, one web search, one subagent, ElevenLabs (credits left, and `creative_generate_speech` with `estimate_only`, free), `curl -sI https://elevenlabsusercontent.com`, one `send_later`. Is his Mac on: ask for the folder `Desktop/Channel Studio`, write one small file there, open YouTube in the built-in browser. A question for approval came up: tell him to choose "always allow" there, and that the chat must approve by itself. What does not work: tell him now.
4. `step.py new`, then `step.py VIDEO autopilot "his words"`. Start `autosave.sh`. Set the wake-ups (`CLAUDE.md`) from now until two hours after the expected end.
5. **The wave, at once, while he is awake** (skill `ideas`, "The scan"): the main agent reads YouTube's lists in the built-in browser, only on youtube.com, and writes `wave.json`. After that nobody opens a page any more.
6. First message: the table with every step, the clock time in India when both films are ready, and "I need nothing from you until then". Is that later than the morning, say it now.

## Nothing may stop at night (owner, 27 December 2026, 5:00 am: "like stopping anywhere for my approval? because i don't want that")
**A question for approval that nobody answers holds the chat until he wakes up.** The wake-ups do not help then, they wait for the end of the running work. So:
- **Never ask.** No `AskUserQuestion`, no "shall I". Where any file here says "ask him" or "tell him first": decide yourself, the careful way, and write it into `team.md`.
- **The Mac may be used for everything but rendering** (owner, 27 December 2026, 5:04 am: "i will try to keep my mac on, so you can use that. But i wont be able to click save so rendering wont be a good idea on mac, but for rest of the tasks you can use my mac"). Films are always drawn in the cloud: `cloud_film.py`, `tall_cloud.py`, reason "autopilot".
  - Only what was opened and allowed while he was awake: the folder `Desktop/Channel Studio`, the sites in the built-in browser. A new folder, app or site at night would ask him: leave it.
  - "Try" means it can sleep or go offline. One retry, then without it, in the cloud. Nothing the film needs may hang on the Mac.
  - Finished films go into `Desktop/Channel Studio/Videos` if it is there, and into the chat in any case.
- **No vidIQ at night:** its credits stay for the upload.
- **NO WEB PAGES AT ALL ON AUTOPILOT (owner, 28 December 2026, 3:06 am: "I cant give you permission again and again to access websites").** Four of five topic agents had opened pages out of a search, and every new site asked him. **The one exception is the scan of the main agent in the first minutes** (youtube.com, already allowed). So: `WebSearch` only, in the topic step only; `WebFetch`, the browser and every other opening of a page are forbidden for every agent, say it in each brief. No numbers without opening a page: write "not found". The line below counts only for manual videos.
- **Web pages only out of a search.** An address from memory or put together by hand asks for permission. That stopped agents twice (26 and 27 December, 9 and about 10 minutes). Tell every agent. Who needs no web gets "no web". The main agent opens no pages himself, only agents in the background do.
- **An agent that is silent for 10 minutes hangs:** stop it, start a new one without the thing it hung on.
- **Something is refused:** no second try and no way around it. Take another allowed way to the same result, or leave it for the morning and go on with the rest.
- **Never end the reply before both films are finished.** After it programs in the background are stopped after a few minutes and nobody goes on. News for him go out in between (`SendUserMessage`). Long jobs in the background or in pieces of at most 3 minutes that go on where they stopped, with a line to him in between.
- **No waiting loop without an end:** every one gets a time limit (26 minutes were lost to one on 26 December).
- `autosave.sh` runs all night. After a break look at what is there and do only the rest.

## 1. Topic, title with thumbnail, page, script
Skill `team`, all four steps, without stopping for him.

## 2. The rough film
Free voices, as always. A `checker` who does not know the script watches it as the owner would: understood, bored, gripped, too many names, a lesson? Together with the readers for boredom and grip. Repair, then their pass stands for his yes.

## 3. The rest
Steps 4 to 7 as in `CLAUDE.md`, with the final voices and the version under 3 minutes, drawn in the cloud when the Mac wants a click. Then the teaser. **Autopilot ends there:** only his "publish" is left (step 8).

## Written down
The rounds stand in `VIDEO/team.md` (skill `team`). His yes is replaced by `step.py VIDEO team pitch "why"`, then `title`, `story`, `script` and `rough`. It stops without a good round.

## In the morning
One message: both films, the teaser, title and his thumbnail (or, if it is not there yet, the prompt for ChatGPT in one copy block on top), and in at most 6 short lines: which wave and why (with its numbers), what the team argued about most, what is still weak. Last line: say "publish" and it goes live.
**Not finished in the morning?** Say it at the top, with the step it is on and the new time. A film with a known fault is never called finished.
**Afterwards:** real minutes and tokens into `CHANNEL/log/costs.md`. Measured with the first one (`ndd-002`, 8:09 of film, topic already picked): page and script 15 min, rough film 42, pictures 33, drawing 13, check and repairs 45, final voices 15, final film with the last look and its repairs 60, short version with its two files 40 more. **From his word to the message about 4 hours 30 minutes.** With the topic search add 30 minutes.

**Measured (video 5 of Last to Know, 27 December 2026):** 4 hours from his word to both films. Topic 17 min, page 13, script 6, free voices and all pictures 70, three rounds of checkers and viewers 65, voices 12, long film 48, short version, repairs and copies 45. 3,212 credits.
- **After the last drawing one new checker on the finished film.** Three rounds on stills had not seen that lions were missing in six pictures. He counts everything the story counts.
- **Programs in the background are lost when the workspace restarts** (it did once at 07:40). Start long ones with `setsid nohup`, they go on where they stopped.
- **The words "autopilot" and a channel in one line are enough**, also without "new video".

**Updates also at night (owner, 28 December 2026):** a short line in the chat at every change and at least about every 3 minutes, `CLAUDE.md` "Keep telling him what is happening". They only tell, they never ask and never wait for an answer.
