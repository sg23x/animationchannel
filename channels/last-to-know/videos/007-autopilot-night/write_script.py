#!/usr/bin/env python3
"""Writes script.json and the page in story.md out of lines.py. python3 write_script.py [OUTDIR for a blind listener]"""
import json,os,re,sys
from lines import*
NUM=[]
FX={}
VFX={}
P0=os.path.dirname(os.path.abspath(__file__));NUDGE=json.load(open(P0+'/nudge.json')) if os.path.exists(P0+'/nudge.json') else {}
lines=[]
for n,x in enumerate(A,1):
    p,s,t,g=x[:4];v=t;g=round(g+NUDGE.get(str(n),0),6)
    for a,b in NUM: v=v.replace(a,b)
    l=dict(id=n,part=p,speaker=s,say=t,gap=g,shot=f's{n}')
    if len(x)>4 and x[4]: l['see']=x[4]
    if len(x)>5: l['tag']=x[5]
    if n in FX: l['fx']=FX[n]
    if t in VFX: l['fx']=VFX[t]
    if v!=t: l['voice']=v[0].upper()+v[1:]
    lines.append(l)
lines[-1]['tail']=TAIL
json.dump(dict(title=TITLE,twist=TWIST,clues=CLUES,lines=lines,hook_short=SHORT),open(P0+'/script.json','w'),ensure_ascii=False,indent=1)
w=[len(l['say'].split()) for l in lines];FULL=[];tot=sum(len(l.get('voice',l['say']).split()) for l in lines)
print(len(lines),'lines',tot,'spoken words, longest',max(w),[(l['id'],x) for l,x in zip(lines,w) if x>16]);print('says/asks:',[l['id'] for l in lines if not l['speaker'] and re.search(r'\b(says|asks|tells|whispers|answers)\b',l['say'])])
print('narrator',sum(len(l['say'].split()) for l in lines if not l['speaker']),'words, others',sum(len(l['say'].split()) for l in lines if l['speaker']),'| silent pictures over 2 s:',sum(1 for l in lines if l['gap']>=2),round(sum(l['gap'] for l in lines if l['gap']>=2)),'s')
t=0
for p in HEAD:
    q=[l for l in lines if l['part']==p];n=sum(len(l.get('voice',l['say']).split()) for l in q)/2.75+sum(l['gap'] for l in q);print(p,HEAD[p],f'{int(t//60)}:{int(t%60):02}',round(n),'s');t+=n
print('about',f'{int(t//60)}:{int(t%60):02}')
if len(sys.argv)>1:
    o=sys.argv[1];os.makedirs(o,exist_ok=True)
    for p in HEAD: open(f'{o}/{p}.txt','w').write('\n'.join(f"{l['speaker'] or 'NARRATOR'}: {l['say']}" for l in lines if l['part']==p)+'\n')

# the page in story.md, always the same words as the script
P=[];M0=0
for p in HEAD:
    b=[]
    for l in lines:
        if l['part']!=p: continue
        if l.get('see'): b.append(f"*({l['see']})*")
        b.append((f"**{l['speaker']}:** " if l['speaker'] else '')+l['say'])
    P.append(f"### {p}. {HEAD[p].capitalize()}\n"+'\n'.join(b))
f=P0+'/story_notes.md';open(P0+'/story.md','w').write((open(f).read() if os.path.exists(f) else '')+'\n## The page, the same words as the script\n'+'\n\n'.join(P)+'\n'+END+'\n')
os.makedirs(P0+'/blind',exist_ok=True)
for i,p in enumerate(P,1): open(f'{P0}/blind/{i}.md','w').write(p.split('\n',1)[1]+('\n'+END if i==len(P) else '')+'\n')
