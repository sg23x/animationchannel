import os,sys;os.chdir('/tmp/rig');sys.path.insert(0,'/tmp/rig')
from puppet import *
W,H=1920,804;NG=(97,41)
PL=cv2.GaussianBlur(plate(),(0,0),1.6);PW=PL.shape[1]
GX,GY=np.meshgrid(np.arange(W,dtype=f32),np.arange(H,dtype=f32));SG=np.meshgrid(np.linspace(0,W-1,NG[0]),np.linspace(0,H-1,NG[1]))
noise=np.random.RandomState(3);GR=noise.normal(0,2.6,(5,H,W,1)).astype(f32);VG=(1-.30*(((GX-W*.52)/(W*.55))**2*.6+((GY-H*.45)/(H*.62))**2*.45).clip(0,1))[...,None].astype(f32)
hashf=lambda i,j=0:(np.sin(i*127.1+j*311.7)*43758.5453)%1
TURN=[(0,0),(2.28,0),(3.05,1)]
def acting(t):
    """what he does. Numbers, not pictures."""
    o={}
    o['turn']=key(t,TURN)                    # 0 = looks away, 1 = looks at you
    o['yaw']=key(t,[(0,0),(1.05,0),(1.35,.05),(2.2,.02),(3.05,0),(3.35,-.035),(4.0,0),(4.75,-.01),(4.98,.03),(5.6,.01),(6.6,-.02),(8.2,.03)])
    o['pitch']=key(t,[(0,-.02),(1.1,-.02),(1.4,.03),(1.95,.0),(2.35,.05),(2.9,-.02),(3.35,.03),(3.75,.09),(4.35,.0),(4.78,-.035),(4.95,.075),(5.5,.045),(6.15,.05),(6.75,-.03),(7.45,.11),(8.2,.09)])
    o['roll']=key(t,[(0,0),(1.4,-.02),(2.3,0),(3.05,0),(4.4,.015),(4.95,-.02),(6.2,-.005),(7.4,.03),(8.2,.03)])+.004*np.sin(t*1.3)
    o['hy']=4*np.sin(t*1.7)+key(t,[(0,0),(6.1,0),(6.75,-16),(7.5,22),(8.2,18)]);o['hx']=5*np.sin(t*.9)
    o['chest']=9*np.sin(t*1.75)+key(t,[(0,0),(4.2,0),(4.7,16),(5.2,4),(6.1,2),(6.75,44),(7.55,-22),(8.2,-14)])
    o['brow']=key(t,[(0,-.1),(1.0,0),(1.3,.9),(2.2,.3),(3.0,.2),(4.2,.3),(4.9,1.1),(6.0,.7),(6.7,1.0),(7.5,.35),(8.2,.4)])
    o['knit']=key(t,[(0,.0),(1.1,.1),(1.35,1.2),(2.2,.6),(3.1,0),(4.6,.3),(4.95,1.3),(5.8,.8),(6.7,1.3),(7.5,.1),(8.2,.1)])
    o['jaw']=key(t,[(2.4,-25),(2.9,-25),(3.4,-24),(4.35,-25),(4.62,-12),(4.80,30),(4.90,42),(5.05,12),(5.22,-4),(5.5,-16),(6.0,-22),(6.6,-4),(7.0,4),(7.55,-14),(8.2,-23)])if t>2.4 else key(t,[(0,0),(1.25,3),(1.6,0)])
    o['wide']=key(t,[(0,0),(4.55,0),(4.7,-.9),(4.86,.5),(5.05,1.3),(5.35,.3),(8,0)]);o['sad']=key(t,[(0,0),(3.0,0),(5.3,.4),(5.9,1.1),(7.0,.6),(8.2,.5)])
    o['swallow']=sum(max(0,np.sin((t-a)/.5*np.pi)) if a<t<a+.5 else 0 for a in(1.72,5.62))
    gx=key(t,[(0,0),(1.02,0),(1.12,9),(1.62,9),(1.72,0)])+1.2*np.sin(t*7.3)*(np.sin(t*2.1)>.3)
    if t>2.5: gx=key(t,[(2.5,0),(3.42,0),(3.5,-3),(4.22,-3),(4.32,0),(5.3,0),(5.38,-9),(5.86,-9),(5.95,0),(7.5,0),(8.2,2)])
    gy=key(t,[(0,0),(3.42,0),(3.52,15),(4.2,15),(4.32,0),(7.4,6),(7.62,2),(8.2,0)]);o['gx'],o['gy']=gx,gy
    lid=.03+.02*np.sin(t*1.1)
    for a,b,h in((.42,.10,.03),(1.84,.12,.05),(2.50,.13,.10),(3.98,.1,.03),(5.42,.11,.05),(6.02,.10,.0)):
        u=t-a
        if 0<u<2*b+h: lid=max(lid,float(sm(u/b)) if u<b else 1 if u<b+h else 1-float(sm((u-b-h)/b)))
    if 3.4<t<4.3: lid=max(lid,.34*float(sm((t-3.42)/.12))*(1-float(sm((t-4.18)/.12))))
    if t>6.5: lid=max(lid,float(sm((t-6.62)/.3))*(1-float(sm((t-7.36)/.34))),.16*float(sm((t-7.3)/.2)))
    o['lid']=lid;return o
