#!/usr/bin/env python3
"""Sounds made for video 6 of Last to Know, by calculation, free, ours. python3 library/tools/synth_alert.py
alarm (forty phones, our own three falling notes, never a real warning tone) alarm1 (one phone) train crossing horn drive motorbike beep hand glass (hands on a car window) crowd (shouting, no words) rail (barrier) bird_quiet, music radio_song"""
import os,subprocess,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/library/sounds/';SR=48000;rng=np.random.default_rng(11)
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
# one phone: three falling notes, twice a second. Not a real warning tone
def phone(d,p=1.,wob=0.):
    t=T(d);y=np.zeros_like(t);step=.17
    for i in range(int(d/step)):
        q=i%4
        if q==3: continue
        f=[1180,930,700][q]*p;a=int(i*step*SR);n=int(.155*SR);u=np.arange(n)/SR;s=np.sin(2*np.pi*f*u)+.45*np.sin(2*np.pi*2*f*u)+.2*np.sin(2*np.pi*3*f*u);y[a:a+n]+=(s*np.minimum(1,u*180)*np.exp(-u*5))[:max(0,len(y)-a)]
    return y
d=4.2;s=np.zeros(int(d*SR))
for i in range(16):
    o=int(rng.uniform(0,.13)*SR);x=phone(d-.3,rng.uniform(.985,1.015));x=bp(x,350,rng.uniform(2600,6000));s[o:o+len(x)]+=x*rng.uniform(.25,1)
save('sfx_alarm',room(s,.9,.25),.8,.5);save('sfx_alarm1',phone(2.4),.6)
# train: wheels over the joints, iron, wind
d=14.;t=T(d);env=.85+.15*np.sin(2*np.pi*.21*t);s=1.1*bp(noise(d),30,260)*env+.5*bp(noise(d),300,1500)*env+.12*bp(noise(d),2500,7000)*(1+.5*np.sin(2*np.pi*.9*t))
k=0.
while k<d-.5:
    for z in(0,.13,.42,.55):
        i=int((k+z)*SR);n=int(.11*SR);u=np.arange(n)/SR
        if i+n<len(s): s[i:i+n]+=4.2*(np.sin(2*np.pi*88*u)*np.exp(-u*34)+.5*bp(rng.normal(0,1,n),500,2600)*np.exp(-u*60))
    k+=1.06
s+=.09*np.sin(2*np.pi*(2150+30*np.sin(2*np.pi*.5*t))*t)*np.clip(np.sin(2*np.pi*.11*t),0,1)**2;save('sfx_train',room(s,.7,.2,60),.9,.6,.8)
# crossing bell
d=5.;s=np.zeros(int(d*SR));
for i in range(int(d/.42)):
    a=int(i*.42*SR);u=T(.42);q=sum(g*np.sin(2*np.pi*f*u)*np.exp(-u*c) for f,g,c in[(1046,1,9),(1568,.5,12),(2637,.35,18),(3322,.2,25)]);s[a:a+len(q)]+=q[:len(s)-a]
save('sfx_crossing',room(s,.6,.2),.6,.3)
# car horn, two notes, long
d=3.4;t=T(d);s=sum(g*np.sign(np.sin(2*np.pi*f*t))*.5+g*np.sin(2*np.pi*f*t) for f,g in[(392,1),(494,.9)]);save('sfx_horn',room(bp(s,250,3400),.9,.25)*1.,.8,.4,.02)
# inside a driving car
d=10.;t=T(d);s=bp(noise(d),35,180)*1.2+.25*bp(noise(d),200,800)*(1+.3*np.sin(2*np.pi*.4*t))+.35*np.sin(2*np.pi*58*t+2*np.sin(2*np.pi*.3*t))+.2*np.sin(2*np.pi*116*t+3*np.sin(2*np.pi*.23*t));save('sfx_drive',s,.7,.6,.4)
# motorbike comes, stays, goes
d=5.;t=T(d);f=np.interp(t,[0,1,2,3.4,5],[72,88,80,96,70]);ph=2*np.pi*np.cumsum(f)/SR;s=sum(np.sin(k*ph+k*k*.3)/k**.7 for k in range(1,14))*(1+.35*np.sin(ph/2))+.3*bp(noise(d),200,1800);save('sfx_motorbike',room(bp(s,50,2600)*np.interp(t,[0,.7,3.8,5],[.15,1,.9,.1]),.5,.15),.8,.5,.2)
# a watch: two small beeps
t=T(1.);s=np.zeros_like(t)
for a in(0,.22):
    i=int(a*SR);u=T(.1);s[i:i+len(u)]+=np.sin(2*np.pi*3100*u)*np.minimum(1,u*400)*np.minimum(1,(.1-u)*400)
