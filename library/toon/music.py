#!/usr/bin/env python3
"""Music of the cartoon look, made by code (plucked strings, bass, clarinet, music box). Our own notes, no samples, no AI. python3 library/toon/music.py   writes library/sounds/music_toon_*.mp3, loops of 30 to 50 s"""
import numpy as np,subprocess,os,sys
SR=48000;R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/sounds';rng=np.random.default_rng(7);hz=lambda n:440*2**((n-69)/12)
def pluck(n,d=1.1,br=.5,dec=.996):   # string plucked with the finger (Karplus-Strong)
    f=hz(n);N=int(d*SR*1.03);p=int(SR/f);b=rng.uniform(-1,1,p);b=np.convolve(b,np.ones(3)/3,'same')*(1-br)+b*br;o=np.empty(N);
    from scipy.signal import lfilter
    x=np.zeros(N);x[:p]=b;a=np.zeros(p+2);a[0]=1;a[p]=-dec*.5;a[p+1]=-dec*.5;o=lfilter([1],a,x);q=(SR/(p+.5))/f;o=np.interp(np.arange(int(N/1.03))/q,np.arange(N),o);N=len(o);o*=np.exp(-np.arange(N)/SR*2.4);o[-900:]*=np.linspace(1,0,900);return o*.55
def bass(n,d=.5):
    t=np.arange(int(d*SR))/SR;f=hz(n);o=np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)*np.exp(-t*8)+.12*np.sin(6*np.pi*f*t)*np.exp(-t*12);o*=np.minimum(1,t/.008)*np.exp(-t*3.6);o[-600:]*=np.linspace(1,0,600);return o*.6
def clar(n,d=.4,v=.3):   # clarinet: odd overtones
    t=np.arange(int(d*SR))/SR;f=hz(n)*(1+.004*np.sin(2*np.pi*5.2*t)*np.minimum(1,t/.25));p=2*np.pi*np.cumsum(f)/SR;o=np.sin(p)+.42*np.sin(3*p)+.2*np.sin(5*p)+.08*np.sin(7*p)+.05*np.sin(2*p);e=np.minimum(1,t/.03)*np.minimum(1,(d-t)/.05);return o*e*v
def box(n,d=1.8):   # music box
    t=np.arange(int(d*SR))/SR;f=hz(n);o=np.sin(2*np.pi*f*t)*np.exp(-t*2.6)+.5*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*7)+.25*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*14);o*=np.minimum(1,t/.002);o[-900:]*=np.linspace(1,0,900);return o*.34
def pad(n,d):
    t=np.arange(int(d*SR))/SR;f=hz(n);o=sum(np.sin(2*np.pi*f*k*(1+q)*t)/k**1.8 for k in(1,2,3,4) for q in(-.0016,.0016));e=np.minimum(1,t/.5)*np.minimum(1,(d-t)/.6);return o*e*.09
def shak(d=.06): x=rng.uniform(-1,1,int(d*SR));x=np.diff(x,prepend=0);return x*np.exp(-np.arange(len(x))/SR*70)*.12
def wood(f=900): t=np.arange(int(.09*SR))/SR;return np.sin(2*np.pi*f*t*(1-.8*t))*np.exp(-t*60)*.35
class Song:
    def __init__(s,bpm,beats): s.b=60/bpm;s.n=int(beats*s.b*SR);s.o=np.zeros((2,s.n));s.beats=beats
    def add(s,x,at,g=1,pan=0):   # loops: what rings over the end comes in at the start again
        i=int(at*s.b*SR)%s.n;x=x*g
        while len(x): k=min(len(x),s.n-i);s.o[0,i:i+k]+=x[:k]*(1-max(0,pan)*.6);s.o[1,i:i+k]+=x[:k]*(1+min(0,pan)*.6);x=x[k:];i=0
    def save(s,name):
        o=s.o;dl=int(.031*SR);o=o+.16*np.roll(o[::-1],dl,1)+.09*np.roll(o,int(.067*SR),1)+.05*np.roll(o[::-1],int(.113*SR),1);o=np.concatenate([o,o[:,:int(1.2*SR)]],1);o/=np.abs(o).max()*1.12
        import soundfile as sf;sf.write('/tmp/m.wav',o.T,SR);subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/m.wav','-c:a','libmp3lame','-b:a','160k',f'{R}/music_toon_{name}.mp3'],check=True);print(name,round(s.n/SR,1),'s')
