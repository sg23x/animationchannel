#!/usr/bin/env python3
"""Sounds and music of Nine Doors Deep made by calculation, free, ours. python3 library/tools/synth.py   writes library/sounds/sfx_*.mp3 and music_deep.mp3, music_drums.mp3, music_dark.mp3, music_still.mp3
gong (door cards) stone (grinding) slam (stone gate) fire drip twang boom drum dig flies shimmer crumble sweep. The four pieces of music belong to video 1 of Nine Doors Deep."""
import os,subprocess,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/library/sounds/';SR=48000;rng=np.random.default_rng(7)
T=lambda d:np.arange(int(d*SR))/SR
def bp(x,lo,hi,o=2):
    if lo: x=sosfilt(butter(o,lo,'highpass',fs=SR,output='sos'),x)
    if hi: x=sosfilt(butter(o,hi,'lowpass',fs=SR,output='sos'),x)
    return x
noise=lambda d:rng.normal(0,1,int(d*SR))
def room(x,sec=1.8,wet=.35,lo=120,hi=4200):
    n=int(sec*SR);ir=bp(rng.normal(0,1,n)*np.exp(-np.arange(n)/SR*6.9/sec),lo,hi);ir/=np.sqrt((ir**2).sum());y=np.concatenate([x,np.zeros(n)]);return y+wet*fftconvolve(y,ir)[:len(y)]
def save(n,x,peak=.8,out=.05):
    x=x-x.mean();k=int(out*SR);x[-k:]*=np.linspace(1,0,k);x=x/np.abs(x).max()*peak
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','160k',f'{R}{n}.mp3'],stdin=subprocess.PIPE);p.communicate(x.astype(np.float32).tobytes());print(n,round(len(x)/SR,1),'s')
# gong
t=T(6);g=np.zeros_like(t)
for f,a,d in[(62,1,3.2),(93.5,.7,2.8),(124.8,.5,2.6),(171,.55,2.0),(219,.4,1.7),(287,.33,1.4),(352,.22,1.1),(431,.18,.9),(540,.12,.7),(663,.09,.55),(812,.06,.4)]:
    g+=a*np.sin(2*np.pi*f*t*(1+.0025*np.exp(-t*2))+rng.uniform(0,6))*np.exp(-t/d)*(1-np.exp(-t*(18+f/14)))*(1+.18*np.sin(2*np.pi*(1.1+f/300)*t))
g+=.5*bp(noise(6),200,1600)*np.exp(-t*9);save('sfx_gong',room(g,2.6,.4),.85,.6)
# stone
t=T(2.4);e=np.clip(t/.25,0,1)*np.clip((2.4-t)/.4,0,1);w=np.interp(t,np.arange(0,2.6,.05),rng.uniform(.35,1,52));s=bp(noise(2.4),40,520)*w*e+.35*bp(noise(2.4),700,2600)*w**3*e;save('sfx_stone',room(s,1.2,.3),.7)
t=T(1.6);s=np.sin(2*np.pi*(46+40*np.exp(-t*22))*t)*np.exp(-t*4.2)*1.3+bp(noise(1.6),60,900)*np.exp(-t*16)*.9+.25*bp(noise(1.6),1500,5000)*np.exp(-t*30);save('sfx_slam',room(s,2.8,.5),.95,.5)
# fire
d=9;t=T(d);s=.35*bp(noise(d),90,700)*(1+.4*np.interp(t,np.arange(0,d+.2,.1),rng.uniform(-1,1,int(d*10)+2)))
for _ in range(150):
    i=rng.integers(0,len(t)-4000);n=rng.integers(200,2600);s[i:i+n]+=rng.uniform(.3,2.4)*bp(rng.normal(0,1,n),900,7000)*np.exp(-np.arange(n)/n*7)
