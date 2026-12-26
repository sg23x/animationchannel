# Publishing of Nine Doors Deep: only for this channel
The shared part is the skill `publish`.
**The owner uploads himself, from his phone (since video 1, 26 December 2026: "Do it without vidiq", "Give me all the material. I will upload myself from phone").** After his yes to both films send into the chat, all at once:
1. Long film for YouTube. **The chat takes files up to 400 MiB**: make it about 395 MB (`ffmpeg … -preset medium -tune animation -b:v 4650k -maxrate 10000k -bufsize 20000k`, sound copied, 14 min for 11 minutes of film). Do this during the last checks, so he does not wait.
2. Short version for YouTube, short version for Instagram, `thumb.png` (under 2 MB), `subtitles.srt`.
3. One text file: title, description, tags of the long film, title and text of the Short, text of the Reel. Names start with "NDD 001".
4. The steps in plain words: right channel first (Nine Doors Deep, not Last To Know), visibility **Private**, not made for kids, the question about altered content is his. In the Shorts screen the bar at the bottom must cover the whole film (2:57), or the end is cut off.
5. After his "done": look at both videos in the built-in browser if his Mac is on, and write the links into `publish.md`.
vidIQ below is only for the case that he asks for it again. It connected only Last To Know (tried three times on 26 December).

**How:** vidIQ. YouTube channel `UCLKK5XAlu_kXqBSIDhCBsUg` (@NineDoorsDeep), Instagram @ninedoorsdeep. **Neither is connected to vidIQ yet:** first `vidiq_authorize_with_youtube` and `vidiq_social_account_connect`, he signs in himself. Read the channel ID back before every upload: Last To Know hangs on the same login, and a film on the wrong channel is the worst mistake here.
- **Description:** as in the skill `titles-thumbnails`: two sentences, chapters, then all sources. Never promise how often videos come. No AI mention.
- **Sources:** `python3 library/tools/facts.py VIDEO` must pass, and every fact that is used has its link in the description.
- Category: Education.