def cam(t):
    u=float(sm(t/8.6));w=lp(3520,2760,u);return lp(2430,2400,u)+7*np.sin(t*.83)+4*np.sin(t*1.9),lp(815,790,u)+6*np.sin(t*1.07)+3*np.sin(t*2.3),w
def world(c): k=c[2]/W;return c[0]+(SG[0]-W/2)*k,c[1]+(SG[1]-H/2)*k,k
def back(t,c):
    k=c[2]/W;cx=2560+(c[0]-2560)*.55;cy=1000+(c[1]-1000)*.72;kk=lp(3520,c[2],.55)/W*.98
    X=(cx+(GX-W/2)*kk)/4;Y=(cy+(GY-H/2)*kk)/4;sea=np.clip((Y-203)/20,0,1)*np.clip((378-Y)/20,0,1);dep=1+np.clip((Y-203)/60,0,3)
    X=X+sea*dep*(.9*np.sin(Y*.9/dep+t*2.6)+.5*np.sin(Y*.37+X*.06-t*1.7));Y=Y+sea*dep*.55*np.sin(X*.11/dep+t*2.1+Y*.2);sky=np.clip((190-Y)/30,0,1);X=X-sky*t*.9
    o=cv2.remap(PL,X.astype(f32),Y.astype(f32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).astype(f32)
    g=np.zeros((H,W),f32)                                    # sparks on the water, more of them under the sun
    for i in range(170):
        y=205+150*hashf(i,2)**1.7;d=(y-200)/60;x=(60+(hashf(i,1)-.5)*(60+150*d) if i<95 else 1280*hashf(i,3));a=max(0,np.sin(t*(2.2+3*hashf(i,4))+i*2.4))**4
        if a<.08: continue
        sx=(x*4-cx)/kk+W/2;sy=(y*4-cy)/kk+H/2
        if -20<sx<W+20 and 0<sy<H: cv2.ellipse(g,(int(sx),int(sy)),(int((3+10*a)*(1+d*.7)),max(1,int(1+d))),0,0,360,float(a*(1 if i<95 else .45)),-1,cv2.LINE_AA)
    g=cv2.GaussianBlur(g,(0,0),1.8)[...,None];o=o*(1-g*.8)+np.float32([150,214,255])*g*.8
    return o
YH,YW=Yc.shape[:2]
RG=[2.]
def layer(img,mat,D,S,c,t,wind):
    x,y,k=world(c);m=tps(D,S,x,y,reg=RG[0]);mx=cv2.resize(m,(W,H),interpolation=cv2.INTER_CUBIC)
    wx,wy=c[0]+(GX-W/2)*k,c[1]+(GY-H/2)*k;hx,hy=D[KI[10],0],D[KI[10],1]
    r=np.hypot((wx-hx)/1.0,(wy-hy-120)/1.0);a=np.clip((r-330)/330,0,1)*np.clip((hy+420-wy)/260,0,1)+.35*np.clip((hy+150-wy)/120,0,1)*np.clip(1-np.abs(wx-hx)/420,0,1)   # hair moves, the face does not
    fx=a*wind*(9*np.sin(t*3.1+wy*.012+wx*.004)+5*np.sin(t*5.7+wy*.027-wx*.011));fy=a*wind*(3.5*np.sin(t*2.6+wx*.013)+2*np.sin(t*6.1+wx*.03))
    tr=np.exp(-(((wx-3230)/190)**2+((wy-1600)/170)**2));fx+=tr*9*np.sin(t*7.3+wy*.02);fy+=tr*6*np.sin(t*5.1+wx*.02)   # the torn collar
    mx=mx+np.dstack([fx,fy]).astype(f32);rgb=cv2.remap(img,mx[...,0],mx[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(f32);al=cv2.remap(mat,mx[...,0],mx[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    return rgb,al[...,None],mx
YmF,AmF=Ym.astype(f32),Am.astype(f32)
def scr(P,c): k=c[2]/W;return np.c_[(P[:,0]-c[0])/k+W/2,(P[:,1]-c[1])/k+H/2]
def strands(o,D,c,t,wind):
    """loose hair, drawn line by line"""
    T=D[KI[10],:2];ax=D[KI[10],:2]-D[KI[152],:2];ax/=np.linalg.norm(ax);sd=np.array([-ax[1],ax[0]]);R=[(-330,150,-300,-60,9),(-390,40,-330,40,11),(-300,230,-240,-150,8),(-420,-60,-230,120,8),(330,170,250,-60,9),(400,30,280,60,10),(380,-110,200,150,8),(300,250,230,-170,8),(-60,60,-90,310,10),(30,70,-40,280,8),(130,40,60,250,8),(-190,40,-110,260,8)]
    for i,(x,y,dx,dy,w) in enumerate(R):
        a=T+sd*x+ax*y;b=a+sd*dx*.62+ax*(-dy)*.62;P=[]
        for j in range(15):
            u=j/14;g=wind*u**1.6*(30*np.sin(t*2.9-u*2.2+i*1.7)+16*np.sin(t*5.3-u*3+i))
            p=a+(b-a)*u+ax*(1-(2*u-1)**2)*(34+14*hashf(i))*(1 if dy<200 else .2)+sd*g*.75+ax*g*.35;P.append(p)
        P=scr(np.array(P),c);n=np.gradient(P,axis=0);n=np.c_[-n[:,1],n[:,0]]/np.maximum(np.linalg.norm(n,axis=1),1e-6)[:,None];u=np.linspace(0,1,15);k=W/c[2]
        for wd,col in((w+5,(17,14,20)),(w,(40,52,88) if x<0 else (26,32,54))):
            h=(wd*k*(1-u**2.2)*np.minimum(1,u*5+.35))[:,None]/2*1.5;Q=np.r_[P+n*h,(P-n*h)[::-1]];cv2.fillPoly(o,[np.int32(Q*16)],col,cv2.LINE_AA,4)
        if x<0: h=(w*.3*k*(1-u**2))[:,None];Q=np.r_[P-n*h*.2,(P-n*h*1.5)[::-1]];cv2.fillPoly(o,[np.int32(Q*16)],(70,128,206),cv2.LINE_AA,4)
    return o
def person(t,c,o):
    s=float(o['turn']);base=SA*(1-s)+SY*s;RG[0]=2+90*max(0,1-abs(2*s-1))**1.5;base[:nh]=rot(base[:nh],-.16*np.sin(s*np.pi)*.5,.05*np.sin(s*np.pi),0) if 0<s<1 else base[:nh];D=pose(base,o,t);wind=.8+.35*np.sin(t*.8)+(.5*np.sin(s*np.pi))
    mix=1. if s>=.46 else 0.;res=None
    if mix<1:
        x0,y0,x1,y1=EAr.box;k1=[Ac[e.box[1]:e.box[3],e.box[0]:e.box[2]].copy() for e in(EAr,EAl)];paste(Ac,EAr,o['lid'],o['gx']*.7,o['gy']*.5);paste(Ac,EAl,o['lid'],o['gx'],o['gy']*.5);a,am,_=layer(Ac,AmF,D,SA0,c,t,wind)
        for e,k in zip((EAr,EAl),k1): Ac[e.box[1]:e.box[3],e.box[0]:e.box[2]]=k
        res=(a,am)
    if mix>0:
        k1=[Yc[e.box[1]:e.box[3],e.box[0]:e.box[2]].copy() for e in(EYr,EYl)];paste(Yc,EYr,o['lid'],o['gx'],o['gy']);paste(Yc,EYl,o['lid'],o['gx'],o['gy']);y,ym,_=layer(Yc,YmF,D,SY,c,t,wind)
        for e,k in zip((EYr,EYl),k1): Yc[e.box[1]:e.box[3],e.box[0]:e.box[2]]=k
        # the mouth: lips from the puppet, behind them the dark and the teeth, which do not stretch
        q=dict(o);q['jaw']=0;Dr=pose(base,q,t);fw=lambda P,d:tps(SY,d,P[:,0][None].astype(float),P[:,1][None].astype(float))[0]
        U,L=scr(fw(MU,D),c),scr(fw(ML,D),c);gap=float((L-U)[4,1])*c[2]/W
        def fine(P): x=np.linspace(P[0,0],P[-1,0],60);yy=np.interp(x,P[:,0],P[:,1]);yy[1:-1]=(yy[:-2]+2*yy[1:-1]+yy[2:])/4;return np.c_[x,yy]
        U,L=fine(U),fine(L);ww=np.clip(np.minimum(np.arange(60),59-np.arange(60))/11,0,1)**.8;L[:,1]=U[:,1]+np.maximum(L[:,1]-U[:,1],2.2)*ww+.4;PLG=np.zeros((H,W),f32);cv2.fillPoly(PLG,[np.int32(np.r_[U-[0,1.5],(L+[0,1.0])[::-1]]*16)],1.0,cv2.LINE_AA,4)
        gx,gy,k=world(c);mr=cv2.resize(tps(Dr,SY,gx,gy),(W,H),interpolation=cv2.INTER_CUBIC);te=cv2.remap(TEETH,mr[...,0],mr[...,1],cv2.INTER_LINEAR)*np.clip((gap-13)/12,0,1);tc=cv2.remap(Yc,mr[...,0],mr[...,1],cv2.INTER_LINEAR).astype(f32)
        ins=np.ones((H,W,3),f32)*np.float32([20,15,24])
        if gap>44: M=L[18:43].mean(0);tg=np.zeros((H,W),f32);cv2.ellipse(tg,(int(M[0]),int(M[1]+4)),(int(92*W/c[2]),int((gap-34)*.62*W/c[2])),-13,0,360,1.0,-1,cv2.LINE_AA);tg=cv2.GaussianBlur(tg,(0,0),1.2)[...,None]*.8;ins=ins*(1-tg)+np.float32([48,46,98])*tg
        ins=ins*(1-te[...,None])+tc*te[...,None]
        if gap>0: y=y*(1-PLG[...,None])+ins*PLG[...,None]
        res=(y,ym) if res is None else (res[0]*(1-mix)+y*mix,res[1]*(1-mix)+ym*mix)
    v=abs(key(t+.02,TURN)-key(t-.02,TURN))/.04                # speed of the turn: motion blur, as a camera would see it
    n=int(v*8)
    if n>3: k=np.ones((1,n|1),f32)/(n|1);P=cv2.filter2D(np.dstack([res[0]*res[1],res[1]]),-1,k);res=(P[...,:3]/np.maximum(P[...,3:],1e-3),P[...,3:])
    return res[0],res[1],D,wind
def frame(t):
    c=cam(t);o=acting(t);b=back(t,c);p,a,D,wind=person(t,c,o)
    halo=cv2.GaussianBlur(a,(0,0),14)[...,None]*(1-a);b=b*(1-.16*halo);im=b*(1-a)+p*a;im=np.clip(im,0,255).astype(np.uint8);im=im.astype(f32)
    # the low sun breathes over the lens
    fl=np.exp(-(((GX+120)/760)**2+((GY-330)/420)**2))[...,None]*(.13+.03*np.sin(t*1.4));im=im+(255-im)*fl*np.float32([.30,.62,1.0]);im=im*VG+GR[int(t*12)%5]
    return np.clip(im,0,255).astype(np.uint8)
if __name__=='__main__':
    import time;V=[];t0=time.time()
    for x in sys.argv[2:]: V.append(cv2.resize(frame(float(x)),(960,402),interpolation=cv2.INTER_AREA))
    print((time.time()-t0)/len(V),'s a picture')
    while len(V)%2: V.append(V[-1]*0)
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(V[i:i+2]) for i in range(0,len(V),2)]))
