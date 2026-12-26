#!/usr/bin/env python3
"""python3 library/tools/jumps.py VIDEO FILM.mp4   looks at every frame of the finished film and lists the moments inside a shot where a part of the picture changes at once: a cut (fine, if planned) or something that jumps (never fine). Each of them needs a reason (light, blink, hit, fade). Also black, frozen and flashing moments. About 90 seconds.
A small jump counts too: the picture is split in 12 x 6 fields, the strongest field decides. "big": the share of the whole picture that changed a lot."""
import sys,os,json,subprocess,numpy as np,where
d=where.find(sys.argv[1]);T=json.load(open(d+'/timeline.json'));W,H=384,160
p=subprocess.Popen(['ffmpeg','-v','error','-i',sys.argv[2],'-vf',f'crop=iw:ih*804/1080:0:ih*138/1080,scale={W}:{H}:flags=area,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE);pv=None;D=[];M=[];BR=[];B=[]
while True:
    b=p.stdout.read(W*H)
    if len(b)<W*H: break
    a=np.frombuffer(b,np.uint8).reshape(H,W).astype(np.int16);BR.append(a.mean())
    if pv is not None:
        q=np.abs(a-pv);x=q[:156].reshape(6,26,12,32).mean((1,3));D.append(x.max());M.append(q.mean());B.append((q>40).mean())
    else: D.append(0);M.append(0);B.append(0)
    pv=a
D,M,BR,B=map(np.array,(D,M,BR,B));print(len(D),'frames')
for q in T:
    a,b=round(q['t0']*24)+1,min(len(D),round(q['t1']*24));x,m,g=D[a:b],M[a:b],B[a:b]
    if len(x)<5: continue
    for i in range(len(x)):
        lo,hi=max(0,i-6),i+7
        one=x[i]>max(9,5*np.median(x)+4) and x[i]>=x[max(0,i-3):i+4].max()                                               # one field jumps (Nine Doors Deep)
        two=m[i]>3.2 and m[i]>2.6*np.median(m[lo:hi]) or g[i]>.05 and g[i]>3*np.median(g[lo:hi])+.02                       # the whole picture jumps (Last to Know)
        if one or two: print(f"{str(q['id']):6} {(a+i)/24:7.2f} s  frame {a+i:5}  in the shot {(i+1)/24:5.2f} s  field {x[i]:5.1f}  whole {m[i]:5.1f}  big {g[i]:.3f}  usual {np.median(x):4.1f}  {'CUT' if m[i]>9 else 'look'}")
    if BR[a:b].mean()<7: print(f"{str(q['id']):6} very dark: {BR[a:b].mean():.1f}")
    if np.median(m)<.03: print(f"{str(q['id']):6} almost nothing moves")
