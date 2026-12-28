#!/usr/bin/env python3
"""Cartoon sounds, calculated, free: python3 library/toon/synth.py   writes library/sounds/toon_NAME.mp3"""
import numpy as np,soundfile as sf,subprocess,os
SR=48000;R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/sounds/';rng=np.random.default_rng(4)
T=lambda d:np.arange(int(d*SR))/SR
env=lambda t,a,k:np.minimum(1,t/a)*np.exp(-t*k)
def sweep(f,t): return np.sin(2*np.pi*np.cumsum(f)/SR)
def lp(x,f):
    X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/(1+(q/f)**4),len(x))
def hp(x,f): return x-lp(x,f)
noise=lambda n:rng.normal(0,1,n)
def mixin(n,*L):
    o=np.zeros(int(n*SR))
    for at,x in L: i=int(at*SR);e=min(len(o),i+len(x));o[i:e]+=x[:e-i]
    return o
S={}
t=T(.16);S['pop']=sweep(300+900*np.exp(-t*30)+500*t/.16,t)*env(t,.002,26)
t=T(.7);S['boing']=sweep(180+140*np.sin(2*np.pi*13*t)*np.exp(-t*4)+60*t,t)*env(t,.004,5.5)+.3*sweep(360+280*np.sin(2*np.pi*13*t)*np.exp(-t*4),t)*env(t,.004,7)
t=T(.42);S['thud']=sweep(120*np.exp(-t*9)+42,t)*env(t,.002,11)+.35*lp(noise(len(t)),500)*env(t,.001,30)
t=T(1.0);S['bigthud']=sweep(95*np.exp(-t*7)+30,t)*env(t,.002,5)+.6*lp(noise(len(t)),260)*env(t,.002,9)+.2*lp(noise(len(t)),1800)*env(t,.001,22)
def bell(f,d,k): t=T(d);return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*k*(1+.6*i)) for i,(m,a) in enumerate([(1,1),(2.0,.5),(3.01,.28),(4.2,.15)]))*np.minimum(1,t/.002)
S['ding']=bell(1320,1.1,4.5)
S['ding2']=mixin(1.3,(0,bell(1047,.9,5)),(.13,bell(1568,1.1,4.5)))
S['win']=mixin(1.5,*[(i*.09,bell(f,.9,5)*.8) for i,f in enumerate([784,988,1175,1568])])
S['lose']=mixin(1.6,*[(i*.24,(lambda t,f:sweep(f*(1-.05*t/.24)+f*.012*np.sin(2*np.pi*6*t),t)*np.minimum(1,t/.02)*np.minimum(1,(.3-t).clip(0)/.05)+.3*sweep(2*f*(1-.05*t/.24),t)*np.minimum(1,t/.02)*np.minimum(1,(.3-t).clip(0)/.05))(T(.3 if i<3 else .7)[:int(.3*SR)],f)) for i,f in enumerate([392,370,349,311])])
t=T(.5);S['swish']=hp(lp(noise(len(t)),5200),700)*np.sin(np.pi*np.minimum(1,t/.32))**2*(t<.32)
t=T(.75);S['slideup']=sweep(420+900*(t/.6).clip(0,1)**1.4,t)*np.minimum(1,t/.03)*np.minimum(1,(.62-t).clip(0)/.05)
t=T(.85);S['slidedown']=sweep(1350-1000*(t/.7).clip(0,1)**.8,t)*np.minimum(1,t/.03)*np.minimum(1,(.72-t).clip(0)/.06)
t=T(.22);S['gulp']=sweep(260-150*np.sin(np.pi*t/.22),t)*env(t,.01,14)
t=T(.1);tk=hp(noise(len(t)),2500)*env(t,.0006,90)+.6*np.sin(2*np.pi*2100*t)*env(t,.0006,70);S['tick']=tk
S['ticks']=mixin(3,*[(i*.5,tk*(1 if i%2==0 else .7)) for i in range(6)])
def wood(f,k=60): t=T(.12);return np.sin(2*np.pi*f*t)*env(t,.0006,k)+.4*lp(hp(noise(len(t)),900),4200)*env(t,.0005,110)
S['wood']=wood(620)
S['dice']=mixin(1.15,*[(a,wood(700+rng.random()*900)*g) for a,g in [(0,.7),(.07,.5),(.13,.8),(.2,.6),(.26,.7),(.36,1),(.47,.8),(.56,.9),(.64,.5),(.7,.6),(.78,.35),(.84,.25)]])
S['bones']=mixin(.8,*[(i*.055+rng.random()*.02,wood(1050+rng.random()*700,80)*(1-i*.05)) for i in range(12)])
S['card']=mixin(.25,(0,hp(noise(int(.09*SR)),1800)*env(T(.09),.004,42)),(.07,wood(900,120)*.4))
t=T(.34);S['squeak']=sweep(900+500*np.sin(np.pi*t/.3)+80*np.sin(2*np.pi*38*t),t)*np.minimum(1,t/.02)*np.minimum(1,(.32-t).clip(0)/.05)
t=T(1.6);S['sparkle']=sum(np.roll(np.pad(bell(f,.6,8),(0,len(t)-int(.6*SR))),int(a*SR))*.5 for a,f in [(0,2093),(.08,2637),(.17,3136),(.27,2349),(.38,3520),(.5,2794)])
t=T(1.4);S['poof']=lp(noise(len(t)),1500)*env(t,.008,6)+.4*sweep(200*np.exp(-t*8)+60,t)*env(t,.004,9)
t=T(2.2);S['chill']=(lp(hp(noise(len(t)),500),2400)*(.5+.5*np.sin(2*np.pi*.8*t)**2)*np.sin(np.pi*t/2.2)*.7+.16*np.sin(2*np.pi*(311+4*np.sin(2*np.pi*5*t))*t)*np.sin(np.pi*t/2.2))
t=T(1.7);S['sand']=hp(lp(noise(len(t)),7500),2600)*np.sin(np.pi*t/1.7)**.6*(.7+.3*rng.random(len(t)))
def clap(): t=T(.05);return hp(lp(noise(len(t)),3600),700)*env(t,.0008,75)
S['clap']=mixin(2.6,*[(rng.random()*2.1+.02,clap()*(.35+.65*rng.random())) for _ in range(240)])*np.minimum(1,(2.6-T(2.6))/.7)
S['cheer']=S['clap']*.8+mixin(2.6,(0,lp(hp(noise(int(2.6*SR)),420),1500)*np.sin(np.pi*(T(2.6)/2.6)**.5)*(.8+.2*np.sin(2*np.pi*3*T(2.6)))*.8))
S['gasp']=hp(lp(noise(int(.6*SR)),2600),500)*(T(.6)/.42).clip(0,1)**1.5*(T(.6)<.45)
t=T(1.3);S['drumroll']=lp(noise(len(t)),1900)*(.35+.65*(np.sin(2*np.pi*22*t)>.2))*(.35+.65*t/1.3)
S['stamp']=mixin(.5,(0,S['thud'][:int(.3*SR)]),(0,wood(380,40)*.8))
t=T(1.5);S['snore']=lp(noise(len(t)),420)*np.sin(np.pi*(t/.95).clip(0,1))**2*(1+.8*np.sign(np.sin(2*np.pi*31*t)))+.4*sweep(620+200*t,t)*np.sin(np.pi*((t-1.0)/.45).clip(0,1))**2*.5
S['heart2']=mixin(1.2,(0,sweep(70*np.exp(-T(.2)*6)+38,T(.2))*env(T(.2),.004,16)),(.24,sweep(62*np.exp(-T(.2)*6)+36,T(.2))*env(T(.2),.004,18)*.75))
t=T(.9);S['bell']=bell(880,.9,3.2)+.5*bell(886,.9,3.2)
S['doorbell']=mixin(1.7,(0,bell(659,.9,3)),(.45,bell(523,1.2,2.8)))
t=T(1.1);S['camera']=mixin(.35,(0,wood(1500,150)),(.08,hp(noise(int(.1*SR)),3000)*env(T(.1),.002,50)*.5),(.17,wood(1100,150)*.8))
t=T(.3);S['smack']=hp(lp(noise(len(t)),4200),500)*env(t,.0008,34)+.5*sweep(240*np.exp(-t*18)+70,t)*env(t,.001,22)
def string(f,d=3.2):
    t=T(d);return sum(np.sin(2*np.pi*f*m*(1+.0004*m*m)*t+m)*np.exp(-t*(1.1+.5*m))/m for m in range(1,9))*np.minimum(1,t/.003)