save('sfx_beep',s,.45)
# hands on a car window
s=np.zeros(int(1.7*SR))
for a in(0,.21,.33,.6,.78,1.02,1.2,1.31):
    i=int(a*SR);n=int(.2*SR);u=np.arange(n)/SR;s[i:i+n]+=rng.uniform(.6,1)*(np.sin(2*np.pi*rng.uniform(95,150)*u)*np.exp(-u*32)+.4*bp(rng.normal(0,1,n),600,3000)*np.exp(-u*70))
save('sfx_handglass',room(s,.35,.2),.85)
# people who shout, no word can be understood
d=4.5;t=T(d);s=np.zeros_like(t)
for v in range(11):
    f0=rng.choice([115,135,160,205,230,260])*rng.uniform(.92,1.08);k=rng.uniform(0,.4)
    while k<d-.7:
        L=rng.uniform(.16,.42);u=T(L);f=f0*(1+.18*np.sin(np.pi*u/L));ph=2*np.pi*np.cumsum(f)/SR;q=sum(np.sin(h*ph)/h for h in range(1,24));F1=rng.uniform(480,850);F2=rng.uniform(1000,2100);q=bp(q,F1*.75,F1*1.3)+.7*bp(q,F2*.85,F2*1.15);i=int(k*SR);s[i:i+len(q)]+=q*np.sin(np.pi*u/L)**.6*rng.uniform(.4,1);k+=L+rng.uniform(.03,.3)
save('sfx_crowd',room(s,.9,.3),.75,.6,.2)
# a barrier: motor and a knock at the end
d=2.;t=T(d);s=.5*bp(np.sign(np.sin(2*np.pi*64*t)),80,900)*np.clip((1.7-t)*6,0,1);i=int(1.7*SR);u=T(.28);s[i:i+len(u)]+=2*np.sin(2*np.pi*75*u)*np.exp(-u*20);save('sfx_barrier',room(s,.4,.2),.6)
# a cheerful song out of a small radio, ours
bpm=.26;N=dict(c=523.25,d=587.33,e=659.25,f=698.46,g=783.99,a=880,h=987.77,C=1046.5);mel='e.g.a.g.e.c.d.e.g...a.C.a.g.e.d.c...';s=np.zeros(int((len(mel)*bpm/2+1)*SR))
for i,m in enumerate(mel):
    a=int(i*bpm/2*SR)
    if m in N:
        u=T(.32);f=N[m];s[a:a+len(u)]+=(np.sin(2*np.pi*f*u)+.4*np.sin(4*np.pi*f*u)+.2*np.sin(6*np.pi*f*u))*np.exp(-u*7)
    if i%4==0:
        u=T(.3);f=[130.8,174.6,196,130.8][i//8%4];s[a:a+len(u)]+=1.1*np.sin(2*np.pi*f*u)*np.exp(-u*8)
    if i%4==2:
        u=T(.05);s[a:a+len(u)]+=.5*bp(rng.normal(0,1,len(u)),3000,9000)*np.exp(-u*60)
save('sfx_song',bp(s,300,3400),.6,.3)
