"""the bride from behind: body, lace, arms, hands, hair, shoes. Built once, then turned round her joints. No face"""
import sys;sys.path[:0]=['/tmp/b3','.'];from sdf import *;import sdf as SD
from gait import *;import numpy as np
from hand import Hand
F=np.float32
def torso_parts():
    g=SD.G((-24,-15,-7),(24,15,58),.42);d=ell(g,(0,-.3,11),(12.6,9.4,17));d=U(d,ell(g,(0,-.5,19),(14.6,9.8,10.5)),4);d=both(lambda s:path(g,[(s*16.2,.2,26.2),(s*8,-.3,29.6),(0,-.5,30.4)],[4.5,3.6,3.4],3),g,d,3.4)
    d=both(lambda s:ell(g,(s*7.4,-8.2,20),(4.4,2.1,6.4),SD.rot('y',s*.18)),g,d,2.4);d=S(d,cap(g,(0,-12.2,4),(0,-11.6,27),1.3),2.6)                # shoulder blades and the line of the spine
    d=U(d,path(g,[(0,-.6,26),(0,-.8,36),(0,.5,44)],[5.6,4.6,4.7],2),3.2);x=np.broadcast_to(d,g.n)
    cut=np.broadcast_to(15.5+.040*g.x**2+np.where(g.y>0,5.,0.),g.n);z=np.broadcast_to(g.z,g.n);O={}
    O['skin']=mesh(g,np.maximum(x,-(z+5.5)))
    O['bodice']=mesh(g,np.maximum(np.maximum(x-.55,z-cut),np.maximum(-(z+5.5),-(x+.6))))
    O['lace']=mesh(g,np.maximum(np.maximum(x-.22,z-30.6-.02*np.broadcast_to(g.x,g.n)**2),np.maximum(cut-1.2-z,-(x+.05))))
    h=SD.G((-10,-11,-3),(10,12,20.5),.4);e=ell(h,(0,-.6,8.8),(7.5,9.0,8.6));e=U(e,ell(h,(0,3.2,3.2),(5.4,5.2,6)),3);e=both(lambda s:ell(h,(s*7.4,.6,5.2),(1.0,1.7,2.9),SD.rot('z',-s*.35)),h,e,.7);O['head']=mesh(h,e);R={}
    for k,(v,f) in O.items(): R[k]=(relax(v,f,4),f)
    return R
def hair_strands(n=9000,k=14,seed=1):
    rs=np.random.RandomState(seed);C=np.array([0,-.6,8.8]);A=np.array([7.62,9.12,8.75]);B=np.array([0,-9.6,9.6]);un=lambda v:v/np.linalg.norm(v,axis=-1,keepdims=True)
    q=un(rs.normal(size=(n*3,3)));p=C+q*A;ok=(p[:,1]<5.5-(p[:,2]<9)*4.5-(p[:,2]<4)*3.0)&(p[:,2]>1.2-.0*p[:,1])&~((np.abs(p[:,0])>6.2)&(p[:,1]>-1.8)&(p[:,2]<8.5));p=p[ok][:n];a=(p-C)/A;b=un(((B-C)/A)[None]);u=np.linspace(0,1,k)[None,:,None];w=u**.85
    lk=np.round(np.arctan2(p[:,0],p[:,2]-9.6)*9)/9;wav=np.sin(u*7+lk[:,None,None]*13)*.10;d=un(a[:,None]*(1-w)+b[:,None]*w+0*u);P=C+d*A*(1+.05+.09*np.sin(np.pi*u)*(.7+.5*np.sin(lk*40))[:,None,None]);P[...,0]+=wav[...,0]*1.2;E=[P]
    m=7000;ax=un(rs.normal(size=(m,3))*[1.,.7,1.]);e1=un(np.cross(ax,[.3,.9,.2]));e2=np.cross(ax,e1);th=rs.uniform(0,6.3,m)[:,None]+np.linspace(0,1.9,k)[None];Lk=np.floor(rs.rand(m)*26);r=(4.7+.65*np.sin(Lk*2.1)+rs.normal(0,.10,m))[:,None,None];E.append(B+np.array([0,-3.2,.8])+(np.cos(th)[...,None]*e1[:,None]+np.sin(th)[...,None]*e2[:,None])*r*np.array([1.12,.86,1.]))
    s=260;r0=np.stack([rs.uniform(-6.5,6.5,s),np.full(s,-6.5)+rs.uniform(-.8,.8,s),rs.uniform(1.2,3.0,s)],-1);t=np.linspace(0,1,k)[None,:,None];cl=np.round(r0[:,:1]*1.2)/1.2;E.append(r0[:,None]+t*np.array([0,-1.6,-5.5])+t**1.5*np.concatenate([np.sin(cl*9)*1.8,np.cos(cl*5)*1.2-1,cl*0],1)[:,None]+(cl-r0[:,:1])[:,None]*t*np.array([.7,0,0]));return np.concatenate(E).astype(F)
def tube(P,R,n=26,k=None):                                                # a round sleeve along a bent line
    P=np.asarray(P,float);T_=np.gradient(P,axis=0);T_/=np.linalg.norm(T_,axis=1,keepdims=True);a=np.linspace(0,2*np.pi,n,endpoint=False);x=np.array([0,1.,0]);V_=[]
    for p,t,r in zip(P,T_,R): u=x-t*(x@t);u/=np.linalg.norm(u);w=np.cross(t,u);V_.append(p+r*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*w));x=u
    return np.concatenate(V_)
def tubefaces(m,n=26): i,j=np.meshgrid(np.arange(m-1),np.arange(n),indexing='ij');return np.stack([i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j],-1).reshape(-1,4)
def bend(a,b,c,m=40,soft=.16):                                            # two bones with a soft elbow
    t=np.linspace(0,1,m);L1=np.linalg.norm(b-a);L2=np.linalg.norm(c-b);s=t*(L1+L2);Q=np.array([a+(b-a)*min(x/L1,1) if x<L1 else b+(c-b)*(x-L1)/L2 for x in s])
    for _ in range(int(m*soft)): Q[1:-1]=Q[1:-1]*.5+(Q[:-2]+Q[2:])*.25
    return Q
def fist(side):
    M=np.stack([[1,0,0],[0,1.,0],[0,0,1]],1).astype(float);M[:,1]*=1;H=Hand((0,0,0),M,[(.95,1.45,.9),(1.0,1.5,.95),(1.05,1.5,.95),(1.1,1.45,.9)],(.75,.45,.55,.6),.86,.90,.02,False);(v,f),(nv,nf)=H.build(.16);v=v.copy();k=v[:,0]>-1.5;keep=k[f].all(1);f=f[keep]
    if side<0: v=v*[1,-1,1];nv=nv*[1,-1,1];f=f[:,::-1];nf=nf[:,::-1]
    return (v,f),(nv,nf)
