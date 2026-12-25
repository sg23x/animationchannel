#!/usr/bin/env python3
"""The rough film: whole script, free voices, name tags, over pictures of an old film. For the owner's first look, before anything new is drawn.
python3 library/tools/rough.py VIDEO OLD_FILM.mp4 OUT.mp4 [test ID ID …]
Needs in the video folder: script.json (speaker, say, gap, fx, old = scene of the old film | new + base = card), cast.json, timeline_v1.json (times of the old film), audio/draft/ (draft_voice.py), rough_sound.json, portraits.json.
1280x720, 24 fps. A 9-minute film takes about 5 minutes on two cores."""
import sys,os,json,glob,math,re,subprocess
import numpy as np,cv2,soundfile as sf,cairocffi as cairo
from PIL import Image,ImageDraw,ImageFont
from voicename import fname
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));d=glob.glob(f'{R}/videos/{sys.argv[1]}*')[0];FILM,OUT=sys.argv[2:4];X=sys.argv[4:]
J=lambda f:json.load(open(f'{d}/{f}'));W,H,Y0,Y1,FPS,SR=1280,720,92,628,24,48000
S=J('script.json')['lines'];CAST=J('cast.json');OLD={q['id']:(q['t0'],q['t1']) for q in J('timeline_v1.json')};PO=J('portraits.json');SN=J('rough_sound.json');TMP=os.path.expanduser('~/rough');os.makedirs(TMP,exist_ok=True)
hexc=lambda h:tuple(int(h[i:i+2],16) for i in(1,3,5));COL={k:hexc(v['color']) for k,v in CAST.items()}
def ff(a): subprocess.run(['ffmpeg','-y','-v','error',*a],check=True)
def font(n):
    p=f'{TMP}/{n}.ttf'
    if not os.path.exists(p):
        from fontTools.ttLib import TTFont
        f=TTFont(glob.glob(f'{R}/library/fonts/{n}*.woff2')[0]);f.flavor=None;f.save(p)
    return p
F_N,F_D,F_T,F_C,F_S=[ImageFont.truetype(font(a),b) for a,b in(('league',39),('league',46),('oswald',25),('league',52),('oswald',20))]
# 1. times
V={}
for l in S:
    p=f"{d}/audio/draft/{fname(l,CAST)}"
    if not os.path.exists(p) and X: V[l['id']]=(np.full(int(24000*.36*len(l['say'].split())),.05,np.float32),24000);continue   # test only: not recorded yet
    a,sr=sf.read(p,dtype='float32');k=np.where(np.abs(a)>.012)[0];a=a[max(0,k[0]-int(.03*sr)):k[-1]+int(.08*sr)];V[l['id']]=(a,sr)
t=1.15;T=[]
for i,l in enumerate(S):
    if i: t+=l['gap']
    n=len(V[l['id']][0])/V[l['id']][1];T.append((t,t+n));t+=n
END=t+2.6
key=lambda l:json.dumps([l.get('old'),l.get('new'),l.get('base')])
SH=[]
for i,l in enumerate(S):
    if SH and SH[-1]['k']==key(l): SH[-1]['ids'].append(l['id']);continue
    SH.append(dict(k=key(l),l=l,ids=[l['id']],t0=0 if not i else T[i][0]-min(.28,l['gap']*.55)))
for a,b in zip(SH,SH[1:]+[None]): a['t1']=b['t0'] if b else END
# 2. words: each line in pieces of at most 44 letters
SUB=[]
for l,(a,b) in zip(S,T):
    w=l['say'].split();we=[len(x)+1.5+(7 if re.search(r'[.?!]$',x) else 3 if x[-1] in ',:' else 0) for x in w];we[-1]=len(w[-1])+1;c=np.cumsum([0]+we)/sum(we);ws=[(x,a+.04+c[i]*(b-a-.1)) for i,x in enumerate(w)]
    def split(z):
        if sum(len(x)+1 for x,_ in z)<=(42 if l['speaker'] else 46): return [z]
        h=sum(len(x)+1 for x,_ in z)/2
        def cost(i): return abs(sum(len(x)+1 for x,_ in z[:i])-h)+(0 if re.search(r'[.?!]$',z[i-1][0]) else 7 if z[i-1][0][-1]==',' else 18)+(30 if min(i,len(z)-i)<2 else 0)
        i=min(range(1,len(z)),key=cost);return split(z[:i])+split(z[i:])
    P=split(ws)
    for n,p in enumerate(P): SUB.append(dict(id=l['id'],who=l['speaker'],w=p,s=p[0][1],e=P[n+1][0][1]-.03 if n+1<len(P) else b+.3))
