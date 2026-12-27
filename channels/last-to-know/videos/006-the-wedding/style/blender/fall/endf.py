import numpy as np,soundfile as sf,subprocess,cv2
L='/home/claude/animationchannel/library/sounds/';SR=48000;FR=[('e',i) for i in range(35)]+[('f',i) for i in range(48)];D=len(FR)/24;N=int(D*SR);db=lambda x:10**(x/20);o=np.zeros(N);CUT=35/24
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',L+f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).copy()
def trim(x): e=np.abs(x)>.08*np.abs(x).max();return x[np.argmax(e):]
def put(x,t,g,l=9,fo=.15): x=trim(x)[:int(l*SR)].copy();k=min(len(x),int(fo*SR));x[-k:]*=np.linspace(1,0,k);i=int(t*SR);n=min(len(x),N-i);o[i:i+n]+=x[:n]*db(g)/np.abs(x).max()
def bed(f,l): x=rd(f);x=np.tile(x,N//len(x)+1)[:N];return x*db(l)/np.sqrt((x**2).mean()+1e-9)
t=np.arange(N)/SR;o+=bed('sfx_wind.mp3',-34)*(1+1.2*(t>CUT))+bed('sfx_water.mp3',-40)*np.where(t>CUT,5.,1.)+bed('music_unease.mp3',-32)*(t<.95)
put(rd('sfx_steps.mp3'),.62,-9,.25);put(rd('sfx_creak.mp3'),.70,-13,.35);put(rd('sfx_crackle.mp3'),.76,-12,.5);put(rd('sfx_crash.mp3'),.92,-4,1.6,.8);put(rd('sfx_boom.mp3'),.93,-8,1.2,.8);put(rd('sfx_crumble.mp3'),1.05,-12,2.4,1.);put(rd('sfx_breath.mp3'),CUT+.35,-13,.9);put(rd('sfx_sub.mp3'),CUT+.05,-14,1.8,1.);put(rd('sfx_creak.mp3'),CUT+1.05,-15,.8,.3)
o*=np.clip((D-t)/.25,0,1);o*=min(1,.89/np.abs(o).max());sf.write('/tmp/b3/fall/mix.wav',np.stack([o,o],1),SR)
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-i','/tmp/b3/fall/mix.wav','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','/home/claude/Floor breaks 3D test.mp4'],stdin=subprocess.PIPE)
for n,i in FR: q=cv2.resize(cv2.imread(f'/tmp/b3/fall/mac/{n}_{i:03d}.png'),(1920,804),interpolation=cv2.INTER_LANCZOS4);q=cv2.addWeighted(q,1.25,cv2.GaussianBlur(q,(0,0),1.6),-.25,0);f=np.zeros((1080,1920,3),np.uint8);f[138:942]=q;p.stdin.write(f.tobytes())
p.stdin.close();p.wait();print(round(D,2),'s')
