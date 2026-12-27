#!/usr/bin/env python3
"""From script and voices to the film's timing, name tags and sound (videos where every person has a voice of their own).
python3 library/cut.py VIDEO [draft|final]     voices from audio/draft/ (free) or audio/final/ (ElevenLabs, same file names)
Reads script.json, cast.json, sound.json. Writes timeline.json (one entry a shot), tags.json (who talks when, how loud) and audio/mix.wav + mix.m4a.
A shot is one line, or several lines in a row with the same "shot" in script.json. "lead" in a line: the picture comes that many seconds before the voice (door cards)."""
import sys,os,json,glob,math,re,subprocess
import numpy as np,soundfile as sf
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,R+'/library/tools')
import where;from voicename import fname
d=where.find(sys.argv[1]);mode=sys.argv[2] if len(sys.argv)>2 else 'draft';SR,FPS=48000,24
J=lambda f:json.load(open(f'{d}/{f}'));S=J('script.json')['lines'];CAST=J('cast.json');SN=J('sound.json');TMP=os.path.expanduser('~/cut');os.makedirs(TMP,exist_ok=True)
# 1. times
# real word times come with the final voices (split_voice.py)
WT=J('words.json') if mode=='final' and os.path.exists(d+'/words.json') else {}
V={};OFF={};VX={}
for l in S:
    a,sr=sf.read(f"{d}/audio/{mode}/{fname(l,CAST)}",dtype='float32');a=a if a.ndim==1 else a.mean(1);k=np.where(np.abs(a)>.012)[0];V[l['id']]=(a[max(0,k[0]-int(.03*sr)):k[-1]+int(.08*sr)],sr);OFF[l['id']]=max(0,k[0]-int(.03*sr))/sr;i0,e0=max(0,k[0]-int(.03*sr)),k[-1]+int(.08*sr);p0=min(i0,int(.12*sr));VX[l['id']]=(a[i0-p0:e0+int(.28*sr)],p0/sr)   # nothing of a word is cut off (owner, 26 December 2026)
REST=J('rest.json') if mode=='final' and os.path.exists(d+'/rest.json') else {}   # tools/rest.py: the final voice is quicker than the free one
t=S[0].get('start',SN.get('lead',1.15));T=[]   # seconds before the first word
for i,l in enumerate(S):
    if i: t+=l['gap']+REST.get(str(l['id']),0)
    n=len(V[l['id']][0])/V[l['id']][1];T.append((t,t+n));t+=n
CLOSE=2.5 if where.since(d,'closing') else 0   # the last 2.5 seconds are the closing frame, in all videos (owner, 25 December 2026). stage.js draws it
STORY=round((t+S[-1].get('tail',2.8))*FPS)/FPS;END=STORY+CLOSE
# 2. words in pieces for the lower bar
def subs(l,a,b):
    w=l['say'].split();we=[len(x)+1.5+(7 if re.search(r'[.?!]$',x) else 3 if x[-1] in ',:' else 0) for x in w];we[-1]=len(w[-1])+1;c=np.cumsum([0]+we)/sum(we);ws=[(x,a+.04+c[i]*(b-a-.1)) for i,x in enumerate(w)]
    z=WT.get(str(l['id']))
    if z and len(z)==len(w): ws=[(x,min(b-.05,max(a,a+q-OFF[l['id']]))) for x,q in zip(w,z)]
    def split(z):
        n=sum(len(x)+1 for x,_ in z)
        if n<=(42 if l['speaker'] else 46): return [z]
        def cost(i): return abs(sum(len(x)+1 for x,_ in z[:i])-n/2)+(0 if re.search(r'[.?!]$',z[i-1][0]) else 7 if z[i-1][0][-1]==',' else 18)+(30 if min(i,len(z)-i)<2 else 0)
        i=min(range(1,len(z)),key=cost);return split(z[:i])+split(z[i:])
    P=split(ws);o=[]
    for n,p in enumerate(P):
        e=P[n+1][0][1]-.03 if n+1<len(P) else b+.3
        o.append(dict(s=round(p[0][1],3),e=round(e,3),who=l['speaker'],w=[dict(t=x.upper(),s=round(q,3),e=round(p[i+1][1] if i+1<len(p) else min(e,b),3)) for i,(x,q) in enumerate(p)]))
    return o
