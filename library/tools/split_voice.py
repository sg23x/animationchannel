#!/usr/bin/env python3
"""Cuts the final recordings into one file a line. python3 library/tools/split_voice.py VIDEO
Reads voice_takes.json (which lines a take holds, what was said), audio/final_TAKE.mp3 and final_words.json {take: [[word, start, end], …]} (word times from the transcript of the fresh recording, free).
Writes audio/final/NAME.wav (same names as the draft) and words.json {line id: [start of every word on screen, seconds in that file]} for exact subtitles. Pauses inside a line over 0.55 s become 0.45 s (PMAX=.9 in front of the command keeps more of the speaker's own pauses: right for a calm narrator who is quicker than the free voice)."""
import sys,os,json,glob,re,difflib,subprocess
import numpy as np,soundfile as sf
<<<<<<< HEAD
import where;from voicename import fname,text
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));d=where.find(sys.argv[1]);J=lambda f:json.load(open(f'{d}/{f}'))
S={l['id']:l for l in J('script.json')['lines']};C=J('cast.json');T=J('voice_takes.json');W=J('final_words.json');SR=48000;PMAX=float(os.environ.get('PMAX','.55'));os.makedirs(d+'/audio/final',exist_ok=True);nm=lambda w:re.sub(r"[^a-z0-9]",'',w.lower());out={};rep=[]
=======
from voicename import fname,text
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));d=glob.glob(f'{R}/videos/{sys.argv[1]}*')[0];J=lambda f:json.load(open(f'{d}/{f}'))
S={l['id']:l for l in J('script.json')['lines']};C=J('cast.json');T=J('voice_takes.json');W=J('final_words.json');SR=48000;os.makedirs(d+'/audio/final',exist_ok=True);nm=lambda w:re.sub(r"[^a-z0-9]",'',w.lower());out={};rep=[]
def notags(L):   # a direction may have several words: '[a', 'small', 'voice]'
    o=[];z=0
    for x in L:
        if x[0].startswith('['): z=1
        if not z: o.append(x)
        if x[0].endswith(']'): z=0
    return o
>>>>>>> origin/main
for k,t in T.items():
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{d}/audio/final_{k}.mp3','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
    w=notags(W[k]);h=int(.01*SR);e=np.sqrt(np.convolve(a**2,np.ones(h)/h,'same')[::h])
    quiet=lambda x,y:(lambda i,j:(i+int(np.argmin(np.convolve(e[i:max(j,i+1)],np.ones(5)/5,'same'))))*.01)(max(0,int(x*100)),min(len(e),int(y*100)))
    n=0;L=[]
    for i in t['ids']:
        m=text(S[i]).split();g=w[n:n+len(m)];n+=len(m)
        if [nm(x) for x in m]!=[nm(x[0]) for x in g]: sys.exit(f'STOP: take {k}, line {i}: "{" ".join(m)}" is not "{" ".join(x[0] for x in g)}"')
        L.append((i,m,g))
    if n!=len(w): sys.exit(f'STOP: take {k} has {len(w)} words, the script {n}')
    # the word times of the transcript come up to 0.25 s late (video 3: "The", "One", "Eleven" lost their first sound). So: the longest real silence between the last word and the next one, never a point inside a word
    pk=np.percentile(e,98)
    def gap(p,q):
        i,j=int((p[2][-1][1]+.05)*100),int((q[2][0][1]+.12)*100);z=e[i:j]<.035*pk;best=(0,0);k=0
        for n0,v in enumerate(list(z)+[False]):
            if v: k+=1
            else:
                if k>best[1]-best[0]: best=(n0-k,n0)
                k=0
        if best[1]-best[0]<4: g0=quiet(p[2][-1][1]+.05,q[2][0][1]+.05);print('look: hardly a pause between',p[0],'and',q[0]);return g0,g0
        return (i+best[0])*.01,(i+best[1])*.01
    GP=[gap(p,q) for p,q in zip(L,L[1:])];E1=[min(a0+.3,b0) for a0,b0 in GP]+[len(a)/SR];S1=[0.]+[max(a0,b0-.12) for a0,b0 in GP]
    for (i,m,g),x,y in zip(L,S1,E1):
        s=a[int(x*SR):int(y*SR)].copy();ws=[q[1]-x for q in g];on=np.where(np.abs(s)>.02*np.abs(s).max())[0][0]/SR;ws[0]=min(ws[0],on)
        if len(s)<.2*SR: sys.exit(f"STOP: line {i} is empty: {x:.2f} to {y:.2f}, words {g}")
        # long pauses inside the line
        thr=max(.004,.035*np.abs(s).max());q=np.sqrt(np.convolve(s**2,np.ones(h)/h,'same'));P=[];z=None
        for f in range(0,len(q),h):
            if q[f]<thr*.6: z=f if z is None else z
            else:
                if z is not None and z>int(.05*SR) and f-z>PMAX*SR: P.append((z,f))
                z=None
        for u,v in reversed(P):
            cut=(v-u)-int((PMAX-.1)*SR);mid=(u+v)//2;c0,c1=mid-cut//2,mid-cut//2+cut;s=np.concatenate([s[:c0],s[c1:]]);ws=[q0-cut/SR if q0>c0/SR else q0 for q0 in ws]
        r=min(len(s)//4,int(.008*SR));s[:r]*=np.linspace(0,1,r);s[-r:]*=np.linspace(1,0,r);sf.write(f"{d}/audio/final/{fname(S[i],C)}",s,SR)
        sc=S[i]['say'].split();o=[None]*len(sc)
        for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,[nm(q0.replace('’',"'")) for q0 in sc],[nm(q0) for q0 in m],autojunk=False).get_opcodes():
            for z0 in range(i1,i2): o[z0]=(ws[max(j1,j2-(i2-z0))] if z0>i1 and j2-j1>i2-i1 else ws[min(j2-1,j1+z0-i1)]) if j2>j1 else None   # '11:27. 33' is said in three words: the first word starts, the rest is counted from the end
        for z0 in range(len(o)):
            if o[z0] is None: o[z0]=(o[z0-1] if z0 else 0)+.2
        out[i]=[round(float(q0),3) for q0 in o];rep.append((i,len(s)/SR,S[i]))
json.dump(out,open(d+'/words.json','w'))
D=lambda l:(lambda f:sf.info(f).duration if os.path.exists(f) else 0)(f"{d}/audio/draft/{fname(l,C)}")
rep.sort(key=lambda x:x[0]);print(len(rep),'lines',round(sum(r[1] for r in rep)),'s, draft',round(sum(D(r[2]) for r in rep)),'s')
for i,n,l in rep:
    q=n/max(.1,D(l))
    if q<.72 or q>1.4: print(i,l['speaker'] or '-',round(n,2),'s, draft',round(D(l),2),'|',l['say'])
