"""the cast: Daniel (suit or torn shirt), Maya, Owen, the old woman. Same strings for all of them (rig.py)"""
import numpy as np,os;from look import *;import view as VW,rig as RG,body as BD,eyes as E,hair as HH,actor as AC,bride as BR,sdf as SD
from sdf import *;from daniel import EYE,ER;from body import poly,torso,neck,noise,weave
from scipy.ndimage import gaussian_filter
F=np.float32;sm=RG.sm;un=HH.un
SP=dict(daniel=dict(head='head.npz',iris=(.055,.17,.23),mel=.82,red=.45,brow=1.,skin=(1,1,1),stub=1),maya=dict(head='head_maya.npz',iris=(.10,.16,.05),mel=.40,red=.80,brow=.62,skin=(1.12,1.10,1.08),stub=0),
 owen=dict(head='head_owen.npz',iris=(.09,.14,.18),mel=.035,red=.1,brow=1.35,skin=(1.02,.98,.98),stub=0),granny=dict(head='head_granny.npz',iris=(.10,.12,.12),mel=.02,red=.05,brow=.55,skin=(1.10,1.08,1.06),stub=0))
def skull_out(p,h): return HH.out(p,h)
def long_hair(H,n=26000,k=30,seed=3,L=33.):
    rs=np.random.RandomState(seed);m=lambda c:HH._hl(c)|((c[:,1]>-.5)&(c[:,2]>-4.5)&~((np.abs(c[:,0])>6)&(c[:,1]<4)&(c[:,2]<2)));R,N=HH.roots(H,m,n,rs);x,y,z=R.T;pt=1.4;sd=np.where(x>pt+rs.normal(0,.12,n),1.,-1.);lk=rs.randint(0,150,n);la=rs.uniform(0,6.3,150);lb=rs.normal(0,1,(150,3));l=L*(.86+.22*rs.rand(n));l=np.where(y<-3.4,l*.93,l);p=R+N*.05;P=[p];d=un(N*.8+np.c_[sd*.6,np.zeros(n),np.full(n,.5)]);st=l/(k-1);ph=la[lk]
    for i in range(1,k):
        u=i/(k-1);hi=sm((p[:,2]+1.5)/6);tp=sm((p[:,2]-7.)/3.5);fl=np.c_[sd*(.75*tp+.03),.14*tp+.25*(p[:,1]<-1)*hi+.02,-1.0*np.ones(n)];e_=(p-HH.SK[0])/HH.SK[1];lv=np.linalg.norm(e_,axis=1);nr=un(e_/HH.SK[1]);fl=fl-nr*(np.sum(fl*nr,1)*(lv<1.22))[:,None]*1.02;wv=(1-hi)*.42*np.sin(u*13+ph);fl=un(fl)+np.c_[wv*np.cos(ph),wv*np.sin(ph),0*ph]+lb[lk]*.05;d=un(d*.52+un(fl)*.55);p=p+d*st[:,None]
        p=skull_out(p,(.45+.65*sm((R[:,2]-3)/4))[:,None]);b=(p[:,2]<-2.5);r=np.hypot(p[:,0],(p[:,1]-2.4)*.95);rm=6.5+1.7*sm((-p[:,2]-3)/6)+ (lk%7)*.16;c=np.where(b&(r<rm),rm/np.maximum(r,1e-3),1.);p[:,0]*=c;p[:,1]=(p[:,1]-2.4)*c+2.4
        tg=6.5+.12*(lk%6);fc=(p[:,1]<-2.2)&(np.abs(p[:,0])<tg);k_=.10+.30*sm((7.5-p[:,2])/5);p[:,0]=np.where(fc,p[:,0]+(sd*tg-p[:,0])*k_,p[:,0]);p[:,2]=np.where(fc&(p[:,2]>1),p[:,2]+st*.35,p[:,2]);P.append(p.copy())
    P=np.stack(P,1);u=np.linspace(0,1,k)[None,:,None];ce=np.stack([np.stack([P[lk==q].mean(0) if (lk==q).any() else P[0] for q in range(150)])[lk]],0)[0];cl=.0*u;return P.astype(F)