SUB=[subs(l,*x) for l,x in zip(S,T)];flat=[x for y in SUB for x in y]
# dots instead of a word that nobody may hear yet (sound.json "dots": line, d, len, n, who; say + fx: that line's voice, muffled). The word itself later: "spell":1 in the script, the dots turn into its letters
def at(q):
    for l,t in zip(S,T):
        if l['say'].startswith(q): return t
    sys.exit('STOP: no line starts with "'+q+'" (sound.json)')
for l,x in zip(S,SUB):
    if l.get('spell'): x[0]['w'][0]['sp']=1
DOTS=[]
# a line that is heard once more before another one, out of a phone or in a memory (sound.json "replay": line, d, say, fx, g): its words stand in the bar, no name tag (video 7)
REP=[]
for z in SN.get('replay',[]):
    a=at(z['line'])[0]+z['d'];i=next(i for i,l in enumerate(S) if l['say'].startswith(z['line']));j=next(j for j,l in enumerate(S) if l['say'].startswith(z['say']));n=T[j][1]-T[j][0];REP.append((a,j,z));SUB[i-1]+=subs(S[j],a,a+n)
for z in SN.get('dots',[]):
    a=at(z['line'])[0]+z['d'];i=next(i for i,l in enumerate(S) if l['say'].startswith(z['line']));DOTS.append((a,a+z['len'],z));q=lambda:dict(s=round(a-z.get('pre',0),3),e=round(a+z['len']+(z.get('hold',.35) if 'say' in z else 0),3),who=z['who'],w=[dict(t='●'*z['n'],s=round(a,3),e=round(a+z['len'],3),x=1)]);SUB[i-1].append(q())   # the pictures before a line belong to the line before it
    if 'say' not in z: SUB[i].insert(0,q())
flat=[x for y in SUB for x in y]
for a,b in zip(flat,flat[1:]):
    if b['s']>a['s']: a['e']=round(min(a['e'],b['s']-.02),3)
# 3. shots
key=lambda l:l.get('shot') or json.dumps([l.get('old'),l.get('new')]);TL=[];pk=None
for i,l in enumerate(S):
    if i and key(l)==pk: TL[-1]['lines'].append(l['id']);TL[-1]['subs']+=SUB[i];continue
    pk=key(l);q=dict(id=l.get('shot') or f"s{l['id']}",t0=0 if not i else round(round((T[i][0]-l.get('lead',min(.28,l['gap']*.55)))*FPS)/FPS,4),lines=[l['id']],see=(l.get('new') or l['say'])[:70],subs=list(SUB[i]))
    if l.get('old') is not None: q['src']=7 if l['old']=='7b' else l['old'];q['u']=l.get('u') or ([.36,1] if l['old']=='7b' else [0,1])
    TL.append(q)
for a,b in zip(TL,TL[1:]+[None]): a['t1']=b['t0'] if b else STORY
if CLOSE: TL.append(dict(id='close',t0=STORY,t1=END,lines=[],see='closing frame: subscribe for more',subs=[]))
json.dump(TL,open(d+'/timeline.json','w'),ensure_ascii=False,indent=0)
TALK=[];pv=None
for l,(a,b) in zip(S,T):
    if l['speaker'] and pv==l['speaker']: TALK[-1]['e']=round(b+.3,3)
    elif l['speaker']: TALK.append(dict(who=l['speaker'],s=round(a-.12,3),e=round(b+.3,3)))
    pv=l['speaker']
for a,b,z in DOTS:
    n=next((q for q in TALK if q['who']==z['who'] and -.3<=q['s']-b<.5),None)
    if n: n['s']=round(a-.12,3)
    else: TALK.append(dict(who=z['who'],s=round(a-.12,3),e=round(b+.35,3)))
