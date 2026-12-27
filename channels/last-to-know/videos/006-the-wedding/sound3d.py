"""the whole sound of the long film: voices, effects, music. python3 sound3d.py [OUT.wav]   stems go next to it. Times of effects are seconds inside the shot"""
import json,os,sys,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
R=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,R+'/../../../../library/tools');from voicename import fname
SR=48000;L=R+'/../../../../library/sounds/';S=R+'/audio/sfx/';TL=json.load(open(R+'/timeline3d.json'));T={x['id']:x for x in TL};J={l['id']:l for l in json.load(open(R+'/script.json'))['lines']};C=json.load(open(R+'/cast.json'));END=2.5
NF=TL[-1]['f0']+TL[-1]['n'];DUR=NF/24+END;N=int(DUR*SR);db=lambda x:10**(x/20);_c={}
def rd(f):
    if f not in _c: _c[f]=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).copy()
    return _c[f]
def fx(n): p=S+n+'.mp3';return rd(p if os.path.exists(p) else L+'sfx_'+n+'.mp3')
voice,eff,mus,bed=[np.zeros((N,2)) for _ in range(4)]
def put(o,x,t,g=1.,pan=0.):
    i=int(round(t*SR));a=max(-i,0);x=x[a:];i=max(i,0);n=min(len(x),N-i)
    if n>0: o[i:i+n,0]+=x[:n]*g*min(1,1-pan);o[i:i+n,1]+=x[:n]*g*min(1,1+pan)
def fade(x,a=.01,b=.08): x=x.copy();n=max(int(a*SR),1);x[:n]*=np.linspace(0,1,n);n=min(max(int(b*SR),1),len(x));x[-n:]*=np.linspace(1,0,n);return x
def filt(x,lo=None,hi=None): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos') if lo and hi else butter(2,hi or lo,'low' if hi else 'high',fs=SR,output='sos'),x)
def act(x): e=np.abs(x)>np.abs(x).max()*.06;return np.sqrt((x[e]**2).mean())
def hall(x,s=1.2,wet=.3): n=int(s*SR);r=np.random.RandomState(2).normal(size=n)*np.exp(-np.arange(n)/SR/(s/5));r/=np.sqrt((r**2).sum());y=np.concatenate([x,np.zeros(n-1)]);return y+wet*fftconvolve(x,r)[:len(y)]
# --- voices
SP=[]
for x in TL:
    l=J[x['id']];v=rd(R+'/audio/final/'+fname(l,C));v=v/act(v)*db(-20)
    if x['id'] in(65,67): v=filt(v,250,3800)*1.25                        # her words out of the message
    if x['id'] in(61,): v=hall(filt(v,220,5200),1.4,.35)*.95              # she calls up from the beach
    put(voice,fade(v,.004,.03),x['say']);SP.append((x['say'],x['say']+len(v)/SR))
