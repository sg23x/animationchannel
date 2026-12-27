import numpy as np,soundfile as sf,subprocess
L='/home/claude/animationchannel/library/sounds/';SR=48000;N=int(14.4*SR)
def rd(f):
    b=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout;return np.frombuffer(b,np.float32).copy()
db=lambda x:10**(x/20);o=np.zeros(N)
def put(x,t,g): i=int(t*SR);n=min(len(x),N-i);o[i:i+n]+=x[:n]*g
def act(x): e=np.abs(x)>np.abs(x).max()*.06;return np.sqrt((x[e]**2).mean())
for f,t in(('you',.55),('dan',5.5),('nar',10.05)): x=rd('/tmp/t10/'+f+'.wav');put(x,t,db(-17)/act(x))
def bed(f,l):
    x=rd(L+f);x=np.tile(x,N//len(x)+1)[:N];return x*db(l)/np.sqrt((x**2).mean()+1e-9)
o+=bed('sfx_wind.mp3',-37)+bed('sfx_water.mp3',-40)+bed('music_unease.mp3',-34)*np.clip(np.arange(N)/SR/1.2,0,1)
x=rd(L+'sfx_sub.mp3');put(x,5.45,db(-14)/np.abs(x).max())
x=rd(L+'sfx_thump.mp3')
for t in(11.27,11.89,12.51): put(x[:int(.5*SR)],t+.08,db(-20)/np.abs(x).max())
x=rd(L+'sfx_breath.mp3')[:int(1.3*SR)];x=x*np.clip((len(x)-np.arange(len(x)))/SR/.3,0,1);put(x,8.5,db(-24)/act(x))
x=rd(L+'sfx_click1.mp3')[:int(.4*SR)];put(x,7.52,db(-24)/np.abs(x).max())
o*=np.clip((14.4-np.arange(N)/SR)/.6,0,1);m=np.abs(o).max();o*=min(1,.89/m);sf.write('/tmp/t10/mix2.wav',np.stack([o,o],1),SR);print('peak',round(m,2))