C={'C':(36,[60,64,67]),'Am':(33,[57,60,64]),'F':(41,[57,60,65]),'G':(43,[59,62,67]),'Dm':(38,[57,62,65]),'E':(40,[56,59,64]),'Fm':(41,[56,60,65]),'Em':(40,[55,59,64]),'G7':(43,[59,62,65])}
# 1 tiptoe: sneaky and cheeky, for the years and the games
s=Song(116,64);ch='C C Am Am F F G G C C Am Am Dm G C G'.split();mel=[(0,72),(.5,76),(1,79),(2.5,76),(3,74),(4,72),(5,69),(6.5,72),(7,74),(8,76),(8.5,77),(9,79),(10.5,81),(11,79),(12,74),(13,77),(14,74),(15,71),(16,72),(16.5,76),(17,79),(18.5,84),(19,83),(20,81),(21,76),(22.5,72),(23,76),(24,77),(24.5,76),(25,74),(26,71),(27,74),(28,72),(29.5,67),(30,72)]
for i,c in enumerate(ch):
    b,t=C[c]
    for k in range(4): s.add(bass(b+(7 if k%2 else 0)) if k%2==0 else bass(b+7),i*4+k,.8 if k%2==0 else .5)if k in(0,2) else None
    for k in range(4):
        for n in t: s.add(pluck(n,.45,.3,.985),i*4+k+.5,.34,-.4)
    s.add(shak(),i*4+1,.9,.5);s.add(shak(),i*4+3,.9,.5);s.add(wood(980),i*4+3.5,.5,.3)
for r in(0,32):
    for at,n in mel: s.add(pluck(n,1.0,.5),r+at,.9,.15);r and s.add(clar(n-12,.22,.11),r+at,1,-.2)
s.save('tiptoe')
# 2 bounce: faster and silly, for the big games and the party
s=Song(148,64);ch='C C F F G G C C Am Am Dm Dm G G C G'.split();mel=[(0,79),(1,76),(1.5,77),(2,79),(3,84),(4,81),(5,77),(5.5,79),(6,81),(8,79),(9,74),(9.5,76),(10,77),(11,83),(12,84),(13,79),(14,76),(16,81),(17,76),(17.5,77),(18,81),(19,84),(20,86),(21,81),(21.5,82),(22,81),(24,79),(25,83),(26,86),(27,83),(28,84),(29,79),(30,84)]
for i,c in enumerate(ch):
    b,t=C[c]
    for k in(0,2): s.add(bass(b+(7 if k else 0),.34),i*4+k,.95)
    for k in(1,3):
        for n in t: s.add(pluck(n+12,.3,.4,.98),i*4+k,.36,-.35)
        s.add(wood(1200),i*4+k,.4,.4)
    for k in range(8): s.add(shak(.04),i*4+k*.5,.55 if k%2 else .3,.5)
for r in(0,32):
    for at,n in mel: s.add(clar(n-12,.24,.2),r+at,1,.1);s.add(pluck(n,.6,.6),r+at,.5,-.1)
s.save('bounce')
# 3 clock: the Thursday nearly missed and the last game. Ticking, few notes
s=Song(100,64);ch='Am Am Dm Dm Am Am E E F F Dm Dm E E Am E'.split()
for i,c in enumerate(ch):
    b,t=C[c]
    for k in range(4): s.add(wood(1500 if k%2==0 else 1150),i*4+k,.42,.35*(-1)**k)
    s.add(bass(b,1.2),i*4,.9);s.add(bass(b,.5),i*4+2.5,.5)
    for k,n in enumerate([t[0],t[1],t[2],t[1]]*2): s.add(pluck(n,.7,.35),i*4+k*.5,.42,-.2)
    for n in t: s.add(pad(n,4*s.b*1.05),i*4,.8)
s.save('clock')
# 4 heart: music box and soft pad, for the quiet moment
s=Song(72,48);ch='F G Em Am Dm G C C F G Am F'.split();mel=[(0,81),(1,79),(2,77),(3,76),(4,79),(6,74),(8,76),(9,74),(10,72),(11,71),(12,72),(16,77),(17,76),(18,74),(19,77),(20,79),(22,83),(24,84),(26,79),(28,76),(32,81),(33,84),(34,81),(35,79),(36,83),(38,79),(40,81),(41,79),(42,76),(43,72),(44,77),(46,72)]
for i,c in enumerate(ch):
    b,t=C[c]
    for n in t: s.add(pad(n,4*s.b*1.1),i*4,1.1)
    s.add(bass(b+12,2.2),i*4,.4)
    for k,n in enumerate([t[0],t[2],t[1],t[2]]): s.add(pluck(n,1.6,.15,.998),i*4+k,.3,-.3)
for at,n in mel: s.add(box(n),at,.85,.15)
s.save('heart')
