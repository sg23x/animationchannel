#!/usr/bin/env python3
"""python3 library/tools/balance.py VIDEO [draft|final]   runs cut.py and says in which lines music and sounds come too close to the voice (less than 9 dB under it, in the range of speech)"""
import sys,os,runpy,numpy as np
from scipy.signal import butter,sosfilt
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.argv[1:] or sys.exit(__doc__);sys.argv=['cut.py']+sys.argv[1:];G=runpy.run_path(R+'/cut.py')
sos=butter(2,[250,4000],'bandpass',fs=48000,output='sos');v,m=sosfilt(sos,G['voice']),sosfilt(sos,G['mix']);r=lambda x:float(np.sqrt((x**2).mean())+1e-9);bad=[];D=[]
for l,(a,b) in zip(G['S'],G['T']):
    i,j=int(a*48000),int(b*48000);d=20*np.log10(r(v[i:j])/r(m[i:j]));D.append(d)
    if d<9: bad.append((l['id'],round(d,1),l['say'][:40]))
print('voice over the rest: middle',round(float(np.median(D)),1),'dB, lowest',round(min(D),1),'dB');[print('TOO LOUD',*b) for b in bad]
