#!/usr/bin/env python3
"""python3 library/tools/split.py VIDEO [SOURCE]      makes VIDEO/timeline.json out of the shot list VIDEO/shots.md and the timeline of SOURCE (or VIDEO/timeline_lines.json: one entry per line of the script).
A line of shots.md: "s9b @BUT | picture": shot s9b begins on the word BUT of line s9 (":2" the second time). First shot of a line: no word. "@+1.5": 1.5 s after the last word of the line, "@-1": 1 s before the end: for silent pictures after a line.
Where the shots have names like b8b already, the second picture is called b8b_2: "b8b_2 @BUT | picture". cut.py runs this again by itself: a fresh timeline.json is kept as timeline_lines.json."""
import sys,os,json,re,glob,shutil,where
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));fd=where.find
d=fd(sys.argv[1]);src=d+'/timeline_lines.json'
if len(sys.argv)>2: shutil.copy(fd(sys.argv[2])+'/timeline.json',src)
# fresh from cut.py: every line stands in one shot only. Already split: leave timeline_lines.json alone
if len(sys.argv)<3 and (lambda N:len(N)==len(set(N)))([i for q in json.load(open(d+'/timeline.json')) for i in q['lines']]): shutil.copy(d+'/timeline.json',src)
T=json.load(open(src));S={};ord=[];ID={str(q['id']) for q in T}
for l in open(d+'/shots.md'):
    m=re.match(r'^([a-z]+\d+[a-z]?)(_\d)?(?:\s+@(\S+))?\s*\|\s*(.+)',l)
    if m and (m[1] in ID or m[2]): S.setdefault(m[1],[]).append((m[1]+(m[2] or ''),m[3],m[4]));continue
    m=re.match(r'^(s\d+)([a-z]?)(?:\s+@(\S+))?\s*\|\s*(.+)',l)
    if m: S.setdefault(m[1],[]).append((m[1]+m[2],m[3],m[4]))
o=[];bad=[];short=[];EX=where.since(d,'cut_on_word')
for q in T:
    if q['id'] not in S:
        if q['id']!='close': bad.append(q['id'])
        o.append(q);continue
    W=[w for s in q['subs'] for w in s['w']];cuts=[]
    for i,(sid,w,_) in enumerate(S[q['id']]):
        if i==0: cuts.append(q['t0']);continue
        if not w: sys.exit(f'STOP {sid}: no word for the cut')
        if re.match(r'[+-][\d.]+$',w):
            v=float(w);cuts.append(round((([s for s in q['subs'] if not s['w'][0].get('x')][-1]['e']-.3 if v>=0 and w[0]=='+' else q['t1'])+v)*24)/24);continue
        k=1
        if re.search(r':\d$',w): w,k=w[:-2],int(w[-1])
        c=[x for x in W if x['t']==w] or [x for x in W if re.sub(r'\W','',x['t'])==re.sub(r'\W','',w)]
        if len(c)<k: sys.exit(f'STOP {sid}: word {w} ({k}) is not in the line: '+' '.join(x['t'] for x in W))
        x=c[k-1];pv=[y for y in W if y['s']<x['s']][-1:]
        # a picture changes in the rest between two words. No rest (no comma, no full stop before it): exactly where the new word begins, never in the last sound of the word before (channel.json "cut_on_word", hard rule of cutting)
        cuts.append(round((x['s']-(0 if EX and pv and pv[0]['t'][-1] not in '.,?!:;' else .07))*24)/24)
    cuts.append(q['t1'])
    if any(b<=a for a,b in zip(cuts,cuts[1:])): sys.exit(f"STOP {q['id']}: cuts out of order {cuts}")
    for i,(sid,_,_) in enumerate(S[q['id']]):
        if cuts[i+1]-cuts[i]<.75: short.append((sid,round(cuts[i+1]-cuts[i],2)))
        o.append({**q,'id':sid,'t0':cuts[i],'t1':cuts[i+1]})
json.dump(o,open(d+'/timeline.json','w'),ensure_ascii=False)
L=[q['t1']-q['t0'] for q in o];print(len(o),'shots, mean',round(sum(L)/len(L),2),'s, longest',sorted([(round(b-a,1),i) for a,b,i in [(q['t0'],q['t1'],q['id']) for q in o]])[-8:]);print('lines without a shot:',bad);print('shorter than .75 s:',short)
gone=[q['id'] for q in T if q['id'] in S and S[q['id']][0][0].startswith(q['id']+'_')]
if gone: sys.exit('STOP: the first picture of these lines is not in the list, add "ID | stays": '+' '.join(gone))
