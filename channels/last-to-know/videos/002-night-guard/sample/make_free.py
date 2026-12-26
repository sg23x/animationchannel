import cv2,numpy as np,subprocess,math,sys
from PIL import Image,ImageDraw,ImageFont
import cairocffi as cairo
SR=48000;FPS=24;SRC="/mnt/user-data/outputs/Video 2 for the phone.mp4"
W,H=1280,720;Y0,Y1=92,628
SND=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../../../library/sounds')+'/'
# picture: start in sample, start in film
CUTS=[(0,0.0),(4.7,6.6),(6.4,10.15),(9.25,14.9),(10.95,21.2),(13.0,31.3),(17.45,47.0),(19.25,33.0),(22.55,49.1),(24.75,162.2),(27.2,172.2),(28.95,199.0)];END=32.2
COL={'RAY':(255,193,90),'BOSS':(255,84,70),'YOU':(126,226,160)};CREAM=(244,233,210)
# who, file, from, to, at, text, sub-id
FV='/home/claude/work/freevoice/'
import soundfile as sf
def L(f): i=sf.info(FV+f+'.wav');return i.frames/i.samplerate
def E(who,f,at,tx): return (who,FV+f,0,L(f),at,tx)
P=[E(None,'narr_0',.7,'5:02 in the morning.'),E(None,'narr_1',2.65,'The lobby phone won’t stop ringing.'),E(None,'narr_2',5.15,'So you answer.'),
E('RAY','ray_0',6.8,'Don’t hang up. Look at the door.'),E(None,'narr_3',9.6,'It’s Ray, the day guard.'),E(None,'narr_4',11.55,'He’s an hour early.'),
E('BOSS','boss_0',13.6,'Everything all right down there?'),E('BOSS','boss_1',16.15,'Who was that?'),E('YOU','narr_5',17.65,'It’s the day guard.'),
E('BOSS','boss_2',19.5,'Ray? I fired him two weeks ago.'),E('BOSS','boss_3',22.75,'Do not let him in.'),E(None,'narr_6',25.0,'But the phone is still off the hook.'),
E('RAY','ray_1',27.6,'Don’t listen to him.'),E('RAY','ray_2',28.95,'That building has never had a night guard.')]
def load(f,af='anull'):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(r,np.float32).copy()
N=int(END*SR);mix=np.zeros(N,np.float32);voice=np.zeros(N,np.float32)
FX={'RAY':'highpass=f=320,highpass=f=320,lowpass=f=3300,lowpass=f=3300,acompressor=threshold=0.08:ratio=4:makeup=2.2','BOSS':'highpass=f=380,highpass=f=300,lowpass=f=3000,lowpass=f=3400,volume=2.2,asoftclip=type=tanh:threshold=0.7,acompressor=threshold=0.08:ratio=5:makeup=2.0','YOU':'volume=1.0','N':'anull'}
cache={}
def lvl(x,r=.11): return x*(r/max(1e-6,math.sqrt(float((x**2).mean()))))
def put(b,x,at,g=1.):
    i=int(at*SR);e=min(len(b),i+len(x))
    if e>i: b[i:e]+=x[:e-i]*g
env={}
rng=np.random.default_rng(3)
noise=load(SND+'sfx_radio.mp3')
for who,f,a,b,at,tx in P:
    k=(f,who)
    if k not in cache: cache[k]=load(f+'.wav',FX[who or 'N'])
    x=cache[k][int(a*SR):int(b*SR)].copy();n=int(.012*SR);x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n)
    x=lvl(x,.115 if who!='YOU' else .1);put(voice,x,at)
    if who=='BOSS':
        s=rng.normal(0,1,int((b-a+.35)*SR)).astype(np.float32);s=np.convolve(s,np.ones(7)/7,'same');s=s-np.convolve(s,np.ones(90)/90,'same');m=int(.03*SR);s[:m]*=np.linspace(0,1,m);s[-m:]*=np.linspace(1,0,m);put(voice,s,at-.12,.016)
