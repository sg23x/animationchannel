#!/usr/bin/env python3
"""python3 library/tools/nudge.py VIDEO OLDCOMMIT     after some lines changed: writes VIDEO/nudge.json, less than one picture of extra rest after each changed line, so that all shots of unchanged lines start on a whole picture and their finished pieces can be used again (copy them to their new number, then cloud_film.py). write_script.py of the video must read nudge.json (see video 4)."""
import json,subprocess,sys,os,where,numpy as np,soundfile as sf,math
from voicename import fname
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))));d=where.rel(where.find(sys.argv[1]))+'/';C=json.load(open(d+'cast.json'));new=json.load(open(d+'script.json'))['lines'];G=[subprocess.run(['git','show',sys.argv[2]+':'+p+'script.json'],capture_output=True,text=True).stdout for p in(d,'videos/'+d.split('/videos/')[1])];old=json.loads(G[0] or G[1] or sys.exit('STOP: this commit has no script of the video'))['lines']   # before 27 December 2026 the videos of Last to Know lay in videos/
def L(l):
    a,sr=sf.read(d+'audio/draft/'+fname(l,C),dtype='float32');a=a if a.ndim==1 else a.mean(1);k=np.where(np.abs(a)>.012)[0];return len(a[max(0,k[0]-int(.03*sr)):k[-1]+int(.08*sr)])/sr
to=tn=.35;N={}
for i,(o,n) in enumerate(zip(old,new)):
    if i: to+=o['gap'];tn+=n['gap']
    if i and o['say']==n['say'] and o['gap']==n['gap']:
        x=(tn-to)*24;k=math.ceil(x-1e-6)-x
        if k>1e-5 and k<1-1e-5: N[str(n['id'])]=round(k/24,6);tn+=k/24
    to+=L(o);tn+=L(n)
print(N,'film longer by',round(tn-to,3));P=json.load(open(d+'nudge.json')) if os.path.exists(d+'nudge.json') else {}
for k,v in P.items(): N[k]=round(N.get(k,0)+v,6)   # what an earlier round added stays
json.dump(N,open(d+'nudge.json','w'))
