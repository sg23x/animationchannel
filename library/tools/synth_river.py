#!/usr/bin/env python3
"""Sounds made for video 7 of Last to Know, by calculation, free, ours. python3 library/tools/synth_river.py
bell2 (a bicycle bell, two rings) bellfar (the same, far away in the rain) bellwood (through a wooden door) rain (on a window, loop) rainroof (on wood and water, loop) flood (a town siren, slow) busy (an engaged tone) wade (steps in deep water) gate (a big wooden door gives way, water rushes in) brushpaint oars"""
import os,subprocess,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/library/sounds/';SR=48000;rng=np.random.default_rng(17)
T=lambda d:np.arange(int(d*SR))/SR
def bp(x,lo,hi,o=2):
    if lo: x=sosfilt(butter(o,lo,'highpass',fs=SR,output='sos'),x)
    if hi: x=sosfilt(butter(o,hi,'lowpass',fs=SR,output='sos'),x)
    return x
noise=lambda d:rng.normal(0,1,int(d*SR))
def room(x,sec=1.,wet=.3,lo=150,hi=5000):
    n=int(sec*SR);ir=bp(rng.normal(0,1,n)*np.exp(-np.arange(n)/SR*6.9/sec),lo,hi);ir/=np.sqrt((ir**2).sum());y=np.concatenate([x,np.zeros(n)]);return y+wet*fftconvolve(y,ir)[:len(y)]
def save(n,x,peak=.8,out=.05,inn=.004):
    x=x-x.mean();k=int(out*SR);x[-k:]*=np.linspace(1,0,k);k=int(inn*SR);x[:k]*=np.linspace(0,1,k);x=x/np.abs(x).max()*peak
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','160k',f'{R}{n}.mp3'],stdin=subprocess.PIPE);p.communicate(x.astype(np.float32).tobytes());print(n,round(len(x)/SR,1),'s')
# one ring of a bicycle bell: a little hammer goes round and hits the cup about 22 times a second, then it rings out
def ring(f=2350,hits=9,rate=25):
    d=1.5;t=T(d);y=np.zeros_like(t)
    for i in range(hits):
        a=int((i/rate+.002*rng.uniform(-1,1))*SR);u=t[:len(t)-a];g=(.55+.45*np.sin(np.pi*(i+.5)/hits))
        for k,am,dc in((1,1,3.6),(1.006,.7,3.2),(2.41,.5,6),(4.1,.24,11),(5.9,.12,18)): y[a:]+=g*am*np.sin(2*np.pi*f*k*u+rng.uniform(0,6))*np.exp(-u*dc)*np.minimum(1,u*3000)
        n=int(.006*SR);y[a:a+n]+=2.2*bp(rng.normal(0,1,n),2500,9000)*np.linspace(1,0,n)
    return y
g=np.zeros(int(2.7*SR));r=ring();g[:len(r)]+=r;r=ring(2350,10);o=int(.78*SR);g[o:o+len(r)]+=r
save('sfx_bell2',room(g,.5,.08,600,7000),.7,.5)
save('sfx_bellfar',bp(room(g,1.6,.9,500,4200),500,3300),.5,.6)
save('sfx_bellwood',bp(room(g,.7,.45,300,2600),350,1900,3),.6,.5)
# rain: many small drops, a soft bed. The end runs into the beginning
def rainy(d,drops,lo,hi,bed):
    n=int(d*SR);x=bed*bp(rng.normal(0,1,n),900,7500)*(1+.12*np.sin(2*np.pi*2*T(d)/d))
    for _ in range(int(drops*d)):
        a=rng.integers(0,n);f=rng.uniform(lo,hi);m=int(rng.uniform(.008,.03)*SR);u=np.arange(m)/SR;q=rng.uniform(.1,1)**2*np.sin(2*np.pi*f*u)*np.exp(-u*220);i=(a+np.arange(m))%n;x[i]+=q*3
    return x
save('sfx_rain',rainy(10,240,900,4200,.16),.5,.02,.02);save('sfx_rainroof',rainy(10,330,300,1700,.12)+.25*bp(noise(10),80,400),.6,.02,.02)
# a town siren far away: up, hold, down
d=11.;t=T(d);f=260+190*np.clip(t/3.2,0,1)**.8-190*np.clip((t-7)/4,0,1)**1.2;p=2*np.pi*np.cumsum(f)/SR;s=(np.sin(p)+.5*np.sin(2*p)+.33*np.sin(3*p)+.2*np.sin(4.01*p))*np.clip(t/1.5,0,1)*np.clip((d-t)/2.5,0,1);save('sfx_flood',bp(room(s,2.2,1.0,150,2200),150,1700),.6,.8,.3)
# engaged
d=3.4;t=T(d);save('sfx_busy',bp((np.sin(2*np.pi*425*t)+.25*np.sin(2*np.pi*850*t))*((t%.74)<.37)*np.clip(((t%.74))*90,0,1),300,3000),.4)
# steps in deep water
d=4.2;s=.12*bp(noise(d),150,900)
for i in range(6):
    a=int((.1+i*.66)*SR);n=int(.6*SR);u=np.arange(n)/SR;q=bp(rng.normal(0,1,n),180,2600)*np.sin(np.pi*np.clip(u/.6,0,1))**1.5*(1+.8*np.sin(2*np.pi*rng.uniform(5,9)*u));s[a:a+n]+=q[:len(s)-a]
save('sfx_wade',room(s,.4,.15),.7,.3,.05)
# the big door: wood under tension, it gives, water rushes in
d=5.;t=T(d);s=np.zeros(int(d*SR))
for a,f0,f1,L in((0,150,230,.7),(.75,170,300,.6),(1.4,190,420,.5)):
    i=int(a*SR);n=int(L*SR);u=np.arange(n)/SR;f=f0+(f1-f0)*(u/L)**2+18*np.sin(2*np.pi*11*u);p=2*np.pi*np.cumsum(f)/SR;s[i:i+n]+=.8*np.sign(np.sin(p))*np.sin(np.pi*u/L)**.6
s=bp(s,120,2400);i=int(1.95*SR);n=int(.5*SR);u=np.arange(n)/SR;s[i:i+n]+=3.2*bp(rng.normal(0,1,n),40,500)*np.exp(-u*11);w=1.5*bp(noise(d),160,2400)*np.clip((t-1.95)/.25,0,1)*np.exp(-np.clip(t-2.2,0,9)*1.1)*(1+.4*np.sin(2*np.pi*4.3*t));save('sfx_gate',room(s+w,.6,.2),.85,.8)
# a brush on wood
d=2.2;t=T(d);save('sfx_brush',bp(noise(d),1400,6500)*(np.clip(np.sin(2*np.pi*.9*t),0,1)**1.3),.25,.2,.05)
# oars: two pulls in still water
d=5.;s=.05*bp(noise(d),200,900)
for a in(.2,2.6):
    i=int(a*SR);n=int(1.2*SR);u=np.arange(n)/SR;s[i:i+n]+=bp(rng.normal(0,1,n),200,1800)*np.sin(np.pi*u/1.2)**2*(1+.6*np.sin(2*np.pi*6*u));m=int(.18*SR);v=np.arange(m)/SR;s[i:i+m]+=.9*np.sin(2*np.pi*(190+240*v/.18)*v)*np.exp(-v*16)
save('sfx_oars',room(s,.5,.15),.6,.5,.05)