TALK.sort(key=lambda q:q['s'])
# 4. sound
kd=1.15 if mode=='draft' else 1.06;KID=f'aresample=48000,asetrate={round(48000*kd)},aresample=48000,atempo={1.058/kd:.4f}'   # a grown-up voice a little higher, for a child: 15 % for the free voice, 6 % for a young ElevenLabs voice
FX={'mouth':'highpass=f=90,lowpass=f=340,lowpass=f=420,lowpass=f=520','radio':'highpass=f=380,highpass=f=300,lowpass=f=3000,lowpass=f=3400,volume=2.2,asoftclip=type=tanh:threshold=0.7,acompressor=threshold=0.08:ratio=5:makeup=2','phone':'highpass=f=320,highpass=f=320,lowpass=f=3300,lowpass=f=3300,acompressor=threshold=0.08:ratio=4:makeup=2','door':'lowpass=f=950,lowpass=f=1500,volume=1.6','pa':'highpass=f=260,lowpass=f=3400,aecho=0.8:0.6:95|190:0.38|0.2','memory':'highpass=f=180,lowpass=f=2600,aecho=0.8:0.7:120|260:0.42|0.26','kid':KID+',highpass=f=90','behind':KID+',lowpass=f=2400','box':KID+',highpass=f=160,lowpass=f=1700','memkid':KID+',highpass=f=180,lowpass=f=2600,aecho=0.8:0.7:120|260:0.42|0.26','':'anull'}
snd=lambda f,af='anull':np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
N=int(END*SR)+SR;voice=np.zeros(N,np.float32);mix=np.zeros(N,np.float32);rng=np.random.default_rng(3)
def put(b,x,at,g=1.):
    i=max(0,int(at*SR));e=min(len(b),i+len(x));b[i:e]+=x[:e-i]*g
def fd(x,a,b):
    x=x.copy();a,b=int(a*SR),int(b*SR)
    if a: x[:a]*=np.linspace(0,1,a,dtype=np.float32)
    if b: x[-b:]*=np.linspace(1,0,b,dtype=np.float32)
    return x
C={};lib=lambda n:C.setdefault(n,snd(f'{R}/library/sounds/{n}.mp3'));pv=None
for l,(a,b) in zip(S,T):
    v,sr=V[l['id']];p=f'{TMP}/v.wav';sf.write(p,v,sr);sf.write(f'{TMP}/v0.wav',v,sr);F=l.get('fx','')
    for fx in F.split('+'):
        x=snd(p,FX[fx]);x=x*(.11/max(1e-6,math.sqrt(float((x**2).mean()))));two='+' in F and fx=='radio'
        if not F:   # the line with its natural edges, at the same loudness and the same moment
            y,pre=VX[l['id']];sf.write(p,y,sr);y=snd(p,'anull');g=.11/max(1e-6,math.sqrt(float((snd(TMP+'/v0.wav','anull')**2).mean())));put(voice,fd(y*g,.01,.03),a-pre);continue
        put(voice,fd(x,.01,.02),a+(.09 if two else 0),(.6 if two else 1)*(.8 if fx=='door' else 1))
        if fx=='radio':
            s=rng.normal(0,1,int((b-a+.35)*SR)).astype(np.float32);s=np.convolve(s,np.ones(7)/7,'same');s-=np.convolve(s,np.ones(90)/90,'same');put(voice,fd(s,.03,.03),a-.12,.014)
            if pv!=l['speaker']: put(mix,fd(lib('sfx_radio')[:int(.45*SR)],0,.08),a-.5,.32)
    pv=l['speaker']
for a,b,z in DOTS:
    if 'say' in z:
        v,sr=V[next(l['id'] for l in S if l['say'].startswith(z['say']))];p=f'{TMP}/v.wav';sf.write(p,v,sr);x=snd(p,FX[z['fx']]);put(voice,fd(x*(.11/max(1e-6,math.sqrt(float((x**2).mean())))),.02,.05),a,10**(z.get('g',0)/20))
