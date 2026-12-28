#!/usr/bin/env python3
"""python3 library/tools/srt.py VIDEO : subtitles.srt for YouTube out of timeline_lines.json (or timeline.json) and script.json, videos from number 3 on. The name stands in front when another person starts to talk."""
import json,re,sys,glob,os,where
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));V=where.find(sys.argv[1])+'/'
T=json.load(open(V+('timeline_lines.json' if os.path.exists(V+'timeline_lines.json') else 'timeline.json')));o=[];seen=set()
ts=lambda t:(lambda m:f"{m//3600000:02d}:{m//60000%60:02d}:{m//1000%60:02d},{m%1000:03d}")(round(t*1000))
S={l['id']:l for l in json.load(open(V+'script.json'))['lines']}
for q in T:
    if not q.get('lines') or q['lines'][0] in seen or not q['subs']: continue
    n=q['lines'][0];seen.add(n);say=S[n]['say'].split();M=[s for s in q['subs'] if s['who']==(S[n]['speaker'] or '')];E=[] if len(M)==len(q['subs']) or not M else [s for s in q['subs'] if s not in M];W=[w for s in (M if E else q['subs']) for w in s['w'] if not w.get('x')];assert len(say)==len(W),(n,len(say),len(W));P=[[]]
    for a,w in zip(say,W):
        P[-1].append((a,w));t=' '.join(x for x,_ in P[-1])
        if re.search(r'[.?!]$',a) and len(t)>14 or len(t)>36: P.append([])
    P=[p for p in P if p]
    if len(P)>1 and len(' '.join(x for x,_ in P[-1]))<13: x=P.pop();P[-1]+=x
    for p in P: o.append([p[0][1]['s'],p[-1][1]['e']+.3,' '.join(x for x,_ in p),S[n]['speaker']])
    for s in E: o.append([s['s'],s['e']+.3,(lambda t:t[:1]+t[1:].lower())(' '.join(w['t'] for w in s['w'])).replace(' i ',' I '),s['who']])   # a recording played on a phone
for a,b in zip(o,o[1:]): a[1]=min(a[1],b[0]-.03)
prev=None;out=[]
for i,(a,b,t,w) in enumerate(o,1): out.append(f"{i}\n{ts(max(0,a-.02))} --> {ts(b)}\n{(w+': ' if w and w!=prev else '')+t}\n");prev=w
open(V+'subtitles.srt','w').write('\n'.join(out));print(len(o),'subtitles for',len(seen),'lines, last ends at',ts(o[-1][1]),'| wrong order:',[x for x in o if x[1]<=x[0]][:3])
