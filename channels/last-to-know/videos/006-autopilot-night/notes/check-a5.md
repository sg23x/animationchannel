# Picture check A, fifth look, ltk-006, s25b, s53a, s53b, 27 December 2026, sheets of 20:45
How it was looked at: `/tmp/sheets4`, all pictures of these three shots (8 a second), then larger, s25b as a strip with the cut to s26a. Files of 20:44, unchanged during the look. `guard.json` (20:44, 170 scenes, 0 faults) fits them, I read it and did not run it again.

## Table for check.md
| scene | who or what moves, and why | verdict |
|---|---|---|
| s25b | the old man sits with his bag, the car comes and passes on its lane, he lifts his hand and waves at it to the end | ok |
| s53a | two police cars and the white car stand, lights blink, stripe now below the hood, tree behind the white car | ok |
| s53b | the police cars closer, lights blink | ok |

C in s53a, no must: the tail lights of the white car hang out under the new stripe like two small red drops (about 8 points high in the full picture). | world6.js, `auto`: `y=h1-(k?.48:.28)` instead of `y=h1-.28`.

## Outside my three shots, seen on the same sheet
**s83a, B, new, came with the lower stripe:** the stripe runs through the upper edge of the word AMBULANCE, red on red, the tops of the letters are gone. This is the shot where the viewer reads what the white car is. | b.js, s83a: `R.card(.05,.52,.95,g=>T(g,'AMBULANCE',0,0,340,` instead of `R.card(.05,.62,.95,g=>T(g,'AMBULANCE',0,0,390,`.
Both repairs were tried in a copy under /tmp: the word stands free below the stripe, first and last picture, guard on s53a, s82b, s83a 0 faults. The other shots on the sheets were not judged.

**Verdict for s1a to s53b: pass.** Every shot has been looked at, no A or B fault is open. Pictures 9 out of 10.
