"""Backup sound made on this computer, used only when ElevenLabs cannot be reached: python3 library/synth.py OUTDIR
Writes the same names as the sound plan: sfx_*.wav and music_*.wav"""
import sys,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
O=sys.argv[1];os.makedirs(O,exist_ok=True);SR=48000;R=np.random.default_rng(4)
n=lambda s:int(s*SR);t=lambda s:np.arange(n(s))/SR;N=lambda s:R.standard_normal(n(s)).astype(np.float64)
f=lambda x,a,b=None,k=2:sosfilt(butter(k,b and [a,b] or a,'bp' if b else 'lp',fs=SR,output='sos'),x)
hp=lambda x,a:sosfilt(butter(2,a,'hp',fs=SR,output='sos'),x)
ex=lambda s,k:np.exp(-t(s)*k)
def at(L,*ev):
    y=np.zeros(n(L)+SR)
    for s,x in ev: i=n(s);x=x[:len(y)-i];y[i:i+len(x)]+=x
    return y[:n(L)]
ir=lambda s,k,c=3000:f(N(s)*np.exp(-t(s)*k),c)*.05
def wet(x,s=1.2,k=4,m=.35,c=2600): h=ir(s,k,c);y=fftconvolve(x,h)[:len(x)];return x*(1-m)+y/max(1e-6,np.abs(y).max())*np.abs(x).max()*m
def save(k,x,pk=.7,st=.0):
    x=np.asarray(x,float);x=x/max(1e-9,np.abs(x).max())*pk
    d=n(.011);b=np.concatenate([np.zeros(d),x[:-d]]) if st else x;sf.write(f'{O}/{k}.wav',np.stack([x*(1-st*.2)+b*st*.2,b*(1-st*.2)+x*st*.2] if st else [x,x],1),SR,subtype='PCM_16')
def ad(a,b):
    y=np.zeros(max(len(a),len(b)));y[:len(a)]+=a;y[:len(b)]+=b;return y
