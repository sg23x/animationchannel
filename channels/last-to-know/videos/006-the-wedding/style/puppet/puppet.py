"""Daniel as a puppet: painted ink, moved in 3D by 468 face points. All coordinates: pixels of the 4x picture 'yes' (5120x2880)."""
import cv2,numpy as np
sm=lambda x:(lambda x:x*x*(3-2*x))(np.clip(x,0,1));lp=lambda a,b,k:a+(b-a)*k
def key(t,K):
    if t<=K[0][0]: return K[0][1]
    for (a,p),(b,q) in zip(K,K[1:]):
        if t<=b: return lp(p,q,float(sm((t-a)/(b-a))))
    return K[-1][1]
f32=np.float32
# ---------- pictures
Yc,Cc,Ac=[cv2.imread(n+'_4x.png') for n in('yes','closed','away_gpt')]
def matte(img,m0,sky,cut,side):
    """model + 'hair is dark, sky is bright' where the sky is behind; cut: polygons that are surely background"""
    L=cv2.GaussianBlur(cv2.cvtColor(img,cv2.COLOR_BGR2GRAY),(0,0),1).astype(f32);m=m0.astype(f32)/255
    for p in cut: q=np.ones(m.shape,f32);cv2.fillPoly(q,[np.int32(p)],0);m*=cv2.GaussianBlur(q,(0,0),3)
    core=cv2.erode((m>.6).astype(np.uint8),np.ones((3,3),np.uint8),iterations=26);far=cv2.dilate((m>.15).astype(np.uint8),np.ones((3,3),np.uint8),iterations=30)
    d=np.clip((132-L)/62,0,1);yy=np.arange(img.shape[0],dtype=f32)[:,None];u=np.clip((sky-yy)/30,0,1);edge=(far>0)&(core==0)
    hsv=cv2.cvtColor(cv2.GaussianBlur(img,(0,0),1),cv2.COLOR_BGR2HSV);pale=(hsv[...,2]>138)&(hsv[...,1]<105)&(yy<sky)&((np.arange(img.shape[1])[None]<side[0])|(np.arange(img.shape[1])[None]>side[1]));m=np.where(pale,np.minimum(m,d),m);edge=edge&~pale
    return np.where(edge,d*u+np.clip((m-.35)/.4,0,1)*(1-u),np.clip((m-.35)/.4,0,1))*(far>0)
Ym=matte(Yc,cv2.imread('yes_m0.png',0),755,[[(0,1450),(760,1450),(420,2880),(0,2880)],[(4300,1500),(5120,1500),(5120,2880),(4500,2880)]],(1690,2850))
Am=matte(Ac,cv2.imread('away_gpt_m0.png',0),845,[[(3530,800),(5120,240),(5120,2880),(4912,2880),(4850,2420),(4740,2160),(4590,2000),(4370,1888),(4090,1748),(3850,1672),(3640,1562),(3420,1440),(3400,1395),(3464,1160)],[(0,900),(1650,900),(1650,1290),(600,1800),(0,2080)]],(1740,3560))
def hole(img,m):   # colour under the soft edge must be his, not the sky
    a=(m>.92).astype(np.uint8);s=cv2.resize(img,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA);k=cv2.resize(a,(s.shape[1],s.shape[0]),interpolation=cv2.INTER_NEAREST).astype(f32);n=(s*k[...,None]).astype(f32);w=k.copy()
    n=cv2.GaussianBlur(n,(0,0),5);w=cv2.GaussianBlur(w,(0,0),5);z=cv2.resize(n/np.maximum(w,1e-3)[...,None],(img.shape[1],img.shape[0]))
    q=np.clip((m-.8)/.2,0,1)[...,None];return np.where(m[...,None]>.02,img*q+np.minimum(z,img)*(1-q),img).astype(np.uint8)
