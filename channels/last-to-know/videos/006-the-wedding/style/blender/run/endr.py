import numpy as np,soundfile as sf,subprocess,cv2,sys;sys.path[:0]=['/tmp/b3/run'];from gait import T,DUTY
L='/home/claude/animationchannel/library/sounds/';SR=48000;NF=72;D=NF/24;N=int(D*SR);db=lambda x:10**(x/20);o=np.zeros((N,2))
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',L+f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).copy()
st=rd('sfx_steps.mp3');e=np.convolve(np.abs(st),np.ones(480)/480,'same');on=[];i=0
while i<len(e)-9600:
    if e[i]>.35*e.max(): on.append(max(0,i-700));i+=int(.3*SR)
    else: i+=48
print('single steps found',len(on))
P=sorted(T*(k-.5*s)-2*T for k in range(0,12) for s in(0,1));rs=np.random.RandomState(1)
for j,p in enumerate(P):
    if 0<=p<D-.05: a=on[j%len(on)];x=st[a:a+int(.26*SR)]*np.linspace(1,0,int(.26*SR))**.6;i=int(p*SR);n=min(len(x),N-i);g=db(-9)/np.abs(x).max()*(1 if j%2 else .85);pan=.55 if j%2 else .45;o[i:i+n]+=x[:n,None]*g*np.array([1-pan,pan])*1.6
def bed(f,l): x=rd(f);x=np.tile(x,N//len(x)+1)[:N];return x*db(l)/np.sqrt((x**2).mean()+1e-9)
o+=(bed('sfx_wind.mp3',-30)+bed('sfx_water.mp3',-38)+bed('music_unease.mp3',-30))[:,None];b=rd('sfx_breath.mp3')
for q in(.15,1.0,1.85): x=b[:int(.6*SR)];i=int(q*SR);n=min(len(x),N-i);o[i:i+n]+=(x[:n]*db(-22)/np.abs(x).max())[:,None]
w=rs.normal(size=N);w=np.convolve(w,np.ones(7)/7,'same')-np.convolve(w,np.ones(60)/60,'same');t=np.arange(N)/SR;o+=(w*db(-33)/w.std()*(.35+.65*np.sin(np.pi*t/(T/2)+.4)**4))[:,None]   # the dress
o*=np.clip((D-t)/.2,0,1)[:,None];o*=min(1,.89/np.abs(o).max());sf.write('/tmp/b3/run/mix.wav',o,SR)
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-i','/tmp/b3/run/mix.wav','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','/home/claude/Bride runs 3D test.mp4'],stdin=subprocess.PIPE)
for i in range(NF): q=cv2.resize(cv2.imread('/tmp/b3/run/mac/r_%03d.png'%i),(1920,804),interpolation=cv2.INTER_LANCZOS4);q=cv2.addWeighted(q,1.25,cv2.GaussianBlur(q,(0,0),1.6),-.25,0);f=np.zeros((1080,1920,3),np.uint8);f[138:942]=q;p.stdin.write(f.tobytes())
p.stdin.close();p.wait();print('done')
