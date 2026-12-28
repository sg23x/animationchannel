#!/usr/bin/env python3
"""Cartoon look (Last to Know since ltk-008): from the narrator's lines to the times of all pictures, the subtitles and the sound.
python3 library/toon/cut.py VIDEO [draft|final] [times]     "times": only timeline.json, no sound
Reads script.json (lines: id, say, gap, count), shots.md, sound.json, audio/MODE/ID.wav, words.json (final: the second of every word). Writes timeline.json, tags.json, audio/mix.m4a.
shots.md, one picture a line:  12a | what is seen        first picture of line 12
                               12b @word | …             from this word on (@word:2 the second time, @+0.4 = that long after the last word, @-0.5 = before the line begins)
sound.json: {"start":.25,"tail":1.6,"sfx":[["thud","12b",.2,-6]],"music":[["bounce","1a","40a",-33]]}   name, picture (or picture@word), seconds after it, level in dB"""
import sys,os,json,re,math,subprocess
import numpy as np,soundfile as sf
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));sys.path.insert(0,R+'/library/tools');import where
d=where.find(sys.argv[1]);mode=sys.argv[2] if len(sys.argv)>2 else 'draft';only='times' in sys.argv;SR,FPS=48000,(30 if where.since(d,'fps60') else 24);J=lambda f:json.load(open(f'{d}/{f}'))
S=J('script.json')['lines'];SN=J('sound.json');WT=J('words.json') if mode=='final' and os.path.exists(d+'/words.json') else {};key=lambda w:re.sub(r"[^a-z0-9]","",w.lower())
fr=lambda t:round(t*FPS)/FPS
V={}
for l in S:
    a,sr=sf.read(f"{d}/audio/{mode}/{l['id']}.wav",dtype='float32');a=a if a.ndim==1 else a.mean(1)
    if sr!=SR: a=np.interp(np.arange(int(len(a)*SR/sr))*sr/SR,np.arange(len(a)),a).astype(np.float32)
    k=np.where(np.abs(a)>.008)[0];i,e=max(0,k[0]-int(.03*SR)),min(len(a),k[-1]+int(.1*SR));V[l['id']]=(a[i:e],i/SR)
t=SN.get('start',.25);T=[]
for i,l in enumerate(S):
    if i: t+=l.get('gap',.18)
    n=len(V[l['id']][0])/SR;T.append((t,t+n));t+=n
CLOSE=2.5;STORY=fr(t+SN.get('tail',1.6));END=STORY+CLOSE
# the second of every word
W=[]
for l,(a,b) in zip(S,T):
    w=l['say'].split();z=WT.get(str(l['id']))
    if z and len(z)==len(w): q=[max(a,a+x-V[l['id']][1]) for x in z]
    else:
        g=[len(key(x))+1.6+(6 if re.search(r'[.?!…]["”]?$',x) else 2.6 if x[-1] in ',:;' else 0) for x in w];g[-1]=len(key(w[-1]))+1;c=np.cumsum([0]+g)/sum(g);q=[a+.03+x*(b-a-.1) for x in c[:-1]]
    W.append([dict(t=x,s=round(s,3),e=round(min(b,q[i+1] if i+1<len(q) else b),3)) for i,(x,s) in enumerate(zip(w,q))])
# WHO SPEAKS: words inside quotation marks are spoken by somebody in the picture; only they move a mouth (owner, 29 December 2026: "mouth movement crappy").
# One run = what is said without a break in the quotation. v = how loud each 1/60 s is (0 to 9, the real voice), m = the shape of the mouth (A E O open, M closed, F teeth on the lip, S L K small), laid over the time in which the voice really sounds: the word times of a recording are not exact enough
VL=[(r'oo|ou|ow|oa|ew|ue|o|u|w','O',2),(r'ee|ea|ie|ei|ey|ay|ai|i|e|y','E',2),(r'au|a','A',2.2),(r'mm|bb|pp|m|b|p','M',1),(r'ff|ph|f|v','F',1),(r'th|ll|tt|dd|nn|l|t|d|n','L',.9),(r'ss|sh|ch|ck|s|z|j|c|x','S',1),(r'.','K',.8)]
def mouth(words):
    o=[]
    for x in words:
        x=re.sub('[^a-z]','',x.lower());x=dict(one='wun',come='kum',some='sum',have='hav',give='giv',know='no',are='ar',were='wer',you='yu',eight='ate',who='hu',school='skool').get(x,x)
        if len(x)>3 and re.search('[^aeiou]e$',x): x=x[:-1]
        while x:
            for r,k,w in VL:
                m=re.match(r,x)
                if m: o.append((k,w));x=x[m.end():];break
    return o or [('A',1)]