Yc,Ac=hole(Yc,Ym),hole(Ac,Am)
def match(a,ma,b,mb):
    A,B=a.astype(f32),b.astype(f32);k=.9;pa,pb=A[1000:1500:6,1900:3100:6][ma[1000:1500:6,1900:3100:6]>.9],B[620:1100:6,1950:2700:6][mb[620:1100:6,1950:2700:6]>.9];mu,mv,sa,sb=pa.mean(0),pb.mean(0),pa.std(0),pb.std(0);g=np.clip(sb/sa,.85,1.15);out=(A-mu)*g+mv;w=np.clip((A[...,2]/np.maximum(A[...,0],8)-1.12)/.35,0,1);w=cv2.GaussianBlur(w,(0,0),3)[...,None]*k;return np.clip(A*(1-w)+out*w,0,255).astype(np.uint8)
Ac=match(Ac,Am,Yc,Ym)
# ---------- points: 468 of the face, and some for hair, ears, coat
LY=np.load('yes.npy')*4;LA=np.load('away_gpt.npy')*4
EX=[  # name, yes, away, depth (positive = behind the face)
('ear l',(435,198),(300,262),110),('ear r',(721,128),(832,230),120),('ear r low',(716,180),(815,290),110),('hair l',(361,118),(335,77),130),('hair l2',(392,60),(372,40),110),('hair r',(748,77),(928,77),170),('hair r2',(735,30),(905,20),170),('top l',(425,4),(395,3),60),('top m',(560,2),(620,2),40),('top r',(690,6),(850,3),110),('bang',(545,78),(520,95),-10),('bang r',(622,60),(640,60),0),
('neck l',(490,262),(461,336),90),('neck r',(717,232),(806,372),110),('collar l',(525,422),(563,589),60),('collar r',(800,384),(909,550),70),('button',(561,435),(606,606),50),('throat',(620,455),(665,600),50),('lapel l',(397,397),(371,582),60),('lapel r',(909,397),(992,557),80),('sh l',(211,358),(70,506),100),('sh r',(1011,339),(1139,499),120),('chest',(659,602),(710,698),40)]
EY=np.array([(*np.multiply(e[1],4),e[3]*4) for e in EX],f32);EA=np.array([(*np.multiply(e[2],4),e[3]*4) for e in EX],f32);NB=12   # the first 12 belong to the head
s=np.linalg.norm(LY[10,:2]-LY[152,:2])/np.linalg.norm(LA[10,:2]-LA[152,:2]);c0=LY[[33,263,1,152],:2].mean(0);c1=LA[[33,263,1,152],:2].mean(0);S0=s
toY=lambda P:np.c_[(P[:,:2]-c1)*s+c0,P[:,2]*s]
KEEP=sorted(set([33,263,1,2,4,5,6,8,9,10,13,14,17,0,152,148,176,149,150,136,172,58,132,93,234,127,162,21,54,103,67,109,377,400,378,379,365,397,288,361,323,454,356,389,251,284,332,297,338,61,291,78,308,37,267,40,270,84,314,91,321,199,200,18,164,98,327,48,278,45,275,195,197,168,193,417,70,63,105,66,107,55,65,52,53,46,300,293,334,296,336,285,295,282,283,276,159,145,386,374,133,362,157,154,384,381,160,144,387,373,50,280,205,425,207,427,187,411,212,432,117,346,101,330,36,266,151,69,299,104,333,214,434,210,430,135,364,57,287,43,273,106,335,182,406]))
KI={k:i for i,k in enumerate(KEEP)}
SY=np.r_[LY[KEEP],EY].astype(f32);SA0=np.r_[LA[KEEP],EA].astype(f32);SA=toY(SA0).astype(f32)   # SA: the turned head, laid on the front head
PIV=np.array([2430,1330,420],f32)    # the head turns round the neck
nh=len(KEEP)+NB
def rot(P,yaw,pitch,roll,dx=0,dy=0):
    cy,sy,cp,sp,cr,sr=np.cos(yaw),np.sin(yaw),np.cos(pitch),np.sin(pitch),np.cos(roll),np.sin(roll);q=P-PIV
    x=q[:,0]*cy-q[:,2]*sy;z=q[:,0]*sy+q[:,2]*cy;y=q[:,1]*cp-z*sp;z=q[:,1]*sp+z*cp;x,y=x*cr-y*sr,x*sr+y*cr;return np.c_[x,y,z]+PIV+[dx,dy,0]
