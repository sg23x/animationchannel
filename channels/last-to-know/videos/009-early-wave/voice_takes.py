"""The seven takes of the one narrator, cut where a new day or place begins. python3 voice_takes.py"""
import json,os
R=os.path.dirname(os.path.abspath(__file__));S=json.load(open(R+'/script.json'))['lines'];V=json.load(open(R+'/../../channel.json'))['voice']
G=dict(a=(1,17),b=(18,35),c=(36,54),d=(55,74),e=(75,101),f=(102,125),g=(126,155));T={}
for n,(x,y) in G.items():
    L=[l for l in S if x<=int(l['id'])<=y]
    T[n]=dict(voice=V,who='NARRATOR',ids=[l['id'] for l in L],text='\n\n'.join((f"[{l['dir']}] " if l.get('dir') else '')+(l.get('rec') or l['say']) for l in L))
json.dump(T,open(R+'/voice_takes.json','w'),ensure_ascii=False,indent=1)
for a,v in T.items(): print(a,len(v['ids']),'lines',len(v['text']),'characters')
print(sum(len(v['text']) for v in T.values()))
