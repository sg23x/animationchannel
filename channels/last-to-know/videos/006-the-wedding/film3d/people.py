"""more heads from the same clay: every person is Daniel's sculpture, pushed and pulled into somebody else. writes head_NAME.npz"""
import numpy as np,sys,daniel as D
from sdf import mesh,relax
sm=lambda x:(lambda x:x*x*(3-2*x))(np.clip(x,0,1));g_=lambda v,s:np.exp(-(v/s)**2)
def woman(v,old=0.):
    x,y,z=v.T.copy();ax=np.abs(x);s=np.sign(x);out=sm((ax-1.6)/3.2);fr=sm((-y-2)/3)
    jaw=sm((-2.6-z)/4.6)*(1-sm((-11-z)/4));x=x-s*out*jaw*1.05                                               # a small, round jaw
    z=z+1.0*sm((-7.0-z)/2.2)*(1-sm((-12.0-z)/5));y=y+.55*g_(z+8.9,1.5)*g_(x,2.6)*fr
    nz=g_(z+3.0,2.0)*g_(x,1.5)*sm((-y-6.4)/1.3);y=y+nz*.85;x=x*(1-.24*g_(z+3.6,1.2)*sm((-y-7)/1));z=z+nz*.42*g_(z+3.8,1.)                    # nose
    br=g_(z-1.9,1.1)*sm((ax-.6)/1.2)*(1-sm((ax-5.6)/1.4))*fr;y=y+br*.62                                     # no ridge over the eyes
    lp=g_(z+6.45,.95)*g_(x,2.2)*sm((-y-6.2)/.8);y=y-lp*.16;z=z+(z+6.5)*lp*.22;z=z+(.0 if old else .20)*np.exp(-((ax-2.6)/.8)**2-((z+6.45)/.8)**2)*sm((-y-4)/1)                                 # fuller lips
    ck=g_(z+3.0,1.8)*g_(ax-4.1,1.6)*fr;y=y-ck*.32;x=x+s*ck*.12
    nk=sm((-9.5-z)/3.2);c=1-.30*nk*(1-sm((-17-z)/5));x=x*c;y=(y-2.2)*c+2.2;x=x*(1-.035*sm((z-2)/3))
    if old: y=y-.25*g_(z+8.2,1.2)*g_(ax-3.2,1.4)*fr;y=y+.35*ck
    return np.stack([x,y,z],1)
def age(v,k=1.):
    x,y,z=v.T.copy();ax=np.abs(x);s=np.sign(x);fr=sm((-y-2.5)/2.5)
    fh=sm((z-3.0)/.8)*(1-sm((z-7.4)/.9))*(1-sm((ax-4.4)/1.4));y=y+k*fr*fh*.085*np.maximum(np.sin(z*5.3+.35*np.cos(x*1.1)),-.2)                 # lines on the forehead
    q=(ax-1.55)-(-3.7-z)*.52;nl=g_(q,.26)*sm((-3.6-z)/.7)*(1-sm((-7.3-z)/.9))*fr;y=y+k*nl*.30;b=g_(q-.75,.75)*sm((-3.4-z)/1)*(1-sm((-7.6-z)/1))*fr;y=y-k*b*.22      # from the nose to the mouth
    bag=g_(z+1.62,.34)*g_(ax-3.3,1.4)*fr;y=y-k*bag*.16;b2=g_(z+2.1,.16)*g_(ax-3.2,1.3)*fr;y=y+k*b2*.10
    cr=sm((ax-5.1)/.4)*(1-sm((ax-6.6)/.5))*g_(z+.1,1.3)*(y<-1);y=y+k*cr*.05*np.sin((z-.0)*7+ax*2)
    jl=g_(z+8.4,1.3)*g_(ax-3.6,1.3);z=z-k*jl*.45;x=x+s*k*jl*.18;ho=g_(ax-4.1,1.3)*g_(z+4.7,1.5)*fr;y=y+k*ho*.42;ck=sm((-9.8-z)/1.2)*(1-sm((-15-z)/2))*g_(ax-1.2,.5)*(y<0);y=y-k*ck*.35
    n=g_(z+3.4,1.5)*g_(x,1.6)*sm((-y-7)/1);y=y-k*n*.28;x=x*(1+.10*k*n);return np.stack([x,y,z],1)
W={'maya':lambda v:woman(v),'granny':lambda v:age(woman(v,1),1.0),'owen':lambda v:age(v,1.0)}
if __name__=='__main__':
    g,d,l=D.head();v,fa=mesh(g,d);v=relax(v,fa,2);ix=tuple(np.clip(((v-g.lo)/g.h).round().astype(int),0,np.array(g.n)-1).T);lip=np.broadcast_to(l,g.n)[ix];b=D.warp(v)
    for k,w in W.items(): q=w(b);np.savez(f'head_{k}.npz',v=q.astype(np.float32),f=fa,lip=lip);print(k,q.shape)
    g,d,l=D.head(.34);v,fa=mesh(g,d);v=relax(v,fa,1);ix=tuple(np.clip(((v-g.lo)/g.h).round().astype(int),0,np.array(g.n)-1).T);lip=np.broadcast_to(l,g.n)[ix];b=D.warp(v)
    for k,w in (W|{'man':lambda v:v}).items(): q=w(b);keep=(q[:,2]>-19)[fa].all(1);np.savez(f'low_{k}.npz',v=q.astype(np.float32),f=fa[keep],lip=lip);print('low',k,q.shape)