S['piano']=mixin(3.4,(0,S['bigthud']*1.6),(.01,sum(string(f) for f in [65.4,92.5,130.8,185,233,311,466,622])*.33),(.16,sum(string(f,2.4) for f in [277,415,740])*.16),(.9,string(880,1.6)*.16),(1.25,string(988,1.6)*.14))
t=T(.3);S['snap']=hp(noise(len(t)),1500)*env(t,.0005,55)+.7*sweep(1400*np.exp(-t*16)+160,t)*env(t,.001,18)
# ltk-009: hooves and wooden slippers, the smallest thunder of the world
CL=lambda g=1:(wood(430,34)+.7*np.pad(wood(1180,95),(0,0)))*g
S['clack']=mixin(.2,(0,CL()))
S['clacks']=mixin(1.75,(0,CL(.8)),(.55,CL(.9)),(1.1,CL()))
t=T(.62);S['prrrt']=np.sign(np.sin(2*np.pi*np.cumsum(118-46*(t/.62)+9*np.sin(2*np.pi*7*t))/SR))*(.55+.45*np.sin(2*np.pi*27*t))*np.minimum(1,t/.015)*np.minimum(1,(.6-t).clip(0)/.12);S['prrrt']=lp(S['prrrt'],900)
t=T(.8);S['meh']=lp(np.sign(np.sin(2*np.pi*np.cumsum(330+26*np.sin(2*np.pi*11*t))/SR)),2300)*(.7+.3*np.sin(2*np.pi*11*t))*np.minimum(1,t/.03)*np.minimum(1,(.75-t).clip(0)/.2)
import sys   # python3 synth.py clack prrrt = only these
if sys.argv[1:]: S={k:v for k,v in S.items() if k in sys.argv[1:]}
for n,x in S.items():
    x=np.asarray(x,dtype=np.float64);x=x/np.abs(x).max()*.89;sf.write('/tmp/_t.wav',x.astype(np.float32),SR);subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/_t.wav','-b:a','160k',f'{R}toon_{n}.mp3'],check=True)
print(len(S),'sounds:',' '.join(S))
