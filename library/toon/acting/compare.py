#!/usr/bin/env python3
"""BEFORE | AFTER: the pictures of ltk-009 (only read) beside the same moments with acting. Silent.
python3 library/toon/acting/compare.py OUTDIR [fps=30]     OUTDIR/before_after.mp4, strip_….jpg (both rows at the same seconds), phone.jpg (as big as on a phone)"""
import sys,os,json,base64,subprocess
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))));sys.path[:0]=[R+'/library/tools',R+'/library/toon'];import where,film,cv2,numpy as np
from playwright.sync_api import sync_playwright
if len(sys.argv)<2: sys.exit(__doc__)
OUT=sys.argv[1];os.makedirs(OUT,exist_ok=True);FPS=int(next((x[4:] for x in sys.argv if x.startswith('fps=')),30));REEL='library/toon/acting/videos/reel'
PAIRS=[('1b','n1b','1b  the squeeze'),('5a','n5a','5a  the splash'),('6a','6a','6a  the crowd (unchanged)'),('6b','n6b','6b  he looks up'),('50a','50a','50a  sleeves (unchanged)'),('50b','n50b','50b  both bend'),(None,'n1s','quiet reaction, camera locked')]
dec=lambda s:cv2.imdecode(np.frombuffer(base64.b64decode(s.split(',')[1]),np.uint8),1)
def tag(im,t,x=14,y=34,s=.8): (w,h),_=cv2.getTextSize(t,0,s,2);cv2.rectangle(im,(x-8,y-h-9),(x+w+8,y+9),(30,20,20),-1);cv2.putText(im,t,(x,y),0,s,(255,255,255),2,cv2.LINE_AA);return im
with sync_playwright() as p:
    b0,g0,_=film.page(p,where.rel(where.find('ltk-009')));b1,g1,bad=film.page(p,REEL)
    dur={q['id']:q['t1']-q['t0'] for q in json.load(open(R+'/'+REEL+'/timeline.json'))}
    ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate',str(FPS),'-i','-','-vf','format=yuv420p','-c:v','libx264','-crf','19','-movflags','+faststart',OUT+'/before_after.mp4'],stdin=subprocess.PIPE);ph=[]
    for o,n,name in PAIRS:
        N=round(dur[n]*FPS);A=[];Q=[]
        for i in range(N):
            l=i/FPS;f1=dec(g1.evaluate(f'window.at("{n}",{l})'));f0=dec(g0.evaluate(f'window.at("{o}",{l})')) if o else None;w,h=960,540;v=np.full((640,1920,3),(38,28,28),np.uint8)
            if o: v[60:600,:w]=cv2.resize(f0,(w,h),interpolation=cv2.INTER_AREA);v[60:600,w:]=cv2.resize(f1,(w,h),interpolation=cv2.INTER_AREA);tag(v,'BEFORE');tag(v,'AFTER',w+14)
            else: v[60:600,480:480+w]=cv2.resize(f1,(w,h),interpolation=cv2.INTER_AREA);tag(v,'NEW')
            tag(v,f'{name}   {l:.2f} s',700,628,.7);ff.stdin.write(cv2.imencode('.jpg',v,[1,95])[1].tobytes());A.append((l,f0,f1))
        K=[round(j*(N-1)/7) for j in range(8)];rows=[]
        for r,t in ((1,'before'),(2,'after')):
            if r==1 and not o: continue
            rows.append(np.hstack([tag(cv2.resize(A[k][r],(480,270),interpolation=cv2.INTER_AREA),f'{t} {A[k][0]:.2f} s',10,258,.5) for k in K]))
        S=np.vstack(rows);cv2.imwrite(f'{OUT}/strip_{n}.jpg',np.vstack([S[:,:1920],S[:,1920:]]),[1,88]);m=A[K[4]][2];ph.append(cv2.resize(m,(390,219),interpolation=cv2.INTER_AREA));print(name,N,'frames',flush=True)
    ff.stdin.close();assert ff.wait()==0;cv2.imwrite(OUT+'/phone.jpg',np.hstack(ph[:4]),[1,90]);b0.close();b1.close();print('ERR' if bad else 'OK',bad[:3])