for a,j,z in REP:
    v,sr=V[S[j]['id']];p=f'{TMP}/v.wav';sf.write(p,v,sr);x=snd(p,FX[z.get('fx','phone')]);put(voice,fd(x*(.11/max(1e-6,math.sqrt(float((x**2).mean())))),.02,.05),a,10**(z.get('g',-2)/20))
for s in SN['sfx']:
    a,b=at(s['line']);x=lib('sfx_'+s['s']);x=x[:int(s['len']*SR)] if 'len' in s else x;put(mix,fd(x,.005,min(.25,len(x)/SR/3)),(b if s.get('from')=='end' else a)+s.get('d',0),10**(s.get('g',-8)/20))
for m in SN.get('beds',[]):   # a sound without an end under several lines (rain): from, to, g = its level (video 7)
    a=0 if m['from']==0 else at(m['from'])[0]+m.get('d',-1.);b=END if m['to']=='end' else at(m['to'])[0]+m.get('e',-.6);x=lib('sfx_'+m['s']);k=int(.4*SR);y=np.zeros(int((b-a)*SR)+len(x),np.float32);w=np.ones(len(x),np.float32);w[:k]=np.linspace(0,1,k);w[-k:]=np.linspace(1,0,k)
    for i in range(0,int((b-a)*SR),len(x)-k): y[i:i+len(x)]+=x*w
    y=y[:int((b-a)*SR)];put(mix,fd(y*(10**(m.get('g',-32)/20)/math.sqrt(float((x**2).mean()))),1.2,1.),a)
for m in SN['music']:
    a=0 if m['from']==0 else at(m['from'])[0]+m.get('d',0);b=END if m['to']=='end' else at(m['to'])[0]+m.get('e',-.3);x=lib('music_'+m['m']);x=np.tile(x,int((b-a)*SR/len(x))+1)[:int((b-a)*SR)];put(mix,fd(x*(10**(m.get('g',-37)/20)/math.sqrt(float((x**2).mean()))),2,m.get('fo',1.5)),a)
al=np.clip(fd((mix+voice)[:int(END*SR)],0,1.2),-1,1);sf.write(TMP+'/raw.wav',al,SR,subtype='FLOAT')
r=subprocess.run(['ffmpeg','-hide_banner','-i',TMP+'/raw.wav','-af','loudnorm=I=-15.5:TP=-1.3:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;q=json.loads(r[r.rindex('{'):])
subprocess.run(['ffmpeg','-y','-v','error','-i',TMP+'/raw.wav','-af',f"loudnorm=I=-15.5:TP=-1.3:LRA=11:linear=true:measured_I={q['input_i']}:measured_TP={q['input_tp']}:measured_LRA={q['input_lra']}:measured_thresh={q['input_thresh']}:offset={q['target_offset']}",'-ar',str(SR),'-ac','2',d+'/audio/mix.wav'],check=True)
subprocess.run(['ffmpeg','-y','-v','error','-i',d+'/audio/mix.wav','-c:a','aac','-b:a','192k',d+'/audio/mix.m4a'],check=True)
pul=[min(9,int(math.sqrt(float((voice[int(i/FPS*SR):int((i+1)/FPS*SR)]**2).mean())+1e-12)/.17*10)) for i in range(round(END*FPS))]
json.dump(dict(cast={k:v['color'] for k,v in CAST.items()},talk=TALK,pulse=''.join(map(str,pul))),open(d+'/tags.json','w'))
L=[q['t1']-q['t0'] for q in TL];print(f"{mode}: {int(END//60)}:{END%60:04.1f} | {round(END*FPS)} frames | {len(TL)} shots, {min(L):.1f} to {max(L):.1f} s | drawn new {sum('src' not in q for q in TL)}")
# a video with a shot list: cut the lines into their shots again, or the film would show the old, longer ones
if os.path.exists(d+'/shots.md'): print(subprocess.run([sys.executable,R+'/library/tools/split.py',where.rel(d)],capture_output=True,text=True).stdout.split('\n')[0])
