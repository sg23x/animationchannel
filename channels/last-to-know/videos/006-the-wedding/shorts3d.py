"""the three choice Shorts and the Reel, tall. python3 shorts3d.py plan | sound NAME | film NAME OUT.mp4 [insta] | look NAME OUT.jpg   NAME: s1 s2 s3 reel"""
import json,os,sys,subprocess,re,numpy as np,cv2,soundfile as sf
R=os.path.dirname(os.path.abspath(__file__));SR=48000
src=open(R+'/sound3d.py').read();G={'__file__':R+'/sound3d.py','__name__':'x'};exec(compile(src[:src.index('# --- voices')],'s','exec'),G);k=src.index('E=[(');exec(compile(src[k:src.index('\nfor i,t,n,g,a,l,p in E')],'e','exec'),G)
T,J,C,E,fname,fx,rd,db,fade,filt,act,hall,L,S=[G[n] for n in('T','J','C','E','fname','fx','rd','db','fade','filt','act','hall','L','S')]
D=json.load(open(R+'/durations.json'));SJ=json.load(open(R+'/script.json'));J['h1']={**SJ['hook_short'],'id':'h1'};J.update({l['id']:l for l in SJ['short_lines']});CUT={int(k):v for k,v in json.load(open(R+'/film3d/cuts.json')).items()};CUT[13]=[[0,60]];CUT[69]=[[0,24],[24,44],[44,64],[64,84],[84,122],[122,168]];CUT[94]=[[0,62]];T[94]=dict(id=94,n=62,f0=0,say=0,dur=0,speaker='',text='')
CL=os.environ.get('CLT','/mnt/user-data/uploads/Channel Studio 3D/wedding/clip_tall');PRE,POST=.24,.20
# a step: line id, or a dict: say (line), pic [(shot, first picture)], n (pictures), top (gold line), pre/post
P=dict(
 s1=dict(steps=[dict(say=1,pre=.62,top='YOUR WEDDING. 47 GUESTS.'),2,dict(say=3,),4,7,dict(say=29,post=.35),dict(say=31,post=.1),32,33,34,dict(say=35,post=.55)],card=('STAY','RUN'),music=[('unease',0,.60),('dread',.56,1.)]),
 s2=dict(steps=[dict(say=46,top='EVERY GUEST GOT THE SAME TEXT.'),dict(say='n1',pic=[(3,4)],top='YOU DIDN’T.'),38,36,37,44,dict(say=45,post=.4),dict(say=47,post=.45),dict(pic=[(94,2)],n=58)],card=('LOOK','TRUST HIM'),music=[('dread',0,1.)]),
 s3=dict(steps=[dict(say=39,top='YOUR SISTER IS GONE. HE CAME BACK BAREFOOT.'),40,41,42,48,49,50,51,52,dict(say=53,post=.25),dict(say=54,post=.6)],card=('TRUST HIM','RUN'),music=[('dread',0,.42),('unease',.66,1.)]),
 reel=dict(steps=[dict(say='h1',pic=[(1,0)],pre=.35,top='YOUR WEDDING DAY'),4,7,dict(say=11,top='TEN MINUTES EARLIER'),13,14,15,dict(say=29,top='NOW'),30,31,32,33,34,35,39,40,41,42,dict(say=43,post=.75),44,45,48,49,50,51,52,53,55,56,57,58,59,60,dict(say=61,pre=9.),62,63,64,65,66,67,69,70,71,72,74,76,78,80,81,83,86,87,88,dict(say=91,pre=1.35),dict(say=93,post=.7)],card=None,music=[('unease',0,.045),('wedding',.05,.135),('dread',.14,.44),('unease',.46,.55),('deep',.575,.70),('drums',.70,.86),('wedding2',.87,1.)]))
def build(name):
    """[(shot, picture)] for every picture, voices [(time, line)], tops, card start"""
    fr=[];vo=[];tops=[];seg=[]
    for s in P[name]['steps']:
        s=dict(say=s) if not isinstance(s,dict) else s;i=s.get('say');pre,post=s.get('pre',PRE),s.get('post',POST);t0=len(fr)/24
        if 'pic' in s:
            sh,a=s['pic'][0];n=s.get('n') or round((pre+D[str(i)]+post)*24);b=a+n;off=pre
            if i is not None: vo.append((t0+pre,i))
        else:
            x=T[i];o=x['say']-x['f0']/24;sh=i;a=max(0,round((o-pre)*24));b=min(x['n'],round((o+D[str(i)]+post)*24));b=max(b,min(a+20,x['n']));a=max(0,min(a,b-20))
            for c0,c1 in CUT[sh]:                                         # no piece of a picture under .8 s
                if c0<=a<c1 and c1<b and c1-a<20: a=c1 if o-c1/24>=.05 else max(0,c1-20)
                if c0<b<=c1 and a<c0 and b-c0<20: b=min(c0+20,c1) if c0+20<=x['n'] else c0
            vo.append((t0+o-a/24,i))
        if s.get('top'): tops.append((t0,s['top']))
        seg.append((sh,a,b,t0));fr+=[(sh,k) for k in range(a,b)]
    return fr,vo,tops,seg