SAY=[]
for l,(a,b),w in zip(S,T,W):
    x=V[l['id']][0];h=SR//60;e=np.array([math.sqrt(float((x[i:i+h]**2).mean())) for i in range(0,max(1,len(x)-h),h)] or [0]);top=np.percentile(e[e>.004],90) if (e>.004).any() else 1;e=np.clip(e/top,0,1)**.75;runs=[];cur=None
    for q in w:
        if q['t'][0] in '"“': cur=[]
        if cur is not None: cur.append(q)
        if re.search(r'["”][.,!?]?$',q['t']) and cur is not None: runs.append(cur);cur=None
    if cur: runs.append(cur)
    for g in runs:
        i0=max(0,int((g[0]['s']-a)*60));i1=min(len(e),max(i0+2,int((g[-1]['e']-a)*60)));q=e[i0:i1].copy();on=q>.12
        # a pause of the voice of more than 0.12 s
        C=[];k=0
        while k<len(on):
            if on[k]:
                j=k
                while j<len(on) and (on[j] or on[j:j+8].any()): j+=1
                C.append((k,j));k=j
            else: k+=1
        C=[c for c in C if c[1]-c[0]>3] or [(0,len(q))];P2=[];z=[]
        for y in g:
            z.append(y['t'])
            if re.search(r'[.,!?;:]["”]?$',y['t']): P2.append(z);z=[]
        if z: P2.append(z)
        if len(P2)!=len(C): P2=[[y['t'] for y in g]];C2=[C]
        else: C2=[[c] for c in C]
        m=['-']*len(q)
        for ws,cs in zip(P2,C2):
            F=[f for c in cs for f in range(*c)];sh=mouth(ws);tot=sum(r[1] for r in sh);acc=0
            for k,r in sh:
                for f in F[int(acc/tot*len(F)):int((acc+r)/tot*len(F))+1]: m[f]=k
                acc+=r
        SAY.append(dict(s=round(a+i0/60,3),v=''.join(str(int(round(9*float(y)))) for y in q),m=''.join(m)))
# subtitles: 3 to 7 words
G=[]
for l,w in zip(S,W):
    # every sentence for itself; a long one is halved, best after a comma. Never a leftover word in front of the next sentence
    L=[];cur=[];n=lambda q:sum(len(y['t'])+1 for y in q)-1
    def halve(q):
        if n(q)<=42 or len(q)<4: return [q]
        k=min(range(2,len(q)-1),key=lambda k:abs(n(q[:k])-n(q[k:]))-(16 if re.search(r'[,:;]["”]?$',q[k-1]['t']) else 0));return halve(q[:k])+halve(q[k:])
    for x in w:
        cur.append(x)
        if re.search(r'[.?!…:]["”\']?$',x['t']): L+=halve(cur);cur=[]
    if cur: L+=halve(cur)
    for g in L: G.append(dict(s=g[0]['s'],e=g[-1]['e']+.25,w=g))
for a,b in zip(G,G[1:]): a['e']=round(min(a['e'],b['s']-.01) if b['s']-a['e']<.35 else a['e'],3)
# pictures
P=[];see={};idx={str(l['id']):i for i,l in enumerate(S)}
for r in open(d+'/shots.md'):
    m=re.match(r'^(\w*?\d+)([a-z]?)(?:\s+@(\S+))?\s*\|\s*(.+)',r)
    if not m: continue
    lid,sfx,at,sx=m[1],m[2],m[3],m[4].strip()
    if lid not in idx: sys.exit(f'STOP {lid}{sfx}: no such line in script.json')
    i=idx[lid];a,b=T[i]
    if not at: x=0 if not i else a-min(.12,S[i].get('gap',.18)*.6)
    elif re.match(r'[+-][\d.]+$',at): x=b+float(at) if at[0]=='+' else a+float(at)
    else:
        w,_,n=at.partition(':');c=[q for q in W[i] if key(q['t'])==key(w)]
        if len(c)<int(n or 1): sys.exit(f'STOP {lid}{sfx}: the word "{w}" is not in the line: {S[i]["say"]}')
        x=c[int(n or 1)-1]['s']-.02
    P.append(dict(id=lid+sfx,t0=fr(x),lines=[S[i]['id']],see=sx[:170]))
