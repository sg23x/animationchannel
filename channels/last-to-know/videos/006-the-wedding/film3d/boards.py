"""boards that break: long torn fibres at the end, each half hangs on its joist, pieces and splinters fly by their own weight"""
import numpy as np
from act import SNAP,CREAK,HOLE
F=np.float32;W=13.4;H=3.2;PITCH=14.2;J=38.                                  # width, thickness, distance, joist
def piece(L0,ends,seed,M=30,K=5,N=26):
    """one end cut, the other torn (or both). returns v,f, how fresh (0 old wood, 1 torn)"""
    rs=np.random.RandomState(seed);y=np.linspace(-W/2,W/2,M+1);z=np.linspace(-H/2,H/2,K+1);t=np.linspace(0,1,N)
    def torn(sg):
        base=np.interp(np.arange(M+1),np.linspace(0,M,7),rs.uniform(-6,6,7));fib=rs.uniform(-2.2,2.2,M+1)+np.where(rs.rand(M+1)<.22,rs.uniform(2,9,M+1),0);lay=rs.uniform(-2.6,2.6,(M+1,K+1));return base[:,None]+fib[:,None]+lay+np.linspace(-3,3,K+1)[None]*rs.choice([-1,1])
    a=(torn(-1)*-1 if ends[0] else 0*torn(1));b=torn(1) if ends[1] else 0*torn(1);X=np.zeros((N,M+1,K+1));X[:]=(-L0/2+a)[None]*(1-t[:,None,None])+(L0/2+b)[None]*t[:,None,None]
    s=np.minimum(1,1.) ;V=np.stack([X,np.broadcast_to(y[None,:,None],X.shape),np.broadcast_to(z[None,None],X.shape)],-1);ix=np.arange(X.size).reshape(X.shape);f=[]
    def q(A,fl): A=np.asarray(A);B=np.stack([A[:-1,:-1],A[1:,:-1],A[1:,1:],A[:-1,1:]],-1).reshape(-1,4);f.append(B[:,::-1] if fl else B)
    q(ix[:,:,0],1);q(ix[:,:,-1],0);q(ix[:,0,:],0);q(ix[:,-1,:],1);q(ix[0],0);q(ix[-1],1)
    fr=np.zeros(X.shape);dl=(X-X[:1]);dr=(X[-1:]-X)
    if ends[0]: fr=np.maximum(fr,np.clip(1-dl/5.5,0,1))
    if ends[1]: fr=np.maximum(fr,np.clip(1-dr/5.5,0,1))
    return V.reshape(-1,3).astype(F),np.concatenate(f),fr.ravel().astype(F)
def rx(v,a,ax):
    c,s=np.cos(a),np.sin(a);v=v.copy();i,j=[(1,2),(2,0),(0,1)][ax];p,q=v[:,i].copy(),v[:,j].copy();v[:,i]=p*c-q*s;v[:,j]=p*s+q*c;return v
class Break:
    def __init__(s,seed=7):
        rs=np.random.RandomState(seed);s.P=[];n=5
        for k in range(n):
            y=HOLE[0]+PITCH*(k+.5);d=abs(k-2);t0=SNAP+[.05,.02,0,.015,.045][k];br=rs.uniform(-9,9)-3
            off=rs.uniform(-900,900,3)
            for kk,L,cx in(('still',150.,-(J+7+75.)),('still',150.,J+7+75.),('whole',2*(J+7),0.)): v,f,fr=piece(L,(0,0),1,M=4,K=2,N=8);v[:,0]+=cx;s.P.append(dict(v=v,f=f,fr=fr,k=kk,y=y,off=off))
            for sg in(-1,1):
                L=J+sg*br+7;v,f,fr=piece(L,(sg>0,sg<0),seed*50+k*2+(sg>0));v[:,0]+=sg*(J+7-L/2)                      # from the joist to the tear
                s.P.append(dict(v=v,f=f,fr=fr,k='hang',off=off,y=y,sg=sg,t0=t0+rs.uniform(0,.03),max=rs.uniform(.95,1.45),w=rs.uniform(9,14),sag=(1.9-.45*d)))
        for k in range(9): L=rs.uniform(9,24);v,f,fr=piece(L,(1,1),seed*90+k,M=14,K=4,N=12);v[:,1]*=rs.uniform(.25,.75);s.P.append(dict(v=v,f=f,fr=fr,k='fly',p=np.array([rs.uniform(-16,16),rs.uniform(24,70),-1.]),u=np.array([rs.uniform(-60,60),rs.uniform(-40,60),rs.uniform(-60,130)]),r=rs.uniform(-9,9,3),a=rs.uniform(-1,1,3),t0=SNAP+rs.uniform(0,.05)))
        for k in range(130):
            l=rs.uniform(1.2,6);w=rs.uniform(.08,.35);v=np.array([[-l/2,0,0],[0,w,0],[l/2,0,.05],[0,-w,0],[0,0,w]],F);f=np.array([[0,3,4,4],[3,2,4,4],[2,1,4,4],[1,0,4,4],[0,1,2,3]]);s.P.append(dict(v=v,f=f,fr=np.ones(5,F),k='fly',p=np.array([rs.uniform(-20,20),rs.uniform(20,74),1.]),u=np.array([rs.normal(0,75),rs.normal(10,75),rs.uniform(40,330)]),r=rs.uniform(-22,22,3),a=rs.uniform(-3,3,3),t0=SNAP+rs.uniform(0,.06)))
    def at(s,t):
        O=[]
        for q in s.P:
            v=q['v']
            if q['k'] in('still','whole'): O.append((v if q['k']=='still' or t<CREAK else v*0+np.array([0,0,-9.],F))+np.array([0,q['y'],-H/2],F));continue
            if q['k']=='hang' and t<CREAK: O.append(v*0+np.array([0,46,-6.],F));continue
            u=t-q['t0']
            if q['k']=='hang':
                sag=q['sag']*np.clip((t-CREAK)/.10,0,1)/J if t<q['t0'] else 0;a=sag
                if u>=0: a=q['sag']/J+.5*42*u*u;m=q['max'];ti=np.sqrt(2*(m-q['sag']/J)/42);a=a if u<ti else m-.22*np.exp(-(u-ti)*5)*np.abs(np.sin((u-ti)*q['w']))
                p=v-np.array([q['sg']*(J+3),0,0],F);p=rx(p,-q['sg']*a if 0 else q['sg']*-a,1);p=p+np.array([q['sg']*(J+3),q['y'],-H/2],F)
            else:
                if u<0: p=v*0+np.array([0,46,-6.],F)
                else: p=rx(rx(rx(v,q['a'][0]+q['r'][0]*u,0),q['a'][1]+q['r'][1]*u,1),q['a'][2]+q['r'][2]*u,2)+(q['p']+q['u']*u+np.array([0,0,-490.5])*u*u).astype(F)
            O.append(p.astype(F))
        return np.concatenate(O)
    def mesh(s):
        f=[];n=0;fr=[]
        for q in s.P: f.append(q['f']+n);n+=len(q['v']);fr.append(q['fr'])
        return np.concatenate(f),np.concatenate(fr)
if __name__=='__main__': b=Break();print(b.at(.9).shape,b.mesh()[0].shape,b.at(.95)[:,2].min())
