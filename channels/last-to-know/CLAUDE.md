# Last to Know (`ltk`): what is different here
The shared rules are in `CLAUDE.md` at the top of the repo. This file and `rules/` count only for this channel.

## The channel
Animated thrillers for US viewers, in English. "You" are the main character and something terrible is happening to you right now. The last minute flips the story, then something happens because of what you did. One channel: @lasttoknowstories on YouTube and Instagram.

## Its own rules
- Never repeat a clue, twist, setting or ending within 10 videos: check `log/episodes.md`.
- Never more than two videos in a row from the same title idea.
- **At most four people in a story, "you" included. No "he says"** (owner, 24 December 2026).
- The long film has 8 to 10 minutes, the short version the whole story with the flip and its ending.
- The rules of the guard, the closing frame and the two versions count from video 3 on (`channel.json`).

## The steps here
He reads the script (Claude Doc) before any voice is made: his words go into `log/decisions.md`. Everything else as in the shared table. The pitches come from the story-writer.

## Handing out work
- Start agents with the model and effort shown on the dashboard; the owner changes them there.

## Dashboard (only this channel has one)
Artifact "Last to Know studio", slug `9e48315d-ae31-4345-931e-f55d75eda446`, collections: `state/now`, `asks`, `videos`, `agents`, `setup`, `library`, `log`, `notes`. When the owner writes "check", read `asks` and `notes`, act, then mark them handled. After every step update `state/now` and the video's `stage`. The dashboard copies GitHub, never the other way round, except his answers, notes and model choices. The old plan document (Claude Doc) is history only, do not update it.