tone=lambda F,s,k,h=(1,):sum(a*np.sin(2*np.pi*F*(i+1)*t(s)) for i,a in enumerate(h))*ex(s,k)
thud=lambda F=110,s=.25,k=26:tone(F,s,k,(1,.4,.15))+f(N(s),900)*ex(s,60)*.5
save('sfx_buzz',at(1.5,(.05,np.sign(np.sin(2*np.pi*165*t(.42)))*.5*np.hanning(n(.42))**.15),(.62,np.sign(np.sin(2*np.pi*165*t(.42)))*.5*np.hanning(n(.42))**.15)) if 0 else f(at(1.5,(.05,np.sign(np.sin(2*np.pi*165*t(.42)))*np.hanning(n(.42))**.15),(.62,np.sign(np.sin(2*np.pi*165*t(.42)))*np.hanning(n(.42))**.15)),120,1800),.6)
save('sfx_ping',wet(at(1,(0,tone(1046,.8,7,(1,.25))),(.09,tone(1568,.8,7,(1,.2))*.7)),m=.25),.5,1)
w=N(.5)*np.hanning(n(.5));save('sfx_whoosh',at(1,(0,f(w,500,2600))),.4,1)
save('sfx_knocks',wet(at(3,(.0,thud(150)),(.7,thud(142)),(1.4,thud(150))),1,5,.3),.8,1)
siz=lambda s:hp(N(s),2500)*(.35+.65*np.clip(f(np.abs(N(s)),14)*3,0,1))+at(s,*[(R.random()*(s-.05),hp(N(.01),3000)*ex(.01,300)*4) for _ in range(int(s*30))])
save('sfx_sizzle',siz(8),.5,1);save('sfx_water',f(N(8),350,5200)*(.7+.3*np.clip(f(N(8),6)*20,-1,1)),.5,1)
eng=lambda F,s:sum(np.sin(2*np.pi*F*k*t(s)+R.random()*6)/k*(1+.2*np.sin(2*np.pi*.7*t(s)*k)) for k in range(1,9));save('sfx_idle',f(eng(27,10)+.8*eng(31,10)+f(N(10),200)*.8,240),.7,1)
g=lambda s:f(N(s),700,5200)*np.clip(f(np.abs(N(s)),30)*1.6-.9,0,3)
save('sfx_tires',at(4,(0,g(3)*np.interp(t(3),[0,1.2,2.4,3],[.2,1,.6,0])),(0,f(eng(33,3.4),200)*np.interp(t(3.4),[0,1.5,3.4],[.3,1,.5])*.12)),.7,1)
ck=lambda F,k=300:(hp(N(.05),F)*ex(.05,k))
save('sfx_lamp',at(1,(.05,ck(2500)),(.12,ck(1500,180)*1.4),(.12,tone(900,.08,60)*.3)),.8)
save('sfx_plate',wet(f(at(2.5,(0,thud(200,.2)),(0,sum(tone(F,.5,9+R.random()*9)*R.random() for F in R.uniform(1800,6000,14))),*[(R.random()*.7+.03,tone(R.uniform(2000,6500),.2,25)*R.random()*.6) for _ in range(26)]),2600),1.2,4,.4),.9,1)
hit=lambda:at(5,(0,np.sin(2*np.pi*np.cumsum(38+70*np.exp(-t(5)*14))/SR)*ex(5,1.1)),(0,f(N(1.5),160)*ex(1.5,4)*2.2));save('sfx_hit',np.tanh(hit()*1.3),.9)
save('sfx_clock',wet(at(10,*[(i*.5+(i%2)*.012,(ck(1800,260)+tone(1400 if i%2 else 1750,.05,110)*.6)*(1 if i%2 else .75)) for i in range(20)]),.8,7,.3),.6,1)
hb=lambda:at(1,(0,tone(52,.22,16,(1,.5))),(.27,tone(46,.24,16,(1,.4))*.75));save('sfx_heart',np.concatenate([hb() for _ in range(8)]),.8)
save('sfx_keys',at(4,*[(.1+i*.13+R.random()*.07,ck(1600,220)*R.uniform(.5,1)+thud(260,.05,90)*.25) for i in range(18)]),.6)
save('sfx_tin',at(3,(.1,ad(ck(2500)*1.2,tone(2600,.05,80))),(.55,f(N(.9),900,3200)*np.hanning(n(.9))*np.clip(np.sin(2*np.pi*23*t(.9)),0,1)*.5),(1.5,sum(tone(F,.5,12) for F in(820,1330,2110))*.3)),.7,1)
pa=lambda s:hp(N(s),1800)*np.clip(f(np.abs(N(s)),22)*2-1.1,0,2)*np.hanning(n(s));save('sfx_paper',at(2,(0,pa(.7)),(.8,pa(.9)*.8)),.6,1)
save('sfx_glove',at(3.5,*[(i*.62,f(N(.5),400,1700)*np.hanning(n(.5))*np.clip(f(np.abs(N(.5)),40)*2-.8,0,2)) for i in range(5)]),.6,1)
cr=lambda s,F:np.sin(2*np.pi*np.cumsum(F+80*f(N(s),8)*6)/SR)*np.clip(np.sin(2*np.pi*(31+8*t(s))*t(s)),0,1)**3*np.hanning(n(s))
save('sfx_handle',wet(at(4,(0,ck(1500,150)),(.12,cr(.5,620)*.3),(.75,ad(ck(1200,120)*1.3,thud(180,.1)*.5)),(1.3,cr(2.2,430)*.35)),1,5,.35),.7,1)
save('sfx_latch',wet(at(2,(0,thud(75,.4,12)*1.2),(.09,ck(1700,160))),1,5,.3),.8,1)
bd=lambda:sum(np.sin(2*np.pi*(2800+900*np.sin(2*np.pi*9*t(.18)+p))*t(.18))*np.hanning(n(.18)) for p in(0,2))*.12
save('sfx_field',at(8,(0,f(N(8),300,1400)*.10*(1+.6*f(N(8),1.2)*60)),(1.2,ad(ck(900,90)*1.6,thud(420,.08,60))),(1.5,f(N(3),500,2200)*np.hanning(n(3))*.35),*[(x,bd()) for x in(.3,.55,3.2,3.5,5.1,6.4)]),.6,1)
save('sfx_pen',at(3,*[(.05+i*.21,hp(N(.17),2200)*np.hanning(n(.17))*R.uniform(.5,1)) for i in range(12)]),.4)
save('sfx_snip',at(1.5,(.05,hp(N(.3),2600)*np.linspace(.2,1,n(.3))**2),(.36,ad(ck(2600,150)*2,tone(3800,.12,40)*.6))),.6)
save('sfx_crickets',at(8,(0,f(N(8),250)*.5),*[(i*.62+.1*R.random(),sum(at(.3,*[(j*.045,np.sin(2*np.pi*4300*t(.03))*np.hanning(n(.03)))]) for j in range(4))*.35) for i in range(12)]),.4,1)
save('sfx_river',f(N(8),420)*(1+.8*np.sin(2*np.pi*.23*t(8)))+f(N(8),500,1500)*.25*(1+np.sin(2*np.pi*.4*t(8)+1)),.6,1)
save('sfx_mat',at(3,(.1,f(N(.55),700,3200)*np.hanning(n(.55))),(1.0,f(N(.6),700,3000)*np.hanning(n(.6))*.9)),.6,1)
save('sfx_chair',at(1.5,(.05,f(N(.7),250,1300)*np.hanning(n(.7))*(1+np.sin(2*np.pi*47*t(.7)))),(.8,thud(130,.15))),.7,1);save('sfx_riser',N(1),.1)
# music: slow strings from detuned saws, felt piano, pulse
def pad(F,s,c=700,v=5):
    y=np.zeros(n(s))
    for k in range(v):
        d=F*(1+(k-v//2)*.0025);ph=2*np.pi*d*t(s)+.25*np.sin(2*np.pi*(4.6+k*.2)*t(s)+k);y+=sum(np.sin(ph*h)/h**1.25 for h in range(1,9))
    return f(y,c)*(1+.25*np.sin(2*np.pi*.11*t(s)+F))/v
hz=lambda m:440*2**((m-69)/12)
swell=lambda x,a=2.5,b=3.:x*np.interp(np.arange(len(x))/SR,[0,a,len(x)/SR-b,len(x)/SR],[0,1,1,0])
pno=lambda m,s=4:f(sum(np.sin(2*np.pi*hz(m)*(h+1)*(1+.0004*h*h)*t(s))*np.exp(-t(s)*(1.1+.8*h))*(.6**h) for h in range(6)),1900)
def song(L,chords,step,extra): ev=[(i*step,swell(sum(pad(hz(m),step+3) for m in c),3,3)) for i,c in enumerate(chords) if i*step<L];return wet(at(L,*ev,*extra),2.5,1.6,.35,2200)
save('music_unease',song(90,[(33,45,48),(33,44,48),(29,41,48),(31,43,46)]*3,8,[(x,pno(m)*1.3) for x,m in((6,72),(14.5,71),(22,72),(31,76),(39,75),(47,72),(55.5,71),(63,69),(72,72),(80,75))]+[(i*.8333,ck(2600,300)*.22) for i in range(106)]),.7,1)
save('music_dread',song(90,[(26,38),(26,38,39),(27,39),(26,38,44)]*3,8,[(i*1.0,tone(48,.3,12,(1,.4))*1.5) for i in range(88)]+[(i*16+9,swell(pad(hz(81),7,2600)*.35,3,3)) for i in range(5)]),.7,1)
save('music_confront',song(75,[(28,40),(28,41),(28,40,43),(27,39)]*3,6,[(i*.2727,pad(hz(40 if i%8<6 else 41),.24,900,3)*np.hanning(n(.24))*1.3) for i in range(270)]+[(i*.2727,ck(2400,320)*.18) for i in range(270)]),.7,1)
wz=[(76,0),(79,1),(83,1),(74,0),(79,1),(83,1),(72,0),(76,1),(81,1),(71,0),(75,1),(78,1)]
bell=lambda m,s=3:(np.sin(2*np.pi*hz(m)*1.004*t(s))+.35*np.sin(2*np.pi*hz(m)*3.01*t(s))*ex(s,6)+.15*np.sin(2*np.pi*hz(m)*5.9*t(s))*ex(s,12))*ex(s,2.1)
save('music_mother',song(60,[(28,40,47),(28,40,48),(26,38,47),(27,39,47)]*2,8,[(1+i*.62,bell(m)*(.5 if q else .8)) for i,(m,q) in enumerate(wz*5) if 1+i*.62<38]+[(44,bell(76,6)*.6)]),.7,1)
print('ok',len(os.listdir(O)))
