#!/usr/bin/env python3
"""python3 library/tools/tall_cuts.py VIDEO FILM.mp4 OUTDIR   lays both sides of every cut of the short version next to each other (cuts1.jpg, cuts2.jpg) and lists the shots with sudden changes. Look at every pair before he sees the film."""
import sys,os,glob
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));sys.path.insert(0,R+"/library/tools");import where;VD=where.find(sys.argv[1]);os.makedirs(sys.argv[3],exist_ok=True)
import cv2,json,numpy as np
P=json.load(open(VD+'/shorts_full/p1.json'));F=sys.argv[2];c=cv2.VideoCapture(F);fr=[]
W,H=162,288;cuts=[round(s['p0']*24) for s in P['shots'][1:]];want={}
for i,f in enumerate(cuts): want[f-2]=(i,0);want[f+1]=(i,1)
C=8;rows=-(-len(cuts)//C);S=np.zeros((rows*(H+6),C*(2*W+10),3),np.uint8);f=0;pr=None;J=[]
sc=set(cuts)
while True:
    ok,g=c.read()
    if not ok: break
    q=cv2.resize(g,(180,320),interpolation=cv2.INTER_AREA).astype(np.int16)
    if pr is not None and f not in sc:
        d=np.abs(q-pr).max(2);m=float(d.mean());b=float((d>60).mean())
        if b>.03 or m>9: J.append((f,round(f/24,2),round(m,1),round(b,3)))
    pr=q
    if f in want:
        i,k=want[f];y=(i//C)*(H+6);x=(i%C)*(2*W+10)+k*(W+1);S[y:y+H,x:x+W]=cv2.resize(g,(W,H),interpolation=cv2.INTER_AREA)
        if not k: cv2.putText(S,f"{f/24:.1f}s",(x+3,y+14),0,.45,(0,255,255),1,cv2.LINE_AA)
    f+=1
h=(rows//2+1)*(H+6);cv2.imwrite(sys.argv[3]+'/cuts1.jpg',S[:h],[1,84]);cv2.imwrite(sys.argv[3]+'/cuts2.jpg',S[h:],[1,84]);print(S.shape,len(cuts))
G=[];
for j in J:
    s=next((s['q'] for s in P['shots'] if round(s['p0']*24)<=j[0]<round(s['p1']*24)),'last card');G.append((s,)+j)
o={}
for g in G: o.setdefault(g[0],[]).append(g[2:])
for k,v in o.items(): print(k,len(v),v[:4])
