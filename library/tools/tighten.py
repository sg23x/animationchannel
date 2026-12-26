#!/usr/bin/env python3
"""python3 library/tools/tighten.py VIDEO [LONGEST=.45] [KEEP=.38]    shortens pauses inside a line (after a full stop) that are longer than LONGEST seconds to KEEP
Lines said slowly, quietly or whispered keep theirs. Writes audio/voice_N.wav (sound.py takes the .wav first) and moves the times in words.json. Run once, after fit_words.py. The .mp3 stays as recorded."""
import sys,os,json,subprocess,where
import numpy as np, soundfile as sf
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));V=where.find(sys.argv[1]);LO=float((sys.argv+['.45'])[2]) if len(sys.argv)>2 else .45;KE=float(sys.argv[3]) if len(sys.argv)>3 else .38
W=json.load(open(V+'/words.json'));S=json.load(open(V+'/script.json'))['lines'];SR=48000;tot=0
if any(os.path.exists(f'{V}/audio/voice_{p}.wav') for p in W): sys.exit('STOP: already done, voice_N.wav is there')
for p in W:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{V}/audio/voice_{p}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
    h=SR//100;e=np.array([np.sqrt(np.mean(x[i:i+h]**2)+1e-12) for i in range(0,len(x)-h,h)])>10**(-44/20);i=0;C=[]
    for l in [l for l in S if str(l['part'])==p]:
        k=len(l['say'].split());a,b=W[p][i]['s'],W[p][i+k-1]['e'];i+=k;st=None
        if l.get('tag') in('slowly','quietly','whispers'): continue
        for j in range(int(a*100),min(int(b*100)+1,len(e))):
            if not e[j] and st is None: st=j
            if e[j] and st is not None:
                if (j-st)/100>LO: m=(st+j)/200;c=(j-st)/100-KE;C.append((m-c/2,m+c/2))
                st=None
    y=[];q=0
    for a,b in C: y.append(x[int(q*SR):int(a*SR)]);q=b
    y.append(x[int(q*SR):]);n=240
    for i in range(len(y)-1): y[i]=y[i].copy();y[i+1]=y[i+1].copy();y[i][-n:]*=np.linspace(1,0,n);y[i+1][:n]*=np.linspace(0,1,n)
    sf.write(f'{V}/audio/voice_{p}.wav',np.concatenate(y),SR,subtype='PCM_16');f=lambda t:t-sum(min(b,t)-a for a,b in C if t>a)
    for w in W[p]: w['s'],w['e']=round(f(w['s']),3),round(f(w['e']),3)
    tot+=sum(b-a for a,b in C)
json.dump(W,open(V+'/words.json','w'),ensure_ascii=False,separators=(',',':'));print('took out %.1f s of pauses'%tot)
