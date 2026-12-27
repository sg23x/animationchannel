import numpy as np,soundfile as sf,subprocess,cv2,glob
from PIL import Image,ImageDraw,ImageFont
B='/tmp/b3/';T='/tmp/t10/';L='/home/claude/animationchannel/library/sounds/';SR=48000;NF=dict(a=72,b=34,c=58,d=76);FR=[(n,i) for n in 'abcd' for i in range(NF[n])];D=len(FR)/24;N=int(D*SR);st=dict(a=0,b=72/24,c=106/24,d=164/24)
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).copy()
db=lambda x:10**(x/20);o=np.zeros(N)
def put(x,t,g): i=int(t*SR);n=min(len(x),N-i);o[i:i+n]+=x[:n]*g
def act(x): e=np.abs(x)>np.abs(x).max()*.06;return np.sqrt((x[e]**2).mean())
nar=rd(B+'nar.wav');yes=rd(T+'dan.wav');on=np.argmax(np.abs(yes)>.05*np.abs(yes).max())/SR;V=[('you',rd(T+'you.wav'),.18,'You and my sister?'),('dan',yes,st['c']+.72-on,'Yes.'),('nar',nar,st['d']+.12,'And he squeezes your hand. Three times.')]
for _,x,t,_ in V: put(x,t,db(-17)/act(x))
def bed(f,l): x=rd(L+f);x=np.tile(x,N//len(x)+1)[:N];return x*db(l)/np.sqrt((x**2).mean()+1e-9)
o+=bed('sfx_wind.mp3',-38)+bed('sfx_water.mp3',-38)+bed('music_unease.mp3',-33)*np.clip(np.arange(N)/SR/1.2,0,1)
x=rd(L+'sfx_sub.mp3')[:int(2.2*SR)];x=x*np.linspace(1,0,len(x))**1.5;put(x,1.0,db(-18)/np.abs(x).max());x=rd(L+'sfx_creak.mp3');put(x[:int(.7*SR)]*np.linspace(1,0,int(.7*SR))[:len(x)],st['b']+.42,db(-24)/np.abs(x).max());x=rd(L+'sfx_breath.mp3');put(x[:int(.9*SR)],st['c']+1.55,db(-24)/np.abs(x).max());x=rd(L+'sfx_thump.mp3')
for t in(.75,1.42,2.09): put(x[:int(.5*SR)],st['d']+t+.05,db(-19)/np.abs(x).max())
o*=np.clip((D-np.arange(N)/SR)/.35,0,1);o*=min(1,.89/np.abs(o).max());sf.write(B+'mix.wav',np.stack([o,o],1),SR)
F=ImageFont.truetype(T+'lg.ttf',62);sub={}
for k,x,t,s in V: im=Image.new('L',(1920,1080),0);ImageDraw.Draw(im).text((960,1008),s,font=F,fill=255,anchor='mm');sub[k]=(t-.04,t+len(x)/SR+.35,np.asarray(im)[942:1080,:,None].astype(np.float32)/255)
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-i',B+'mix.wav','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','/home/claude/Daniel 3D test.mp4'],stdin=subprocess.PIPE)
for j,(n,i) in enumerate(FR):
    q=cv2.imread(f'{B}fin/{n}_{i:03d}.png');q=cv2.resize(q,(1920,804),interpolation=cv2.INTER_LANCZOS4);q=cv2.addWeighted(q,1.25,cv2.GaussianBlur(q,(0,0),1.6),-.25,0);f=np.zeros((1080,1920,3),np.uint8);f[138:942]=q;t=j/24
    for a,b,m in sub.values():
        if a<=t<b: f[942:]=(m*np.float32([225,240,248])).astype(np.uint8)
    p.stdin.write(f.tobytes())
p.stdin.close();p.wait();print(round(D,2),'s')
