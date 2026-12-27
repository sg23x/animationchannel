"""hair as single hairs: they grow out of the sculpted skin, follow a combed flow, gather in locks"""
import numpy as np,bpy
from daniel import EYE,ER,lids
from scipy.spatial import cKDTree
sm=lambda x:(lambda x:x*x*(3-2*x))(np.clip(x,0,1));un=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-6)
def roots(H,mask,n,rs):
    v,f=H['v'],H['f'];c=v[f].mean(1);ok=np.where(mask(c+rs.normal(0,1,c.shape)*[0,.16,.30]))[0];a=np.linalg.norm(np.cross(v[f[ok,1]]-v[f[ok,0]],v[f[ok,2]]-v[f[ok,0]]),axis=1);p=rs.choice(len(ok),n,p=a/a.sum());F=f[ok[p]];w=rs.dirichlet((1,1,1),n);q=(v[F]*w[...,None]).sum(1);N=-un(np.cross(v[F[:,1]]-v[F[:,0]],v[F[:,2]]-v[F[:,0]]));return q,N
def curves(name,P,r0,r1,m):
    n,k=P.shape[:2];h=bpy.data.hair_curves.new(name);h.add_curves([k]*n);h.attributes['position'].data.foreach_set('vector',P.astype(np.float32).ravel());R=(r0+(r1-r0)*np.linspace(0,1,k)**1.5)[None].repeat(n,0);a=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT');a.data.foreach_set('value',R.astype(np.float32).ravel());h.materials.append(m);o=bpy.data.objects.new(name,h);bpy.context.scene.collection.objects.link(o);return o
def hair_mat(mel=.82,red=.45,rough=.32,rand=.25):
    m=bpy.data.materials.new('hair');m.use_nodes=True;nt=m.node_tree;nt.nodes.remove(nt.nodes['Principled BSDF']);h=nt.nodes.new('ShaderNodeBsdfHairPrincipled');h.parametrization='MELANIN'
    for k,v in(('Melanin',mel),('Melanin Redness',red),('Roughness',rough),('Radial Roughness',.45),('Random Color',rand)): h.inputs[k].default_value=v
    nt.links.new(h.outputs[0],nt.nodes['Material Output'].inputs[0]);return m
def hairline(c):
    ear=(np.abs(c[:,0])>6.0)&(((c[:,1]-1.9)/2.6)**2+((c[:,2]+1.1)/3.5)**2<1);return _hl(c)&~ear
def _hl(c):
    x,y,z=np.abs(c[:,0]),c[:,1],c[:,2];front=5.7+.55*np.exp(-((x-3.3)/1.2)**2)-.25*np.exp(-(x/1.2)**2)-.08*np.maximum(x-4,0)**2;lim=np.where(y<-1.2,front-np.maximum(x-4.6,0)*1.7*(y>-4.6),-1.0);side=np.where(y<-1.2,1e9,np.where(y<.2,-2.2,np.where(y<2.7,2.2,-6.8+.0*y)));lim=np.where((y>=-2.6)&(y<.2)&(x>5.2),-2.4,lim);tem=np.clip(front-np.maximum(y+4.9,0)*2.2,-99,99);tem=np.where((y>-1.9)&(y<.3),-3.0,np.maximum(tem,1.2));return z>np.where(y<.3,np.where(x>4.2,tem,front),np.where(y<2.6,np.where(y<-.2,99,2.4),np.minimum(-5.6-.2*y,-6.2)))
SK=(np.array([0,1.9,4.2]),np.array([7.45,9.1,8.0]))
def out(p,h):                                                     # keep outside the skull, h above it
    q=(p-SK[0])/(SK[1]+h);l=np.linalg.norm(q,axis=-1,keepdims=True);return np.where(l<1,SK[0]+q/np.maximum(l,1e-6)*(SK[1]+h),p)
