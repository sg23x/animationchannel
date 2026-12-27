#!/usr/bin/env python3
"""python3 library/tools/short_listen.py VIDEO [wav]   hears the finished short version, every line in the mix with 0.25 s around it, and measures every edge of the voice. 0 credits."""
import sys,os,json,glob,re,subprocess,where,numpy as np,soundfile as sf,sherpa_onnx
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));d=where.find(sys.argv[1]);P=json.load(open(d+'/'+os.environ.get('SET','shorts_full')+'/p1.json'));f=sys.argv[2] if len(sys.argv)>2 else d+'/'+os.environ.get('SET','shorts_full')+'/p1.wav'
M=os.path.expanduser('~/listen/sherpa-onnx-whisper-base.en');rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=M+'/base.en-encoder.int8.onnx',decoder=M+'/base.en-decoder.int8.onnx',tokens=M+'/base.en-tokens.txt',num_threads=2)
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
L=[];pl=None
for g in P['groups']:
    k=(g['w'][0]['s']);
    if L and L[-1][2][-1]['e']>=k-.02: L[-1][2]+=g['w']
    else: L.append([g['who'],k,list(g['w'])])
N=lambda s:re.sub(r'[^a-z0-9 ]','',s.lower().replace('’',"'").replace("'",'')).split();bad=0
for who,s,w in L:
    e=w[-1]['e'];y=x[int(max(0,s-.25)*16000):int((e+.3)*16000)];q=rec.create_stream();q.accept_waveform(16000,np.concatenate([np.zeros(4000,np.float32),y,np.zeros(8000,np.float32)]));rec.decode_stream(q);h=N(q.result.text);t=N(' '.join(z['t'] for z in w))
    if h!=t: bad+=1;print(f"{int(s//60)}:{s%60:04.1f} {who or 'NARRATOR'}: want '{' '.join(t)}' | heard '{' '.join(h)[:110]}'")
print(len(L),'pieces heard,',bad,'differ')
