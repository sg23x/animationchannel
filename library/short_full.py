#!/usr/bin/env python3
"""The version under 3 minutes, cut like a film (since 26 December 2026, after the owner's "poor cuts, audio cuts off").
python3 library/short_full.py VIDEO      reads short_plan.json (lines, sentences, sections) + short_windows.json, writes shorts_full/p1.json and shorts_full/p1.wav
Rules built in: whole sentences only, a line is cut only in a real pause of at least 0.12 s, the voice always dies away by itself, sound effects of the long film come with their pictures, a quiet bed of wind or room under everything,
music pieces overlap, no picture under 0.95 s, no frozen picture, a short fade where time or place changes. Then tall_look.py, tall_cloud.py and tall_join.py with SET=shorts_full."""
import sys,os,json,glob,math,re,subprocess
import numpy as np,soundfile as sf
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,R+'/library/tools')
import where;from voicename import fname
d=where.find(sys.argv[1]);SR,FPS=48000,24;SET=os.environ.get('SET','shorts_full');O=f'{d}/{SET}';os.makedirs(O,exist_ok=True)
J=lambda f:json.load(open(f'{d}/{f}'));S={l['id']:l for l in J('script.json')['lines']};CAST=J('cast.json');TL=J('timeline.json');WT=J('words.json');SN=J('sound.json');PL=J('short_plan.json' if SET=='shorts_full' else SET+'.json');WIN=J('short_windows.json')
# the hook of the short version (hook_short in script.json, take 'hook' in voice_takes.py) is line 'h1' of the plan. It always needs its own 'pics'
if 'say' in J('script.json').get('hook_short',{}): S['h1']={**J('script.json')['hook_short'],'id':'h1','speaker':J('script.json')['hook_short'].get('speaker') or ''}
# own sentences of the short version (short_lines in script.json, ids n1, n2 …, take 'short'). Each needs its own 'pics'
N_=J('script.json').get('short_lines',[]);S.update({l['id']:l for l in N_})
snd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
C_={};lib=lambda n:C_.setdefault(n,snd(f'{R}/library/sounds/{n}.mp3'));fr=lambda t:round(round(t*FPS)/FPS,4);stop=[]
def fade(x,a,b):
    x=x.copy();a,b=min(int(a*SR),len(x)//2),min(int(b*SR),len(x)//2)
    if a: x[:a]*=np.sin(np.linspace(0,np.pi/2,a,dtype=np.float32))**2
    if b: x[-b:]*=np.cos(np.linspace(0,np.pi/2,b,dtype=np.float32))**2
    return x
FX=(lambda q:(exec('\n'.join(re.search(rf'^{k}=.*$',open(R+'/library/cut.py').read(),re.M)[0] for k in('kd','FX')),dict(mode='final'),q),q['FX'])[1])({})   # the same filters as in the long film
def through(a,fx):
    sf.write('/tmp/_a.wav',a,SR,subtype='FLOAT');subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/_a.wav','-af',FX[fx],'-ar',str(SR),'-ac','1','-c:a','pcm_f32le','/tmp/_b.wav'],check=True);return sf.read('/tmp/_b.wav',dtype='float32')[0]
# film time of the first word of every line
F0={'h1':0.,**{l['id']:0. for l in N_}}
for q in TL:
    w=[x for s in q['subs'] for x in s['w'] if not x.get('x')];k=0
    for i in q['lines']: F0.setdefault(i,w[k]['s'] if k<len(w) else None);k+=len(S[i]['say'].split())
def clip(x):
    """the sound of one item: (samples, second of the file where they start, first and last heard second in the file, words i..j)"""
    l=S[x['l']];a,sr=sf.read(f"{d}/audio/final/{fname(l,CAST)}",dtype='float32');a=a if a.ndim==1 else a.mean(1);assert sr==SR or True
    if sr!=SR: a=np.interp(np.arange(0,len(a),sr/SR),np.arange(len(a)),a).astype(np.float32)
    kf=1.
    if l.get('fx'): b0=through(a,l['fx']);kf=1/1.058 if l['fx'] in('behind','box','memkid') else 1.;a=b0   # a child's voice is lifted and a little shorter
    n=int(.01*SR);e=np.sqrt(np.convolve(a**2,np.ones(n)/n,'same'))[::n];pk=np.percentile(e,98);loud=np.where(e>.022*pk)[0];first,last=loud[0]*.01,(loud[-1]+1)*.01
    W=l['say'].split();wt=[u*kf for u in WT[str(l['id'])]];ends=[m for m in range(len(W)) if W[m][-1] in '.?!' and W[m] not in('Ms.','Mr.','Dr.')];ends=ends if ends and ends[-1]==len(W)-1 else ends+[len(W)-1];sa,sb=x.get('s') or [1,len(ends)]
    i=0 if sa==1 else ends[sa-2]+1;j=ends[sb-1]
    def pause(m):
        p,q=int((wt[m]+.08)*100),int((wt[m+1]+.15)*100);z=e[p:q]<.03*pk;b=(0,0);k=0
        for u,v in enumerate(list(z)+[False]):
            if v: k+=1
            else:
                if k>b[1]-b[0]: b=(u-k,u)
                k=0
        if b[1]-b[0]<12: stop.append(f"line {l['id']}: no real pause after \"{W[m]}\" ({(b[1]-b[0])*10} ms), take the whole line")
        return (p+b[0])*.01,(p+b[1])*.01
    A,h0=(max(0,first-.10),first) if i==0 else (lambda g:(max(g[0]+.02,g[1]-.12),g[1]))(pause(i-1))
    B,h1=(min(len(a)/SR,last+.28),last) if j==len(W)-1 else (lambda g:(min(g[1]-.02,g[0]+.26),g[0]))(pause(j))
    full=a[int(first*SR):int(last*SR)];g=.11/max(1e-6,math.sqrt(float((full**2).mean())))
    c=fade(a[int(A*SR):int(B*SR)]*g,min(.03,max(.004,h0-A)),max(.03,min(.2,B-h1)));return c,A,h0,h1,i,j,W,wt
# 1. times
I=[];t=PL.get('lead',.35);sec=None;pv=None
for k,x in enumerate(PL['lines']):
    c,A,h0,h1,i,j,W,wt=clip(x);l=S[x['l']];new=x.get('sec') and k
    if k: t+=x.get('gap',PL.get('sec_gap',.85) if new else PL.get('gap',.42))
    s=t;t+=h1-h0+x.get('pad',0);film=lambda y,l=x['l'],w0=wt[0]:F0[l]+y-w0
    ws=[dict(t=W[m].upper(),s=round(s+max(0,(h0 if m==i else wt[m]-.05)-h0),3)) for m in range(i,j+1)]
    for m,w in enumerate(ws): w['e']=ws[m+1]['s'] if m+1<len(ws) else round(s+h1-h0,3)
    I.append(dict(x=x,l=x['l'],who=l['speaker'],s=s,e=s+h1-h0,fs=film(h0),fe=film(h1),c=c,at=s-(h0-A),w=ws,sec=x.get('sec') if x.get('sec') else I[-1]['sec'],new=bool(new)))
card=math.ceil((t+PL.get('last',.55))*FPS)/FPS;END=card+round(PL.get('card',2.5)*FPS)/FPS
for a,b in zip(I,I[1:]+[None]):
    a['p0']=0 if a is I[0] else a['p0'];a['p1']=fr(b['s']-min(.2,(b['s']-a['e'])*.45)) if b else END
    if b: b['p0']=a['p1']
# 2. pictures
SH=[]
for a in I:
    x=a['x'];off=a['fs']-a['s']
    if x.get('pics'):   # [shot, second in the shot (None: go on where the picture before stopped), how long]: silent pictures in their own order, the last one takes the rest
        u=a['p0']
        for n,(sid,at,dur) in enumerate(x['pics']):
            q=next(q for q in TL if q['id']==sid);w=WIN.get(sid,{});v=a['p1'] if n+1==len(x['pics']) else fr(u+dur);f0=SH[-1]['f1'] if at is None else q['t0']+at;D=v-u;L=q['t1']-.05-f0;span=int(D>L)
            if D/L>1.6: stop.append(f"{sid} is needed for {D:.1f} s, the film has {L:.1f} s")
            SH.append(dict(l=a['l'],who=a['who'],q=sid,p0=round(u,4),p1=round(v,4),f0=round(f0,3),f1=round(min(q['t1']-.05,f0+D),3),span=span,cx=w.get('cx',[.5]),z=w.get('z',[.6]),up=w.get('up',.4),jump=w.get('jump'),fi=.2 if a['new'] and not n else 0,fo=0));u=v
        continue
    if x.get('show'):   # one picture chosen for this line. The same one in the next line simply goes on
        q=next(q for q in TL if q['id']==x['show']);w=WIN.get(q['id'],{})
        if SH and SH[-1]['q']==q['id'] and SH[-1].get('show'): z=SH[-1];z['p1']=round(a['p1'],4)
        else: z=dict(l=a['l'],who=a['who'],q=q['id'],p0=round(a['p0'],4),p1=round(a['p1'],4),f0=round(max(q['t0'],a['p0']+off) if a['l'] in q['lines'] else q['t0']+.05,3),cx=w.get('cx',[.5]),z=w.get('z',[.6]),up=w.get('up',.4),jump=w.get('jump'),fi=.2 if a['new'] else 0,fo=0,show=1);SH.append(z)
        D=z['p1']-z['p0'];L=q['t1']-.05-z['f0'];z['span']=int(D>L);z['f1']=round(min(q['t1']-.05,z['f0']+D),3)
        if D/L>1.6: stop.append(f"{q['id']} is needed for {D:.1f} s, the film has {L:.1f} s")
        continue
    Q=[q for q in TL if a['l'] in q['lines'] and (not x.get('only') or q['id'] in x['only'])];c=[[q,max(a['p0'],q['t0']-off),min(a['p1'],q['t1']-off)] for q in Q];c=[y for y in c if y[2]-y[1]>.05] or [[Q[0],a['p0'],a['p1']]]
    c[0][1]=a['p0'];c[-1][2]=a['p1']
    while len(c)>1 and min(y[2]-y[1] for y in c)<x.get('short',PL.get('short',.95)):   # too short: the neighbour takes over
        n=min(range(len(c)),key=lambda n:c[n][2]-c[n][1])
        if n+1<len(c) and (n==0 or c[n+1][2]-c[n+1][1]<c[n-1][2]-c[n-1][1]): c[n+1][1]=c[n][1]
        else: c[n-1][2]=c[n][2]
        c.pop(n)
    for y,z in zip(c,c[1:]): y[2]=z[1]=fr(z[1])
    for q,u0,u1 in c:
        w=WIN.get(q['id'],{});L=q['t1']-q['t0']-.05;D=u1-u0;f0=min(max(q['t0'],u0+off),max(q['t0'],q['t1']-.05-D));span=0
        if f0+D>q['t1']-.045: span=1;f1=q['t1']-.05   # the picture is needed longer than the film shows it: a little slower, never frozen
        else: f1=f0+D
        if D/L>1.6: stop.append(f"{q['id']} is needed for {D:.1f} s, the film has {L:.1f} s: other line or 'only'")
        SH.append(dict(l=a['l'],who=a['who'],q=q['id'],p0=round(u0,4),p1=round(u1,4),f0=round(f0,3),f1=round(f1,3),span=span,cx=w.get('cx',[.5]),z=w.get('z',[.6]),up=w.get('up',.4),jump=w.get('jump'),fi=.2 if a['new'] and u0==a['p0'] else 0,fo=0))
for a,b in zip(SH,SH[1:]):
    if b['fi']: a['fo']=.2
    if a['q']==b['q'] and not a['span'] and not b['span']:   # same picture in the next line: go on where it stopped
        n=a['f0']+a['p1']-a['p0'];q=next(q for q in TL if q['id']==b['q'])
        if n+b['p1']-b['p0']<q['t1']: b['f0'],b['f1']=round(n,3),round(n+b['p1']-b['p0'],3)
# 3. sound
N=int(END*SR)+4*SR;voice=np.zeros(N,np.float32);fx=voice.copy();bed=voice.copy();mus=voice.copy()
def put(b,x,at,g=1.):
    i=int(at*SR)
    if i<0: x=x[-i:];i=0
    e=min(len(b),i+len(x));b[i:e]+=x[:e-i]*g
for a in I: put(voice,a['c'],a['at'])
SEC=[];
for a in I:
    if not SEC or a['new']: SEC.append([a['sec'],a['p0'],a['p1']])
    SEC[-1][2]=a['p1']
end_of=lambda t:next((s[2] for s in SEC if s[1]<=t<s[2]),END)
LONG={'wind','hum','idle','heart','clock','sizzle','field','phone','riser'};used=0
for s in SN['sfx']+PL.get('sfx',[]):
    n=next((l['id'] for l in S.values() if l['say'].startswith(s['line'])),None);l=S[n]
    for a in [a for a in I if a['l']==n]:
        tf=F0[n]+(s.get('d',0) if s.get('from')!='end' else s.get('d',0)+a['fe']-a['fs'])
        if not a['fs']-.75<=tf<=a['fe']+.6 or s['s'] in a['x'].get('mute',[]): continue
        at=a['s']+tf-a['fs'];y=lib('sfx_'+s['s']);y=y[:int(s['len']*SR)] if 'len' in s else y
        if s['s'] in LONG: y=y[:max(int(.3*SR),int((end_of(max(at,a['p0']))+.25-at)*SR))]
        put(fx,fade(y,.01 if s['s'] not in LONG else .25,min(.7 if s['s'] in LONG else .25,len(y)/SR/3)),at,10**(s.get('g',-8)/20));used+=1
for a in I:   # sounds of a silent picture: [name, seconds after the first word, level, length]
    for n,at,g,*z in a['x'].get('fx',[]): y=lib('sfx_'+n);y=y[:int(z[0]*SR)] if z else y;put(fx,fade(y,.01,min(.25,len(y)/SR/3)),a['s']+at,10**(g/20));used+=1
# the secret word: nine boxes. In the morning they fill with stars while it is said, muffled. At the end the stars turn into the letters
BX=[]
for z in SN.get('dots',[]):
    i=next(l['id'] for l in S.values() if l['say'].startswith(z['line']));tf=F0[i]+z['d']
    if 'say' in z:
        for a in I:
            if a['fs']<=tf and tf+z['len']<=a['fe']+a['x'].get('pad',0)+.1:
                v=next(l for l in S.values() if l['say'].startswith(z['say']));y=through(sf.read(f"{d}/audio/final/{fname(v,CAST)}",dtype='float32')[0],z['fx']);y=y*(.11/max(1e-6,math.sqrt(float((y[np.abs(y)>.02*np.abs(y).max()]**2).mean()))));t0=a['s']+tf-a['fs'];put(voice,fade(y,.02,.08),t0);BX.append(dict(kind='fill',who=z['who'],n=z['n'],s=round(t0-z.get('pre',.8),3),a=round(t0,3),b=round(t0+z['len'],3),e=round(min(a['p1'],t0+z['len']+z.get('hold',.6)),3)))
    else:
        for a in I:
            if a['l']==i: BX.append(dict(kind='spell',who=z['who'],word=re.sub('[^A-Z]','',a['w'][0]['t']),n=z['n'],s=round(a['s']-1.25,3),a=round(a['s'],3),b=round(a['e'],3),e=round(a['e']+1.1,3)))
rms=lambda y:math.sqrt(float((y**2).mean()))+1e-9
def loop(y,n,x=.8):   # joined with an overlap, no click at the seam
    k=int(x*SR);o=fade(y,.0,x)
    while len(o)<n: b=np.zeros(len(o)-k+len(y),np.float32);b[:len(o)]+=o;b[len(o)-k:]+=fade(y,x,x);o=b
    return o[:n]
for name,a,b in SEC:
    z=PL['bed'].get(name)
    if z: y=loop(lib('sfx_'+z[0]),int((b-a+.9)*SR));put(bed,fade(y,.6,.9)*(10**(z[1]/20)/rms(y)),a-.3)
M=PL['music']
for m,x in enumerate(M):
    s=lambda n:next(a for a in I if a['l']==n)
    a=0 if not x['from'] else s(x['from'])['s']-x.get('in',1.2);b=END if x.get('to') is None else s(x['to'])['s']-.1+x.get('out',.4)
    y=loop(lib('music_'+x['m']),int((b-a)*SR),1.5);put(mus,fade(y,1.2 if m else .5,x.get('fade',1.6))*(10**(x.get('g',-36)/20)/rms(y)),a)
al=np.clip(fade((voice+fx+bed+mus)[:int(END*SR)],.01,1.4),-1,1);sf.write('/tmp/raw.wav',al,SR,subtype='FLOAT')
for n,b in(('voice',voice),('fx',fx+bed),('music',mus)): sf.write(f'/tmp/stem_{n}.wav',b[:int(END*SR)],SR,subtype='FLOAT')
r=subprocess.run(['ffmpeg','-hide_banner','-i','/tmp/raw.wav','-af','loudnorm=I=-14.5:TP=-1.3:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;q=json.loads(r[r.rindex('{'):])
subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/raw.wav','-af',f"loudnorm=I=-14.5:TP=-1.3:LRA=11:linear=true:measured_I={q['input_i']}:measured_TP={q['input_tp']}:measured_LRA={q['input_lra']}:measured_thresh={q['input_thresh']}:offset={q['target_offset']}",'-ar',str(SR),'-ac','2',f'{O}/p1.wav'],check=True)
# 4. words, 2 to 4 at a time
def split(w):
    z=lambda q:sum(len(x['t'])+1 for x in q)-1
    for i in range(1,len(w)):
        if w[i-1]['t'][-1] in ',:' and (i>1 or len(w[0]['t'])>6): return split(w[:i])+split(w[i:])
    if len(w)==1 or len(w)<=4 and z(w)<=18: return [w]
    i=min(range(1,len(w)),key=lambda i:abs(z(w[:i])-z(w[i:]))-(9 if w[i-1]['t'][-1] in ',:' else 0)+(8 if min(i,len(w)-i)==1 else 0));return split(w[:i])+split(w[i:])
G=[]
for a in I:
    c=[]
    for m,w in enumerate(a['w']):
        c.append(w)
        if re.search(r'[.?!]$',w['t']) and w['t'] not in('MS.','MR.','DR.') or m+1==len(a['w']): G+=[dict(lim=a['p1']-.012,who=a['who'],face=a['x'].get('face',0),sy=a['x'].get('sy',1235),w=y,cut=a['p1']-(.2 if any(b['fi'] and b['p0']==a['p1'] for b in SH) else 0)) for y in split(c)];c=[]
G=[g for g in G if not any(b['kind']=='spell' and abs(g['w'][0]['s']-b['a'])<.05 for b in BX)]
for a,b in zip(G,G[1:]+[None]): a['s']=round(a['w'][0]['s']-.04,3);a['e']=round(min(a['w'][-1]['e']+.35,b['w'][0]['s']-.04 if b else 1e9,max(a.pop('cut'),a['w'][-1]['e']),a.pop('lim')),3)   # never one picture into the next scene
cue=None
if PL.get('cue'): a=next(a for a in I if a['l']==PL['cue']['l']);cs=fr(a['s']+PL['cue']['at']);cue=[cs,cs+round(PL['cue']['len']*FPS)/FPS]
TOPS=[dict(t=q['t'],s=0 if q.get('l') is None else round((next(a for a in I if a['l']==q['l']) if not str(q['l']).endswith('b') else next(a for a in I[::-1] if a['l']==q['l'][:-1]))['p0' if q.get('at') is None else 's']+(q.get('at') or 0),3),y=q.get('y',330),size=q.get('size',92)) for q in PL.get('tops',[])]
for q,z in zip(TOPS,PL.get('tops',[])): q['e']=round(q['s']+z['len'],3)
json.dump(dict(tops=TOPS,cue=cue,n=1,of=1,end=END,card=card,top=PL.get('top','THE FULL STORY'),recap='',end_=PL['end'],shots=SH,groups=G,boxes=BX),open(O+'/p1.json','w'),ensure_ascii=False,indent=0)
D=[s['p1']-s['p0'] for s in SH];print(f"{END:.1f} s, card at {card:.1f} | {len(I)} lines, {sum(len(a['w']) for a in I)} words | {len(SH)} pictures, {min(D):.2f} to {max(D):.2f} s, average {sum(D)/len(D):.1f} | {len(SEC)} sections | {used} sound effects | slower: {[s['q'] for s in SH if s['span']]}")
if END>179.2: stop.append(f'{END:.1f} seconds, at most 179')
if stop: sys.exit('\n'.join('STOP: '+x for x in stop))
print('OK')