for a,b in zip(SUB,SUB[1:]): a['e']=min(a['e'],b['s']-.02)
TALK=[]   # how long the name tag stays: as long as one person keeps the word
for l,(a,b) in zip(S,T):
    if not l['speaker']: TALK.append(None);continue
    if TALK and TALK[-1] and TALK[-1]['who']==l['speaker']: TALK[-1]['e']=b+.3;continue
    TALK.append(dict(who=l['speaker'],s=a-.12,e=b+.3))
TALK=[x for x in TALK if x]
json.dump([dict(id=l['id'],t0=round(a,2),t1=round(b,2),say=l['say']) for l,(a,b) in zip(S,T)],open(TMP+'/times.json','w'))
# 3. sound
FX={'radio':'highpass=f=380,highpass=f=300,lowpass=f=3000,lowpass=f=3400,volume=2.2,asoftclip=type=tanh:threshold=0.7,acompressor=threshold=0.08:ratio=5:makeup=2','phone':'highpass=f=320,highpass=f=320,lowpass=f=3300,lowpass=f=3300,acompressor=threshold=0.08:ratio=4:makeup=2','door':'lowpass=f=950,lowpass=f=1500,volume=1.6','':'anull'}
def snd(f,af='anull'):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
N=int(END*SR)+SR;voice=np.zeros(N,np.float32);mix=np.zeros(N,np.float32);rng=np.random.default_rng(3)
def put(b,x,at,g=1.):
    i=max(0,int(at*SR));e=min(len(b),i+len(x));b[i:e]+=x[:e-i]*g
def fd(x,a,b):
    x=x.copy();a,b=int(a*SR),int(b*SR);a and x.__setitem__(slice(0,a),x[:a]*np.linspace(0,1,a));b and x.__setitem__(slice(-b,None),x[-b:]*np.linspace(1,0,b));return x
C={};lib=lambda n:C.setdefault(n,snd(f'{R}/library/sounds/{n}.mp3'))
prev=None
for l,(a,b) in zip(S,T):
    v,sr=V[l['id']];p=f'{TMP}/v.wav';sf.write(p,v,sr)
    for fx in l.get('fx','').split('+'):
        x=snd(p,FX[fx]);x=x*(.11/max(1e-6,math.sqrt(float((x**2).mean()))));g=1 if fx in('','radio','phone') else .8
        put(voice,fd(x,.01,.02),a+(.09 if fx=='radio' and '+' in l.get('fx','') else 0),g*(.6 if '+' in l.get('fx','') and fx=='radio' else 1))
        if fx=='radio':
            s=rng.normal(0,1,int((b-a+.35)*SR)).astype(np.float32);s=np.convolve(s,np.ones(7)/7,'same');s-=np.convolve(s,np.ones(90)/90,'same');put(voice,fd(s,.03,.03),a-.12,.014)
            if prev!=l['speaker']: put(mix,fd(lib('sfx_radio')[:int(.45*SR)],0,.08),a-.5,.32)
    prev=l['speaker']
at=lambda q:next(t for l,t in zip(S,T) if l['say'].startswith(q))
for s in SN['sfx']:
    a,b=at(s['line']);x=lib('sfx_'+s['s']);x=x[:int(s['len']*SR)] if 'len' in s else x;put(mix,fd(x,.005,min(.25,len(x)/SR/3)),(b if s.get('from')=='end' else a)+s.get('d',0),10**(s.get('g',-8)/20))
for m in SN['music']:
    a=0 if m['from']==0 else at(m['from'])[0]+m.get('d',0);b=END if m['to']=='end' else at(m['to'])[0]+m.get('e',-.3);x=lib('music_'+m['m']);x=np.tile(x,int((b-a)*SR/len(x))+1)[:int((b-a)*SR)];x=x*(10**(m.get('g',-37)/20)/math.sqrt(float((x**2).mean())));put(mix,fd(x,2,m.get('fo',1.5)),a)
al=fd((mix+voice)[:int(END*SR)],0,1.2);np.clip(al,-1,1).tofile(TMP+'/mix.f32');ff(['-f','f32le','-ar',str(SR),'-ac','1','-i',TMP+'/mix.f32','-af','loudnorm=I=-15.5:TP=-1.2:LRA=11','-ar',str(SR),'-ac','2','-c:a','aac','-b:a','128k',TMP+'/mix.m4a'])
rms=np.array([math.sqrt(float((voice[int(i/FPS*SR):int((i+1)/FPS*SR)]**2).mean())+1e-12) for i in range(int(END*FPS)+1)]);rms=np.clip(rms/.17,0,1)
# 4. pictures
cap=cv2.VideoCapture(FILM);pos=-9
def film(t):
    global pos;n=int(t*FPS)
    if n!=pos+1: cap.set(cv2.CAP_PROP_POS_FRAMES,n)
    if n==pos: return last.copy()
    f=cap.read()[1];pos=n;globals()['last']=f;return f.copy()
