#!/usr/bin/env python3
"""WORDS AND PICTURES side by side: does every picture SHOW what its words say is happening? (owner, 29 December 2026, about 0:10 of ltk-009: "it says he looks up but he doesn't")
python3 library/toon/acts.py VIDEO [12a 12b]   every picture with its words and what is drawn; >> marks words that name an action. Go through every >> line with a strip of that picture (film.py VIDEO strip OUT.jpg ID): looks up = the head goes up and we see what he sees; puts his hand on = the hand comes and lies there; is wet = the thing itself is wet; comes past = it moves past.
At the end REVIEW: pictures that promise an action (shots.md or S.does) and show no trace of it: bend, squeeze, look up, reach, walk. Measured on the people, not on the camera. It warns, it stops nothing, and no warning is NO proof of good acting: look at the strips.   strict = ends with 1 when there is a warning (for tests)"""
import sys,os,json,re
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));sys.path[:0]=[R+'/library/tools',R+'/library/toon'];import where,film
A=r"look|turn|put|push|pull|take|give|hold|open|shut|clos|eat|laugh|clap|shout|say|says|ask|write|read|sit|stand|come|go|goes|fl(y|ies)|fall|drop|drip|wet|squeez|show|smil|cry|run|walk|jump|hang|melt|blow|stop|start|wait|think|nod|shak|hid|catch|throw|kick|knock|wave|point|sleep|wake|pour"
a=[x for x in sys.argv[1:] if x!='strict']
if not a: sys.exit(__doc__)
d=where.find(a[0]);only=a[1:];n=0
for q in json.load(open(d+'/timeline.json')):
    if only and q['id'] not in only: continue
    w=' '.join(x['t'] for x in q.get('words',[]));k=bool(re.search(r"\b(?:"+A+r")\w*",w,re.I));n+=k
    print(('>> ' if k else '   ')+f"{q['id']:>5} {q['t0']:6.1f} s | {w} | {q.get('see','')[:90]}")
print(n,'pictures with an action in the words')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b,g,bad=film.page(p,where.rel(d));T=g.evaluate('L=>acts(L)',only);b.close()
print('\nREVIEW (warnings, not faults. The guard looks for the impossible, this looks for what is missing)')
W=[(t['id'],m) for t in T for m in t['warn']]
for i,m in W: print(f'WARN  {i}  {m}')
for t in T:
    for m in t['eyes']: print(f"look  {t['id']}  {m}")
C={k:sum(t['cam']==k for t in T) for k in('lock','move','reveal','old')};print(f"{len(T)} pictures, {sum(len(t['promises']) for t in T)} promises, {len(W)} without a trace. Camera: {C['lock']} locked, {C['move']} moves, {C['reveal']} reveals, {C['old']} with the old S.cam")
print('No warning says nothing about good acting. Look at the strips: preparation, contact, farthest pose, recovery, hold.')
sys.exit(1 if 'strict' in sys.argv and W else 0)
