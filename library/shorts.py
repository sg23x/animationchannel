#!/usr/bin/env python3
"""Shorts and Reels from a finished film.
python3 library/shorts.py VIDEO plan             reads shorts.json, writes shorts/pN.json (times, words, windows) and shorts/pN.wav (sound from the final voices)
python3 library/shorts.py VIDEO rough FILM OUT   rough parts, cut out of the finished film (soft picture, only for his first look)
SET=shorts_full in front of the command uses shorts_full.json and the folder shorts_full/ (one video under 3 minutes with the whole story). Without it: shorts.json and shorts/.
Voices, word times and scenes are those of the long film: no new recording."""
import sys,os,json,glob,math,re,subprocess
import numpy as np,soundfile as sf
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,R+'/library/tools')
from voicename import fname
d=glob.glob(f'{R}/videos/{sys.argv[1]}*')[0];cmd=sys.argv[2];SR,FPS=48000,24;SET=os.environ.get('SET','shorts');O=d+'/'+SET;os.makedirs(O,exist_ok=True)
J=lambda f:json.load(open(f'{d}/{f}'));S={l['id']:l for l in J('script.json')['lines']};CAST=J('cast.json');TL=J('timeline.json');SH=J(SET+'.json')
def key(v,u):   # value on evenly spaced points, eased
    if len(v)==1: return v[0]
    x=min(max(u,0),1)*(len(v)-1);i=min(int(x),len(v)-2);k=x-i;k=k*k*(3-2*k) if len(v)==2 else k;return v[i]+(v[i+1]-v[i])*k