G=lambda n:[KI[i] for i in n if i in KI]
JAW=G([152,148,176,149,150,136,172,377,400,378,379,365,397,199,200,18,17,84,314,91,321,14,135,364,210,430,214,434,43,273,182,406]);JW=np.array([1,1,1,.85,.65,.45,.2,1,1,.85,.65,.45,.2,1,1,1,1,1,1,.9,.9,1,.8,.8,.4,.4,.15,.15,.8,.8,.95,.95],f32)
BI=G([107,55,336,285,66,65,296,295,9,8]);BO=G([70,46,300,276,63,53,293,283]);BM=G([105,52,334,282]);CH=G([50,280,205,425,117,346])
def pose(P,o,t):
    """expression, then the turn of the head, then breath"""
    P=P.copy();up=np.array([np.sin(np.radians(-13)),0],f32)
    j=o.get('jaw',0);P[JAW,1]+=j*JW*.96;P[JAW,0]+=j*JW*.2
    b=o.get('brow',0);P[BI,1]-=13*b;P[BM,1]-=5*b;P[BO,1]+=4*b;q=o.get('knit',0);mid=P[G([9])[0],0];P[BI,0]+=(mid-P[BI,0])*.10*q;P[BI,1]+=6*q
    w=o.get('wide',0);a,bb=KI[61],KI[291];P[a,0]-=10*w;P[bb,0]+=10*w;a,bb=KI[57],KI[287];P[a,0]-=6*w;P[bb,0]+=6*w;m=o.get('sad',0);P[KI[61],1]+=6*m;P[KI[291],1]+=6*m
    h=rot(P[:nh],o.get('yaw',0),o.get('pitch',0),o.get('roll',0),o.get('hx',0),o.get('hy',0));R=P.copy();R[:nh]=h
    br=o.get('chest',0)                                   # shoulders rise and fall
    for n,k in(('sh l',1),('sh r',1),('lapel l',.8),('lapel r',.8),('collar l',.55),('collar r',.55),('button',.45),('throat',.4),('chest',.5),('neck l',.35),('neck r',.35)): i=len(KEEP)+[e[0] for e in EX].index(n);R[i,1]-=br*k
    sw=o.get('swallow',0);R[len(KEEP)+[e[0] for e in EX].index('throat'),1]-=10*sw
    return R
USE=np.array([i for i in range(len(KEEP)+len(EX)) if i<len(KEEP) or EX[i-len(KEEP)][0] not in('ear l','neck l','hair l2','button','bang')])
def tps(dst,src,gx,gy,reg=2.0):
    """smooth map from the picture on the screen back to the painted picture"""
    if len(dst)==len(KEEP)+len(EX): dst,src=dst[USE],src[USE]
    c=dst[:,:2]/1000;n=len(c);d=((c[:,None]-c[None])**2).sum(-1);K=np.where(d>0,d*np.log(d+1e-12),0)+np.eye(n)*reg*1e-4;P=np.c_[np.ones(n),c];A=np.zeros((n+3,n+3));A[:n,:n]=K;A[:n,n:]=P;A[n:,:n]=P.T;w=np.linalg.solve(A,np.r_[src[:,:2],np.zeros((3,2))])
    X=np.c_[gx.ravel(),gy.ravel()]/1000;d=((X[:,None]-c[None])**2).sum(-1);U=np.where(d>0,d*np.log(d+1e-12),0);return (U@w[:n]+np.c_[np.ones(len(X)),X]@w[n:]).reshape(gx.shape+(2,)).astype(f32)
# ---------- eyes, painted new for every picture, in the painted picture itself
def curve(P,x): P=np.array(P,f32);return np.interp(x,P[:,0],P[:,1]).astype(f32)
def smc(P,x):
    y=curve(P,x);k=cv2.getGaussianKernel(21,5).ravel();return np.convolve(np.pad(y,10,'edge'),k,'valid').astype(f32)