def outline(S,bg=True):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,S,S);c=cairo.Context(s)
    if bg:
        g=cairo.RadialGradient(S/2,S*.38,10,S/2,S*.45,S*.62);g.add_color_stop_rgb(0,.78,.16,.13);g.add_color_stop_rgb(1,.13,.02,.05);c.set_source(g);c.paint()
    def body():
        c.new_path();c.arc(S/2,S*.41,S*.165,0,7);c.close_path();c.save();c.translate(S/2,S*.46);c.scale(1,1.25);c.arc(0,0,S*.145,0,7);c.close_path();c.restore();c.rectangle(S*.42,S*.55,S*.16,S*.16);c.move_to(S*.08,S*1.02);c.curve_to(S*.1,S*.72,S*.3,S*.72,S*.42,S*.66);c.line_to(S*.58,S*.66);c.curve_to(S*.7,S*.72,S*.9,S*.72,S*.92,S*1.02);c.close_path()
    if not bg: body();c.set_source_rgb(.95,.33,.27);c.set_line_width(9);c.stroke()
    body();c.set_source_rgb(.035,.02,.05);c.fill();return np.ndarray((S,S,4),np.uint8,bytes(s.get_data())).copy()
def port(w):
    if w not in PO: return outline(300)[:,:,:3].copy()
    t,x,y,r,g=PO[w];f=film(t)[y-r:y+r,x-r:x+r];return cv2.convertScaleAbs(cv2.resize(f,(300,300),interpolation=cv2.INTER_CUBIC),alpha=g,beta=6)
PORT={k:port(k) for k in CAST if k!='NARRATOR'};MAN=outline(470,False);cards={}
def card(q):
    if q['k'] in cards: return cards[q['k']]
    l=q['l'];a,b=OLD[l['base']];f=film((a+b)/2);f=cv2.convertScaleAbs(cv2.GaussianBlur(f,(0,0),16),alpha=.45);man=re.search(r'\b(man|his|he)\b',l['new'],re.I) and not l['new'].startswith('Nora')
    if man: x,y=W-520,Y1-470;m=MAN[:,:,3:].astype(np.float32)/255;f[y:y+470,x:x+470]=(MAN[:,:,:3]+f[y:y+470,x:x+470]*(1-m)).astype(np.uint8)
    im=Image.fromarray(f[:,:,::-1]);dr=ImageDraw.Draw(im);x0,wmax=(90,650) if man else (170,940);dr.rounded_rectangle((x0,190,x0+212,226),4,fill=(255,193,90));dr.text((x0+106,207),'NEW PICTURE',font=F_S,fill=(12,8,20),anchor='mm');ln=[''];
    for w in l['new'].split():
        if dr.textlength(ln[-1]+' '+w,font=F_C)>wmax: ln.append('')
        ln[-1]=(ln[-1]+' '+w).strip()
    for n,z in enumerate(ln): dr.text((x0,262+n*64),z,font=F_C,fill=(244,233,210))
    cards[q['k']]=np.array(im)[:,:,::-1].copy();return cards[q['k']]
CX,CY,RR=128,590,70;ez=lambda x:1-(1-min(1,max(0,x)))**3
def badge(img,who,u,v):
    Z=2*RR+90;s=cairo.ImageSurface(cairo.FORMAT_ARGB32,Z,Z);c=cairo.Context(s);col=[x/255 for x in COL[who]];c.translate(Z/2,Z/2);k=.86+.14*u;c.scale(k,k)
    c.set_source_rgba(*col,.28*u*v);c.arc(0,0,RR+8+20*v,0,7);c.fill();c.set_source_rgba(0,0,0,u);c.arc(0,0,RR+5,0,7);c.fill()
    p=cv2.resize(PORT[who],(2*RR,2*RR),interpolation=cv2.INTER_AREA);ps=cairo.ImageSurface.create_for_data(bytearray(np.dstack([p,np.full((2*RR,2*RR),255,np.uint8)]).tobytes()),cairo.FORMAT_ARGB32,2*RR,2*RR)
    c.save();c.arc(0,0,RR,0,7);c.clip();c.set_source_surface(ps,-RR,-RR);c.paint_with_alpha(u);c.restore();c.set_source_rgba(*col,u);c.set_line_width(7);c.arc(0,0,RR,0,7);c.stroke()
    b=np.ndarray((Z,Z,4),np.uint8,bytes(s.get_data())).astype(np.float32);x,y=CX-Z//2,CY-Z//2;h=min(Z,H-y);r=img[y:y+h,x:x+Z].astype(np.float32);b=b[:h];img[y:y+h,x:x+Z]=np.clip(b[:,:,:3]+r*(1-b[:,:,3:]/255),0,255).astype(np.uint8)
