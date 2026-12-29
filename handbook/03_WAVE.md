# Step 0: find the sentence, fill the blank (30 min)
**First command:** `python3 library/tools/step.py new ltk-0NN short-name "Working name"` (next free number) makes the folder VIDEO. A film that was put on hold may be used again.
**In:** nothing. **Out:** `VIDEO/wave.json`, `VIDEO/team.md` (part `## pitch`), new lines in `library/waves.md`. **Then he picks.**

## Why this way
- The same film idea gets 100 times more views when its title is a sentence that is passing a million on small channels in the same week. Our own strong titles outside every wave were shown by YouTube only 195 to 403 times (`log/results.md`).
- **The two big channels of our kind, TOI and Miko, do not invent titles.** They take a small hit, often from another language, and make the bigger version about a week later. Counted on 495 films (`library/makers.md`): before them 41 % of the films passed 100,000 views, up to 6 days after them with an own idea 39 %, with the same title 17 %, a week later 5 %.
- **So the order is: 1. a small channel's hit that TOI and Miko do not have yet and that has no big English version. 2. their newest film, within 2 to 4 days, with our own idea in it. 3. Never the same title, never after a week.** (28 December 2026: "We should be able to do our research and hop on the trends early", "We can be super inspired by toi or miko".)
- **MIRKFALL, MIKO AND TOI ARE OUR MODELS, title and content (owner, 29 December 2026, 9:50 am: "We have to copy mirkfall's, miko's, toi's blueprint of getting viral. Not just the title but also content").** Their newest films are read in every scan (`UCBgzJbGxFfdPaXe_Cw_MmEQ` is Mirkfall), their skeleton stands in `library/makers.md`, "THE BLUEPRINT". We copy how a film is built, never lines, jokes, scenes, figures or pictures (rule 16). Every Lie Shows still counts only when the scan finds it by itself.

**The smallest change wins (owner, 28 December 2026, 6:47 pm: "Don't divert much from viral videos. We just need to do small tweaks for our version, not big changes. We have to use already proven frameworks and not waste our time creating new ones, so stay as close to viral videos as possible").** We look for the base film, not for an idea: which film is running away right now, and which ONE word can we change so that nobody has it yet?

## 1. The scan (main agent alone, 10 minutes, free)
Built-in browser on his Mac, any youtube.com page, only reading. Is the Mac off: `WebSearch` gives only a weak picture, say so. Do not open YouTube with anything else.
Load the browser tools, open `https://www.youtube.com`, paste the whole file `library/tools/wave_scan.js` once into the page (`javascript_tool`), then one call after the other (each under 30 seconds):
```
await W.latest('toi')          newest films of TOI · await W.latest('miko') · await W.latest('UC…') for every channel below
await W.langs()                the same question in eight other languages, this week
await W.scan(W.words.slice(0,16))   then   await W.scan(W.words.slice(16))
await W.size()                 again until "left" is 0: how many subscribers each channel has
W.waves()                      sentences that two or more channels share
W.alone()                      single films that run away on a small channel: tomorrow's waves
await W.check('name',['search 1','search 2'],/pattern/i)      one sentence: how old, how many, how crowded, which stage
```
A call that ends with "context destroyed" or nothing: the page has reloaded, paste the file again. YouTube asks for a check: stop, tell him, try later.
**Channels that had ideas first, look at the newest films of each:** What1fy `UCGOm49IO4nPkOmBhNPm84IA`, À ta place `UCpfFqdAZBU3qexQmmaI1W8A` (French), Kokishin `UCVzGbRfZAzHE0iKBuTLni0g`, Lenda Studio `UCreVR5zhEAE-cm64JrtKy2Q` (Portuguese), FrabyESP `UCsQ7shYAbcbzBIZV9Mccq0g` (Spanish), Zendro `UCj5doSmkbFy_VuqMSngyquw` (Spanish), IFNation `UCjXCoo0SOXZD8BFgb5ABlMg`. Add a channel when two of its sentences were copied by others.
**Check every candidate twice:** the narrow sentence and its whole family (its first three words). The more crowded answer counts.
| Stage | Means | What we do |
|---|---|---|
| **EARLY** | 2 to 7 channels under 50,000 subscribers passed 100,000 views in 7 days, the first at most a week ago, no film over 5 million | **take it first** |
| **OPEN** | an older sentence that still worked this week for two small channels, at most 12 uploads a day | good |
| **SEED** | one big film, nobody small has proved it | greatest chance, greatest risk. A film only with his word (`"seed_yes":"his words"` in `wave.json`), on autopilot too |
| **MIDDLE** | a giant is in it, or people pour in | only when there is nothing better, `"why_middle"` says why |
| **LATE** | over 25 uploads a day or over 7 small channels | never |
The limits stand in `library/tools/wave_stage.py`: correct them when our own results say something else.
**Then read two of the biggest films:** the thumbnail (`vidiq_get_images`, free) and the first minutes: what is the joke machine, what does the picture show in half a second?
**Write down:** all candidates into `library/waves.md` (newest on top, with date and hour), the chosen one into `VIDEO/wave.json` (form: `handbook/forms/wave.json`) with the blanks others have used.
**The scan is made new for every film, on the day itself** (owner, 29 December 2026, 9:50 am: "I don't want stale data. I want to hop on the trend asap"): titles left over from an older scan are never offered to him. On 29 December the favorite of the evening before had cooled down in 15 hours. **The film is public at most two days after the scan.** Is the scan older than a day and a half when the story starts: scan again (`step.py` stops).

