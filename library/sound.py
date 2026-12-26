"""Turns the recorded voice into the video's timing and final sound.
python3 library/sound.py timing VIDEO   words.json + script.json + sound_plan.json -> timeline.json (needs no audio)
python3 library/sound.py mix VIDEO      also needs audio/voice_1.mp3 …, audio/music_*.mp3, audio/sfx_*.mp3 -> audio/mix.wav
python3 library/sound.py srt VIDEO      subtitles.srt for YouTube"""
import sys,os,json,re,difflib,subprocess
import numpy as np
ROOT0=ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));mode,vid=sys.argv[1:3];sys.path.insert(0,ROOT+'/library/tools');import where;vid=where.rel(where.find(vid))
if mode=='srt':   # subtitle file for YouTube from the finished timeline
    f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000);n=0;o=''
    for q in json.load(open(f'{ROOT0}/{vid}/timeline.json')):
        for k in q.get('subs',[]): n+=1;w=' '.join(x['t'] for x in k['w']);o+=f"{n}\n{f(k['s'])} --> {f(k['e'])}\n{w}\n\n"
    open(f'{ROOT0}/{vid}/subtitles.srt','w').write(o);print(n,'subtitle lines');sys.exit()
DR='--backup' in sys.argv;V=f'{ROOT}/{vid}';SR=48000
J=lambda f:json.load(open(f'{V}/{f}'))
S=J('script.json')['lines'];W=J('words.json');PL=J('sound_plan.json')
nrm=lambda w:re.sub(r"[^a-z0-9]","",w.lower().replace('’',"'"))
NUM={'999':'999','99':'99'}
# 1. line each script word up with the word that was really spoken
rows=[]
for p in sorted({l['part'] for l in S}):
    L=[l for l in S if l['part']==p];sw=[(l['id'],w) for l in L for w in l['say'].split()];tw=W[str(p)]
    a=[nrm(w) for _,w in sw];b=[nrm(x['w']) for x in tw];m=[None]*len(a)
    for o in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if o[0]=='equal' or (o[0]=='replace'):
            n1,n2=o[2]-o[1],o[4]-o[3]
            for i in range(n1): m[o[1]+i]=(tw[o[3]+min(n2-1,i*n2//n1)]['s'],tw[o[3]+min(n2-1,((i+1)*n2-1)//n1)]['e'])
    for i in range(len(m)):   # a word the transcript missed: squeeze it between its neighbours
        if m[i] is None:
            pr=m[i-1][1] if i else 0;nx=next((x[0] for x in m[i+1:] if x),pr+.25);m[i]=(pr,max(pr+.05,min(nx,pr+.25)))
    for l in L:
        ix=[i for i,(q,_) in enumerate(sw) if q==l['id']];rows.append(dict(id=l['id'],part=p,l=l,w=[(sw[i][1],m[i][0],m[i][1]) for i in ix],s=m[ix[0]][0],e=m[ix[-1]][1]))
for i,r in enumerate(rows):   # where the recording is cut: at most halfway into the silence around the line
    a=rows[i-1]['e'] if i and rows[i-1]['part']==r['part'] else max(0,r['s']-.3);b=rows[i+1]['s'] if i+1<len(rows) and rows[i+1]['part']==r['part'] else r['e']+.5
    r['a']=max(r['s']-.09,(a+r['s'])/2);r['b']=min(r['e']+.22,(b+r['e'])/2)
# 2. lay the lines on the timeline. gap = silence before a line
t=PL.get('start',.45);G={int(k):v for k,v in PL.get('gap',{}).items()};B=PL.get('base',.34);TG=PL.get('tag_gap',{})
for i,r in enumerate(rows):
    if i: t+=G.get(r['id'],PL.get('part_gap',.95) if r['part']!=rows[i-1]['part'] else TG.get(r['l'].get('tag',''),B))
    r['t']=t;t+=r['b']-r['a']
end=t+PL.get('tail',3.2)
lead=PL.get('lead',.22);LD={int(k):v for k,v in PL.get('lead_by',{}).items()}
for r in rows: r['t0']=max(0,r['t']-LD.get(r['id'],lead))
rows[0]['t0']=0
def subs(r):
    ks=r['l'].get('key','').lower();ws=[];q=False;off=r['t']-r['a'];say=PL.get('say',{}).get(str(r['id']))
    toks=(say or r['l']['say']).split()
    keyw=[nrm(x) for x in ks.split()]
    for i,(w,s,e) in enumerate(r['w']):
        tx=toks[i] if i<len(toks) else w
        if tx[0] in '“"': q=True
        ws.append(dict(t=tx.upper().replace('"',''),**({'u':1} if re.match(r'[“"]?[A-Z][a-z]+',tx) and i and not re.search(r'[.?!]”?$',toks[i-1]) else {}),s=round(s+off,2),e=round(e+off,2),**({'q':1} if q else {}),**({'k':1} if nrm(w) in keyw and nrm(w) else {})))
        if re.search(r'[”"][.,?!]?$',tx): q=False
    if sum('k' in w for w in ws)>1 and len(keyw)==1:   # only the last one is red
        for w in [w for w in ws if 'k' in w][:-1]: del w['k']
    ln=lambda c:sum(len(x['t'])+1 for x in c)-1
    def split(c):   # at most 46 letters a line: break near the middle, best after a full stop or comma, never leave one word alone
        if ln(c)<=46: return [c]
        def cost(i):
            w=c[i-1]['t'];p=0 if re.search(r'[.?!]”?$',w) and w!='E.S.' else 6 if re.search(r',”?$',w) else 16
            p+=25 if c[i-1].get('u') and c[i].get('u') else 8 if re.sub(r'\W','',c[i-1]['t']).lower() in('a','the','of','in','to','your','his','her','is','was') else 0   # keep names together, no small word at the end
            return p+abs(ln(c[:i])-ln(c[i:]))*.6+(30 if min(i,len(c)-i)<2 else 0)
        i=min(range(1,len(c)),key=cost);return split(c[:i])+split(c[i:])
    out=split(ws)
    return [dict(s=c[0]['s'],e=0,w=c) for c in out]
tl=[]
for i,r in enumerate(rows):
    t1=rows[i+1]['t0'] if i+1<len(rows) else end;sb=subs(r)
    for j,k in enumerate(sb): k['e']=round(sb[j+1]['s']-.05 if j+1<len(sb) else min(t1,k['w'][-1]['e']+.7),2)
    tl.append(dict(id=r['id'],t0=round(r['t0'],3),t1=round(t1,3),see=r['l']['see'][:60],subs=sb))
f=24
for q in tl: q['t0']=round(round(q['t0']*f)/f,4);q['t1']=round(round(q['t1']*f)/f,4)
json.dump(tl,open(f'{V}/timeline.json','w'),ensure_ascii=False)
ds=[q['t1']-q['t0'] for q in tl];print('length %d:%05.2f'%(end//60,end%60),'| shots',len(tl),'avg %.2f min %.2f max %.2f'%(np.mean(ds),min(ds),max(ds)),'| over 6.5 s:',[q['id'] for q,d in zip(tl,ds) if d>6.5],'under 1.8:',[q['id'] for q,d in zip(tl,ds) if d<1.8])
if mode=='timing': sys.exit()
# 3. sound
def load(p,ch=1):
    p=next((q+e for q in(p,f'{ROOT}/library/sounds/'+os.path.basename(p)) for e in('.wav','.mp3') if os.path.exists(q+e)),p)   # own file first, then the shared sound library
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    x=np.frombuffer(r,np.float32).copy();return x if ch==1 else x.reshape(-1,2)
N=int(end*SR)+SR;vo=np.zeros(N,np.float32);A=f'{V}/audio'+('_draft' if DR else '')
from scipy.signal import butter,sosfiltfilt,sosfilt
if DR:
    for r in rows: r['x']=load(f"{V}/audio/draft/{r['id']}")
else: raw={p:load(f'{A}/voice_{p}') for p in {r['part'] for r in rows}}
db=lambda x:20*np.log10(max(1e-6,float(np.sqrt(np.mean(x**2)))))
act=lambda x:x[np.abs(x)>.02*np.abs(x).max()] if len(x) else x
def quiet(x,a,b):   # longest silence between a and b seconds: (start, end)
    h=int(.01*SR);i0,i1=int(max(0,a)*100),int(b*100);e=np.array([np.sqrt(np.mean(x[i*h:(i+1)*h]**2)+1e-12) for i in range(i0,min(i1,len(x)//h))]);best=(0,0);st=None
    for i,q in enumerate(list(e<10**(-46/20))+[False]):
        if q and st is None: st=i
        if not q and st is not None:
            if i-st>best[1]-best[0]: best=(st,i)
            st=None
    return (i0+best[0])/100,(i0+best[1])/100
if not DR:   # the word list is up to half a second late at line starts: move every cut into the real silence
    late=[]
    for i,r in enumerate(rows):
        x=raw[r['part']];pr=rows[i-1] if i and rows[i-1]['part']==r['part'] else None
        z0,z1=quiet(x,pr['w'][-1][1] if pr else 0,r['w'][0][2]+.02)
        if z1-z0<.06:
            if not pr: r['t']-=r['a'];r['a']=0   # first line of a block: keep its very first breath
            continue
        a=max(z0+.01,z1-.05);r['t']-=r['a']-a;late.append((round(r['s']-z1,2),r['id']));r['a']=a
        if pr: pr['b']=min(z1-.06,z0+.14)
    for r in rows:
        if r is rows[-1] or rows[rows.index(r)+1]['part']!=r['part']: r['b']=min(len(raw[r['part']])/SR,r['e']+.3)
    print('late word starts over .2 s:',sorted([q for q in late if q[0]>.2],reverse=True)[:60])
    for i in range(1,len(rows)):
        g=rows[i]['t']-(rows[i-1]['t']+rows[i-1]['b']-rows[i-1]['a'])
        if g<.12: print('tight gap',rows[i]['id'],round(g,2))
cut=lambda r:r['x'] if DR else raw[r['part']][int(r['a']*SR):int(r['b']*SR)]
ref=np.median([db(act(cut(r))) for r in rows])
for r in rows:
    x=cut(r).copy();d=db(act(x))-ref
    g=-d*(.84 if d<0 else .5);x*=10**(g/20);r['gain']=g   # lift whispers most of the way, keep some drop
    n=int(.012*SR);x[:n]*=np.linspace(0,1,n);n=int(.05*SR);x[-n:]*=np.linspace(1,0,n);i=int(r['t']*SR);vo[i:i+len(x)]+=x
vo=sosfilt(butter(2,75,'hp',fs=SR,output='sos'),vo).astype(np.float32)
# gentle compressor
env=np.sqrt(np.maximum(sosfiltfilt(butter(1,12,'lp',fs=SR,output='sos'),vo**2),1e-9));th=10**(-21/20);cg=np.where(env>th,(env/th)**(-.5),1);vo=vo*cg.astype(np.float32)
import pyloudnorm as pn
M=pn.Meter(SR);vo*=10**((-16.5-M.integrated_loudness(vo))/20)
mx=np.zeros((N,2),np.float32)+vo[:,None]
T0={r['id']:r['t0'] for r in rows};TV={r['id']:r['t'] for r in rows}
def tm(c):  # "99" shot start, "99v" when the voice starts, "99+1.2"
    m=re.match(r'(\d+)@([A-Za-z]+)([+-][\d.]+)?$',str(c))   # "90@lamp-0.1": when that word is spoken
    if m: r=next(r for r in rows if r['id']==int(m[1]));return next(a for w,a,_ in r['w'] if nrm(w)==m[2].lower())-r['a']+r['t']+float(m[3] or 0)
    m=re.match(r'(\d+)(v?)([+-][\d.]+)?$',str(c));k=int(m[1]);return (end if k>rows[-1]['id'] else (TV if m[2] else T0)[k])+float(m[3] or 0)
fx=np.zeros((N,2),np.float32)
def put(buf,x,t,g=0,pan=0,fi=0,fo=0):
    i=int(max(0,t)*SR);x=x[:max(0,N-i)].copy()*10**(g/20)
    if fi: n=min(len(x),int(fi*SR));x[:n]*=np.linspace(0,1,n)[:,None]**1.5
    if fo: n=min(len(x),int(fo*SR));x[-n:]*=np.linspace(1,0,n)[:,None]**1.5
    x[:,0]*=min(1,1-pan);x[:,1]*=min(1,1+pan);buf[i:i+len(x)]+=x
sf={}
def snd(k,kind):
    if (k,kind) not in sf:
        x=load(f'{A}/{kind}_{k}',2);sf[k,kind]=x*10**((-20-db(act(x)))/20) if kind=='sfx' else x*10**((-20-M.integrated_loudness(x))/20)
    return sf[k,kind]
def onset(x):   # drop the silence before a sound starts
    e=np.abs(x).max(1);i=int(np.argmax(e>.12*e.max()));return x[max(0,i-int(.015*SR)):]
def loop(x,sec,xf=2.):
    n=int(sec*SR);k=int(xf*SR);
    if len(x)>=n: return x[:n].copy()
    out=np.zeros((n+len(x),2),np.float32);step=len(x)-k;i=0;up=np.sqrt(np.linspace(0,1,k))[:,None]
    while i<n:
        y=x.copy()
        if i: y[:k]*=up
        y[-k:]*=up[::-1];out[i:i+len(y)]+=y[:len(out)-i];i+=step
    return out[:n]
for c in PL['sfx']:
    x=snd(c['s'],'sfx');t=tm(c['at'])
    if 'to' not in c: x=onset(x)
    if 'to' in c: x=loop(x,tm(c['to'])-t,.6)
    put(fx,x,t,c.get('g',-8),c.get('pan',0),c.get('fi',.01),c.get('fo',.08 if 'to' not in c else .5))
mu=np.zeros((N,2),np.float32)
for c in PL['music']: t=tm(c['at']);put(mu,loop(snd(c['m'],'music'),tm(c['to'])-t,4.),t,c.get('g',-15),0,c.get('fi',2.5),c.get('fo',2.5))
# music steps back while the voice speaks
ve=np.sqrt(np.maximum(sosfiltfilt(butter(1,2.2,'lp',fs=SR,output='sos'),vo**2),1e-9));dk=1-.42*np.clip(ve/10**(-24/20),0,1);mu*=dk[:,None].astype(np.float32)
mx+=fx+mu;mx=mx[:int(end*SR)];mx*=10**((-15.5-M.integrated_loudness(mx))/20)
pk=np.abs(mx).max();c=.89;mx=np.where(np.abs(mx)>.7,np.sign(mx)*(.7+(c-.7)*np.tanh((np.abs(mx)-.7)/(c-.7))),mx)
import soundfile as sfile;sfile.write(f"{V}/audio/{'mix_backup' if DR else 'mix'}.wav",mx,SR,subtype='PCM_16')
v=np.abs(vo[:len(mx)])>10**(-40/20);print('mix LUFS %.1f peak %.2f (before limit %.2f) | voice over music %.1f dB'%(M.integrated_loudness(mx),np.abs(mx).max(),pk,db(vo[:len(mx)][v])-db(mu[:len(mx)][v])),'| line gains %.1f…%.1f'%(min(r['gain'] for r in rows),max(r['gain'] for r in rows)))