save('sfx_fire',s,.6,.5)
# drip
t=T(.5);f=700+900*np.clip(t/.05,0,1);s=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*26)*np.clip(t/.004,0,1);save('sfx_drip',room(s,2.2,.6,300,6000),.6,.4)
# twang and arrow
t=T(.9);s=sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,a,k in[(98,1,9),(197,.6,12),(301,.35,16),(588,.2,24)])+.8*bp(noise(.9),900,6000)*np.exp(-t*40)+.35*bp(noise(.9),1800,9000)*np.exp(-((t-.13)/.07)**2);save('sfx_twang',room(s,.9,.3),.85)
t=T(2.2);save('sfx_boom',np.sin(2*np.pi*(38+46*np.exp(-t*14))*t)*np.exp(-t*2.3)+.2*bp(noise(2.2),60,400)*np.exp(-t*20),.95,.3)
def taiko(v=1,f0=68):
    t=T(1.1);return v*(np.sin(2*np.pi*(f0+52*np.exp(-t*30))*t)*np.exp(-t*6.5)+.5*np.sin(2*np.pi*f0*1.59*t)*np.exp(-t*11)+.5*bp(noise(1.1),200,2400)*np.exp(-t*75))
save('sfx_drum',room(taiko(),1.6,.35),.9,.3)
t=T(.7);s=bp(noise(.7),250,3200)*np.exp(-((t-.10)/.05)**2)+.5*bp(noise(.7),500,2200)*np.exp(-((t-.34)/.10)**2)+.6*np.sin(2*np.pi*90*t)*np.exp(-t*30);save('sfx_dig',s,.6)
# flies
d=5;t=T(d);s=np.zeros_like(t)
for f0 in(174,196,221):
    f=f0*(1+.07*np.interp(t,np.linspace(0,d,40),rng.uniform(-1,1,40)));ph=np.cumsum(f)/SR;a=np.clip(np.interp(t,np.linspace(0,d,20),rng.uniform(-.2,1,20)),0,1);s+=a*(2*(ph%1)-1)
save('sfx_flies',bp(s,300,2600),.4,.6)
# shimmer, crumble, sweep
d=3.2;t=T(d);s=sum(rng.uniform(.3,1)*np.sin(2*np.pi*f*t)*np.exp(-np.clip(t-o,0,9)*rng.uniform(1.6,3))*np.clip((t-o)/.02,0,1) for f,o in[(1174.7,0),(1568,.12),(1760,.22),(2349,.35),(2637,.5),(3136,.66),(3520,.85)]);save('sfx_shimmer',room(s,2.4,.6,400,8000),.5,.6)
d=2.8;t=T(d);s=np.zeros_like(t)
for _ in range(420):
    i=int(min(.93,rng.beta(1.6,2.2))*(len(t)-3000));n=rng.integers(120,1500);s[i:i+n]+=rng.uniform(.1,1)*bp(rng.normal(0,1,n),rng.uniform(600,2400),7500)*np.exp(-np.arange(n)/n*6)
save('sfx_crumble',room(s,.8,.2),.55,.5)
d=1.6;t=T(d);save('sfx_sweep',room(np.sin(2*np.pi*np.cumsum(360+900*(t/d)**2)/SR)*np.exp(-((t-.8)/.42)**2)*(.6+.4*np.sin(2*np.pi*17*t)),1.2,.5,300,6000),.35,.3)
# ---------- music: loops without a seam (everything is added in a circle)
def circ(b,x,at):
    i=int(at*SR)%len(b);n=len(b);k=np.arange(len(x));np.add.at(b,(i+k)%n,x)
def pluck(f,d=5.0,bright=.5,v=1.):
    n=int(SR/f);buf=bp(rng.uniform(-1,1,n*3),0,1200+4200*bright)[n:2*n];out=np.zeros(int(d*SR));N=len(out)//n+1;rows=np.empty((N,n));b=buf-buf.mean();g=.5**(1/(f*1.15))
    for r in range(N): rows[r]=b;b=g*(.5*b+.5*np.roll(b,1))
    x=rows.ravel()[:len(out)];return v*x*np.clip(np.arange(len(x))/60,0,1)*np.exp(-np.arange(len(x))/SR*.55)
def drone(L,fs,sl=.05):
    t=T(L);w=2*np.pi/L;s=np.zeros_like(t)
    for i,(f,a) in enumerate(fs):
        f=round(f*L)/L;k=1+i%3;s+=a*np.sin(2*np.pi*f*t+i)*(1+.45*np.sin(w*k*2*t+i*1.7));s+=.35*a*np.sin(2*np.pi*(round(f*L)+1)/L*t*1+i*2)
    return s