# --- effects: (shot, second in the shot, name, dB of the loudest point, from, length, side)
E=[(1,.02,'phones',-13,.62,3.3,0),(3,.1,'phones',-28,2.45,1.5,.3),(4,.75,'chair',-30,0,1.2,-.3),(8,1.0,'glove',-27,0,.6,.1),(8,1.75,'click2',-26,0,.4,0),(8,3.62,'drip',-24,0,.5,0),
 (9,-.35,'laugh',-19,.6,6.2,0),(10,-.1,'laugh',-21,2.2,6.,.2),(10,.1,'glove',-28,0,3.4,-.1),(11,.0,'wasp',-19,.35,2.0,.15),(12,-.02,'wasp',-31,1.0,1.4,.2),(13,.0,'run',-20,.2,2.5,0),(13,.35,'laugh',-24,.4,3.,0),
 (16,1.0,'thump',-22,0,.5,0),(16,1.75,'thump',-22,0,.5,0),(16,2.5,'thump',-22,0,.5,0),(17,.42,'ring',-14,.30,2.,0),(18,2.95,'run',-23,.2,1.3,.5),(19,.45,'buzz',-17,0,.75,.1),(19,1.45,'buzz',-18,0,.75,.1),(19,2.6,'glove',-29,0,.5,.1),(20,.55,'click1',-23,0,.4,0),(20,1.15,'click1',-22,0,.4,0),
 (24,4.0,'mat',-24,0,.6,0),(25,.25,'dial',-24,0,1.6,.25),(26,1.12,'linedead',-22,0,1.6,0),(27,1.2,'click2',-27,0,.4,0),(28,.55,'glove',-25,0,.7,0),(29,.98,'hit',-15,0,2.2,.1),(29,2.6,'thump',-15,0,.6,-.1),(29,.3,'creak',-25,0,1.2,0),(30,.2,'creak',-25,0,1.2,.1),(30,1.3,'breath',-19,0,2.4,0),(31,.1,'breath',-22,.2,2.2,0),
 (34,.42,'glove',-20,0,.5,0),(34,.5,'thump',-22,0,.5,0),(33,-.1,'breath',-26,.4,.9,0),(39,1.28,'sub',-17,0,2.2,0),(40,1.75,'creak',-22,0,1.1,0),(41,.35,'thump',-22,0,.5,0),(41,.36,'creak',-26,.1,.8,0),(41,1.9,'breath',-20,.6,1.6,0),
 (43,.7,'thump',-20,0,.5,0),(43,1.35,'thump',-20,0,.5,0),(43,2.0,'thump',-20,0,.5,0),(43,3.0,'glove',-24,0,.5,-.2),(45,.05,'sub',-16,0,3.0,0),(48,3.9,'whoosh',-25,0,1.,0),
 (49,-.1,'birthday',-19,2.5,2.6,0),(49,2.35,'puff',-20,0,1.,0),(50,.0,'birthday',-17,3.9,2.6,.1),(51,-.1,'birthday',-23,6.2,2.8,0),(53,.0,'sub',-19,0,2.6,0),
 (57,4.05,'drip',-25,0,.5,.1),(57,2.5,'creak',-27,0,1.2,.2),(59,.95,'whoosh',-20,0,1.,0),(60,0,'run',-14,.2,1.8,0),
 (61,.10,'crash',-9,0,2.2,0),(61,.12,'boom',-13,0,2.2,0),(61,.6,'crumble',-20,0,3.,0),(63,.15,'creak',-19,0,1.2,.1),(63,1.68,'crackle',-17,0,1.4,0),(63,2.0,'crumble',-27,.3,2.4,0),(63,4.08,'crackle',-16,.1,1.3,.1),(65,.55,'click1',-23,0,.4,0),(67,.7,'click1',-23,0,.4,0),(68,1.15,'crack',-19,2.2,1.4,-.3),
 (69,.02,'chair',-24,0,1.2,-.2),(69,1.45,'wasp',-24,.5,.95,.2),(69,2.4,'thump',-20,0,.5,0),(69,3.3,'breath',-21,.6,1.6,0),(70,.0,'sub',-20,0,3.5,0),(71,.0,'crack',-14,1.0,5.,.1),(71,1.6,'siren',-34,0,3.8,-.6),
 (72,1.5,'glove',-24,0,.6,-.2),(72,2.5,'glove',-24,0,.6,.2),(72,.1,'creak',-25,0,1.2,0),(74,1.7,'chair',-21,0,1.4,.4),(74,2.0,'chair',-23,.1,1.3,-.4),(75,.2,'glove',-21,0,2.,0),(75,2.0,'pull',-20,.3,2.4,0),(76,.2,'pull',-15,.3,5.,0),(76,.4,'mat',-22,0,1.,0),
 (77,.1,'breath',-18,0,2.4,0),(78,.0,'tear',-10,1.05,2.9,0),(78,2.2,'crackle',-22,0,1.4,.1),(79,.1,'glove',-21,0,.5,0),(80,.75,'fall',-10,.2,3.7,0),(80,.3,'pull',-19,2.2,3.,0),(81,.1,'breath',-17,0,2.4,0),(81,2.4,'breath',-21,.1,2.3,.2),(82,.45,'chair',-23,0,1.4,-.2),(82,2.7,'chair',-21,0,1.4,.3),(82,3.1,'chair',-24,.2,1.2,-.4),
 (83,.12,'bell',-14,.28,4.,-.2),(83,1.12,'bell',-15,.28,4.,-.2),(83,2.12,'bell',-15,.28,4.,-.2),(84,.0,'bell',-20,.28,4.,-.2),(84,1.0,'bell',-22,.28,4.,-.2),(83,1.55,'truck',-15,.9,2.6,.2),(86,.3,'gravel',-24,0,3.8,0),(88,1.1,'thump',-22,0,.5,0),(88,1.8,'thump',-22,0,.5,0),(88,2.5,'thump',-22,0,.5,0),
 (91,1.0,'phones',-13,.62,3.3,0),(92,.2,'buzz',-19,0,1.2,.1),(93,.75,'click1',-24,0,.4,0),(93,2.3,'click1',-23,0,.4,0)]
for i,t,n,g,a,l,p in E:
    x=fx(n);x=x[int(a*SR):int((a+l)*SR)]
    if len(x)<100: print('short?',i,n);continue
    x=fade(x,.008 if a>0 else .002,min(.35,l*.35));put(eff,x*db(g)/np.abs(x).max(),T[i]['f0']/24+t,1.,p)
