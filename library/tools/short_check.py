#!/usr/bin/env python3
"""HARD RULE (owner, 26 December 2026): "The 3 min version could have poor cuts. Audio may also get cut off. Make sure this never happens."
python3 library/tools/short_check.py VIDEO FILE.mp4 [FILE2.mp4]     checks the finished tall files (SET=shorts_full in front is the default)
python3 library/tools/short_check.py VIDEO sound                    only the sound, before anything is drawn
python3 library/tools/short_check.py VIDEO long FILM.mp4           the long film: every line heard in the finished sound
python3 library/tools/short_check.py VIDEO selftest [FILE.mp4]                 faults on purpose: are they all caught?
python3 library/tools/short_check.py VIDEO ok?                      did the files pass for the plan as it is now? (exit 0 or 1)
1 every line is heard again out of the finished sound and compared with its own recording: first word, last word, everything between. 2 the sound is as long as the picture and does not stop early. 3 rest after the last word.
4 every picture change of the finished file: no picture under .7 s (a flash), no black or frozen second. shorts.py and short_full.py themselves refuse half sentences, half words, too short pictures (where.py, MINP) and a change of picture in the middle of a word.
Without its pass step.py does not finish the upload step, and nothing is sent to the owner."""
import sys,os,json,glob,re,difflib,subprocess,hashlib
import numpy as np,soundfile as sf
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import where;from voicename import fname,text
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));SET=os.environ.get('SET','shorts_full');d=where.find(sys.argv[1]);O=f'{d}/{SET}';A=sys.argv[2:];pl=lambda:hashlib.sha256(b''.join(open(f,'rb').read() for f in sorted(glob.glob(O+'/p?.json')))).hexdigest()
if A==['ok?']:
    f=O+'/check.json';c=json.load(open(f)) if os.path.exists(f) else {};ok=c.get('plan')==pl() and c.get('files') and not c.get('faults');print('OK, the short version has passed' if ok else 'the short version has not passed: python3 library/tools/short_check.py '+sys.argv[1]+' FILE.mp4');sys.exit(0 if ok else 1)
S={l['id']:l for l in json.load(open(d+'/script.json'))['lines']};C=json.load(open(d+'/cast.json'));WT=json.load(open(d+'/words.json'));_h=json.load(open(d+'/script.json')).get('hook_short',{});_='say' in _h and S.update({'h1':dict(id='h1',speaker=_h.get('speaker') or '',**{k:v for k,v in _h.items() if k not in('id','speaker')})});M=os.path.expanduser('~/listen');N='sherpa-onnx-whisper-base.en';rec=None;OWN={}
def hear(a,sr):
    global rec
    if rec is None:
        if not os.path.isdir(f'{M}/{N}'): subprocess.run([sys.executable,R+'/library/tools/listen.py',sys.argv[1],'final','1'],check=True,capture_output=True)
        import sherpa_onnx;rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=f'{M}/{N}/base.en-encoder.int8.onnx',decoder=f'{M}/{N}/base.en-decoder.int8.onnx',tokens=f'{M}/{N}/base.en-tokens.txt',num_threads=2)
    a=np.interp(np.arange(0,len(a),sr/16000),np.arange(len(a)),np.convolve(a,np.ones(3)/3,'same')).astype(np.float32);a=a/max(1e-3,np.abs(a).max())*.8;s=rec.create_stream();s.accept_waveform(16000,np.concatenate([np.zeros(8000,np.float32),a,np.zeros(40000,np.float32)]));rec.decode_stream(s);return [NUM.get(x,x) for x in re.sub(r'[^a-z0-9 ]','',s.result.text.lower().replace('-',' ')).split()]   # the recognizer writes "9" or "nine", as it likes
NUM=dict(zip('1 2 3 4 5 6 7 8 9 10'.split(),'one two three four five six seven eight nine ten'.split()))
wav=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
like=lambda a,b:difflib.SequenceMatcher(None,a,b).ratio()
NEW=SET=='shorts_full' and os.path.exists(d+'/short_plan.json')   # the plan of short_full.py wins over an older shorts_full.json
def plan_lines(n): return json.load(open(d+'/short_plan.json'))['lines'] if NEW else json.load(open(f'{d}/{SET}.json'))['parts'][n-1]['lines']
def words_of(x,W):   # first and last word: "w" counts words (shorts.py), "s" counts sentences (short_full.py)
    if not NEW: return x.get('w',[0,len(W)-1])
    e=[m for m in range(len(W)) if W[m][-1] in '.?!'];e=e if e and e[-1]==len(W)-1 else e+[len(W)-1];a,b=x.get('s') or [1,len(e)];return 0 if a==1 else e[a-2]+1,e[b-1]