def sound(name):
    fr,vo,tops,seg=build(name);cd=2.6 if name!='reel' else 2.8;d=len(fr)/24+cd;N=int(d*SR);G['N']=N;G['DUR']=d;v,e,m,b=[np.zeros((N,2)) for _ in range(4)];put=G['put']
    for t,i in vo:
        l=J[i];x=rd(R+'/audio/final/'+fname(l,C));x=x/act(x)*db(-20)
        if i in(65,67): x=filt(x,250,3800)*1.25
        if i==61: x=hall(filt(x,220,5200),1.4,.35)*.95
        put(v,fade(x,.004,.03),t)
    for j,(sh,a,bb,t0) in enumerate(seg):
        for i,t,n,g,o,l,p in E:
            if i!=sh or not(a/24-.05<=t<bb/24-.05 or (t<a/24 and t+l*.5>a/24+.3 and n in('laugh','birthday','pull','siren','breath','crack'))): continue
            late=max(a/24-t,0);x=fx(n)[int((o+late)*SR):int((o+l)*SR)];nx=(bb-a)/24-(max(t,a/24)-a/24);x=x[:int((nx+.45)*SR)] if n in('laugh','birthday','wasp','run','pull') else x
            if len(x)>200: x=fade(x,.02 if late else .003,min(.35,len(x)/SR*.4));put(e,x*db(g)/np.abs(fx(n)[int(o*SR):int((o+l)*SR)]).max(),t0+max(t,a/24)-a/24,1.,p)
    t=np.arange(N)/SR;loop=G['loop'] if 'loop' in G else None
    def lp(x,g): n=int(1.5*SR);y=x.copy();y[:n]=y[:n]*np.linspace(0,1,n)+x[-n:]*np.linspace(1,0,n);y=y[:-n];return np.tile(y,N//len(y)+1)[:N]*db(g)/np.sqrt((y**2).mean()+1e-9)
    b+=(lp(rd(L+'sfx_wind.mp3'),-39)+lp(rd(L+'sfx_water.mp3'),-41))[:,None]+(filt(np.random.RandomState(1).normal(size=N),60,300)*db(-52))[:,None]
    for f,a,bb in P[name]['music']:
        off=dict(unease=20.,dread=20.,deep=2.,drums=0.,wedding=0.,wedding2=52.).get(f,0);x=rd(S+'wedding.mp3' if f.startswith('wedding') else L+f'music_{f}.mp3')[int(off*SR):];g=dict(wedding=-31,wedding2=-31,drums=-31).get(f,-33);r=np.sqrt((x**2).mean());t0=a*d;n=int(((bb-a)*d+1.6)*SR);x=np.tile(x,n//len(x)+1)[:n]*db(g)/r;q=np.arange(n)/SR;put(m,x*np.clip(q/.9,0,1)*np.clip((n/SR-q)/1.6,0,1),t0)
    if P[name]['card']: x=fx('sub')[:int(2.4*SR)];put(e,fade(x,.002,1.)*db(-14)/np.abs(x).max(),len(fr)/24+.02)
    g=np.zeros(N)
    for tt,i in vo: g[max(int((tt-.1)*SR),0):int((tt+D[str(i)]+.1)*SR)]=1
    from scipy.ndimage import uniform_filter1d as uf;g=uf(g,int(.18*SR))[:,None];y=v+e*(1-.42*g)+m*(1-.38*g)+b*(1-.25*g);y*=np.clip((d-t)/.5,0,1)[:,None];sf.write(f'/tmp/pre_{name}.wav',y,SR,subtype='FLOAT')
    i=subprocess.run(['ffmpeg','-hide_banner','-i',f'/tmp/pre_{name}.wav','-af','loudnorm=I=-14.5:TP=-1.2:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;I=float(json.loads(i[i.rindex('{'):])['input_i']);subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'/tmp/pre_{name}.wav','-af',f'volume={-14.5-I}dB,alimiter=limit=0.86:attack=4:release=60:level=false','-ar',str(SR),f'/tmp/mix_{name}.wav'],check=True);print(name,round(d,2),'s')
from PIL import Image,ImageDraw,ImageFont
LG='/tmp/t10/lg.ttf';GOLD=(250,196,60);CREAM=(250,243,228);COL=dict(YOU=(242,169,124),DANIEL=(140,200,255),MAYA=(156,203,132),OWEN=(255,217,74))
def words(i):
    """[(words shown, start, end, [(word, start)])] 2 to 4 words at a time"""
    l=J[i];t=l['say'].replace("'",'’').upper();w=t.split();v,sr=sf.read(R+'/audio/final/'+fname(l,C));h=sr//100;e=np.sqrt(np.add.reduceat(v**2,np.arange(0,len(v)-h,h))/h);on=np.cumsum(e>e.max()*.07);tot=max(on[-1],1);c=0;st=[]
    for x in w: st.append(int(np.searchsorted(on,tot*c/(len(t)+1)))/100);c+=len(x)+1
    G_=[];a=0
    while a<len(w):
        b=a+1
        while b<len(w) and b-a<4 and len(' '.join(w[a:b+1]))<=17 and w[b-1][-1] not in '.?!,': b+=1
        if len(w)-b==1 and b-a>=3 and w[b-1][-1] not in '.?!,': b-=1
        G_.append((a,b));a=b
    return [(w[a:b],st[a],(st[b] if b<len(w) else len(v)/sr+.12),st[a:b]) for a,b in G_]
_F={}
NEED=json.load(open(R+'/film3d/need.json')) if os.path.exists(R+'/film3d/need.json') else {}
def F_(s): return _F.setdefault(s,ImageFont.truetype(LG,s))
def text(im,x,y,parts,size):
    """parts [(text, colour)], one line, dark edge"""
    d=ImageDraw.Draw(im);f=F_(size);sp=d.textlength(' ',font=f);wd=sum(d.textlength(p,font=f) for p,_ in parts)+sp*(len(parts)-1);x-=wd/2
    for p,c in parts: d.text((x,y),p,font=f,fill=c+(255,),stroke_width=max(size//16,4),stroke_fill=(10,8,12,235),anchor='lm');x+=d.textlength(p,font=f)+sp
SY={31:1330,45:1500,65:1500,67:1500,94:1560,44:1430,57:1400,62:1390,86:1450,93:1560,49:1500,50:1500,51:1450}
def film(name,out,insta=False,look=None):
    fr,vo,tops,seg=build(name);cd=round((2.6 if name!='reel' else 2.8)*24);W_=[];cap={}
    for t,i in vo:
        for ws,a,b,st in words(i): W_.append((t+a-.03,t+b,ws,[t+q for q in st],J[i].get('speaker',''),i))
    if look is None: p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-i',f'/tmp/mix_{name}.wav','-c:v','libx264']+(['-crf','21','-maxrate','4400k' if name=='reel' else '10M','-bufsize','9M'] if insta else ['-crf','16','-maxrate','16M','-bufsize','24M'])+['-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-movflags','+faststart',out],stdin=subprocess.PIPE)
    last=None;sheet=[]
    def pic(sh,k):
        f=f'/tmp/b3/tall_r/r_{k:03d}.png' if sh==13 else None
        if sh==69:
            for a,f0,n in [(57,92,24),(11,30,20),(41,4,20),(41,46,20),(13,6,38),(36,8,60)]:
                if k<n: return pic(a,f0+k)
                k-=n
        key='r' if sh==13 else 'e' if sh==61 and k<34 else f's{sh:02d}';k=k-34 if sh==61 and k>=34 else k-NEED.get(str(sh),[0])[0]      # the tall clips hold only the pictures that are needed
        if key not in cap:
            if len(cap)>4: cap.pop(next(iter(cap)))
            cap[key]=[cv2.VideoCapture(f'{CL}/{key}.mp4'),0,None]
        q=cap[key]
        if k<q[1]-1 or k>q[1]+60: q[0].set(1,k);q[1]=k
        while q[1]<=k:
            ok,z=q[0].read();q[1]+=1
            if ok: q[2]=z
        return q[2]
    ids=range(len(fr)+cd) if look is None else sorted({int(s[3]*24+(s[2]-s[1])*z) for s in seg for z in(.12,.8)}|{len(fr)+30})
    W_=sorted(W_,key=lambda w:w[0]);W_=[(w[0],min(w[1],W_[n+1][0]) if n+1<len(W_) else w[1],*w[2:]) for n,w in enumerate(W_)]      # never two groups of words at once
    for j in ids:
        t=j/24;im=Image.new('RGBA',(1080,1920),(0,0,0,0))
        if j<len(fr):
            q=pic(*fr[j]);q=np.zeros((1280,720,3),np.uint8)+60 if q is None else q;q=cv2.resize(q,(1080,1920),interpolation=cv2.INTER_LANCZOS4);q=cv2.addWeighted(q,1.25,cv2.GaussianBlur(q,(0,0),1.7),-.25,0);last=q
            for a,b,ws,st,sp,i in W_:
                if a<=t<b:
                    y=SY.get(fr[j][0],1400);c0=COL[sp] if sp else CREAM;text(im,520 if len(' '.join(ws))>13 else 540,y,[(w,GOLD if st[k]-.03<=t<(st[k+1]-.03 if k+1<len(st) else b) else c0) for k,w in enumerate(ws)],122 if len(' '.join(ws))<15 else 108)
                    if sp: text(im,540,y-104,[(sp,c0)],52)
            for a,s in tops:
                if a<=t<min([a+2.7]+[x_[0]-.05 for x_ in tops if x_[0]>a]): [text(im,540,(330 if len(L_)==1 else 290)+n_*104,[(l_,GOLD)],96) for L_ in [(s.replace('. ','.|').split('|') if len(s)>=20 else [s])] for n_,l_ in enumerate(L_)]
            f=q
        else:
            z=j-len(fr);a=min(z/8,1);l=last if last is not None else np.zeros((1920,1080,3),np.uint8);f=(cv2.GaussianBlur(l,(0,0),24)*(1-.66*a)).astype(np.uint8);cd_=P[name]['card']
            if cd_:
                text(im,540,640,[(cd_[0],CREAM)],230 if len(cd_[0])<6 else 190);text(im,540,840,[('OR',GOLD)],110);text(im,540,1040,[(cd_[1]+'?',CREAM)],230 if len(cd_[1])<6 else 190)
                if z>12: text(im,540,1300,[('THE FULL STORY IS LINKED BELOW',GOLD)],72);text(im,540,1392,[('SUBSCRIBE FOR MORE',CREAM)],72)
            else: text(im,540,760,[('LAST TO KNOW STORIES',CREAM)],130);text(im,540,930,[('THE LONG FILM IS ON YOUTUBE',GOLD)],82);text(im,540,1030,[('FOLLOW FOR MORE',CREAM)],82)
        m=np.asarray(im).astype(np.float32);al=m[...,3:]/255
        if al.any(): f=(f*(1-al)+m[...,2::-1]*al).astype(np.uint8)
        if look is None: p.stdin.write(f.tobytes())
        else: s_=cv2.resize(f,(216,384),interpolation=cv2.INTER_AREA);cv2.putText(s_,f'{fr[j][0]}:{fr[j][1]}' if j<len(fr) else 'card',(4,14),0,.45,(255,255,255),1);sheet.append(s_)
    if look is None: p.stdin.close();p.wait();print(out,round((len(fr)+cd)/24,2),'s',os.path.getsize(out)//1000,'kB')
    else:
        while len(sheet)%12: sheet.append(sheet[0]*0)
        cv2.imwrite(look,np.vstack([np.hstack(sheet[k:k+12]) for k in range(0,len(sheet),12)]))
if __name__=='__main__':
    c=sys.argv[1]
    if c=='plan':
        need={}
        for n in P:
            fr,vo,tops,seg=build(n);print(n,round(len(fr)/24,1),'s +card',len(seg),'pictures; shortest piece',min(sum(1 for q in fr[int(s[3]*24):int(s[3]*24)+(s[2]-s[1])] if c0<=q[1]<c1) or 99 for s in seg for c0,c1 in CUT.get(s[0],[[0,999]])))
            for a,k in (fr if n!='reel' else []):                         # he dropped the Reel on 28 December, 09:25
                if a==69:
                    for b,f0,m in [(57,92,24),(11,30,20),(41,4,20),(41,46,20),(13,6,38),(36,8,60)]:
                        if k<m: a,k=b,f0+k;break
                        k-=m
                need.setdefault(a,set()).add(k)
        json.dump({str(i):[max(min(v)-1,0),min(max(v)+2,T[i]['n'])] for i,v in need.items() if i not in(13,69)},open(R+'/film3d/need.json','w'))
        print('needed',sum(len(v) for v in need.values()),'of',sum(T[i]['n'] for i in need),{i:(min(v),max(v)) for i,v in sorted(need.items())})
    elif c=='sound': [sound(n) for n in(sys.argv[2:] or P)]
    elif c=='film': film(sys.argv[2],sys.argv[3],'insta' in sys.argv)
    elif c=='look': film(sys.argv[2],None,look=sys.argv[3])
