#!/usr/bin/env python3
"""python3 library/tools/look.py VIDEO OUTDIR [w=320] [moments=.12,.5,.92] [ids=1-115 or s3,s9] [step=.5]   contact sheets of every scene straight from the drawing code, with the subtitles, no film needed
For the checker before the one render. About 1 second a picture. Two processes share the work."""
import sys,os,json,subprocess,where,cv2,numpy as np
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));v,o=sys.argv[1:3];A=dict(a.split('=') for a in sys.argv[3:]);w=int(A.get('w',320));M=A.get('moments','.12,.5,.92').split(',')
T=json.load(open(where.find(v)+'/timeline.json'));I=[q['id'] for q in T]
D={str(q['id']):q['t1']-q['t0'] for q in T};I=[str(i) for i in I]
if 'ids' in A: z=A['ids'].split(',');I=[i for x in z for i in ([j for j in I if int(x.split('-')[0])<=int(j)<=int(x.split('-')[1])] if '-' in x else [x])]
# step=.5: a picture every half second instead of fixed moments
G=[(i,[f'{(k+.5)*float(A["step"])/D[i]:.3f}' for k in range(max(1,int(D[i]/float(A['step']))))] if 'step' in A else M) for i in I]
Z=[f'{i}@{m}' for i,ms in G for m in ms];n=int(A.get('per',55 if 'step' in A else 60));col=int(A.get('c',5 if 'step' in A else len(M)*2))
os.makedirs(o,exist_ok=True);C=[Z[k:k+n] for k in range(0,len(Z),n)]
def go(k,c): return subprocess.Popen([sys.executable,f'{R}/library/render.py','stills',f'{o}/sheet{k+1:02d}.jpg',v]+c,env={**os.environ,'w':str(w),'c':str(col),'full':'1'},stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
q=list(enumerate(C));run=[]
while q or run:
    while q and len(run)<2: k,c=q.pop(0);run.append((k,go(k,c)))
    k,p=run.pop(0);out=p.communicate()[0]
    for l in out.splitlines():
        if 'ERR' in l or 'LOG' in l: print(l)
print(len(C),'sheets in',o)