no=[k for k in idx if not any(str(p['lines'][0])==k for p in P)]
if no: print('lines without a picture of their own (the picture before goes on):',' '.join(no))
for a,b in zip(P,P[1:]+[None]):
    a['t1']=b['t0'] if b else STORY
bad=[f"{a['id']} {a['t1']-a['t0']:.2f} s" for a in P if a['t1']-a['t0']<.78]
if bad: sys.exit('STOP, pictures under 0.8 seconds (hard rule of cutting): '+', '.join(bad)+'. In shots.md: join it with the one before or after it, or cut on an earlier word')
flat=[w for q in W for w in q];cnt=None;C=[]
for l,(a,b) in zip(S,T):
    if 'count' in l: C.append((min([a]+[p['t0'] for p in P if p['lines'][0]==l['id']]),l['count']))
for p in P:
    p['t0'],p['t1']=round(p['t0'],4),round(p['t1'],4);p['words']=[w for w in flat if p['t0']-.05<=w['s']<p['t1']-.02];
    say=[y for y in SAY if y['s']<p['t1'] and y['s']+len(y['v'])/60>p['t0']]
    if say: p['say']=say
    p['subs']=[g for g in G if g['s']<p['t1'] and g['w'][-1]['e']>p['t0']+.04]
    z=[c for c in C if c[0]<=p['t1']-.3]
    if z and z[-1][1]: p['count']=[z[-1][1],round(z[-1][0]-p['t0'],3) if z[-1][0]>p['t0'] else -9]
P.append(dict(id='close',t0=STORY,t1=END,lines=[],see='closing frame: subscribe for more',words=[],subs=[]));json.dump(P,open(d+'/timeline.json','w'),ensure_ascii=False)
D=[q['t1']-q['t0'] for q in P[:-1]];nw=sum(len(x) for x in W);print(f"{mode}: {int(END//60)}:{END%60:04.1f} | {len(P)-1} pictures, {min(D):.1f} to {max(D):.1f} s, mean {sum(D)/len(D):.2f} | {nw} words, {nw/(STORY/60):.0f} a minute | longest: "+', '.join(f"{q['id']} {q['t1']-q['t0']:.1f}" for q in sorted(P[:-1],key=lambda q:q['t0']-q['t1'])[:6]))
json.dump(dict(cast={},talk=[],pulse=''),open(d+'/tags.json','w'))
os.makedirs(os.path.expanduser('~/cut'),exist_ok=True);json.dump(dict(mode=mode,lines=[dict(id=str(l['id']),t0=a,t1=b,words=w) for l,(a,b),w in zip(S,T,W)]),open(d+'/lines.json','w'),ensure_ascii=False)   # for short.py
if only: sys.exit()
snd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
def lib(n):
    for f in(f'{d}/audio/sfx/{n}.wav',f'{d}/audio/sfx/{n}.mp3',f'{R}/library/sounds/toon_{n}.mp3',f'{R}/library/sounds/sfx_{n}.mp3',f'{R}/library/sounds/music_{n}.mp3'):
        if os.path.exists(f): return snd(f)
    q=re.sub(r'^(toon|sfx|music)_|\.mp3$','',n);A=sorted(re.sub(r'^(toon|sfx|music)_|\.mp3$','',x) for x in os.listdir(R+'/library/sounds'))
    sys.exit(f'STOP: no sound "{n}". '+(f'Write "{q}".' if q in A and q!=n else 'There are: '+' '.join(dict.fromkeys(A))))
