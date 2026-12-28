"""The new lines of the simple story in six takes (h to m); lines with "keep" come from takes a to g of the first story."""
import json,os
R=os.path.dirname(os.path.abspath(__file__));S=json.load(open(R+'/script.json'))['lines'];V=json.load(open(R+'/../../channel.json'))['voice']
G=dict(h=(10,18),i=(19,30),j=(31,41),k=(42,50),l=(51,69),m=(70,86));T={}
for n,(x,y) in G.items():
    L=[l for l in S if x<=int(l['id'])<=y and 'keep' not in l]
    T[n]=dict(voice=V,who='NARRATOR',ids=[l['id'] for l in L],text='\n\n'.join((f"[{l['dir']}] " if l.get('dir') else '')+(l.get('rec') or l['say']) for l in L))
json.dump(T,open(R+'/voice_takes.json','w'),ensure_ascii=False,indent=1)
for a,v in T.items(): print('=====',a,len(v['ids']),'lines',len(v['text']));print(v['text'])
print(sum(len(v['text']) for v in T.values()))