class Eye:
    def __init__(s,img,box,up,lo,iris,r,shut=None,shutline=None,crease=34):
        x0,y0,x1,y1=box;s.box=box;s.o=img[y0:y1,x0:x1].astype(f32);h,w=s.o.shape[:2];x=np.arange(x0,x1);s.xx,s.yy=np.meshgrid(x.astype(f32),np.arange(y0,y1,dtype=f32));s.U,s.L=smc(up,x),smc(lo,x);s.iris,s.r,s.cr=iris,r,crease;s.x=x
        s.a,s.b=up[0][0],up[-1][0];s.in_=np.clip((x-s.a)/6,0,1)*np.clip((s.b-x)/6,0,1);s.inl=np.clip((x-s.a+14)/34,0,1)*np.clip((s.b+14-x)/34,0,1)
        d=np.hypot(s.xx-iris[0],s.yy-iris[1]);inside=(s.yy>s.U+3)&(s.yy<s.L-3)&(s.xx>s.a+4)&(s.xx<s.b-4);white=inside&(d>r+7);g=s.o.mean(-1);ok=white&(g>np.percentile(g[white],35));col=np.median(s.o[ok],0)
        s.white=s.o.copy();q=np.clip((r+9-d)/6,0,1)[...,None];sh=(.78+.22*np.clip((s.yy-s.U)/26,0,1))[...,None];s.white=s.white*(1-q)+col*sh*q
        v=np.clip((s.yy-s.U)/2.5,0,1)*np.clip((s.L+1-s.yy)/2.5,0,1);s.sp=s.o.copy();low=np.median(s.o[inside&(d<r*.8)],0)*.62;s.sp=s.sp*v[...,None]+low*(1-v[...,None]);s.sa=np.clip((r+1.5-d)/3,0,1)
        s.shut=None if shut is None else shut[y0:y1,x0:x1].astype(f32);s.C=smc(shutline,x) if shutline else s.L-2
    def draw(s,p,dx,dy):
        """p: 0 open … 1 shut (below 0: wider)"""
        X,Y=s.xx,s.yy;M=np.float32([[1,0,dx],[0,1,dy]]);sp=cv2.warpAffine(s.sp,M,s.sa.shape[::-1],borderMode=cv2.BORDER_REPLICATE);sa=cv2.warpAffine(s.sa,M,s.sa.shape[::-1])[...,None]
        ball=s.white*(1-sa)+sp*sa;p1=np.clip(p,0,1);lid=s.U+(s.C-s.U)*p1;ball=ball*(.62+.38*np.clip((Y-lid)/20,0,1))[...,None]
        op=np.clip((Y-s.U)/2,0,1)*np.clip((s.L-Y)/2,0,1)*s.in_;out=s.o*(1-op[...,None])+ball*op[...,None]
        if p1>.02:
            K=s.U-s.cr;end=lid
            # the skin of the lid comes down: stretched from the crease to the new edge
            if s.shut is not None: src=K+(Y-K)/np.maximum(end-K,1)*(s.C-K);skin=cv2.remap(s.shut,(X-s.box[0]).astype(f32),(src-s.box[1]).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            else: skin=np.float32([58,80,118])*(.9+.16*np.clip((Y-K)/np.maximum(end-K,1),0,1))[...,None]
            a=np.clip((Y-K)/8,0,1)*np.clip((end-Y+1)/2,0,1)*s.inl*np.clip(p1*5,0,1);out=out*(1-a[...,None])+skin*a[...,None]
            # its black edge with it
            line=cv2.remap(s.o,(X-s.box[0]).astype(f32),(Y-(end-s.U)-s.box[1]).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);th=lp(15,9,p1);b=np.clip((Y-(end-th))/3,0,1)*np.clip((end+2-Y)/2,0,1)*s.inl*np.clip(p1*6,0,1);dark=np.minimum(line,np.float32([24,22,26]));out=out*(1-b[...,None])+dark*b[...,None]
            if s.shut is not None:
                q=float(sm((p1-.72)/.2));out=out*(1-q)+s.shut*q if q>0 else out
        return np.clip(out,0,255).astype(np.uint8)
EYr=Eye(Yc,(1900,470,2230,690),[(1966,606),(1985,592),(2003,578),(2020,564),(2040,554),(2065,548),(2092,547),(2118,556),(2145,565),(2172,570)],[(1966,606),(1990,613),(2012,614),(2040,609),(2070,600),(2090,592),(2112,583),(2145,576),(2172,570)],(2055,565),44,Cc,[(1900,626),(1955,623),(1990,621),(2030,617),(2060,610),(2090,599),(2120,585),(2145,573),(2170,569),(2230,566)])
EYl=Eye(Yc,(2350,390,2690,590),[(2398,521),(2420,500),(2440,484),(2456,472),(2480,464),(2505,459),(2535,456),(2560,455),(2578,458),(2600,464)],[(2398,521),(2430,512),(2462,507),(2490,504),(2515,500),(2540,494),(2562,487),(2582,477),(2600,464)],(2516,460),45,Cc,[(2350,540),(2398,523),(2430,514),(2460,514),(2500,517),(2530,514),(2560,505),(2590,490),(2620,476),(2690,468)])
EAr=Eye(Ac,(1860,630,2210,840),[(1916,734),(1932,715),(1955,706),(1985,704),(2015,706),(2040,712),(2065,724),(2100,744),(2136,763)],[(1916,734),(1925,770),(1950,779),(1985,779),(2020,774),(2055,768),(2095,764),(2136,763)],(1951,730),50)
EAl=Eye(Ac,(2400,640,2800,850),[(2440,770),(2470,748),(2492,728),(2510,714),(2545,711),(2590,714),(2630,722),(2670,735),(2704,753),(2722,758)],[(2440,770),(2480,766),(2515,770),(2550,780),(2590,783),(2640,781),(2680,772),(2722,758)],(2550,738),52)
def paste(img,e,p,dx,dy): x0,y0,x1,y1=e.box;img[y0:y1,x0:x1]=e.draw(p,dx,dy)
# ---------- mouth
MU=np.float32([(2193,1052),(2250,1030),(2290,1014),(2340,1004),(2380,998),(2420,985),(2460,972),(2500,966),(2573,963)]);ML=np.float32([(2193,1058),(2250,1045),(2300,1037),(2340,1033),(2378,1027),(2412,1017),(2452,1004),(2500,987),(2573,967)])
TEETH=np.zeros(Yc.shape[:2],f32);cv2.fillPoly(TEETH,[np.int32([(2272,1018),(2310,1010),(2380,1001),(2425,988),(2470,976),(2494,972),(2496,984),(2462,998),(2425,1008),(2385,1020),(2330,1030),(2286,1034)])],1);TEETH=cv2.GaussianBlur(TEETH,(0,0),1.5)
# ---------- the place behind him, without him
def plate():
    k=.25;im=cv2.resize(cv2.imread('yes_4x.png'),None,fx=k,fy=k,interpolation=cv2.INTER_AREA);m=(cv2.resize(cv2.dilate((Ym>.04).astype(np.uint8),np.ones((9,9),np.uint8),iterations=20),(im.shape[1],im.shape[0]),interpolation=cv2.INTER_NEAREST)>0)
    m[330:,:]|=np.arange(im.shape[1])[None]<20;o=im.astype(f32);H,W=m.shape
    for y in range(H):
        r=np.where(m[y])[0]
        if len(r)==0: continue
        a,b=r[0],r[-1];n=b-a+1;L=o[y,max(0,a-14):max(1,a-1)].mean(0) if a>20 else o[y,min(W-1,b+4)];Rr=o[y,b+1:min(W-1,b+14)].mean(0) if b<W-20 else L;g=np.linspace(0,1,n)[:,None]
        # texture: what stands right of him, mirrored
        s=np.clip(b+1+(np.arange(n)[::-1]%max(1,min(260,W-b-2))),0,W-1);tex=o[y,s]-cv2.blur(o[y][None],(61,1))[0][s] if b<W-40 else 0;o[y,a:b+1]=L*(1-g)+Rr*g+tex*(.0 if 180<y<222 else .7)
    return np.clip(o,0,255).astype(np.uint8)
