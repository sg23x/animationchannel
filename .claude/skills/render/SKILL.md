---
name: render
description: Turn scenes into a video file. Use when scenes and sound are ready.
---

# Render (Mac about 3 min for 9 minutes of video, cloud about 70 min)
1. Mac first: the Render room page (artifact slug `765c503d-65d6-4dd3-9d37-75a3df2e30f2`) takes jobs from its `jobs` collection while it is open in the Claude app's browser. The owner clicks "Save file". It lands in Downloads; move it to `Desktop/Channel Studio/Videos`.
2. Cloud when the Mac or the owner is away: `python3 film.py film part.mp4 <id> <from> <to> 24`, two parts at a time, then join with `-c copy`.
3. Add sound with `-c:v copy`. Never draw everything again for a sound change.
4. A change in one scene renders that scene only.