def air(L,lo,hi,v):
    n=int(L*SR);x=bp(rng.normal(0,1,n+SR*4),lo,hi);y=x[SR*2:SR*2+n].copy();k=SR*2;u=np.linspace(0,1,k);y[:k]=y[:k]*np.sqrt(u)+x[SR*2+n:SR*2+n+k]*np.sqrt(1-u);t=T(L);return v*y/np.sqrt((y**2).mean())*(1+.5*np.sin(2*np.pi*3/L*t))
def wetloop(b,sec,wet,lo=150,hi=4500):
    n=int(sec*SR);ir=bp(rng.normal(0,1,n)*np.exp(-np.arange(n)/SR*6.9/sec),lo,hi);ir/=np.sqrt((ir**2).sum());H=np.fft.rfft(np.concatenate([ir,np.zeros(len(b)-n)]));return b+wet*np.fft.irfft(np.fft.rfft(b)*H,len(b))
D=73.42;P=lambda s:D*2**(s/12)   # D2; notes of the old five tone scale: D F G A C
L=76.;b=np.zeros(int(L*SR))
for at,s,v in[(0,0,1),(.5,12,.5),(4,15,.8),(6,17,.7),(8,12,.8),(12.5,10,.8),(15,12,.6),(19,0,1),(19.5,7,.5),(23,19,.8),(25,17,.7),(26.5,15,.6),(29,12,.8),(34,5,.9),(34.4,17,.5),(38,0,1),(38.5,12,.5),(42,22,.7),(44,19,.7),(46,17,.6),(48.5,15,.8),(53,7,.9),(53.4,19,.5),(57,24,.7),(59.5,22,.5),(61,19,.7),(64,12,.8),(68,10,.8),(70.5,7,.6)]: circ(b,pluck(P(s),6,.35+.2*v,v),at)
b=wetloop(b/np.abs(b).max(),3.4,.6);dr=drone(L,[(D/2,1),(D,.7),(P(7),.35),(P(12),.18)]);save('music_deep',b*.55+dr*.16+air(L,200,900,.02),.8,.001)
L=48.;b=np.zeros(int(L*SR));beat=1.0
for k in range(48):
    m=k%8
    if m in(0,3): circ(b,taiko(1 if m==0 else .6,58),k*beat)
    if m==6: circ(b,taiko(.5,58),k*beat);circ(b,taiko(.7,58),k*beat+.5)
    if k%16 in(12,13,14,15): circ(b,taiko(.3+.1*(k%16-12),92),k*beat+.25);circ(b,taiko(.3+.1*(k%16-12),92),k*beat+.75)
b=wetloop(b/np.abs(b).max(),2.6,.4,80,3000);save('music_drums',b*.6+drone(L,[(D/2,1),(P(1)/2,.35),(P(7)/2,.4),(D,.3)])*.12+air(L,120,600,.02),.8,.001)
L=64.;b=np.zeros(int(L*SR))   # dark: a slow heart under a low, slightly wrong chord
for k in range(32):
    at=k*2.0;t=T(.8);h=np.sin(2*np.pi*(44+26*np.exp(-t*26))*t)*np.exp(-t*7);circ(b,h,at);circ(b,h*.62,at+.34)
for at,s,v in[(6,1,.5),(22,13,.4),(38,1,.5),(47,8,.4),(58,13,.35)]:
    t=T(7);circ(b,v*.5*np.sin(2*np.pi*P(s)*2*t+3*np.sin(2*np.pi*.7*t))*np.sin(np.pi*t/7)**2*(1+.3*bp(noise(7),0,30)),at)
b=wetloop(b/np.abs(b).max(),3.2,.5,60,2600);save('music_dark',b*.5+drone(L,[(D/2,1),(P(1),.32),(P(6),.22),(P(7)/2,.4),(D,.35)])*.17+air(L,160,700,.025),.8,.001)
L=60.;b=np.zeros(int(L*SR))
for at,s,v in[(0,12,.6),(9,15,.5),(17,10,.55),(26,7,.6),(35,17,.45),(43,12,.55),(52,5,.55)]: circ(b,pluck(P(s),7,.25,v),at)
b=wetloop(b/np.abs(b).max(),4.5,1.0);save('music_still',b*.4+drone(L,[(D/2,1),(D,.8),(P(7),.5),(P(12),.35),(P(19),.16)])*.17+air(L,300,1400,.012),.8,.001)