N=int(END*SR)+SR;voice=np.zeros(N,np.float32);mix=np.zeros(N,np.float32);CA={};get=lambda n:CA.setdefault(n,lib(n))
def put(b,x,at,g=1.):
    i=max(0,int(at*SR));e=min(len(b),i+len(x))
    if e>i: b[i:e]+=x[:e-i]*g
def fd(x,a,b):
    x=x.copy();a,b=min(len(x),int(a*SR)),min(len(x),int(b*SR))
    if a: x[:a]*=np.linspace(0,1,a,dtype=np.float32)
    if b: x[-b:]*=np.linspace(1,0,b,dtype=np.float32)
    return x
lev=lambda x:math.sqrt(float((x[np.abs(x)>.01]**2).mean())) if (np.abs(x)>.01).any() else 1
for l,(a,b) in zip(S,T): x=V[l['id']][0];put(voice,fd(x*(.13/lev(x)),.008,.04),a)
PI={p['id']:p for p in P}
def when(k):
    i,_,w=k.partition('@')
    if i not in PI: sys.exit(f'STOP sound.json: no picture {i}')
    if not w: return PI[i]['t0']
    w,_,n=w.partition(':');c=[q for q in PI[i]['words'] if key(q['t'])==key(w)]
    if len(c)<int(n or 1): sys.exit(f'STOP sound.json: no word "{w}" in picture {i}')
    return c[int(n or 1)-1]['s']
for s in SN.get('sfx',[]):
    n,k,o,g=(s+[0,-8])[:4] if len(s)<4 else s[:4];x=get(n)
    if len(s)>4: x=x[:int(s[4]*SR)]
    put(mix,fd(x,.003,min(.2,len(x)/SR/3)),when(k)+o,10**(g/20)*.5/max(.05,float(np.abs(x).max())))
sf.write(os.path.expanduser('~/cut/dry_'+where.tag(d)+'.wav'),(mix+voice)[:int(END*SR)],SR,subtype='FLOAT')   # voice and sounds without music, for short.py
for m in SN.get('music',[]):
    n,a,b,g=m[:4];a=0 if a==0 else when(a);b=END if b=='end' else when(b);x=get(n);k=int(1.2*SR);y=np.zeros(int((b-a)*SR)+len(x)+SR,np.float32);w=np.ones(len(x),np.float32);w[:k]=np.linspace(0,1,k);w[-k:]=np.linspace(1,0,k);i=0
    while i<int((b-a)*SR): y[i:i+len(x)]+=x*w if i else x*np.concatenate([np.ones(k,np.float32),w[k:]]);i+=len(x)-k
    y=y[:int((b-a)*SR)];put(mix,fd(y*(10**(g/20)/math.sqrt(float((x**2).mean())+1e-9)),.25,m[4] if len(m)>4 else .8),a)
room=np.random.default_rng(1).normal(0,1,N+4800);room=np.convolve(room,np.ones(48)/48,'same')[:N]*.0075   # a very quiet room, so that a silence is never a hole in the sound
al=np.clip(fd((mix+voice+room.astype(np.float32))[:int(END*SR)],0,1.0),-1,1);os.makedirs(os.path.expanduser('~/cut'),exist_ok=True);r=os.path.expanduser('~/cut/toon.wav');sf.write(r,al,SR,subtype='FLOAT')
q=subprocess.run(['ffmpeg','-hide_banner','-i',r,'-af','loudnorm=I=-14.5:TP=-1.3:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;q=json.loads(q[q.rindex('{'):])
subprocess.run(['ffmpeg','-y','-v','error','-i',r,'-af',f"loudnorm=I=-14.5:TP=-1.3:LRA=11:linear=true:measured_I={q['input_i']}:measured_TP={q['input_tp']}:measured_LRA={q['input_lra']}:measured_thresh={q['input_thresh']}:offset={q['target_offset']}",'-ar',str(SR),'-ac','2',d+'/audio/mix.wav'],check=True)
subprocess.run(['ffmpeg','-y','-v','error','-i',d+'/audio/mix.wav','-c:a','aac','-b:a','192k',d+'/audio/mix.m4a'],check=True);print('sound ready')