def plan():
    src=open(R+'/library/cut.py').read();g={};exec(src[src.index("FX={"):src.index('N=int(END*SR)')],dict(np=np,subprocess=subprocess,SR=SR),g);FX,snd=g['FX'],g['snd']
    WT=J('words.json');V={};Q={}
    for q in TL:
        for i in q['lines']: Q[i]=q
    # film time of every word
    FW={}
    for q in TL:
        w=[x for s in q['subs'] for x in s['w']];k=0
        for i in q['lines']: n=len(S[i]['say'].split());FW[i]=w[k:k+n];k+=n
    def fd(x,a,b):
        x=x.copy();a,b=int(a*SR),int(b*SR);x[:a]*=np.linspace(0,1,a,dtype=np.float32);x[-b:]*=np.linspace(1,0,b,dtype=np.float32);return x
    for n,p in enumerate(SH['parts'],1):
        t=.32;I=[];rng=np.random.default_rng(3);buf=np.zeros(200*SR,np.float32);mix=buf.copy()
        def put(b,x,at,g=1.):
            i=max(0,int(at*SR));x=x[max(0,-int(at*SR)):];b[i:i+len(x)]+=x*g
        lib=lambda s:snd(f'{R}/library/sounds/{s}.mp3');pv=None
        for k,x in enumerate(p['lines']):
            l=S[x['l']];a,sr=sf.read(f"{d}/audio/final/{fname(l,CAST)}",dtype='float32');a=a if a.ndim==1 else a.mean(1);nz=np.where(np.abs(a)>.012)[0];i0=max(0,nz[0]-int(.03*sr));e0=nz[-1]+int(.08*sr);off=i0/sr
            W=l['say'].split();i,j=x.get('w',[0,len(W)-1]);wt=[max(0,q-off) for q in WT[str(l['id'])]];s0=0 if i==0 else max(0,wt[i]-.05);s1=(e0-i0)/sr if j==len(W)-1 else wt[j+1]-.06
            c=a[i0+int(s0*sr):i0+int(s1*sr)]
            if j<len(W)-1:   # cut the silence after the last word that is used
                z=np.where(np.abs(c)>.012)[0];c=c[:min(len(c),z[-1]+int(.08*sr))]
            L=len(c)/sr
            if k: t+=x.get('gap',.3 if l['speaker']!=pv else .2)
            f=f'/tmp/_s.wav';sf.write(f,c,sr);F=l.get('fx','')
            for fx in F.split('+'):
                y=snd(f,FX[fx]);y=y*(.11/max(1e-6,math.sqrt(float((y**2).mean()))));put(buf,fd(y,.01,.02),t,.8 if fx=='door' else 1)
                if fx=='radio':
                    s=rng.normal(0,1,int((L+.35)*SR)).astype(np.float32);s=np.convolve(s,np.ones(7)/7,'same');s-=np.convolve(s,np.ones(90)/90,'same');put(buf,fd(s,.03,.03),t-.12,.014)
                    if pv!=l['speaker']: put(mix,fd(lib('sfx_radio')[:int(.4*SR)],.005,.08),t-.42,.32)
            base=FW[x['l']][i]['s'];ws=[dict(t=W[m].upper(),s=round(t+max(0,wt[m]-s0),3)) for m in range(i,j+1)]
            for m,w in enumerate(ws): w['e']=ws[m+1]['s'] if m+1<len(ws) else round(t+L,3)
            for s in x.get('sfx',[]):
                y=lib('sfx_'+s[0]);y=y[:int(s[3]*SR)] if s[3] else y;put(mix,fd(y,.005,min(.25,len(y)/SR/3)),(t if s[1]=='start' else t+L)+s[2],10**(s[4]/20))
            I.append(dict(l=x['l'],who=l['speaker'],s=round(t,3),e=round(t+L,3),film=round(base,3),q=Q[x['l']]['id'],cx=x.get('cx',[.5]),z=x.get('z',[1]),span=x.get('span'),face=x.get('face',0),up=x.get('up',.4),sy=x.get('sy',1235),jump=x.get('jump'),w=ws));t+=L+x.get('pad',0);pv=l['speaker']
        card=math.ceil((t+.35)*FPS)/FPS;END=card+71/FPS;TQ={q['id']:q for q in TL}
        for a,b in zip(I,I[1:]+[None]):   # pictures: change a little before the voice
            a['p0']=0 if a is I[0] else a['p0'];a['p1']=round(round((b['s']-.14)*FPS)/FPS,4) if b else END
            if b: b['p0']=a['p1']
            q=TQ[a['q']];a['f0'],a['f1']=(round(q['t0']+(q['t1']-q['t0'])*u,3) for u in a['span']) if a['span'] else (max(q['t0'],a['film']-(a['s']-a['p0'])),q['t1']-.05)
        # one line has several pictures since video 3 (split.py): every picture of the used words, each with its own window. In shorts_full.json: "pic":{"s1b":{"cx":[.5],"z":[.8]}}, "only":["s1b"] leaves pictures out, "short":.6 is the shortest picture
        N_=[]
        for a,x in zip(I,p['lines']):
            qs=[q for q in TL if a['l'] in q['lines'] and (not x.get('only') or q['id'] in x['only'])]
            if a['span'] or not qs: N_.append(a);continue
            off=a['film']-a['s'];c=[[q,max(a['p0'],q['t0']-off),min(a['p1'],q['t1']-off)] for q in qs];g=[y for y in c if y[2]-y[1]>=x.get('short',.6)] or [max(c,key=lambda y:y[2]-y[1])]
            g[0][1]=a['p0'];g[-1][2]=a['p1']
            for y,z in zip(g,g[1:]): y[2]=z[1]=round(round(z[1]*FPS)/FPS,4)
            for q,u0,u1 in g:
                w=x.get('pic',{}).get(q['id'],{});N_.append({**a,'q':q['id'],'p0':u0,'p1':u1,'f0':round(min(max(q['t0'],u0+off),max(q['t0'],q['t1']-(u1-u0)-.05)),3),'f1':q['t1']-.05,**{k:v for k,v in w.items() if k in('cx','z','up','jump')}})
        LI,I=I,N_
        # same scene in the next line: go on where it stopped
        for a,b in zip(I,I[1:]):
            if a['q']==b['q'] and b['f0']<a['f0']+(a['p1']-a['p0']): b['f0']=a['f0']+a['p1']-a['p0']
        for m,x in enumerate(p['music']):
            a=0 if not x[1] else next(i['s'] for i in LI if i['l']==x[1])-.3;b=END if m+1==len(p['music']) else next(i['s'] for i in LI if i['l']==p['music'][m+1][1])-.2
            y=lib('music_'+x[0]);y=np.tile(y,int((b-a)*SR/len(y))+1)[:int((b-a)*SR)];put(mix,fd(y*(10**(x[2]/20)/math.sqrt(float((y**2).mean()))),.6,1.2),a)
        al=np.clip(fd((mix+buf)[:int(END*SR)],.001,.6),-1,1);sf.write('/tmp/raw.wav',al,SR,subtype='FLOAT')
        r=subprocess.run(['ffmpeg','-hide_banner','-i','/tmp/raw.wav','-af','loudnorm=I=-14.5:TP=-1.3:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;q=json.loads(r[r.rindex('{'):])
        subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/raw.wav','-af',f"loudnorm=I=-14.5:TP=-1.3:LRA=11:linear=true:measured_I={q['input_i']}:measured_TP={q['input_tp']}:measured_LRA={q['input_lra']}:measured_thresh={q['input_thresh']}:offset={q['target_offset']}",'-ar',str(SR),'-ac','2',f'{O}/p{n}.wav'],check=True)
        # words in groups of 2 to 4
        G=[]
        def split(w):   # one sentence in even groups, at most 4 words and about 17 letters, best after a comma
            z=lambda q:sum(len(x['t'])+1 for x in q)-1
            for i in range(1,len(w)):
                if w[i-1]['t'][-1] in ',:' and (i>1 or len(w[0]['t'])>6): return split(w[:i])+split(w[i:])
            if len(w)==1 or len(w)<=4 and z(w)<=18: return [w]
            i=min(range(1,len(w)),key=lambda i:abs(z(w[:i])-z(w[i:]))-(9 if w[i-1]['t'][-1] in ',:' else 0)+(8 if min(i,len(w)-i)==1 else 0));return split(w[:i])+split(w[i:])
        cutat={}   # old words never run into the next line's picture (checker, video 3)
        for q in I: cutat[q['l']]=max(q['p1'],cutat.get(q['l'],0))
        for i in LI:
            c=[]
            for m,w in enumerate(i['w']):
                c.append(w)
                if re.search(r'[.?!]$',w['t']) or m+1==len(i['w']): G+=[dict(who=i['who'],face=i['face'],sy=i['sy'],w=y,cut=cutat[i['l']]) for y in split(c)];c=[]
        for a,b in zip(G,G[1:]+[None]): a['s']=a['w'][0]['s']-.04;a['e']=min(a['w'][-1]['e']+.35,b['w'][0]['s']-.04 if b else 1e9,max(a.pop('cut'),a['w'][-1]['e']))
        cue=None
        if p.get('cue'):
            i=next(i for i in LI if i['l']==p['cue']['l']);cs=round((i['s']+p['cue']['at'])*FPS)/FPS;cue=[cs,cs+round(p['cue']['len']*FPS)/FPS]
        json.dump(dict(cue=cue,n=n,of=len(SH['parts']),end=END,card=card,top=SH.get('top',''),recap=p['recap'],end_=p['end'],shots=I,groups=G),open(f'{O}/p{n}.json','w'),ensure_ascii=False,indent=0)
        print(f"part {n}: {END:.1f} s, last word {t:.1f} s, {len(I)} pictures");print('  '+' | '.join(' '.join(w['t'] for w in g['w']) for g in G))
def rough():
    import cv2
    from PIL import Image,ImageDraw,ImageFont
    from fontTools.ttLib import TTFont
    film,out=sys.argv[3:5];W,H=720,1280;K=W/1080
    ttf='/tmp/lg.ttf'
    if not os.path.exists(ttf): f=TTFont(R+'/library/fonts/league-gothic-latin-400-normal.woff2');f.flavor=None;f.save(ttf)
    F=lambda s:ImageFont.truetype(ttf,int(s*K));hexc=lambda h:tuple(int(h[i:i+2],16) for i in(1,3,5));CREAM,GOLD,INK=(255,243,218),(255,197,46),(4,7,26)
    cap=cv2.VideoCapture(film);tag={}
    def grab(t):
        cap.set(cv2.CAP_PROP_POS_FRAMES,int(t*FPS+.5));return cap.read()[1]
    T=json.load(open(d+'/tags.json'))['talk']
    for who in[k for k in CAST if k!='NARRATOR' and any(x['who']==k for x in T)]:
        q=next(x for x in T if x['who']==who);f=grab((q['s']+q['e'])/2);c=Image.fromarray(cv2.cvtColor(f[885-108:885+108,192-108:192+108],cv2.COLOR_BGR2RGB)).resize((int(150*K),)*2,Image.LANCZOS);m=Image.new('L',(600,600));ImageDraw.Draw(m).ellipse((6,6,594,594),fill=255);tag[who]=(c,m.resize(c.size,Image.LANCZOS))
    def words(d_,y,ws,size,cols,st=9):
        f=F(size);sp=f.getlength(' ')*1.15;tw=sum(f.getlength(w) for w in ws)+sp*(len(ws)-1);mx=(1080-2*70)*K
        if tw>mx: return words(d_,y,ws,size*mx/tw*.99,cols,st)
        x=(W-tw)/2
        for w,c in zip(ws,cols): d_.text((x,y*K),w,font=f,fill=c,anchor='lm',stroke_width=int(st*K),stroke_fill=INK);x+=f.getlength(w)+sp
    for n in range(1,len(SH['parts'])+1):
        P=json.load(open(f'{O}/p{n}.json'));o=f'{out}/'+(f'Part {n} rough.mp4' if P['of']>1 else 'Full story rough.mp4');ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',f'{O}/p{n}.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','23','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',o],stdin=subprocess.PIPE)
        N=round(P['end']*FPS);cache={};pos=-9;fr=None
        for i in range(N):
            t=i/FPS;s=next(x for x in P['shots'] if x['p0']<=t<x['p1'] or x is P['shots'][-1]);u=(t-s['p0'])/(s['p1']-s['p0'])
            ft=s['f0']+(s['f1']-s['f0'])*u if s['span'] else min(s['f0']+t-s['p0'],s['f1']);k=int(ft*FPS+.5)
            if k!=pos:
                if not 0<k-pos<12: cap.set(cv2.CAP_PROP_POS_FRAMES,k);fr=cap.read()[1]
                else:
                    while pos<k: ok,fr=cap.read();pos+=1
                pos=k
            z=key(s['z'],u);h=min(H,int(H*z+.5));sc=h/804;ww=W/sc;x0=min(max(key(s['cx'],u)*1920-ww/2,0),1920-ww)
            pic=fr[138:942];M=np.float32([[sc,0,-x0*sc],[0,sc,0]]);g=cv2.warpAffine(pic,M,(W,h),flags=cv2.INTER_CUBIC)
            if h<H:
                a=(H-h)*2//5;b=H-h-a;big=cv2.copyMakeBorder(g,a,b,0,0,cv2.BORDER_REFLECT_101);sm=cv2.GaussianBlur(cv2.resize(big,(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),9);bg=(cv2.resize(sm,(W,H),interpolation=cv2.INTER_LINEAR)*.62).astype(np.uint8);bg[a:a+h]=g;g=bg
            if t>P['card']: g=(g*(1-.72*min(1,(t-P['card'])/.25))).astype(np.uint8)
            im=Image.fromarray(cv2.cvtColor(g,cv2.COLOR_BGR2RGB));D=ImageDraw.Draw(im)
            D.text((W/2,232*K),f"PART {n} OF {P['of']}  ·  {P['top']}" if P['of']>1 else P['top'],font=F(52),fill=CREAM,anchor='mm',stroke_width=int(6*K),stroke_fill=INK)
            if P['recap'] and t<3: words(D,318,[P['recap']],62,[GOLD],7)
            q=next((x for x in P['groups'] if x['s']<=t<x['e']),None)
            if q and t<P['card']:
                col=hexc(CAST[q['who']]['color']) if q['who'] else CREAM;act=max([m for m,w in enumerate(q['w']) if w['s']<=t+.03] or [0])
                words(D,1235,[w['t'] for w in q['w']],122,[(GOLD if not q['who'] else (255,255,255)) if m==act else col for m in range(len(q['w']))])
                if q['who']:
                    c,m=tag[q['who']];q['face'] or im.paste(c,(int(W/2-c.width/2),int(985*K)),m);f=F(44);bw=f.getlength(q['who'])+26*K;D.rounded_rectangle((W/2-bw/2,1112*K,W/2+bw/2,1164*K),6*K,fill=col);D.text((W/2,1139*K),q['who'],font=f,fill=INK,anchor='mm')
            if t>P['card']+.1: words(D,800,[P['end_']['yt'][0]],210,[GOLD],12);words(D,970,[P['end_']['yt'][1]],110,[CREAM]);words(D,1110,[P['end_']['yt'][2]],92,[(255,120,100)])
            ff.stdin.write(im.tobytes())
        ff.stdin.close();ff.wait();print(o,round(os.path.getsize(o)/1e6,1),'MB')
plan() if cmd=='plan' else rough()