def owen_hair(H,seed=6):
    rs=np.random.RandomState(seed);P,_=HH.comb(H,n=9000,seed=seed);top=(P[:,0,2]>5.2)&(P[:,0,1]<4);keep=~top|(rs.rand(len(P))<.10);P=P[keep];P=P[:,:1]+(P-P[:,:1])*.62;return P
def beard(H,seed=9,n=15000):
    def m(c): x,y,z=np.abs(c[:,0]),c[:,1],c[:,2];mus=(y<-5.6)&(z<-4.7)&(z>-5.95)&(x<3.0);jaw=(z<-6.9)&(z>-10.6)&(y<.4)|((x>2.9)&(z<-4.6-.35*np.clip(-y-1.5,0,4))&(y<.6)&(z>-7));return mus|jaw
    rs=np.random.RandomState(seed);R,N=HH.roots(H,m,n,rs);d=un(N*.55+np.array([0,-.10,-.85])+rs.normal(0,.12,(n,3)));w=np.linspace(0,1,7)[None,:,None];l=(.75+.55*rs.rand(n))*np.where(R[:,2]>-6,.72,1.);return (R[:,None]+d[:,None]*l[:,None,None]*w+np.array([0,.10,-.22])*w**2*l[:,None,None]).astype(F)
def cloth_mesh(g,d,amp,seed=0,sc=(2.6,3.2,1.5)):
    d=gaussian_filter(np.broadcast_to(d,g.n).astype(np.float32),1.1,truncate=2);v,fa=mesh(g,d);v=relax(v,fa,8);n=np.zeros_like(v);fn=np.cross(v[fa[:,1]]-v[fa[:,0]],v[fa[:,2]]-v[fa[:,0]])
    for i in range(3): np.add.at(n,fa[:,i],fn)
    n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9);q=v@np.array([[1,0,.45],[0,1,0],[-.45,0,1]]).T;z=1-np.abs(noise(q+seed*7,sc));z2=noise(v+seed*3,(5,5,4),1);return v+n*((z*.55+z2*.5)*amp)[:,None]*np.clip((-v[:,2]-13)/8,.15,1)[:,None],fa