def lines(P):   # the lines of the plan: number, first and last word, time
    if 'long' in P:
        for l in P['long']:
            W=S[l]['say'].split();w=P['w'][:len(W)];P['w']=P['w'][len(W):];assert [q['t'] for q in w]==[q.upper() for q in W],(l,w);yield l,0,len(W)-1,len(W),w[0]['s'],w[-1]['e'],S[l]['say']
        return
    G=[w for g in P['groups'] for w in g['w']];k=0
    for x in plan_lines(P['n']):
        W=S[x['l']]['say'].split();i,j=words_of(x,W);w=G[k:k+j-i+1];k+=j-i+1;assert [q['t'] for q in w]==[q.upper() for q in W[i:j+1]],x;yield x['l'],i,j,len(W),w[0]['s'],w[-1]['e'],' '.join(W[i:j+1])
def sound(P,a,sr=48000):
    F=[]
    if abs(len(a)/sr-P['end'])>.08: F.append(f"the sound is {len(a)/sr:.2f} s long, the picture {P['end']:.2f} s")
    L=list(lines(P))
    for n,(l,i,j,W,s,e,say) in enumerate(L):
        o,q=sf.read(f"{d}/audio/final/{fname(S[l],C)}",dtype='float32');o=o if o.ndim==1 else o.mean(1);w=WT[str(l)];b0=0 if i==0 else max(0,w[i]-.04);b1=len(o)/q if j==W-1 else w[j+1]-.1
        x=OWN.get((l,i,j)) or OWN.setdefault((l,i,j),hear(o[int(b0*q):int(b1*q)],q));y=hear(a[max(0,int((s-.10)*sr)):int((min(e+.2,L[n+1][4]-.05) if n+1<len(L) else e+.3)*sr)],sr);z=re.sub(r'[^a-z0-9 ]','',say.lower().replace('-',' ')).split()
        # heard like the clean recording, or like the script: both are right
        r=max(like(' '.join(x),' '.join(y)),like(' '.join(z),' '.join(y)));f0=y and max(like(y[0],x[0]) if x else 0,like(y[0],z[0]));f1=y and max(like(y[-1],x[-1]) if x else 0,like(y[-1],z[-1]))
        if r<.8 or not f0 or f0<.5 or not f1 or f1<.5: F.append(f'line {l} at {s:.1f} s: "{say}" is heard as "{" ".join(y)}"')
    e=L[-1][5];v=a[int((P['card']+.0)*sr):int(P['card']*sr)+sr]
    if P['card']-e<.25: F.append(f"only {P['card']-e:.2f} s between the last word and the last card")
    if P['end']-P['card']<.99: F.append('the last card is shorter than 1 s')
    return F,len(L)
