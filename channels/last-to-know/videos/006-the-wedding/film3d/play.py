"""acting: each string gets targets, a spring pulls it there. Fast start, a little too far, settle. Never even, never slow"""
import numpy as np
SP=dict(head=(2.6,.62),gx=(9,.85),gy=(9,.85),blink=(0,0),jaw=(8,.8),corner=(5,.8),pucker=(7,.8),lift=(7,.8),smile=(3.2,.8),bin=(4.5,.6),bout=(4.5,.6),frown=(4,.7),wide=(6,.6),squint=(4,.8),breath=(1.6,.8),lean=(1.9,.6),pos=(1.7,.6))
def spring(T,x0,f,z,h):
    x=np.array(x0,float);v=x*0;w=2*np.pi*f;o=[]
    for i in range(len(T)): v=v+h*(w*w*(T[i]-x)-2*z*w*v);x=x+h*v;o.append(x.copy())
    return np.array(o)
class Act:
    def __init__(s,D,keys,blinks=(),seed=1,H=480):
        s.H=H;n=int(D*H)+H;t=np.arange(n)/H-.5;s.c={};rs=np.random.RandomState(seed)
        for k,L in keys.items():
            v=np.array([np.atleast_1d(q[1]) for q in L],float);i=np.searchsorted([q[0] for q in L],t,side='right')-1;T=v[np.maximum(i,0)];f,z=SP[k];s.c[k]=spring(T,T[0],f,z,1/H)
        nz=lambda f,a:a*sum(np.sin(2*np.pi*f*m*t+rs.uniform(0,6))/m for m in(1,1.7,2.9))
        if 'head' in s.c: s.c['head']+=np.stack([nz(.33,.008),nz(.27,.007),nz(.29,.011)],-1);s.lag=spring(s.c['head'],s.c['head'][0],2.5,.42,1/H)
        sac=np.zeros((n,2));a=0
        while a<n: b=a+int(H*rs.uniform(.35,.9));sac[a:b]=rs.normal(0,.016,2);a=b                      # eyes are never still
        sac=spring(sac,sac[0],14,.9,1/H);s.c['gx']=s.c.get('gx',np.zeros((n,1)))+sac[:,:1];s.c['gy']=s.c.get('gy',np.zeros((n,1)))+sac[:,1:]*.6
        b=np.zeros(n)
        for q in blinks: u=t-q;b=np.maximum(b,np.where(u<0,0,np.where(u<.07,u/.07,np.where(u<.10,1,np.clip(1-(u-.10)/.15,0,1)))));
        s.c['blink']=(b*b*(3-2*b))[:,None]
    def at(s,t):
        i=np.clip((t+.5)*s.H,0,len(s.lag)-1.001);a=int(i);u=i-a;m=lambda c:c[a]*(1-u)+c[a+1]*u;k={n:(m(c) if c.shape[1]>1 else float(m(c)[0])) for n,c in s.c.items()};return k,m(s.lag)
