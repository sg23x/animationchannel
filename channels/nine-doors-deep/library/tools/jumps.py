#!/usr/bin/env python3
"""python3 library/tools/jumps.py VIDEO FILM.mp4   looks at every frame of the finished film and lists the moments inside a shot where a part of the picture changes at once: a cut (fine, if planned) or something that jumps (never fine). Also black, frozen and flashing moments.
A small jump counts too: the picture is split in 12 x 6 fields, the strongest field decides."""
import sys,os,json,glob,subprocess,numpy as np
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));d=glob.glob(f'{R}/videos/{sys.argv[1]}*')[0];T=json.load(open(d+'/timeline.json'));W,H=384,160
p=subprocess.Popen(['ffmpeg','-v','error','-i',sys.argv[2],'-vf',f'crop=iw:ih*804/1080:0:ih*138/1080,scale={W}:{H}:flags=area,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE);pv=None;D=[];M=[];BR=[]
while True:
    b=p.stdout.read(W*H)
    if len(b)<W*H: break
    a=np.frombuffer(b,np.uint8).reshape(H,W).astype(np.int16);BR.append(a.mean())
    if pv is not None:
        x=np.abs(a-pv)[:156].reshape(6,26,12,32).mean((1,3));D.append(x.max());M.append(x.mean())
    else: D.append(0);M.append(0)
    pv=a
D,M,BR=map(np.array,(D,M,BR));print(len(D),'frames')
for q in T:
    a,b=round(q['t0']*24)+1,min(len(D),round(q['t1']*24));x=D[a:b]
    if len(x)<5: continue
    for i in np.where(x>np.maximum(9,5*np.median(x)+4))[0]:
        n=x[max(0,i-3):i+4];
        if x[i]<n.max(): continue
        print(f"{q['id']:6} {i/24:5.2f} s  field {x[i]:5.1f}  whole {M[a+i]:5.1f}  usual {np.median(x):4.1f}  {'CUT' if M[a+i]>9 else 'look'}")
    if BR[a:b].mean()<7: print(f"{q['id']:6} very dark: {BR[a:b].mean():.1f}")
    if np.median(M[a:b])<.03: print(f"{q['id']:6} almost nothing moves")