mix+=voice
ring=load(SND+'sfx_phone.mp3');fade=lambda x,n:np.concatenate([x[:-n],x[-n:]*np.linspace(1,0,n,dtype=np.float32)]);put(mix,fade(ring[:int(4.75*SR)],2400),0.0,.20*.1/ .1)
put(mix,load(SND+'sfx_receiver.mp3'),4.55,.5)
rad=load(SND+'sfx_radio.mp3');put(mix,fade(rad[:int(.6*SR)],4000),12.98,.45);put(mix,fade(rad[:int(.5*SR)],4000),18.85,.4)
mu=load(SND+'music_unease.mp3')[int(6*SR):int((6+END)*SR)];mu=mu*(.0135/ (math.sqrt(float((mu**2).mean()))));mu[:SR*2]*=np.linspace(0,1,SR*2)
put(mix,mu,0,1.);n=int(.7*SR);mix[-n:]*=np.linspace(1,0,n)
mix=np.clip(mix,-1,1);mix.tofile('mixf.f32');subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','mixf.f32','-af','loudnorm=I=-15.5:TP=-1.2:LRA=11','-ar',str(SR),'-ac','2','-c:a','aac','-b:a','160k','mixf.m4a'])
rms=np.array([math.sqrt(float((voice[int(i/FPS*SR):int((i+1)/FPS*SR)]**2).mean())+1e-12) for i in range(int(END*FPS))]);rms=np.clip(rms/.17,0,1)
F=lambda s,f='lg':ImageFont.truetype(f+'.ttf',s)
F_N,F_D,F_T=F(39),F(46),F(26,'os')
def words(who,f,a,b,at,tx):
    w=tx.split();ln=[len(x)+1.5 for x in w];d=b-a-.18;c=np.cumsum([0]+ln)/sum(ln);return [(x,at+.04+c[i]*d*.94) for i,x in enumerate(w)]
SUB=[]
for i,p in enumerate(P): SUB.append(dict(who=p[0],w=words(*p),s=p[4],e=p[4]+p[3]-p[2]+.32))
for a,b in zip(SUB,SUB[1:]): a['e']=min(a['e'],b['s']-.02)
cap=cv2.VideoCapture(SRC)
def frame(t):
    cap.set(cv2.CAP_PROP_POS_FRAMES,int(round(t*FPS)));ok,f=cap.read();return f
def port(who,S=300):
    if who=='BOSS':
        s=cairo.ImageSurface(cairo.FORMAT_RGB24,S,S);c=cairo.Context(s);g=cairo.RadialGradient(S/2,S*.38,10,S/2,S*.45,S*.62);g.add_color_stop_rgb(0,.78,.16,.13);g.add_color_stop_rgb(1,.13,.02,.05);c.set_source(g);c.paint()
        c.set_source_rgb(.035,.02,.05);c.arc(S/2,S*.41,S*.165,0,7);c.fill();c.save();c.translate(S/2,S*.46);c.scale(1,1.25);c.arc(0,0,S*.145,0,7);c.restore();c.fill()
        c.rectangle(S*.42,S*.55,S*.16,S*.16);c.fill();c.move_to(S*.08,S*1.02);c.curve_to(S*.1,S*.72,S*.3,S*.72,S*.42,S*.66);c.line_to(S*.58,S*.66);c.curve_to(S*.7,S*.72,S*.9,S*.72,S*.92,S*1.02);c.fill()
        a=np.ndarray((S,S,4),np.uint8,bytes(s.get_data()));return a[:,:,:3].copy()
    t,x,y,r,g=dict(RAY=(72.0,636,292,160,1.45),YOU=(12.0,392,262,170,1.2))[who]
    f=frame(t);c=f[y-r:y+r,x-r:x+r];return cv2.convertScaleAbs(cv2.resize(c,(S,S),interpolation=cv2.INTER_CUBIC),alpha=g,beta=6)
