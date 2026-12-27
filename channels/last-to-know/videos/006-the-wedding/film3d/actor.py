"""Daniel, ready to act"""
from view import *;import rig as RG,body,world as W
from daniel import EYE,ER
F=np.float32
def teeth(up=True):
    from sdf import G,ell,mesh,U
    g=G((-3,-8,-1.3),(3,-2,1.3),.09);d=None
    for i in range(6):
        for sg in(1,-1):
            a=(i+.5)*.27;w=[.40,.34,.36,.33,.36,.40][i];c=(sg*2.35*np.sin(a),-4.6-2.35*np.cos(a),(0 if up else 0)+[0,.05,-.03,.06,.1,.12][i]*(1 if up else -1));import sdf;q=ell(g,(c[0],c[1],c[2]+(.45 if up else -.45)),(w*1.13,.34,1.15 if up else 1.0),sdf.rot('z',-sg*a));q=U(q,q*0+9,.1) if 0 else -U(-q,(g.z+.52) if up else (.46-g.z),.22);d=q if d is None else U(d,q,.10)
    gum=None;v,f=mesh(g,d);v[:,2]+=(-6.06 if up else -7.12);return v,f
class Daniel:
    def __init__(s,cl='cloth.npz'):
        C=np.load(cl);s.o={};s.k={};sk=skin();o=add('head',H['v'],H['f'],sk);tint(o,H);s.reg('head',o,RG.Skin(H['v']))
        s.eyes=E.eyes();m=HH.hair_mat();P,_=HH.comb(H);k=P.shape[1];h=HH.curves('hair',P,.021,.006,m);s.reg('hair',h,RG.Skin(P,'hair'));s.tip=(np.tile(np.linspace(0,1,k)**1.4,len(P)).astype(F)[:,None],P)
        d=HH.hair_mat(.80,.4,.42,.15)
        for sg in(1,-1):
            for n,p,r0,r1,kd,u in(('brow',HH.brows(H,sg),.015,.004,'brow',None),('lu',HH.lashes(sg),.017,.004,'lash',True),('ll',HH.lashes(sg,False,50),.010,.003,'lash',False)): s.reg(n+str(sg),HH.curves(n,p,r0,r1,d),RG.Skin(p,kd,u))
        st=HH.stubble(H);s.reg('stub',HH.curves('stub',st,.0075,.004,d),RG.Skin(st))
        T=mat('teeth',(.80,.75,.66),.22,Subsurface_Weight=.15,Subsurface_Scale=.3,Coat_Weight=.5)
        for n,u in(('tu',True),('tl',False)): v,f=teeth(u);q=RG.Skin(v);q.jaw[:]=0. if u else 1.;q.hd[:]=1;q.lid=[];[setattr(q,a,getattr(q,a)*0) for a in('bi','bo','bm','co','lp','ch','up')];s.reg(n,add(n,v,f,T),q)
        from eyes import ball;v,f=ball(24,18,1.);v=v*F([.60,1.0,.60])+F([0,-7.75,-2.95]);q=RG.Skin(v);q.hd[:]=1;q.jaw*=0;q.lid=[];[setattr(q,a,getattr(q,a)*0) for a in('bi','bo','bm','co','lp','ch','up')];pg=add('plug',v,f,sk);tint(pg,dict(v=v,lip=np.ones(len(v))));s.reg('plug',pg,q)
        from sdf import G,ell,mesh;g=G((-2.2,-7,-8.6),(2.2,-1,-6.2),.12);v,f=mesh(g,ell(g,(0,-4.4,-7.5),(1.65,2.1,.62)));q=RG.Skin(v);q.jaw[:]=.95;q.hd[:]=1;q.lid=[];[setattr(q,a,getattr(q,a)*0) for a in('bi','bo','bm','co','lp','ch','up')];s.reg('tongue',add('tongue',v,f,mat('tongue',(.45,.12,.11),.35,Subsurface_Weight=.2,Subsurface_Scale=.4)),q)
        s.cl=body.dress({k:(C[k+'v'],C[k+'f']) for k in('shirt','jacket','lapel')});s.cv=[]
        for o in s.cl: v=np.empty(len(o.data.vertices)*3,F);o.data.vertices.foreach_get('co',v);v=v.reshape(-1,3);v[:,2]+=1.2;s.cv.append((v,RG.sm((v[:,2]+50)/22)*RG.sm((26-np.abs(v[:,0]))/8)))
        s.ev=None
        c=H['v'];s.sh=(RG.sm((-13-c[:,2])/6)).astype(F)
    def reg(s,n,o,k): s.o[n]=(o,k)
    def pts(s,k,lag=None,t=0.,wind=.0):
        """where every point is at this moment, whole body included"""
        O={};hd=np.asarray(k.get('head',(0,0,0)),F);lag=hd if lag is None else np.asarray(lag,F);br=k.get('breath',0.);P=F([0,3,-90]);ln=F(k.get('lean',(0,0,0)));ps=F(k.get('pos',(0,0,0)));wr=lambda p:RG.rv(p-P,ln)+P+ps
        for n,(o,q) in s.o.items():
            if n=='hair':
                p=q.p.copy();u=s.tip[0]
                if wind: ph=p[:,0]*.5+p[:,2]*.35;p+=u*np.stack([np.sin(t*5.1+ph)*.5+np.sin(t*8.3+ph*2.1)*.25-.45,np.sin(t*4.3+ph*1.4)*.12,np.sin(t*6.7+ph*1.7)*.28],-1).astype(F)*wind*RG.sm((q.p[:,2]-3)/5)[:,None]
                p=q.head(p,k,lag,np.clip(u,0,1))
            else: p=q.pose(k)
            if n=='head': p[:,2]+=s.sh*br*.45
            O[n]=wr(p)
        for i,(v,w) in enumerate(s.cv): p=v.copy();p[:,2]+=w*br*.55;p[:,1]-=w*br*.25*(v[:,1]<4);O['c%d'%i]=wr(p)
        one=RG.Skin.__new__(RG.Skin);one.hd=np.ones((1,1),F)
        for i,sg in enumerate((1,-1)): v=s.ev;v=RG.rv(RG.rv(v,F([-k.get('gy',0),0,0])),F([0,0,k.get('gx',0)-sg*.028]))+F([sg*EYE[0],EYE[1],EYE[2]]);O['e%d'%i]=wr(one.head(v,k))
        return O
    def pose(s,k,lag=None,t=0.,wind=0.,vel=None):
        if s.ev is None:
            v=np.empty(len(s.eyes[0].data.vertices)*3,F);s.eyes[0].data.vertices.foreach_get('co',v);s.ev=v.reshape(-1,3)
            for e in s.eyes: e.location=(0,0,0)
        A=s.pts(k,lag,t,wind);OB={n:o for n,(o,_) in s.o.items()}|{'c%d'%i:o for i,o in enumerate(s.cl)}|{'e%d'%i:o for i,o in enumerate(s.eyes)}
        B=vel and [s.pts(*a) for a in vel]                             # a little before and a little after: that is the motion blur
        for n,o in OB.items():
            a=o.data;p=A[n].astype(F)
            if B: q=a.attributes.get('velocity') or a.attributes.new('velocity','FLOAT_VECTOR','POINT');q.data.foreach_set('vector',((B[1][n]-B[0][n])/(vel[1][2]-vel[0][2])).astype(F).ravel())
            if hasattr(a,'curves'): a.attributes['position'].data.foreach_set('vector',p.ravel());o.update_tag();a.update_tag()
            else: a.vertices.foreach_set('co',p.ravel());a.update()
