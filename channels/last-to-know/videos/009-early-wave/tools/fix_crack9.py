#!/usr/bin/env python3
"""Line 9, "With the whole SKY in it.": the recording (take A) has a voice crack of 0.05 s between "whole" and "SKY" (the pitch jumps from 150 to 662 Hz; the owner heard it, 29 December 2026: "0:23 audio issue").
Cuts it out of audio/final/9.wav, joins the two sides in the same phase and puts the missing time into the pause between the two sentences, so that no picture moves. Run it once after split_voice.py. 0 credits."""
import os,json,numpy as np,soundfile as sf,shutil
V=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';f=V+'audio/final/9.wav';bak=V+'audio/raw/9_with_crack.wav'
if not os.path.exists(bak): shutil.copy(f,bak)
a,sr=sf.read(bak);n=int(.010*sr);i=int(3.070*sr);j=int(3.156*sr)          # i: the last clean wave of "whole", j: just before the S of "SKY"
w=.5-.5*np.cos(np.linspace(0,np.pi,n));x=np.concatenate([a[:i-n],a[i-n:i]*(1-w)+a[j-n:j]*w,a[j:]]);gone=len(a)-len(x)
p=int(2.40*sr);x=np.concatenate([x[:p],np.zeros(gone),x[p:]]);sf.write(f,x,sr);print('cut',round(gone/sr*1000),'ms, same length:',len(a)==len(x))
