#!/usr/bin/env python3
"""python3 library/tools/rest.py VIDEO APPROVED_TIMELINE_LINES.json [.9]     the final voice is quicker than the free one: give the pictures their time back
He says yes to the film with the free voice, pace included. A shot that lost more than a tenth of its time gets it back as rest between the lines (a shot under 2.2 s gets all of it), at most .35 s inside a shot and .75 s after it.
Writes rest.json {line id: extra seconds before that line}, cut.py adds it in the final version. Run: cut.py VIDEO final, rest.py, cut.py VIDEO final."""
import sys,os,json,glob
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));d=glob.glob(f'{R}/videos/{sys.argv[1]}*')[0];K=float(sys.argv[3]) if len(sys.argv)>3 else .9
A={q['id']:q['t1']-q['t0'] for q in json.load(open(sys.argv[2]))};B=json.load(open(d+'/timeline_lines.json'));old=json.load(open(d+'/rest.json')) if os.path.exists(d+'/rest.json') else {}
if old: sys.exit('STOP: rest.json is there already, delete it and run cut.py first')
o={};left=[]
for q,n in zip(B,B[1:]):
    a=A.get(q['id'],0);b=q['t1']-q['t0'];m=(a if a<2.2 else a*K)-b
    if m<.04: continue
    I=q['lines'][1:];x=min(.35,m*.5/len(I)) if I else 0
    for i in I: o[i]=round(x,2)
    m-=x*len(I);e=min(.75,m);o[n['lines'][0]]=round(e,2)
    if m-e>.1: left.append((q['id'],round(m-e,2)))
json.dump(o,open(d+'/rest.json','w'));print(len(o),'rests,',round(sum(o.values()),1),'s in all, longest',max(o.values()),'| still short:',left)
