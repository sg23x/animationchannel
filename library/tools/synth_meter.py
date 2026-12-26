#!/usr/bin/env python3
"""Sounds for video 2, made by calculation, free, ours. python3 library/tools/synth_meter.py   writes library/sounds/sfx_meter1..3, sfx_shot, sfx_linedead, sfx_drill, sfx_peel, sfx_sub"""
import os,subprocess,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/library/sounds/';SR=48000;rng=np.random.default_rng(11);T=lambda d:np.arange(int(d*SR))/SR
def bp(x,lo,hi,o=2):
    if lo: x=sosfilt(butter(o,lo,'highpass',fs=SR,output='sos'),x)
    if hi: x=sosfilt(butter(o,hi,'lowpass',fs=SR,output='sos'),x)
    return x
def room(x,sec=1.6,wet=.3,lo=150,hi=4500):
    n=int(sec*SR);ir=bp(rng.normal(0,1,n)*np.exp(-np.arange(n)/SR*6.9/sec),lo,hi);ir/=np.sqrt((ir**2).sum());y=np.concatenate([x,np.zeros(n)]);return y+wet*fftconvolve(y,ir)[:len(y)]
def save(n,x,peak=.7,out=.05):
    x=x-x.mean();k=int(out*SR);x[-k:]*=np.linspace(1,0,k);x=x/np.abs(x).max()*peak;p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','160k',f'{R}{n}.mp3'],stdin=subprocess.PIPE);p.communicate(x.astype(np.float32).tobytes());print(n,round(len(x)/SR,1),'s')
def clicks(d,rate):   # rate(t) clicks a second, by chance like the real thing
    x=np.zeros(int(d*SR)+SR//4);t=0
    while True:
        t+=rng.exponential(1/max(.3,rate(t)))
        if t>=d: break
        i=int(t*SR);n=int(.006*SR);u=np.arange(n)/SR;x[i:i+n]+=rng.uniform(.6,1)*np.sin(2*np.pi*rng.uniform(2600,3400)*u)*np.exp(-u*900)
    return x
save('sfx_meter1',room(clicks(6,lambda t:2.2),.9,.25));save('sfx_meter2',room(clicks(6,lambda t:3+t*t*1.4),.9,.25));save('sfx_meter3',room(clicks(5,lambda t:60+t*50),.9,.2),.6)
t=T(.6);s=bp(rng.normal(0,1,len(t)),80,7000)*np.exp(-t*34)+1.1*np.sin(2*np.pi*(70+60*np.exp(-t*30))*t)*np.exp(-t*12);save('sfx_shot',room(s,2.8,.55,90,3500),.9,.6)
t=T(1.8);s=np.where(t<.05,rng.normal(0,.5,len(t))*np.exp(-t*60),0)+np.where(t>.25,.10*np.sin(2*np.pi*425*t)*((t*1.6)%1<.5),0);save('sfx_linedead',bp(s,300,3200),.4,.1)
t=T(4);m=np.interp(t,np.arange(0,4.2,.08),rng.uniform(.6,1,53));s=(np.sign(np.sin(2*np.pi*88*t*(1+.03*np.sin(t*3))))*.25+bp(rng.normal(0,1,len(t)),500,3500)*.6)*m*np.clip(t/.3,0,1);save('sfx_drill',room(bp(s,70,3000),1.2,.4),.6,.5)
t=T(1.1);s=bp(rng.normal(0,1,len(t)),900,7000)*np.interp(t,np.arange(0,1.2,.03),rng.uniform(0,1,40)**2)*np.clip(t/.1,0,1)*np.clip((1.1-t)/.3,0,1);save('sfx_peel',s,.5)
t=T(9);s=np.sin(2*np.pi*41*t)*.6+np.sin(2*np.pi*61.5*t+1)*.3+bp(rng.normal(0,1,len(t)),30,160)*.7;s*=np.clip(t/2.5,0,1)*np.clip((9-t)/2.5,0,1);save('sfx_sub',s,.6,.5)