# the crash of the altar far below, after the fall
t=np.arange(N)/SR
def area(a,b,f=.6):                                                       # 1 between shot a and the end of shot b
    x0=T[a]['f0']/24;x1=(T[b]['f0']+T[b]['n'])/24;return np.clip((t-x0)/f+.5,0,1)*np.clip((x1-t)/f+.5,0,1)
def loop(x,g): n=int(1.5*SR);y=x.copy();y[:n]=y[:n]*np.linspace(0,1,n)+x[-n:]*np.linspace(1,0,n);y=y[:-n];return np.tile(y,N//len(y)+1)[:N]*db(g)/np.sqrt((y**2).mean()+1e-9)
out=1-area(49,51,.1);be=area(62,62,.1)+area(66,66,.1)+area(68,68,.1)+area(84,86,.2)+area(89,89,.1);wi=loop(rd(L+'sfx_wind.mp3'),-40);wa=loop(rd(L+'sfx_water.mp3'),-41);bed+=(wi*out*(1+.9*(area(29,30)+area(5,6)+area(57,57)))+wa*out*(1+1.9*be))[:,None];bed+=(filt(np.random.RandomState(1).normal(size=N),60,300)*db(-54))[:,None]
def music(f,a,b,g,off=0.,fi=1.5,fo=2.): x0=T[a]['f0']/24;x1=(T[b]['f0']+T[b]['n'])/24;x=rd(f);x=x[int(off*SR):];r=np.sqrt((x**2).mean());n=int((x1-x0+fo)*SR);x=np.tile(x,n//len(x)+1)[:n]*db(g)/r;e=np.arange(n)/SR;put(mus,x*np.clip(e/fi,0,1)*np.clip((n/SR-e)/fo,0,1)**1.3,x0)
M=lambda n:L+'music_'+n+'.mp3'
music(M('unease'),1,8,-35,0.,.8,1.2);music(S+'wedding.mp3',9,18,-31,1.,.25,.6);music(M('unease'),20,28,-35,20.,1.5,1.5);music(M('dread'),29,38,-34,8.,.4,1.5);music(M('unease'),39,48,-34,44.,1.,.6);music(M('dread'),52,60,-33,20.,1.2,.10);music(M('deep'),62,68,-34,2.,1.5,2.);music(M('mother'),69,70,-33,10.,1.5,2.);music(M('drums'),71,80,-31,0.,.8,.8);music(M('still'),82,86,-36,0.,2.,2.5);music(S+'wedding.mp3',87,91,-34,36.,2.5,2.);music(S+'wedding.mp3',93,93,-29,56.,1.2,1.5)
x=fx('riser');x=x[-int(3.*SR):];put(eff,fade(x,1.5,.05)*db(-22)/np.abs(x).max(),T[61]['f0']/24-2.95)
# music and effects step back under a voice
g=np.zeros(N)
for a,b in SP: i,j=int((a-.12)*SR),int((b+.10)*SR);g[max(i,0):j]=1
k=int(.18*SR);g=np.convolve(g,np.ones(k)/k,'same') if N<1e7 else __import__('scipy.ndimage',fromlist=['x']).uniform_filter1d(g,k)
mix=voice+eff*(1-.42*g)[:,None]+mus*(1-.38*g)[:,None]+bed*(1-.25*g)[:,None];e=np.clip((DUR-t)/.6,0,1);mix*=e[:,None]
O=sys.argv[1] if len(sys.argv)>1 else '/tmp/mix6.wav';sf.write('/tmp/pre.wav',mix,SR,subtype='FLOAT')
i=subprocess.run(['ffmpeg','-hide_banner','-i','/tmp/pre.wav','-af','loudnorm=I=-15.5:TP=-1.2:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;q=json.loads(i[i.rindex('{'):]);I=float(q['input_i']);gain=-15.5-I
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/pre.wav','-af',f'volume={gain}dB,alimiter=limit=0.86:attack=4:release=60:level=false','-ar',str(SR),O],check=True)
r=subprocess.run(['ffmpeg','-hide_banner','-i',O,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary')[-1];print(round(DUR,2),'s gain',round(gain,1),' '.join(r.split()))
if __name__=='__main__':                                                  # is every line louder than what lies under it?
    u=(eff*(1-.42*g)[:,None]+mus*(1-.38*g)[:,None]+bed*(1-.25*g)[:,None]).mean(1);v=voice.mean(1);b=[]
    for x,(a,c) in zip(TL,SP): i,j=int(a*SR),int(c*SR);d=20*np.log10(act(v[i:j])/(np.sqrt((u[i:j]**2).mean())+1e-9));b.append((round(d,1),x['id']))
    print('least room under a voice:',sorted(b)[:12])