def comb(H,n=30000,k=16,seed=4):
    rs=np.random.RandomState(seed);R,N=roots(H,hairline,n*2//3,rs);R2,N2=roots(H,lambda c:hairline(c)&~hairline(c-np.array([0,0,1.1])+np.array([0,0,0]))&(c[:,1]<0),n-len(R),rs);R,N=np.r_[R,R2],np.r_[N,N2];nc=300;ci=rs.choice(n,nc,replace=False)
    def grow(R,N,j):
        x,y,z=R.T;top=np.maximum(sm((z-4.8)/4.2),.8*sm((-y-2.9)/1.6)*sm((z-3.6)/1.6));fr=sm((-y-1.0)/4.5)*top;L=.34+.30*sm((z-.5)/3)+.25*(y>2)+top*4.8+fr*2.2;L=np.where(y>5,np.maximum(L,1.0+1.7*sm((z+2)/7)),L)*(1+.16*(rs.rand(len(R))-.5) if j is None else 1)
        part=np.tanh((x+3.3)/1.4);P=[R];d=un(N*.55+np.c_[part*.28,-.42*fr+.35*(1-fr),.75*fr+.2]);p=R
        for i in range(1,k):
            u=i/(k-1);flow=np.c_[part*(.72-.15*u)*top+np.sign(x)*.05,np.where(fr>.25,-.35+1.65*u,.95),np.where(fr>.25,.95-1.75*u,.10-1.0*u)*top-(1-top)*1.25];fl=un(flow);sd=(1-top)[:,None];fl=fl-N*(np.sum(fl*N,1,keepdims=True)-.16)*sd;d=un(d*.62+fl*.42);p=p+d*(L/(k-1))[:,None];h=(.18+(.95*top+1.05*fr)*np.sin(np.pi*min(1,u*1.15))**.8*.8+.25*top)[:,None];p=out(p,h);h0=np.maximum((np.linalg.norm((R-SK[0])/SK[1],axis=1)-1)*8,0);hm=(h0+.32+.10*u+1.0*top+1.9*fr)[:,None];q=(p-SK[0])/(SK[1]+hm);l=np.linalg.norm(q,axis=-1,keepdims=True);p=np.where(l>1,p*.45+.55*(SK[0]+q/np.maximum(l,1e-6)*(SK[1]+hm)),p);P.append(p)
        return np.stack(P,1)
    A=grow(R,N,None);G=grow(R[ci],N[ci],1)
    for q in range(nc):                                             # every lock has its own will
        a=rs.normal(0,1,3);u=np.linspace(0,1,k)[:,None];tp=sm((R[ci[q],2]-4)/4);G[q]+=a*np.array([.42,.30,.24])*u**1.5*tp+np.array([.16,.14,.08])*np.sin(u*5+q)*u*tp
        if tp>.5 and any(np.hypot(R[ci[q],0]-cx,R[ci[q],1]+4.3)<.62 for cx in(.9,2.3,3.4)):                  # a few fall over the forehead
            b=R[ci[q]];l=3.4+1.5*rs.rand();G[q]=b+np.c_[u[:,0]*1.6+.7*np.sin(u[:,0]*3),-2.35*np.sin(u[:,0]*1.9)-.35*u[:,0],1.5*np.sin(u[:,0]*2.6)-l*u[:,0]**1.7]
    t=cKDTree(R[ci]*[1,1,1.0]);dd,w=t.query(R+rs.normal(0,.16,R.shape));u=np.linspace(0,1,k)[None,:,None];off=(R-R[ci][w])[:,None];cl=sm(u*1.5)*(.55+.30*sm((-R[:,1]-1)/5))[:,None,None];T=G[w]+off*(1-.62*u**1.0)+rs.normal(0,.05,(n,1,3))*u;P=A*(1-cl)+T*cl;P[:,0]=R
    fly=(rs.rand(n)<.03)&(R[:,2]>8);P[fly]+=(rs.normal(0,.55,(fly.sum(),1,3))*u[0][None]**2);P=np.where(u>.0,out(P,.07),P);return P,w
def brows(H,s,n=640,seed=2):
    rs=np.random.RandomState(seed+(s>0));u=rs.rand(n);v=rs.rand(n)-.5;x=1.05+u*4.65;th=.62*(1-.66*np.clip((u-.45)/.55,0,1)**1.2)*np.clip(u*7+.45,0,1);z=1.30+.80*np.sin(np.clip(u*1.18,0,1.3)*1.75)-1.35*np.clip(u-.66,0,1)**1.2*1.9+v*th;t=cKDTree(H['v'][:,[0,2]][H['v'][:,1]<-1.5]);V=H['v'][H['v'][:,1]<-1.5];_,i=t.query(np.c_[s*x,z],k=4);y=V[i][...,1].min(1);R=np.c_[s*x,y-.0,z];a=lerp=1.25-1.15*sm(u*2.6);d=un(np.c_[s*np.cos(a),-.22*np.ones(n),np.sin(a)-.35*(v>0)*u]);l=.55+.35*rs.rand(n);w=np.linspace(0,1,6)[None,:,None];return R[:,None]+d[:,None]*l[:,None,None]*w+np.array([s*.10,0.02,-.16])*w**2*l[:,None,None]
def lashes(s,up=True,n=80,seed=5):
    rs=np.random.RandomState(seed);x=np.linspace(-1.45,1.66,n)+rs.normal(0,.015,n);zu,zl=lids(x);z=zu if up else zl;e=np.array(EYE);y=-np.sqrt(np.maximum((ER+.13)**2-x**2-z**2,.05));R=np.c_[s*(e[0]+x),e[1]+y,e[2]+z];w=np.linspace(0,1,7)[None,:,None];f=.55+.6*sm((x+1.2)/2.4);l=((.46 if up else .22)*f*(.85+.3*rs.rand(n)))[:,None,None];d=un(np.c_[s*(x*.28+.12*f),-1.0*np.ones(n),(.10 if up else -.45)*np.ones(n)]);c=np.array([0,-.05,.62 if up else -.2]);return R[:,None]+(d[:,None]*w+c*w**2)*l
def stubble(H,n=15000,seed=8):
    def m(c):
        x,y,z=np.abs(c[:,0]),c[:,1],c[:,2];mus=(y<-5.6)&(z<-4.7)&(z>-5.8)&(x<3.0)&(x+np.abs(z+5.2)*.0>.18);jaw=(z<-5.6-np.clip((x-2.6)*.0,0,1))&(z>-10.9)&(y<.6)&~((x<2.8)&(z>-7.55)&(y<-5.5))&~((x>1.2)&(x<3)&(z>-6.4)&(y<-5));che=(x>3.4)&(z<-3.0-.5*np.clip(-y-1.5,0,4))&(z>-7)&(y<1.0)&(y>-6.2);return mus|jaw|che
    rs=np.random.RandomState(seed);R,N=roots(H,m,n,rs);d=un(N*.55+np.array([0,-.12,-.85])+rs.normal(0,.16,(n,3)));w=np.linspace(0,1,3)[None,:,None];return R[:,None]+d[:,None]*(.05+.08*rs.rand(n))[:,None,None]*w
