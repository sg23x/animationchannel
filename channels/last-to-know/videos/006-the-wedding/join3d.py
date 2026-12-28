"""the long film: pictures + words + sound. python3 join3d.py OUT.mp4 [first shot, last shot] [draft]   clips of the shots in CL"""
import json,os,sys,subprocess,glob,numpy as np,cv2,soundfile as sf
from PIL import Image,ImageDraw,ImageFont
R=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,R+'/../../../../library/tools');from voicename import fname
CL=os.environ.get('CL','/mnt/user-data/uploads/Channel Studio 3D/wedding/clip_out');TL=json.load(open(R+'/timeline3d.json'));T={x['id']:x for x in TL};J={l['id']:l for l in json.load(open(R+'/script.json'))['lines']};C=json.load(open(R+'/cast.json'));LG='/tmp/t10/lg.ttf';CREAM=(244,233,210)
COL=dict(YOU=(242,169,124),DANIEL=(140,200,255),MAYA=(156,203,132),OWEN=(255,217,74));END=60
class Clip:
    def __init__(s,f): s.c=cv2.VideoCapture(f);s.i=0;s.n=int(s.c.get(7));s.l=None
    def get(s,k):
        if k<s.i-1 or k>s.i+40: s.c.set(1,k);s.i=k
        while s.i<=k:
            ok,f=s.c.read();s.i+=1
            if ok: s.l=f
        return s.l
_c={}
def clip(n):
    if n not in _c:
        if len(_c)>5: _c.pop(next(iter(_c)))
        _c[n]=Clip(f'{CL}/s{n:02d}.mp4')
    return _c[n]
M69=[(57,92,24),(11,30,20),(41,4,20),(41,46,20),('r',6,38),(36,8,60)]
def png(p,sz=None): i=cv2.imread(p);return i
def src(i,k):
    """picture k of shot i"""
    if i==13: return png('/tmp/b3/run/mac/r_%03d.png'%min(k,71))
    if i==61 and k<34: return png('/tmp/b3/fall/mac/e_%03d.png'%k)
    if i==61: return clip(61).get(k-34)
    if i==69:
        for a,f,n in M69:
            if k<n: return png('/tmp/b3/run/mac/r_%03d.png'%(f+k)) if a=='r' else clip(a).get(f+k)
            k-=n
    if i==81:                                                               # a little closer: at the left edge the end of the sleeve was in the picture
        q=clip(81).get(k);h,w=q.shape[:2];x=int(w*.065);y=int(h*.0325);return cv2.resize(q[y:y+h-2*y,x:],(w,h),interpolation=cv2.INTER_LANCZOS4)
    return clip(i).get(k)
def cuts():                                                              # where one picture follows another, in pictures of the film
    return [x['f0'] for x in TL]