PORT={k:port(k) for k in COL}
if len(sys.argv)>1 and sys.argv[1]=='port': cv2.imwrite('ports.png',np.hstack(list(PORT.values())));sys.exit()
CX,CY,R=128,590,70
def badge(img,who,u,v):
    S=2*R+90;s=cairo.ImageSurface(cairo.FORMAT_ARGB32,S,S);c=cairo.Context(s);m=S/2;col=[x/255 for x in COL[who]]
    k=.86+.14*u
    c.translate(m,m);c.scale(k,k)
    c.set_source_rgba(*col,.28*u*v);c.arc(0,0,R+8+20*v,0,7);c.fill()
    c.set_source_rgba(0,0,0,u);c.arc(0,0,R+5,0,7);c.fill()
    p=cv2.resize(PORT[who],(2*R,2*R),interpolation=cv2.INTER_AREA);a=np.dstack([p,np.full((2*R,2*R),255,np.uint8)]).copy();ps=cairo.ImageSurface.create_for_data(bytearray(a.tobytes()),cairo.FORMAT_ARGB32,2*R,2*R)
    c.save();c.arc(0,0,R,0,7);c.clip();c.set_source_surface(ps,-R,-R);c.paint_with_alpha(u);c.restore()
    c.set_source_rgba(*col,u);c.set_line_width(7);c.arc(0,0,R,0,7);c.stroke()
    b=np.ndarray((S,S,4),np.uint8,bytes(s.get_data())).astype(np.float32);x,y=CX-S//2,CY-S//2;roi=img[y:y+S,x:x+S].astype(np.float32);al=b[:,:,3:]/255;img[y:y+S,x:x+S]=np.clip(b[:,:,:3]+roi*(1-al),0,255).astype(np.uint8)
def ez(x): x=min(1,max(0,x));return 1-(1-x)**3
def draw(i):
    t=i/FPS;c=[q for q in CUTS if q[0]<=t+1e-6][-1];f=frame(c[1]+t-c[0]).copy();f[Y1:]=0;f[:Y0]=0
    q=next((s for s in SUB if s['s']-.06<=t<s['e']),None)
    # the portrait stays while one person keeps the word
    who=None;u=0
    for n,s in enumerate(SUB):
        if s['who']:
            e=s['e']+.12;st=s['s']-.12
            if n+1<len(SUB) and SUB[n+1]['who']==s['who']: e=SUB[n+1]['s']
            if n and SUB[n-1]['who']==s['who']: st=s['s']-9 if False else SUB[n-1]['e']; first=False
            else: first=True
            if st<=t<e: who=s['who'];u=(ez((t-st)/.2) if first else 1)*min(1,max(0,(e-t)/.1)) if not(n+1<len(SUB) and SUB[n+1]['who']==s['who']) else (ez((t-st)/.2) if first else 1)
    if who: badge(f,who,u,rms[min(i,len(rms)-1)])
    im=Image.fromarray(f[:,:,::-1]);d=ImageDraw.Draw(im,'RGBA')
    if who:
        w=d.textlength(who,font=F_T);a=int(255*u);x=CX;y=686;d.rounded_rectangle((x-w/2-14,y-17,x+w/2+14,y+17),5,fill=(*COL[who],a));d.text((x,y-1),who,font=F_T,fill=(12,8,20,a),anchor='mm')
    if q:
        fo=F_D if q['who'] else F_N;sp=12;wd=[sum(d.textlength(ch.upper(),font=fo)+2 for ch in w) for w,_ in q['w']];tot=sum(wd)+sp*(len(wd)-1);x=640-tot/2;col=COL.get(q['who'],CREAM);base=690
        for (w,s),l in zip(q['w'],wd):
            al=ez((t-s+.04)/.16)*min(1,max(0,(q['e']-t)/.1))
            if al>0:
                xx=x
                for ch in w: d.text((xx,base+(1-al)*5),ch.upper(),font=fo,fill=(*col,int(255*al)),anchor='ls');xx+=d.textlength(ch.upper(),font=fo)+2
            x+=sum(d.textlength(ch.upper(),font=fo)+2 for ch in w)+sp
    o=np.array(im)
    if t<.35: o=(o*(t/.35)).astype(np.uint8)
    if t>END-.6: o=(o*max(0,(END-t)/.6)).astype(np.uint8)
    return o
# widths with capitals
_tl=ImageDraw.ImageDraw.textlength
if len(sys.argv)>1 and sys.argv[1]=='test':
    T=[3.2,7.9,10.4,14.8,18.0,19.6,22.0,26.0,28.2,30.5];ims=[cv2.resize(draw(int(x*FPS)),(800,450),interpolation=cv2.INTER_AREA) for x in T];rows=[np.hstack(ims[k:k+2]) for k in range(0,len(ims),2)];cv2.imwrite('test.jpg',np.vstack(rows)[:,:,::-1]);sys.exit()
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mixf.m4a','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-c:a','copy','-shortest','-movflags','+faststart','sample_free_voice.mp4'],stdin=subprocess.PIPE)
for i in range(int(END*FPS)): p.stdin.write(draw(i).tobytes())
p.stdin.close();p.wait()