CH={}
def cw(ch,f): return CH.setdefault((ch,id(f)),f.getlength(ch)+2)
def frame(i):
    t=i/FPS;q=next((s for s in SH if s['t0']<=t<s['t1']),SH[-1]);l=q['l'];u=t-q['t0'];L=q['t1']-q['t0']
    if 'new' in l: f=card(q).copy()
    else:
        o=l['old'];a,b=(OLD[7][0]+1.75,OLD[7][1]) if o=='7b' else OLD[o];a+=.04;D=b-a-.08;f=film(a+(u if L<=D else u*D/L))
    f[:Y0]=0;f[Y1:]=0
    k=next((s for s in TALK if s['s']<=t<s['e']),None);al=0
    if k: al=ez((t-k['s'])/.2)*min(1,max(0,(k['e']-t)/.1));badge(f,k['who'],al,rms[min(i,len(rms)-1)])
    s=next((s for s in SUB if s['s']-.06<=t<s['e']),None)
    if k or s:
        im=Image.fromarray(f[Y1:,:,::-1]);dr=ImageDraw.Draw(im,'RGBA')
        if k: w=dr.textlength(k['who'],font=F_T);dr.rounded_rectangle((CX-w/2-13,686-Y1-16,CX+w/2+13,686-Y1+16),5,fill=(*COL[k['who']],int(255*al)));dr.text((CX,685-Y1),k['who'],font=F_T,fill=(12,8,20,int(255*al)),anchor='mm')
        if s:
            fo=F_D if s['who'] else F_N;wd=[sum(cw(c,fo) for c in w.upper()) for w,_ in s['w']];x=640-(sum(wd)+12*(len(wd)-1))/2;col=COL[s['who'] or 'NARRATOR']
            for (w,ws),n in zip(s['w'],wd):
                g=ez((t-ws+.04)/.16)*min(1,max(0,(s['e']-t)/.1))
                if g>0:
                    xx=x
                    for c in w.upper(): dr.text((xx,690-Y1+(1-g)*5),c,font=fo,fill=(*col,int(255*g)),anchor='ls');xx+=cw(c,fo)
                x+=n+12
        f[Y1:]=np.array(im)[:,:,::-1]
    g=min(1,t/.35,max(0,(END-t)/.8))
    return f if g>=1 else (f*g).astype(np.uint8)
if X and X[0]=='test':
    ims=[]
    for z in X[1:]:
        a,b=T[int(z)-1];m=cv2.resize(frame(int((a+(b-a)*.8)*FPS)),(480,270),interpolation=cv2.INTER_AREA);cv2.putText(m,z,(6,24),0,.7,(0,255,255),2);ims.append(m)
    while len(ims)%5: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(OUT,np.vstack([np.hstack(ims[k:k+5]) for k in range(0,len(ims),5)]));print('length',round(END/60,2),'min');sys.exit()
n=int(END*FPS);half=n//2;pid=os.fork();r=(0,half) if pid else (half,n);out=f'{TMP}/p{0 if pid else 1}.mp4';cap=cv2.VideoCapture(FILM);pos=-9
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','23','-preset','veryfast','-threads','1','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
for i in range(*r): p.stdin.write(cv2.cvtColor(frame(i),cv2.COLOR_BGR2RGB).tobytes())
p.stdin.close();p.wait()
if not pid: os._exit(0)
if os.waitpid(pid,0)[1]: sys.exit('STOP: the second half failed')
open(TMP+'/l.txt','w').write(f"file '{TMP}/p0.mp4'\nfile '{TMP}/p1.mp4'\n");ff(['-f','concat','-safe','0','-i',TMP+'/l.txt','-i',TMP+'/mix.m4a','-map','0:v','-map','1:a','-c','copy','-shortest','-movflags','+faststart',OUT]);print('rough film',round(END/60,2),'min',OUT)
