"""Texts for the ONE final recording: one narrator, takes of about 25 lines. Copy into the folder of the video, then: python3 voice_takes.py
Reads script.json (say, dir) and channel.json (voice). Writes voice_takes.json {take: {voice, who, ids, text}}.
"dir" of a line = how it is said, a few words ("dry, amused"). Every second or third line at most: more makes the voice jump. Never whispers."""
import json,os
R=os.path.dirname(os.path.abspath(__file__));S=json.load(open(R+'/script.json'))['lines'];C=json.load(open(R+'/../../channel.json'));V=C['voice'];N=25
T={};k=[S[i:i+N] for i in range(0,len(S),N)]
if len(k)>1 and len(k[-1])<8: k[-2]+=k.pop()
for n,L in zip('abcdefghij',k): T[n]=dict(voice=V,who='NARRATOR',ids=[l['id'] for l in L],text='\n\n'.join((f"[{l['dir']}] " if l.get('dir') else '')+(l.get('rec') or l['say']) for l in L))
json.dump(T,open(R+'/voice_takes.json','w'),ensure_ascii=False,indent=1)
for a,v in T.items(): print(a,len(v['ids']),'lines',len(v['text']),'characters')
print('together',sum(len(v['text']) for v in T.values()),'characters, credits: about half of that')
