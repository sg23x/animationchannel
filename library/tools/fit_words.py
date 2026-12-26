#!/usr/bin/env python3
"""python3 library/tools/fit_words.py VIDEO    moves the first and last word of every line in words.json to where the voice really starts and stops
Run it once after words.json is written and audio/voice_N.mp3 are there, before `sound.py timing`. Without it the silence after a line counts as speech and the film gets a minute too long."""
import sys,os,json,subprocess,where
import numpy as np
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));V=where.find(sys.argv[1])
W=json.load(open(V+'/words.json'));S=json.load(open(V+'/script.json'))['lines'];cutS=cutE=0
for p in sorted(W,key=int):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{V}/audio/voice_{p}.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
    e=np.array([np.sqrt(np.mean(x[i:i+160]**2)+1e-12) for i in range(0,len(x)-160,160)]);loud=e>10**(-44/20)   # 10 ms steps
    w=W[p];i=0;L=[]
    for l in [l for l in S if str(l['part'])==p]: n=len(l['say'].split());L.append((l['id'],i,i+n-1));i+=n
    if i!=len(w): sys.exit(f'STOP: part {p} has {i} words in the script and {len(w)} in words.json')
    B=[]
    for k,(a,q) in enumerate(zip(L,L[1:]+[None])):   # the longest silence around each line end
        f=int((w[a[2]]['s']+.05)*100);t=int((w[q[1]]['e'])*100) if q else len(loud);best=(None,None);st=None
        for j in range(f,min(t,len(loud))+1):
            on=j>=min(t,len(loud)) or loud[j]
            if not on and st is None: st=j
            if on and st is not None:
                if best[0] is None or j-st>best[1]-best[0]: best=(st,j)
                st=None
        B.append(best)
    for k,(z0,z1) in enumerate(B):
        if z0 is None or z1-z0<8: print('no clear pause after line',L[k][0]);continue
        a=w[L[k][2]];cutE+=max(0,a['e']-z0/100);a['e']=round(max(a['s']+.06,z0/100),3)
        if k+1<len(L): b=w[L[k+1][1]];cutS+=abs(b['s']-z1/100);b['s']=round(min(z1/100,b['e']-.05),3)
json.dump(W,open(V+'/words.json','w'),ensure_ascii=False,separators=(',',':'));print('trimmed %.1f s of silence at line ends, moved line starts by %.1f s in all'%(cutE,cutS))
