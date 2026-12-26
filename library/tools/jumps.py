#!/usr/bin/env python3
"""python3 library/tools/jumps.py VIDEO FILM.mp4      compares every picture of a finished film with the one before and lists the jumps inside a shot. Each of them needs a reason (light, blink, hit, fade). About 90 seconds."""
import cv2,json,sys,os,glob,numpy as np
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
T=json.load(open(glob.glob(f'{R}/videos/{sys.argv[1]}*')[0]+'/timeline.json'));cuts={round(q['t0']*24) for q in T}
name=lambda f:next(q['id'] for q in reversed(T) if round(q['t0']*24)<=f)
c=cv2.VideoCapture(sys.argv[2]);p=None;D=[];i=0
while 1:
    ok,f=c.read()
    if not ok: break
    g=cv2.resize(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)[138:942],(320,134),interpolation=cv2.INTER_AREA)
    if p is not None:
        d=cv2.absdiff(g,p);D.append((i,float(d.mean()),float((d>40).mean())))
    p=g;i+=1
D=np.array(D);print(i,'frames')
med={}
for k,(f,m,b) in enumerate(D):
    f=int(f)
    if f in cuts: continue
    w=D[max(0,k-6):k+7,1];
    if m>3.2 and m>2.6*np.median(w) or b>.05 and b>3*np.median(D[max(0,k-6):k+7,2])+.02: print(name(f),'frame',f,round(f/24,2),'mean',round(m,1),'big',round(b,3))