# ---------- words. a line is shown in pieces of at most 46 letters; a piece ends where the voice makes a pause
def pieces(i,W=46):
    l=J[i];t=l['say'].replace('’','’').upper();w=t.split();best=None;n=max(1,-(-len(t)//W))
    while True:
        # cut into n pieces of about the same length, best after a full stop or comma
        L=len(t);pos=[0];q=0;P=[]
        for x in w: q+=len(x)+1;P.append(q)
        out=[];a=0
        for k in range(1,n):
            goal=L*k/n;j=min(range(a,len(w)-(n-k)),key=lambda j:abs(P[j]-goal)-(9 if w[j][-1] in '.?!' else 6 if w[j][-1] in ',;:' else 0));out.append(' '.join(w[a:j+1]));a=j+1
        out.append(' '.join(w[a:]))
        if max(map(len,out))<=W or n>=len(w): break
        n+=1
    v,sr=sf.read(R+'/audio/final/'+fname(l,C));h=sr//100;e=np.sqrt(np.add.reduceat(v**2,np.arange(0,len(v)-h,h))/h);on=np.cumsum(e>e.max()*.07);tot=max(on[-1],1);r=[0.];c=0
    for p in out[:-1]:
        c+=len(p)+1;x=int(np.searchsorted(on,tot*c/(len(t)+1)));a,b=max(x-22,1),min(x+22,len(e)-1);m=a+int(np.argmin(np.convolve(e,np.ones(5)/5,'same')[a:b]-0*0));r.append(m/100)
    return [(p,r[k],(r[k+1] if k+1<len(r) else len(v)/sr+.30)) for k,p in enumerate(out)]
F58,F66,FN=ImageFont.truetype(LG,58),ImageFont.truetype(LG,68),ImageFont.truetype(LG,34)
def tagpic(n,r=100):
    a=cv2.cvtColor(cv2.imread(f'{R}/film3d/pics/tag_{n}.png'),cv2.COLOR_BGR2RGB);h=dict(YOU=(56,60,320),DANIEL=(50,20,320),MAYA=(56,40,310),OWEN=(50,24,320))[n];a=a[h[1]:h[1]+h[2],h[0]:h[0]+h[2]];return Image.fromarray(a).resize((2*r,2*r),Image.LANCZOS)
TAG={n:tagpic(n) for n in COL}
SUB=[]
for x in TL:
    for p,a,b in pieces(x['id']):
        sp=x['speaker'];im=Image.new('L',(1920,138),0);ImageDraw.Draw(im).text((960 if not sp else 1000,66),p,font=F66 if sp else F58,fill=255,anchor='mm');SUB.append((x['say']+a-.05,x['say']+b,np.asarray(im)[...,None].astype(np.float32)/255,np.float32(COL[sp] if sp else CREAM)))
SUB=[(a,min(b,SUB[n+1][0]) if n+1<len(SUB) else b,m,c) for n,(a,b,m,c) in enumerate(SUB)]      # never two pieces at once
SPK=[(x['say']-.12,x['say']+x['dur']+.28,x['speaker'],x['id']) for x in TL if x['speaker']]
ENVS=json.load(open(R+'/film3d/env.json'))
def drawtag(f,n,a,lv,x=172,y=886,r=100):
    im=Image.new('RGBA',(2*r+60,2*r+90),(0,0,0,0));d=ImageDraw.Draw(im);c=r+30;m=Image.new('L',(2*r,2*r),0);ImageDraw.Draw(m).ellipse((0,0,2*r-1,2*r-1),fill=255);w=7+7*lv;d.ellipse((c-r-w,c-r-w,c+r+w,c+r+w),fill=COL[n]+(255,));im.paste(TAG[n],(30,30),m);tw=d.textlength(n,font=FN);d.rounded_rectangle((c-tw/2-14,c+r-20,c+tw/2+14,c+r+24),10,fill=(16,14,18,255));d.text((c,c+r+2),n,font=FN,fill=COL[n],anchor='mm');q=np.asarray(im).astype(np.float32);x0,y0=x-c,y-c;h=min(q.shape[0],1080-y0);q=q[:h];al=q[...,3:]/255*a;f[y0:y0+h,x0:x0+q.shape[1]]=(f[y0:y0+h,x0:x0+q.shape[1]]*(1-al)+q[...,2::-1]*al).astype(np.uint8)
DIP={9:(255,226,190),20:None,22:(0,0,0),49:(10,8,8),52:(10,8,8),69:(0,0,0),70:(0,0,0),82:(0,0,0),84:(0,0,0)}
def polish(q): q=cv2.resize(q,(1920,804),interpolation=cv2.INTER_LANCZOS4);return cv2.addWeighted(q,1.22,cv2.GaussianBlur(q,(0,0),1.6),-.22,0)
def closing(k,last,sub='SUBSCRIBE FOR MORE'):
    a=min(k/14,1);b=cv2.GaussianBlur(last,(0,0),18+.1*k);f=(b*(1-.62*a)).astype(np.uint8);im=Image.new('L',(1920,804),0);d=ImageDraw.Draw(im);d.text((960,330),'LAST TO KNOW STORIES',font=ImageFont.truetype(LG,150),fill=255,anchor='mm');m=np.asarray(im)[...,None]/255.*np.clip((k-5)/10,0,1);f=(f*(1-m)+np.float32([210,233,244])*m).astype(np.uint8);im=Image.new('L',(1920,804),0);ImageDraw.Draw(im).text((960,490),sub,font=ImageFont.truetype(LG,84),fill=255,anchor='mm');m=np.asarray(im)[...,None]/255.*np.clip((k-11)/10,0,1);return (f*(1-m)+np.float32([60,196,250])*m).astype(np.uint8)
def frames(a,b,card):
    starts={x['f0']:x['id'] for x in TL}
    for x in TL:
        if not a<=x['id']<=b: continue
        for k in range(x['n']):
            q=polish(src(x['id'],k));j=x['f0']+k;t=j/24
            nx=x['id']+1
            if nx in DIP and DIP[nx] is not None and k>=x['n']-4 and nx<=b: z=(k-(x['n']-4)+1)/5;q=(q*(1-z)+np.float32(DIP[nx][::-1])*z).astype(np.uint8)
            if x['id'] in DIP and DIP[x['id']] is not None and k<4 and x['id']>a: z=1-(k+1)/5;q=(q*(1-z)+np.float32(DIP[x['id']][::-1])*z).astype(np.uint8)
            f=np.zeros((1080,1920,3),np.uint8);f[138:942]=q
            for s,e,m,c in SUB:
                if s<=t<e: f[942:]=np.maximum(f[942:],(m*min(1,(t-s)/.10+.3)*c[::-1]).astype(np.uint8))
            for s,e,n,i in SPK:
                if s<=t<e: ev=ENVS[str(i)];u=int((t-T[i]['say'])*100);drawtag(f,n,min(1,(t-s)/.12,(e-t)/.12+.01),ev[u] if 0<=u<len(ev) else 0)
            yield j,f
    if card:
        last=polish(src(TL[-1]['id'],TL[-1]['n']-1))
        for k in range(END): f=np.zeros((1080,1920,3),np.uint8);f[138:942]=closing(k,last);yield TL[-1]['f0']+TL[-1]['n']+k,f
if __name__=='__main__':
    O=sys.argv[1];r=[int(v) for v in sys.argv[2:] if v.isdigit()];a,b=r if len(r)==2 else (1,93);dr='draft' in sys.argv;t0=T[a]['f0']/24;t1=(T[b]['f0']+T[b]['n'])/24+(END/24 if b==93 else 0);W_=os.environ.get('MIX','/tmp/mix6.wav')
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-ss',f'{t0:.3f}','-t',f'{t1-t0:.3f}','-i',W_,'-c:v','libx264','-crf','21' if dr else '15','-preset','veryfast' if dr else 'medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k' if dr else '320k','-movflags','+faststart',O],stdin=subprocess.PIPE);n=0
    for j,f in frames(a,b,b==93): p.stdin.write(f.tobytes());n+=1
    p.stdin.close();p.wait();print(n,'pictures',round(n/24,2),'s',O)
