#!/usr/bin/env python3
"""Every shot of a FINISHED cartoon film as strips of 8 pictures a second, the first picture of a shot in red. python3 library/toon/motion.py VIDEO FILM.mp4 OUTDIR
About 45 sheets for 8:40 of film. Two checkers, half the sheets each. In ltk-008 this look found what the guard and three critics had missed (28 December 2026)."""
import sys,os,json,cv2,numpy as np
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));sys.path.insert(0,R+'/library/tools');import where
if len(sys.argv)<4: sys.exit(__doc__)
d=where.find(sys.argv[1]);OUT=sys.argv[3];os.makedirs(OUT,exist_ok=True)
TL=[q for q in json.load(open(d+'/timeline.json')) if q['id']!='close']
v=cv2.VideoCapture(sys.argv[2]);W,H,C,R=290,163,9,11;want={};F=round(v.get(cv2.CAP_PROP_FPS)) or 24;ST=max(1,round(F/8))   # films since ltk-009 have 60 pictures a second
for q in TL:
    a,b=round(q['t0']*F),round(q['t1']*F)
    fs=list(range(a,b-1,ST))+[b-1]
    for f in fs: want[f]=(q['id'],f==a)
rows=[];cur=[];k=0;cells=[]
while True:
    if not v.grab(): break
    if k in want:
        _,f=v.retrieve();f=cv2.resize(f,(W,H),interpolation=cv2.INTER_AREA);i,first=want[k];s=f'{i} {k/F:.2f}' if first else f'{k/F:.2f}'
        cv2.rectangle(f,(0,0),(9*len(s),17),(0,0,200) if first else (0,0,0),-1);cv2.putText(f,s,(3,13),0,.45,(255,255,255),1,cv2.LINE_AA);cells.append(f)
    k+=1
n=C*R
while len(cells)%n: cells.append(cells[-1]*0+40)
for j in range(0,len(cells),n): cv2.imwrite(f'{OUT}/{j//n+1:02d}.jpg',np.vstack([np.hstack(cells[j+i:j+i+C]) for i in range(0,n,C)]),[1,84])
print(len(cells)//n,'sheets')
