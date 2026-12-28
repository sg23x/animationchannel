#!/usr/bin/env python3
"""Hears every line in the FINISHED file, with music and effects, and compares it with the script. 0 credits. python3 library/toon/hear.py VIDEO FILM.mp4 lines|shorts_full|teaser"""
import sys,os,json,re,difflib,subprocess,numpy as np,sherpa_onnx
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));sys.path.insert(0,R+'/library/tools');import where
V=where.find(sys.argv[1])+'/';f,mode=sys.argv[2:4]
M=os.path.expanduser('~/listen/sherpa-onnx-whisper-base.en');rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=M+'/base.en-encoder.int8.onnx',decoder=M+'/base.en-decoder.int8.onnx',tokens=M+'/base.en-tokens.txt',num_threads=2)
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
if mode=='lines': L=[(l['id'],l['t0'],l['t1'],' '.join(w['t'] for w in l['words'])) for l in json.load(open(V+'lines.json'))['lines']]
else:
    P=json.load(open(V+mode+'/p1.json'));G=P['groups'];L=[];c=[]
    for g in G:
        c+=g['w']
        if re.search(r'[.?!]["”]?$',c[-1]['t']): L.append((round(c[0]['s'],1),c[0]['s'],c[-1]['e'],' '.join(w['t'] for w in c)));c=[]
N={'1':'one','2':'two','3':'three','4':'four','5':'five','6':'six','7':'seven','8':'eight','9':'nine','12':'twelve','11':'eleven','10':'ten','4000':'fourthousand','mr':'mister'}
nm=lambda s:''.join(N.get(q,q) for q in re.sub(r"[^a-z0-9 ]",'',s.lower().replace(',','').replace('-',' ').replace("’","'")).split())
bad=0
for i,a,b,t in L:
    s=x[max(0,int((a-.15)*16000)):int((b+.2)*16000)];s=np.concatenate([np.zeros(4800,np.float32),s/max(1e-3,np.abs(s).max())*.8,np.zeros(8000,np.float32)])
    z=rec.create_stream();z.accept_waveform(16000,s);rec.decode_stream(z);h=z.result.text.strip();r=difflib.SequenceMatcher(None,nm(t),nm(h)).ratio()
    if r<.93: bad+=1;print(i,f'{r:.2f}','|',t,'| heard:',h,flush=True)
print(len(L),'lines heard,',bad,'to look at')