def outfit(kind,h=.22):
    fn=f'outfit_{kind}.npz'
    if os.path.exists(fn): Q=np.load(fn);return {k[:-1]:(Q[k],Q[k[:-1]+'f']) for k in Q if k.endswith('v')}
    g=G((-29,-13,-52),(29,19,-10),h);X,Z=g.x,g.z;fr=g.y-3;O={};sh=lambda Fi,a,b:np.maximum(a-Fi,Fi-b)
    if kind in('torn','suit','owen'):
        T=torso(g);N=neck(g);B=U(T,np.where(g.z<-15,N,9),3);NN=N;top=-13.9+.16*(g.y-2)
        if kind=='torn':
            rs=np.random.RandomState(5);rg=lambda P,k:[(a+rs.uniform(-k,k),b+rs.uniform(-k,k)) for i in range(len(P)) for a,b in [np.array(P[i-1])*(1-q)+np.array(P[i])*q for q in np.linspace(0,1,7)[1:]]]
            op=np.maximum(poly(X,Z,[(-4.4,-13),(4.4,-13),(2.0,-36),(-1.2,-37)]),fr);d=S(sh(B,-1.2,.75),op,.3);d=np.maximum(d,g.z+17.2+.22*(g.y-2));h1=poly(X,Z,rg([(8.5,-25),(17,-22.5),(19.5,-30),(12,-36),(9.5,-31)],1.1));h2=poly(X,Z,rg([(-15,-34),(-10.5,-32.5),(-9,-41),(-13,-45)],.9));d=np.maximum(d,-np.maximum(h1,g.y-6));d=np.maximum(d,-np.maximum(h2,g.y-4))
        else: d=np.maximum(sh(B,-1.2,.62),g.z+17.2+.22*(g.y-2))
        wd=1.7 if kind=='torn' else .25;col=np.maximum(sh(NN,.1,.75),np.maximum(g.z-top-.9,-g.z-19.5));col=S(col,np.maximum(np.abs(X)-wd-.22*np.maximum(-14-Z,0),fr),.25);leaf=None
        for s in(1,-1): P=[(s*(1.6 if kind=='torn' else .5),-13.6),(s*9,-11.0),(s*9,-17.6),(s*6.7,-18.6),(s*(5.1 if kind=='torn' else 3.8),-22.2),(s*(2.6 if kind=='torn' else .9),-17.0)];q=np.maximum(I(sh(U(NN,T,3.5),.6,1.36),poly(X,Z,P),.25),fr-2);leaf=q if leaf is None else np.minimum(leaf,q)
        bk=np.maximum(sh(NN,.6,1.36),np.maximum(np.maximum(Z-top-.75,-Z-17.4),-(fr+.2)));O['shirt']=cloth_mesh(g,np.minimum(np.minimum(d,col),np.minimum(leaf,bk)),1.05 if kind=='torn' else .3,1,(3.4,3.2,1.9) if kind=='torn' else (2.6,3.2,1.5))
        if kind=='torn': O['chest']=(lambda v,f:(relax(v,f,4),f))(*mesh(g,np.maximum(np.broadcast_to(T,g.n)-.05,-(np.broadcast_to(g.z,g.n)+50))))
        else:
            C=np.load('cloth.npz');O['jacket']=(C['jacketv'],C['jacketf']);O['lapel']=(C['lapelv'],C['lapelf']);e=G((-7,-13,-52),(7,-1,-13),.14);T2=torso(e);N2=neck(e);B2=U(U(T2,np.where(e.z<-15,N2,9),3),N2,2.)
            if kind=='suit': bow=None;c=(0,-4.9,-19.6)
            if kind=='suit':
                bow=ell(e,(0,-4.1,-18.3),(.85,.8,.85))
                for s in(1,-1): bow=U(bow,np.maximum(ell(e,(s*2.7,-3.9,-18.3),(2.5,.75,1.75)),-ell(e,(s*2.0,-3.9,-18.3),(1.7,2.,.42))*-1-9),.4)
                O['tie']=(lambda v,f:(relax(v,f,3),f))(*mesh(e,bow))
            else: t=np.maximum(sh(B2,.5,1.5),np.maximum(np.minimum(poly(e.x,e.z,[(-1.5,-17.2),(1.5,-17.2),(1.0,-20),(-1.0,-20)]),poly(e.x,e.z,[(-1.0,-20),(1.0,-20),(3.4,-51),(-3.4,-51)])),e.y+1));O['tie']=(lambda v,f:(relax(v,f,3),f))(*mesh(e,gaussian_filter(np.broadcast_to(t,e.n).astype(np.float32),1)))
    else:                                                                # women: the bride's body, moved under this head
        P=BR.torso_parts();mv=lambda v:v*np.array([1.,1.,1.])+np.array([0,2.7,-45.]);sk=P['skin'];O['chest']=(mv(sk[0]*np.array([1,-1.,1])),sk[1][:,::-1].copy());t=SD.G((-24,-15,-7),(24,15,58),.42);b=P['bodice']
        gg=SD.G((-25,-16,-8),(25,16,34),.36);d=ell(gg,(0,-.3,11),(12.6,9.4,17));d=U(d,ell(gg,(0,-.5,19),(14.6,9.8,10.5)),4);d=both(lambda s:path(gg,[(s*16.2,.2,26.2),(s*8,-.3,29.6),(0,-.5,30.4)],[4.5,3.6,3.4],3),gg,d,3.4);d=both(lambda s:ell(gg,(s*5.2,-6.4,17.0),(5.2,4.2,5.4)),gg,d,4.);x=d
        if kind=='green': cut=np.where(gg.y<2,25.5-1.6*np.exp(-(gg.x/5.)**2)+.020*gg.x**2,29.);q=np.maximum(np.maximum(x-1.05,gg.z-cut),np.maximum(-(gg.z+7),-(x+3)))
        else: q=np.maximum(np.maximum(x-.95,gg.z-(33.2-3.4*np.exp(-(gg.x/4.)**2)*(gg.y<0))),np.maximum(-(gg.z+7),-(x+3)))
        v,f=mesh(gg,gaussian_filter(np.broadcast_to(q,gg.n).astype(np.float32),1));v=relax(v,f,6);z=1-np.abs(noise(v+40,(3,3,2.)));n=v*np.array([1,1,0]);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-6;v=v+n*(z[:,None]-.7)*.35;O['dress']=(mv(v),f)
        v_,f_=O['chest'];f_=f_[(v_[:,2]>(-22.5 if kind=='green' else -19))[f_].all(1)];O['chest']=(v_,f_)
        A=[];Fc=[]
        for i,s in enumerate((1,-1)): c=BR.bend(np.array([s*15.4,2.5,-20.5]),np.array([s*20.5,4.5,-46.]),np.array([s*21.,-3.,-69.]));A.append(BR.tube(c,np.interp(np.linspace(0,1,40),[0,.1,.45,.52,1],[3.6,4.2,3.5,3.4,2.4])));Fc.append(BR.tubefaces(40)+i*1040)
        if kind=='granny': A=[a+(a-np.repeat(a.reshape(40,26,3).mean(1),26,0))*.26 for a in A]
        O['chestarm' if kind=='green' else 'sleeve']=(np.concatenate(A),np.concatenate(Fc))
    np.savez(fn,**{k+i:a for k,(v,f) in O.items() for i,a in(('v',np.asarray(v,F)),('f',f))});return O
