"""cut the takes into lines: choose the pauses so that every piece is as long as its text wants, then hear each piece"""
import json,os,sys,subprocess,re,difflib,numpy as np,soundfile as sf
R=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,R+'/../../../../library/tools');from voicename import fname,text
T=json.load(open(R+'/voice_takes.json'));J=json.load(open(R+'/script.json'));C=json.load(open(R+'/cast.json'));S={l['id']:l for l in J['lines']};S['h1']={**J['hook_short'],'id':'h1'};S.update({l['id']:l for l in J['short_lines']});SR=48000
M=os.path.expanduser('~/listen');N='sherpa-onnx-whisper-base.en';os.makedirs(M,exist_ok=True)
if not os.path.isdir(f'{M}/{N}'): subprocess.run(f'cd {M} && curl -sfL -o m.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/{N}.tar.bz2 && tar xjf m.tar.bz2 && rm m.tar.bz2',shell=True,check=True)
try: import sherpa_onnx
except ImportError: subprocess.run([sys.executable,'-m','pip','install','-q','--break-system-packages','sherpa-onnx'],check=True);import sherpa_onnx
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=f'{M}/{N}/base.en-encoder.int8.onnx',decoder=f'{M}/{N}/base.en-decoder.int8.onnx',tokens=f'{M}/{N}/base.en-tokens.txt',num_threads=2)
def hear(a):
    a=np.concatenate([np.zeros(int(.3*SR)),a,np.zeros(int(.5*SR))]);a=a/max(1e-3,np.abs(a).max())*.8;a=np.convolve(a,np.ones(3)/3,'same')[::3].astype(np.float32);s=rec.create_stream();s.accept_waveform(16000,a);rec.decode_stream(s);return s.result.text.strip()
nm=lambda s:re.sub(r"[^a-z0-9]",'',s.lower());out={};bad=[]
os.makedirs(R+'/audio/final',exist_ok=True)
for k,t in T.items():
    a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'{R}/audio/final_{k}.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).copy();w=480;e=np.sqrt(np.convolve(a*a,np.ones(w)/w,'same'))[::w];th=max(.010*1,e.max()*.018);q=e<th
    P=[];i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            if j-i>=12 and i>0 and j<len(q): P.append((i,j))
            i=j
        else: i+=1
    on=np.where(~q)[0];s0,s1=on[0],on[-1]+1;L=[S[i] for i in t['ids']];n=np.array([len(text(l))+6. for l in L]);tot=(s1-s0)-0;K=len(L)
    # best choice of pauses
    INF=1e18;pts=[(s0,s0)]+P+[(s1,s1)];m=len(pts);rate=sum((b-a_) for a_,b in P);sp=(s1-s0-sum(j-i for i,j in P))/n.sum();D=np.full((K+1,m),INF);B=np.zeros((K+1,m),int);D[0,0]=0
    for c in range(1,K+1):
        for y in range(1,m):
            for x in range(y):
                if D[c-1,x]>=INF: continue
                l=pts[y][0]-pts[x][1]-sum(j-i for i,j in pts[x+1:y]);want=n[c-1]*sp;gap=(pts[y][1]-pts[y][0]);cost=((l-want)/(8+want))**2*3-(.012*min(gap,110) if y<m-1 else 0);v=D[c-1,x]+cost
                if v<D[c,y]: D[c,y]=v;B[c,y]=x
    y=m-1;cut=[]
    for c in range(K,0,-1): x=B[c,y];cut.append((pts[x][1],pts[y][0]));y=x
    for l,(x,y) in zip(L,cut[::-1]):
        i,j=max(0,x*w-int(.045*SR)),min(len(a),y*w+int(.09*SR));b=a[i:j].copy();f=int(.012*SR);b[:f]*=np.linspace(0,1,f);f=int(.05*SR);b[-f:]*=np.linspace(1,0,f);h=hear(b);r=difflib.SequenceMatcher(None,nm(text(l)),nm(h)).ratio();sf.write(f"{R}/audio/final/{fname(l,C)}",b,SR);out[str(l['id'])]=round(len(b)/SR,2)
        if r<.90: bad.append((l['id'],round(r,2),text(l),h))
json.dump(out,open(R+'/durations.json','w'));print(len(out),'lines',round(sum(out.values()),1),'s');[print(*b,sep=' | ') for b in bad]
