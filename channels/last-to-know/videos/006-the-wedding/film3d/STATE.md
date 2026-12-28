# Video 6, final film: state (28 Dec 2026, 04:45 IST)
- All 93 shots are written: shots_a (Daniel), b (crowd, clock), c (hands, phones), d (people), e (beach, hole, message), f (old woman's phone, birthday), g (chain, pull, end). Helpers: bits.py, beach.py, shot_hands.py, shot_heel.py, selfie.py, pics.py (phone pictures).
- 13 = run clip r 0-59, 61 = e 0-33 + f 0-54, 69 = pieces of 1, 11, 13, 41. These are not drawn again.
- The Mac draws from "3D speed test/queue" (NNN.job: `film3d.py w SHOT full` or `w SHOTS strip 13`), pictures in Movies/Channel Studio 3D/wedding/out and strip. Code goes there as in/cN.tgz + in/up.sh N.
- Next: look at strips, repair, wait for the pictures, then sound (../sound3d.py), mix, subtitles, shorts.

## 28 December, 10:10
- Checked 47 finished clips in strips. Repaired in the code (packs c24, c25): thumbs were on the wrong side of every hand (`RH_` in film.py), blobs instead of hands in shot 3, skin patches on the dresses (`offarm` in set3.py), guests without shoes (`FT`), Owen's legs and shoes when he lies on the floor (`prone`), the tear on the old hand, Maya's elbows in shot 10, sand with holes at the waterline.
- Thrown away and drawn again: 03, 09, 57, 29, 34 and 06 from picture 64 and 08 (jobs 2501-2507). Old pictures: Mac `old/bad28`, `old/badclip`.
- No Reel. Tall pictures only for the 3 Shorts. film3d.py on the Mac now tries a shot again by itself (AGAIN in the log).
- 28 December, 12:20: 12 more clips checked. Repaired: shot 31 showed the lower end of Owen's body (camera now starts higher, pictures 0-59 again, job 2508); guests who lean forward now bend from the hips, their feet stay on the floor (74-76, pack c27). Tall clips: `in/enct.sh SECONDS` on the Mac, `shorts3d.py` knows their first picture.
- 28 December, 15:50: 25 more clips checked, all fine except 64 (a piece of skin beside a guest's neck; `H.values()` in Crowd, pack c28): drawn again, job 2509.
- 28 December, 19:00: LONG FILM FINISHED: /tmp/long2.mp4 (6:03.75, checked in pictures and sound), copy on the Mac in `Desktop/Channel Studio/Videos`. Shot 81 is cut a little closer in join3d.py (end of a sleeve). Tall: 29 again (job 3141, hands without arms were visible under the railing), 44 second half closer. Next: enct.sh, stage, `shorts3d.py film s1|s2|s3 OUT`, checks, one message.
- 28 December, 20:35: all 3 Shorts finished (/tmp/f1-f3.mp4, sent to him). They wait for his "publish". The Mac has nothing left to draw.
