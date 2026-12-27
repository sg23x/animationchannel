"""the puppet strings: every point of skin and hair is moved by formulas. Nothing slides, everything turns round a joint"""
import numpy as np
from daniel import EYE,ER,W0,lids
sm=lambda x:(lambda x:x*x*(3-2*x))(np.clip(x,0,1));F=np.float32
def rv(p,r):                                                          # turn points round axis r (one for all, or one for each)
    r=np.asarray(r,F);a=np.linalg.norm(r,axis=-1,keepdims=True);k=r/np.maximum(a,1e-8);c,s=np.cos(a),np.sin(a);return p*c+np.cross(np.broadcast_to(k,p.shape),p)*s+k*(np.sum(k*p,-1,keepdims=True))*(1-c)
SLIT=lambda x:-6.52-.004*x**2-.035*np.exp(-(x/.6)**2)+.012*np.abs(x)
class Skin:
    """weights are made once, for any cloud of points (skin, lashes, brows, stubble, hair)"""
    def __init__(s,p,kind='skin',up=None):
        s.p=p.astype(F).reshape(-1,3);x,y,z=s.p.T;s.lid=[]
        for sg in(1,-1):
            X,Y,Z=(x-sg*EYE[0])*sg,y-EYE[1],z-EYE[2];r=np.sqrt(Y*Y+Z*Z);ph=np.arctan2(Z,-Y);zu,zl=lids(X);ru=np.sqrt(np.maximum(ER**2-np.minimum(X,W0)**2,.3));pu,pl=np.arcsin(np.clip(zu/ru,-1,1)),np.arcsin(np.clip(zl/ru,-1,1));near=sm((W0+.75-np.abs(X))/.75)*(Y<.3)*sm((ER+1.15-r)/.7);mid=(pu+pl)/2
            if kind=='lash': wu=np.full(len(x),1. if up else 0.)*(np.abs(X)<3);wl=np.full(len(x),0. if up else 1.)*(np.abs(X)<3)
            else: wu=near*np.where(ph>mid,sm(1-(ph-pu)/.62),0);wl=near*np.where(ph<=mid,sm(1-(pl-ph)/.6),0)
            if kind=='brow': wu=wl=wu*0
            i=np.where((wu>.001)|(wl>.001))[0];s.lid.append((sg,i,wu[i].astype(F),wl[i].astype(F),(pu-pl)[i].astype(F)))
        ax=np.abs(x);front=sm((-y-3.6)/2.2);step=np.where(z<SLIT(x),1.,0.);soft=sm((-4.9-z)/3.6);c=np.sqrt(np.clip(1-(ax/2.75)**2,0,1))**1.4*front;w=soft*(1-c)+step*c;w=w*sm((3.2-y)/4.5)*sm((z+15.5)/3.2-np.maximum(y+3.5,0)*.22);s.jaw=w.astype(F)
        if kind=='hair': s.jaw=s.jaw*0
        s.up=(sm((z+7.2)/.6)*(1-w)).astype(F);g=lambda cx,cz,rx,rz:np.exp(-((ax-cx)/rx)**2-((z-cz)/rz)**2)*(y<-2.5)
        s.bi,s.bo,s.bm=g(1.5,1.9,1.5,1.7).astype(F),g(4.6,1.9,1.9,1.7).astype(F),(np.exp(-((ax-1.2)/1.2)**2-((z-1.6)/1.4)**2)*(y<-2.5)).astype(F)
        s.co=(np.exp(-((ax-2.5)/1.25)**2-((z+6.4)/1.3)**2)*(y<-4)).astype(F);s.lp=(np.exp(-(x/2.6)**2-((z+6.5)/1.15)**2)*(y<-5.2)).astype(F);s.ch=(np.exp(-((ax-4)/1.7)**2-((z+3.2)/1.7)**2)*(y<-2)).astype(F);s.sg=(np.sign(x)*sm(ax/.9)).astype(F)
        q=z-.55*np.minimum(y-2,0);s.hd=sm((q+18.5)/11.5).astype(F)[:,None]
    def pose(s,k,lag=None,tip=None):
        """k: blink, squint, wide, gx, gy, jaw, corner, pucker, bin, bout, frown, head(3)"""
        g=k.get;p=s.p.copy()
        for sg,i,wu,wl,gap in s.lid:
            q=p[i]-F([0,EYE[1],EYE[2]]);b=np.clip(g('blink',0),0,1);gy=g('gy',0);d=-wu*(gap*.93*b-g('wide',0)*.16*(1-b)+g('squint',0)*.16*(1-b)-gy*.75*(1-b))+wl*(gap*.06*b+g('squint',0)*.13+gy*.30*(1-b));c,n=np.cos(d),np.sin(d);Y,Z=-q[:,1],q[:,2];p[i,1]=EYE[1]-(Y*c-Z*n);p[i,2]=EYE[2]+(Y*n+Z*c)
        z=s.bi*(g('bin',0)*.85-g('frown',0)*.42)+s.bo*(g('bout',0)*.75-g('frown',0)*.12);p[:,2]+=z;p[:,1]+=.10*np.abs(z);p[:,0]-=s.sg*s.bm*g('frown',0)*.34
        co=g('corner',0);p[:,0]+=s.sg*s.co*co*.42;p[:,2]+=s.co*(co*.22);p[:,1]+=s.co*np.abs(co)*.20;p[:,2]+=s.ch*max(co,0)*.25+s.ch*g('squint',0)*.18
        sm_=g('smile',0)
        if sm_:
            ax=np.abs(s.p[:,0]);w_=np.exp(-((s.p[:,2]+6.6)/1.5)**2)*sm((3.9-ax)/1.6)*(s.p[:,1]<-3.5);cv=np.clip(ax/2.7,0,1.25)**2;p[:,2]+=sm_*w_*(1.02*cv-.12);p[:,0]+=s.sg*sm_*w_*cv*.62;p[:,1]+=sm_*w_*(.42*cv-.10);p[:,2]+=s.ch*sm_*.50;p[:,1]-=s.ch*sm_*.30
        pu=g('pucker',0);p[:,0]-=p[:,0]*s.lp*pu*.34;p[:,1]-=s.lp*pu*.45;p[:,2]+=s.lp*s.up*g('lift',0)*.28
        j=g('jaw',0)-.075
        if j: c=F([0,2.0,-2.2]);a=s.jaw*j*.30;q=p-c;cs,sn=np.cos(a),np.sin(a);p[:,1]=c[1]+q[:,1]*cs-q[:,2]*sn;p[:,2]=c[2]+q[:,1]*sn+q[:,2]*cs
        return s.head(p,k,lag,tip)
    def head(s,p,k,lag=None,tip=None):
        P=F([0,2.2,-11.5]);r=F(k.get('head',(0,0,0)))
        if lag is None: R=r*s.hd
        else: R=r+(F(lag)-r)*tip
        P2=F([0,2.6,-18]);p=rv(p-P,R*.72 if lag is None else R*.72)+P;return rv(p-P2,(R if lag is None else R)*.28)+P2
def jawturn(j): return j*.30
