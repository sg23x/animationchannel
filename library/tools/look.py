#!/usr/bin/env python3
"""python3 library/tools/look.py VIDEO OUTDIR [w=320] [moments=.12,.5,.92] [ids=1-115]   contact sheets of every scene straight from the drawing code, with the subtitles, no film needed
For the checker before the one render. About 1 second a picture. Two processes share the work."""
import sys,os,json,subprocess,cv2,numpy as np
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));v,o=sys.argv[1:3];A=dict(a.split('=') for a in sys.argv[3:]);w=int(A.get('w',320));M=A.get('moments','.12,.5,.92').split(',')
T=json.load(open(f'{R}/videos/{v}/timeline.json'));I=[q['id'] for q in T]
if 'ids' in A: a,b=(A['ids'].split('-')+[A['ids']])[:2];I=[i for i in I if int(a)<=i<=int(b)] if '-' in A['ids'] else [int(x) for x in A['ids'].split(',')]
os.makedirs(o,exist_ok=True);C=[I[k:k+20] for k in range(0,len(I),20)];P=[]
def go(k,c): return subprocess.Popen([sys.executable,f'{R}/library/render.py','stills',f'{o}/sheet{k+1}.jpg',v]+[f'{i}@{m}' for i in c for m in M],env={**os.environ,'w':str(w),'c':str(len(M)*2),'full':'1'},stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
q=list(enumerate(C));run=[]
while q or run:
    while q and len(run)<2: k,c=q.pop(0);run.append((k,go(k,c)))
    k,p=run.pop(0);out=p.communicate()[0]
    for l in out.splitlines():
        if 'ERR' in l or 'LOG' in l: print(l)
print(len(C),'sheets in',o)