def fabrics(kind,k):
    if k[:5]=='chest': return None
    C=dict(suit=dict(shirt=(.80,.78,.74),jacket=(.022,.034,.075),lapel=(.017,.027,.062),tie=(.02,.02,.028)),owen=dict(shirt=(.78,.77,.74),jacket=(.060,.058,.060),lapel=(.050,.049,.052),tie=(.16,.035,.040)),torn=dict(shirt=(.74,.71,.66)),green=dict(dress=(.035,.17,.085)),granny=dict(dress=(.33,.24,.42),sleeve=(.33,.24,.42)))[kind][k]
    if k=='shirt':
        m=weave(mat('shirt'+kind,C,.75,Sheen_Weight=.25,Subsurface_Weight=.08,Subsurface_Scale=.5),9,.12)
        if kind=='torn':
            N=m.node_tree.nodes;L=m.node_tree.links.new;a=N.new('ShaderNodeAttribute');a.attribute_name='rest';n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.11;n.inputs['Detail'].default_value=7;n.inputs['Roughness'].default_value=.7;L(a.outputs['Vector'],n.inputs['Vector']);r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.44;e[0].color=(.78,.75,.70,1);e[1].position=.70;e[1].color=(.30,.235,.17,1);x=r.color_ramp.elements.new(.56);x.color=(.66,.61,.53,1);L(n.outputs[0],r.inputs[0])
            sp=N.new('ShaderNodeSeparateXYZ');L(a.outputs['Vector'],sp.inputs[0]);n2=N.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=.35;n2.inputs['Detail'].default_value=5;L(a.outputs['Vector'],n2.inputs['Vector']);ds=N.new('ShaderNodeVectorMath');ds.operation='DISTANCE';ds.inputs[1].default_value=(12.5,-6,-37.);L(a.outputs['Vector'],ds.inputs[0]);mm=N.new('ShaderNodeMath');mm.operation='MULTIPLY_ADD';mm.inputs[1].default_value=-11.;L(n2.outputs[0],mm.inputs[0]);L(ds.outputs['Value'],mm.inputs[2]);lt=N.new('ShaderNodeMapRange');lt.inputs[1].default_value=-1.2;lt.inputs[2].default_value=.8;lt.inputs[3].default_value=.88;lt.inputs[4].default_value=0;L(mm.outputs[0],lt.inputs[0]);mx=N.new('ShaderNodeMix');mx.data_type='RGBA';L(lt.outputs[0],mx.inputs[0]);L(r.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(.20,.022,.016,1);L(mx.outputs[2],N['Principled BSDF'].inputs['Base Color'])
        return m
    if k in('dress','sleeve'): return weave(mat('dr'+kind,C,.58 if kind=='green' else .8,Sheen_Weight=.5),10,.10)
    if k=='tie': return mat('tie'+kind,C,.4,Sheen_Weight=.4)
    return weave(mat('wool'+kind+k,C,.82,Sheen_Weight=.55,Sheen_Roughness=.4),12,.35)
def flat(q,z=0.): q.hd[:]=1;q.jaw=q.jaw*0+z;q.lid=[];[setattr(q,a,getattr(q,a)*0) for a in('bi','bo','bm','co','lp','ch','up')];return q
class Person(AC.Daniel):
    def __init__(s,who='daniel',wear='torn',at=(0,0,0,0),scale=1.,lod=1.):
        P=SP[who];H=dict(np.load(P['head']));s.at=at;s.sc=scale;s.o={};s.k={};sk=VW.skin();b=sk.node_tree.nodes['Principled BSDF']
        old=HH.hairline
        if who=='owen': HH.hairline=lambda c:old(c)&((c[:,2]<5)|(c[:,1]>4))
        o=add('head',H['v'],H['f'],sk);VW.tint(o,H);HH.hairline=old;a=o.data.color_attributes['tint'];c=np.empty(len(H['v'])*4,F);a.data.foreach_get('color',c);c=c.reshape(-1,4)
        if who!='daniel':                                                  # no beard shadow, own colour
            x,y,z=np.abs(H['v'][:,0]),H['v'][:,1],H['v'][:,2];w=(sm((-4.4-z)/2)*(y<2)*(z>-13)*sm((13+z)/2))[:,None]*.20;c[:,:3]=np.where(w>0,(c[:,:3]-np.float32([.25,.19,.17])*w)/(1-w),c[:,:3])
            hl=old(H['v'])
            if who in('owen','granny'): sc=(c[:,0]<.40)&hl;c[sc,:3]=np.float32([.50,.36,.29])
        c[:,:3]*=np.float32(P['skin'])
        if who in('maya','granny'): k=np.clip((.16-H['lip'])/.16,0,1)*(H['v'][:,1]<-5.8);k=k[:,None]*(.75 if who=='maya' else .35);c[:,:3]=c[:,:3]*(1-k)+np.float32([.52,.10,.10])*k
        a.data.foreach_set('color',c.ravel());s.reg('head',o,RG.Skin(H['v']));s.eyes=E.eyes()
        for e in s.eyes: e.data.materials.clear();e.data.materials.append(E.eye_mat(iris=P['iris'],rim=tuple(q*.2 for q in P['iris'])))
        m=HH.hair_mat(P['mel'],P['red'],.30,.25)
        if who=='maya': HP=long_hair(H)
        elif who=='owen': HP=owen_hair(H)
        elif who=='granny': import set3 as S_;HP=S_.bun_hair(H,20000,16)
        else: HP=HH.comb(H)[0]
        HP=HP.astype(F);k=HP.shape[1];s.reg('hair',HH.curves('hair',HP,dict(maya=.024,granny=.034).get(who,.021),.006,m),RG.Skin(HP,'hair'));s.tip=(np.tile(np.linspace(0,1,k)**1.4,len(HP)).astype(F)[:,None],HP)
        if who=='maya': q=s.o['hair'][1];z=HP.reshape(-1,3)[:,2];q.hd=np.maximum(q.hd,0);q.hd=(sm((z+27)/18)**.8).astype(F)[:,None]
        d=HH.hair_mat(max(P['mel']-.02,.03) if who!='maya' else .62,.4,.42,.15);dl=HH.hair_mat(.85,.3,.4,.1)
        for sg in(1,-1):
            bp=HH.brows(H,sg);bp=bp[:int(len(bp)*min(1,P['brow']))];bc=bp[:,:1];bp=bc+(bp-bc)*(1.5 if who=='owen' else 1.)
            for n,p,r0,r1,kd,u,mt in(('brow',bp,.015,.004,'brow',None,d),('lu',HH.lashes(sg) if who!='maya' else (lambda q:q[:,:1]+(q-q[:,:1])*1.45)(HH.lashes(sg)),.017 if who!='maya' else .024,.004,'lash',True,dl if who!='owen' else d),('ll',HH.lashes(sg,False,50),.010,.003,'lash',False,dl if who!='owen' else d)): s.reg(n+str(sg),HH.curves(n,p.astype(F),r0,r1,mt),RG.Skin(p.astype(F),kd,u))
        if P['stub']: st=HH.stubble(H);s.reg('stub',HH.curves('stub',st,.0075,.004,d),RG.Skin(st))
        if who=='owen': st=beard(H);s.reg('stub',HH.curves('beard',st,.017,.006,HH.hair_mat(.05,.1,.35,.3)),RG.Skin(st))
        T=mat('teeth',(.80,.75,.66),.22,Subsurface_Weight=.15,Subsurface_Scale=.3,Coat_Weight=.5)
        for n,u in(('tu',True),('tl',False)): v,f=AC.teeth(u);v=v+np.array([0,.55 if who in('maya','granny') else 0,0]);s.reg(n,add(n,v,f,T),flat(RG.Skin(v),0. if u else 1.))
        v,f=E.ball(24,18,1.);v=v*F([.50 if who in('maya','granny') else .60,1.0,.60])+F([0,-7.6 if who in('maya','granny') else -7.75,-2.95]);pg=add('plug',v,f,sk);VW.tint(pg,dict(v=v,lip=np.ones(len(v))));s.reg('plug',pg,flat(RG.Skin(v)))
        g=G((-2.2,-7,-8.6),(2.2,-1,-6.2),.12);v,f=mesh(g,ell(g,(0,-4.4,-7.5),(1.65,2.1,.62)));s.reg('tongue',add('tongue',v,f,mat('tongue',(.45,.12,.11),.35,Subsurface_Weight=.2,Subsurface_Scale=.4)),flat(RG.Skin(v),.95))
        s.cl=[];s.cv=[]
        for k,(v,f) in outfit(wear).items():
            mt=fabrics(wear,k);o=add(k,v,f,mt or sk)
            if mt is None: a=o.data.color_attributes.new('tint','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.tile(np.append(np.float32([.56,.325,.215])*np.float32(P['skin']),1).astype(F),len(v)))
            v=np.asarray(v,F).copy();v[:,2]+=1.2 if wear in('torn','suit','owen') else 0;s.cl.append(o);s.cv.append((v,sm((v[:,2]+50)/22)*sm((26-np.abs(v[:,0]))/8)))
        if who in('maya','granny'):
            tr=bpy.data.materials.new('gone');tr.use_nodes=True;n=tr.node_tree;t=n.nodes.new('ShaderNodeBsdfTransparent');n.links.new(t.outputs[0],n.nodes['Material Output'].inputs[0]);o=next(x for x in bpy.context.scene.objects if x.name.startswith('head') and x.data==s.o['head'][0].data) if isinstance(s.o['head'],(tuple,list)) else s.o['head'];o.data.materials.append(tr);o.data.polygons.foreach_set('material_index',(H['v'][H['f'][:,0],2]<-23.5).astype(np.int32))
        s.ev=None;c=H['v'];s.sh=(sm((-13-c[:,2])/6)).astype(F)
    def pts(s,k,lag=None,t=0.,wind=0.):
        O=super().pts(k,lag,t,wind);x,y,z,yaw=s.at;c,q=np.cos(yaw),np.sin(yaw);R=F([[c,q,0],[-q,c,0],[0,0,1]])
        return {n:((p*s.sc)@R+F([x,y,z])).astype(F) for n,p in O.items()}
if __name__=='__main__':
    import cv2,sys;II=[]
    for who,wear in(('daniel','suit'),('maya','green'),('owen','owen'),('granny','granny')):
        if sys.argv[1:] and who not in sys.argv[1:]: continue
        s=scene(400,440,8);s.world.node_tree.nodes['Background'].inputs[0].default_value=(.2,.26,.38,1);p=Person(who,wear);lamp((-70,-85,45),(0,0,-3),40,95000,(1,.90,.80));lamp((60,55,28),(0,0,2),16,160000,(1,.62,.36));lamp((60,-80,0),(0,0,0),50,20000,(.7,.8,1));p.pose({} if who not in('maya','daniel') else dict(smile=1.,squint=.45,jaw=.30,lift=.45,bin=.35,bout=.35));r=[]
        for a in(0,.65): cam((math.sin(a)*160,-math.cos(a)*160,0),(0,0,-8),110);shoot('/tmp/wed/x.png');r.append(cv2.imread('/tmp/wed/x.png'))
        II.append(np.vstack(r))
    cv2.imwrite('/tmp/wed/p.png',np.hstack(II))