## 2. Fill the blank (the team, 15 minutes)
Five `ideas` agents at once (about 12 minutes), each alone, each from another side: things children do every day · jobs · school and friends · fears and secrets · one free. Each gets as text: the pattern, its proof, how its two biggest films work, the used blanks, this page from here on, `log/episodes.md`. **They open no page and search nothing.** Each brings 3 titles: the title, the thumbnail in one line, 8 scenes in half a sentence each, how it ends, what speaks against it.
**THE BLANK IS A GLOBAL LEGEND (owner, 29 December 2026, 3:45 pm: "I want to attract global audience but i don't wanna 100% copy my friend's channel theme. We can use everything and use global legends or urban legends to fill in the blanks instead of japanese"):**
- **known in many countries by name or by picture** (Bloody Mary, Baba Yaga, Medusa, La Llorona, vampire, Yeti, the boogeyman), or so simple that ten words are enough. A legend of one country is welcome when its RULE is understood at once
- **the legend has a rule everybody can repeat** (say her name three times in the mirror, never look into her eyes, never open when she asks). The rule gives the danger, the joke and the episodes. That is why Mirkfall's monsters work
- **not Mirkfall's theme:** no Japanese legends, not "raised by urban legends", not "X was your mom and Y was your dad" with his monsters. All other title patterns are free
- **free old folklore only:** no Slender Man, Siren Head, SCP, no film or game monster. No god or holy figure of a living religion, nothing sacred of a living people (no Wendigo, no Skinwalker)
- scary look, warm heart, no blood, no child is ever hurt
- the everyday problem of "you" stays: the legend stands in the middle of a normal day

**A good blank:**
- **one word away from the base film** (Animal → PERSON, Town → SCHOOL, CALM → LAUGH). If the title needs an explanation, it is too far
- the pattern stays word for word, only the blank is ours, and one search for exactly this title finds nobody (main agent, `"same":0`)
- a child of ten knows the thing and sees at once what is funny or impossible about it; words of a six-year-old, often one extreme number
- **"you" are in the middle of it:** you have the power, you have the problem, or everything is about you. The biggest hits of our kind give "you" something: a power, a strength, a place where you are special. What may happen is free: a secret, a power, a strange town, a strange family, a rule
- **the problem behind it is an everyday one that every child on earth knows, told in one sentence** (owner, 29 December 2026); a topic whose problem must be explained is out
- at least 8 different everyday scenes, each another joke; one small, ordinary wish that the impossible thing makes difficult
- all of it comes back in the end and is needed
- one thumbnail that works without the title, and we can draw it
- never a brand, a living person or a figure that belongs to somebody. Folklore is free
**Before anybody judges, the main agent searches every title on YouTube** (`W.get('the title in small letters','CAMSAhAB')`, seconds): somebody has it, even with 100 views: out. (On 28 December all three judges had put a title first that two small channels already had.) Many agents think alike: five agents brought "Mom or Dad controls the sun or the weather" three times. That is a good sign for the title and one idea, not three.
**Three judges** (`checker`), each alone, put all titles in order and score them 0 to 10: would a stranger click it next to the three biggest films of the wave, is the blank new, 8 different funny scenes, simple, drawable. Then they see each other's lists, and each attacks the first place of the others. Nobody reaches 9 from all three: the best six are repaired word for word as the judges said and go to three **new** judges, only title and picture. Still nobody: the agents search again with what was missing. He gets the real scores. You decide and write down why (`team.md`, `## pitch`). The best that lost go into `ideas.md` with the date.

## 3. He picks
One message: the 3-4 best titles, the winner first, two sentences each: what happens, and the numbers behind it. `step.py VIDEO yes pitch "his words"` after his answer. He names a topic himself: no search, but tell him the stage of its sentence. He says no: the whole step again, a topic he turned down does not come back.