def pixels(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','scale=108:192:flags=area,format=gray','-f','rawvideo','-'],capture_output=True,check=True).stdout,np.uint8).reshape(-1,192,108)
def picture(P,V):
    F=[];n=round(P['end']*24);V=V.astype(np.int16)
    if len(V)!=n: F.append(f'{len(V)} pictures instead of {n}')
    V=V[:,30:,:]   # without the top line
    D=np.array([0]+[np.abs(b-a).mean() for a,b in zip(V,V[1:])]);med=np.array([np.median(D[max(0,i-8):i+9]) for i in range(len(D))]);cut=[i for i in range(1,len(D)) if D[i]>max(7,4*med[i]+3)]   # every one, also two in a row: a single wrong picture is a flash
    pl_=[round(s['p0']*24) for s in P['shots'][1:]];cut=[c for c in cut if c<round(P['card']*24)-1]
    E=[0]+cut+[round(P['card']*24)]
    for a,b in zip(E,E[1:]):
        if 0<b-a<17: F.append(f'a picture of only {(b-a)/24:.2f} s at {a/24:.2f} s (a flash)')
    for s in P['shots']:   # the window moves exactly when the scene changes its own picture, not one frame earlier or later
        if s.get('jump'):
            j=int(np.ceil((s['p0']+s['jump'][0]*(s['p1']-s['p0']))*24-1e-6));k=max(range(j-3,j+4),key=lambda x:D[x])
            if k!=j or max(D[j-1],D[j+1])>.5*D[j]: F.append(f"picture {s['q']}: the window jumps at frame {j}, the scene changes at frame {k} ({j/24:.2f} s): correct 'cut' in the plan")
    miss=[i for i in pl_ if not any(abs(i-c)<=1 for c in cut)];B=V.mean((1,2))
    for i in range(0,round(P['card']*24)-24,12):
        if B[i:i+24].max()<4: F.append(f'black for a second at {i/24:.1f} s')
        if D[i+1:i+24].max()<.01: F.append(f'the picture stands still at {i/24:.1f} s')
    return F,dict(changes=len(cut),planned=len(pl_),soft=[round(i/24,2) for i in miss],inside=[round(c/24,2) for c in cut if not any(abs(c-i)<=1 for i in pl_)])
if __name__=='__main__':
    P=json.load(open(O+'/p1.json')) if A[:1]!=['long'] else None
    if A[:1]==['selftest']:
        a=wav(O+'/p1.wav').copy();L=list(lines(P));T=[]
        def t(name,b,P=P): F,_=sound(P,b);T.append(bool(F));print('caught' if F else 'MISSED',name,'|',F[0] if F else '')
        g=L[3];b=a.copy();e=int(g[5]*48000);b[int((g[5]-.55)*48000):e]=0;t('the end of a line is missing',b)
        g=L[8];b=a.copy();b[int(g[4]*48000):int((g[4]+.45)*48000)]=0;t('the start of a line is missing',b)
        t('the sound stops two seconds early',a[:-96000]);b=a.copy();b[int(L[-1][5]*48000)-30000:]=0;t('the last word is cut off',b)
        if A[1:]:   # faults in the pictures of a finished file
            V=pixels(A[1]);q=max(P['shots'],key=lambda s:s['p1']-s['p0']);m=round((q['p0']+q['p1'])*12);c=round(P['shots'][20]['p0']*24)
            def u(name,b): F,_=picture(P,b);T.append(bool(F));print('caught' if F else 'MISSED',name,'|',F[0] if F else '')
            F,_=picture(P,V);T.append(not F);print('caught' if not F else 'MISSED','a good film passes','|',F[:1])
            b=V.copy();b[m]=V[(m+900)%2000];u('one wrong picture inside a scene',b);b=V.copy();b[c-1]=V[(c+900)%2000];u('one wrong picture right before a cut',b)
            b=V.copy();b[c-12:c]=V[(c+900)%2000];u('half a second of another picture',b);b=V.copy();b[m:m+40]=0;u('black',b);b=V.copy();b[m:m+48]=V[m];u('the picture stands still',b);u('ten pictures are missing',V[10:])
        if NEW:   # short_full.py knows only whole sentences: here the plan is made too long
            K=json.load(open(d+'/short_plan.json'));K['lines']+=[{'l':x['l']} for x in K['lines'][:20]];json.dump(K,open(d+'/shorts_test.json','w'));os.makedirs(d+'/shorts_test',exist_ok=True);r=subprocess.run([sys.executable,R+'/library/short_full.py',where.rel(d)],env={**os.environ,'SET':'shorts_test'},capture_output=True,text=True);K_='STOP' in r.stderr;T.append(K_);print('caught' if K_ else 'MISSED','too long','|',(r.stderr.strip().splitlines() or [''])[-1][:150])
        else: J=json.load(open(f'{d}/{SET}.json'))
        for name,ch in () if NEW else (('half a sentence',lambda X:X[8].update(w=[0,3])),('a picture that is too short',lambda X:next(x for x in X if x['l']==91).update(pad=0) if any(x['l']==91 for x in X) else X.insert(1,X[0])),('too long',lambda X:X.extend(X[:12]))):
            K=json.loads(json.dumps(J));ch(K['parts'][0]['lines']);json.dump(K,open(f'{d}/shorts_test.json','w'));r=subprocess.run([sys.executable,R+'/library/shorts.py',where.rel(d),'plan'],env={**os.environ,'SET':'shorts_test'},capture_output=True,text=True);K_='STOP' in r.stderr;T.append(K_);print('caught' if K_ else 'MISSED',name,'|',(r.stderr.strip().splitlines() or [''])[-1][:150])
        subprocess.run(f'rm -rf "{d}/shorts_test.json" "{d}/shorts_test"',shell=True);print(sum(T),'of',len(T),'faults caught');sys.exit(0 if all(T) else 1)
    if A[:1]==['long']:   # the long film: every line, heard in the finished sound
        T=json.load(open(d+'/timeline_lines.json'));ids=[]
        for q in T: ids+=[i for i in q['lines'] if i not in ids and not S[i].get('text_only')]
        z=round(T[-1]['t1'],4);P=dict(long=ids,w=[w for q in T for g in q['subs'] for w in g['w']],end=z,card=z-1);F,n=sound(P,wav(A[1]));print(n,'lines heard,',len(F),'faults');print(*F,sep='\n');sys.exit(1 if F else 0)
    if A==['sound']:
        F,n=sound(P,wav(O+'/p1.wav'));print(n,'lines heard,',len(F),'faults');print(*F,sep='\n');sys.exit(1 if F else 0)
    allF=[]
    for f in A:
        m=re.match(r'Part (\d+) ',os.path.basename(f));P=json.load(open(f'{O}/p{m[1] if m else 1}.json'));F,n=sound(P,wav(f));G,i=picture(P,pixels(f));allF+=[os.path.basename(f)+': '+x for x in F+G];print(os.path.basename(f),'|',n,'lines heard |',i)
    json.dump(dict(plan=pl(),files=[os.path.basename(f) for f in A],faults=allF),open(O+'/check.json','w'),indent=1);print(len(allF),'faults');print(*allF,sep='\n');sys.exit(1 if allF else 0)
