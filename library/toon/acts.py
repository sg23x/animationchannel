#!/usr/bin/env python3
"""WORDS AND PICTURES side by side: does every picture SHOW what its words say is happening? (owner, 29 December 2026, about 0:10 of ltk-009: "it says he looks up but he doesn't")
python3 library/toon/acts.py VIDEO      every picture with its words and what is drawn; >> marks words that name an action. Go through every >> line with a strip of that picture (film.py VIDEO strip OUT.jpg ID): looks up = the head goes up and we see what he sees; puts his hand on = the hand comes and lies there; is wet = the thing itself is wet; comes past = it moves past."""
import sys,os,json,re
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));sys.path.insert(0,R+'/library/tools');import where
A=r"look|turn|put|push|pull|take|give|hold|open|shut|clos|eat|laugh|clap|shout|say|says|ask|write|read|sit|stand|come|go|goes|fl(y|ies)|fall|drop|drip|wet|squeez|show|smil|cry|run|walk|jump|hang|melt|blow|stop|start|wait|think|nod|shak|hid|catch|throw|kick|knock|wave|point|sleep|wake|pour"
d=where.find(sys.argv[1]);n=0
for q in json.load(open(d+'/timeline.json')):
    w=' '.join(x['t'] for x in q.get('words',[]));m=re.findall(r"\b(?:"+A+r")\w*",w,re.I);k=bool(re.search(r"\b(?:"+A+r")\w*",w,re.I));n+=k
    print(('>> ' if k else '   ')+f"{q['id']:>5} {q['t0']:6.1f} s | {w} | {q.get('see','')[:90]}")
print(n,'pictures with an action in the words')
