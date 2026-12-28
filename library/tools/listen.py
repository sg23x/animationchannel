#!/usr/bin/env python3
"""A free listening test: a speech recognizer on this machine hears every final line and compares it with the script. python3 library/tools/listen.py VIDEO [final|draft] [ids…]
Finds a direction that was spoken aloud, a wrong or missing word, a cut word. Whisper base.en comes from GitHub (sherpa-onnx, 200 MB) into ~/listen the first time. About 2 minutes for a film."""
import sys,os,json,glob,re,difflib,subprocess
import numpy as np,soundfile as sf
import where;from voicename import fname as fname_,text
TOON=lambda:where.since(where.find(sys.argv[1]),'toon')   # the cartoon look: one narrator, a file is named after its line
fname=lambda l,c:f"{l['id']}.wav" if TOON() else fname_(l,c)
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));M=os.path.expanduser('~/listen');N='sherpa-onnx-whisper-base.en';os.makedirs(M,exist_ok=True)
if not os.path.isdir(f'{M}/{N}'): subprocess.run(f'cd {M} && curl -sfL -o m.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/{N}.tar.bz2 && tar xjf m.tar.bz2 && rm m.tar.bz2',shell=True,check=True)
try: import sherpa_onnx
except ImportError: subprocess.run([sys.executable,'-m','pip','install','-q','--break-system-packages','sherpa-onnx'],check=True);import sherpa_onnx
d=where.find(sys.argv[1]);mode=sys.argv[2] if len(sys.argv)>2 else 'final';ids=sys.argv[3:];C=json.load(open(d+'/cast.json'))
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=f'{M}/{N}/base.en-encoder.int8.onnx',decoder=f'{M}/{N}/base.en-decoder.int8.onnx',tokens=f'{M}/{N}/base.en-tokens.txt',num_threads=2)
NU={'1':'one','2':'two','3':'three','4':'four','5':'five','6':'six','7':'seven','8':'eight','9':'nine','16':'sixteen','55':'fiftyfive'}
nm=lambda s:[NU.get(x,x) for x in re.sub(r"[^a-z0-9 ]",'',s.lower().replace('-',' ').replace("’","'")).split()]
bad=0
for l in json.load(open(d+'/script.json'))['lines']:
    if ids and str(l['id']) not in ids: continue
    a,sr=sf.read(f"{d}/audio/{mode}/{fname(l,C)}",dtype='float32');a=np.concatenate([np.zeros(int(.3*sr),np.float32),a if a.ndim==1 else a.mean(1),np.zeros(int(.5*sr),np.float32)]);a=a/max(1e-3,np.abs(a).max())*.8;a=np.interp(np.arange(0,len(a),sr/16000),np.arange(len(a)),np.convolve(a,np.ones(3)/3,'same')).astype(np.float32);sr=16000
    s=rec.create_stream();s.accept_waveform(sr,a);rec.decode_stream(s);h=s.result.text.strip();r=difflib.SequenceMatcher(None,''.join(nm(text(l))),''.join(nm(h))).ratio()
    if r<.93: bad+=1;print(l['id'],l['speaker'] or '-',f'{r:.2f}','| script:',text(l),'| heard:',h)
print(bad,'lines to look at')
