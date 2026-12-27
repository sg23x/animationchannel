"""dress and veil: pinned to her waist, hands and hair, everything else is left to the cloth solver"""
import numpy as np,ctypes,time
from gait import *
L=ctypes.CDLL('./cloth.so') if __name__=='__main__' else None;P=np.ctypeslib.ndpointer(np.float32,flags='C');B8=np.ctypeslib.ndpointer(np.uint8,flags='C')
if L: L.sim.argtypes=[ctypes.c_int]*3+[P,P,B8,P]+[ctypes.c_int]*2+[ctypes.c_float,ctypes.c_int,P,P]+[ctypes.c_float]*6+[P]
F=np.float32
def rot(ax,a):
    c,s=np.cos(a),np.sin(a);return np.array({'x':[[1,0,0],[0,c,-s],[0,s,c]],'y':[[c,0,s],[0,1,0],[-s,0,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[ax])
PRE=30                                                                    # pictures to settle before the film begins
def frames(t):
    """turning points of the body: pelvis, chest, head. Each is (origin, matrix)"""
    D=body(t);pel=rot('z',D['twist'])@rot('y',D['roll']*.8)@rot('x',-D['lean']*.55);che=rot('z',D['ctwist'])@rot('y',-D['roll']*.5)@rot('x',-D['lean']);hea=rot('z',D['ctwist']+D['look'])@rot('x',-D['lean']*.35);h=D['hip'];w=h+pel@np.array([0,0,13.]);c=w+che@np.array([0,0,32.]);D.update(P=(h,pel),C=(w,che),H=(c+che@np.array([0,-1.5,6.]),hea));return D
def hands(t,D):
    """both hands hold the dress in front of the hips and swing a little with the chest"""
    O=[]
    for s in(-1,1): w,c=D['C'];p=D['hip']+D['P'][1]@np.array([s*23.,13.+4*np.sin(2*np.pi*t/T)*s,-4+2.0*np.sin(4*np.pi*t/T+.6)]);O.append(p)
    return O
def run(NF,nu=200,nv=84,sub=26,frames=frames,hands=hands,T0=2*T,hole=None,letgo=None,free=False,wind=(60,-40,10)):
    N=PRE+NF;ts=[(i-PRE)/FPS+T0 for i in range(N)]
    if hole:
        for k,x in zip(('HX0','HX1','HY0','HY1'),hole[:4]): ctypes.c_float.in_dll(L,k).value=x
        ctypes.c_int.in_dll(L,'HF').value=PRE+int(hole[4]*FPS)
    a=np.arange(nu)/nu*2*np.pi;v=np.arange(nv)/(nv-1);LEN=100.
    r=np.array([[ (12.3+ (60-12.3)*q**.85),(9.6+(60-9.6)*q**.85)] for q in v]);X=r[:,:1]*np.cos(a)[None];Y=r[:,1:]*np.sin(a)[None];Z=-LEN*np.broadcast_to(v[:,None],X.shape);R=np.stack([X,Y,Z],-1).reshape(-1,3).astype(F)
    fix=np.zeros(nu*nv,np.uint8);fix[:nu]=1;fix[nu:2*nu]=1;grab=[]
    for s in(() if free else (-1,1)):
        an=np.arctan2(13.,s*23.)%(2*np.pi);iu=int(round(an/(2*np.pi)*nu));iv=int(.44*nv);g=[(iu+k)%nu+(iv+j)*nu for k in range(-5,6) for j in range(-1,2)];fix[g]=1;grab.append((np.array(g),R[iu%nu+iv*nu]))
    Pn=np.zeros((N,nu*nv,3),F);Cp=[];
    for i,t in enumerate(ts):
        D=frames(t);h,M=D['P'];w=D['C'][0];Pn[i]=(R@M.T)+w-np.array([0,0,0]);Hn=hands(t,D)
        ease=sm(i/18)
        for (g,c),p in zip(grab,Hn): q=R[g]-c;q=q*np.array([.30,.45,.5]);tar=p+q@M.T;Pn[i][g]=Pn[i][g]*(1-ease)+tar*ease
        K=[]
        for hh,k,an,b,p,l in D['legs']: K+=[(hh,k,10.0,9.0),(k,k+(an-k)*.35,9.0,6.6),(k,an,6.8,5.0),(an,b,5.2,4.2)]
        K+=[(h+M@np.array([-7,-1.5,2]),h+M@np.array([7,-1.5,2]),12.6,12.6),(h+M@np.array([0,0,3]),h+M@np.array([0,0,11]),12.4,11.0)];Cp.append([list(x)+list(y)+[ra,rb] for x,y,ra,rb in K])
    Cp=np.array(Cp,F);W=np.tile(F(list(wind)),(N,1));out=np.zeros((N,nu*nv,3),F);x=Pn[0].copy();t0=time.time()
    L.sim(nu,nv,1,R,Pn.copy(order='C'),fix,x,N,sub,1/FPS,Cp.shape[1],Cp,W,.020,2e-7,6e-6,.8,260.,1.5,out);print('dress',round(time.time()-t0,1),'s',np.isnan(out).any(),np.abs(np.diff(out,axis=0)).max())
    # veil
    vu,vv=70,96;u=np.linspace(-1,1,vu);q=np.linspace(0,1,vv)[:,None];VL=112.;Wd=9+46*q**.8;RV=np.stack([u*Wd,-0*q-3*(1-u**2)*np.ones_like(q),-VL*q*np.ones_like(u)],-1).reshape(-1,3).astype(F);fv=np.zeros(vu*vv,np.uint8);fv[:vu]=1;PV=np.zeros((N,vu*vv,3),F);CV=[]
    for i,t in enumerate(ts):
        D=frames(t);o,M=D['H'];comb=np.stack([u*7.4,-6.8-3.2*np.sqrt(np.clip(1-(u*.9)**2,0,1)),13.5-1.6*u**2+0*u],-1);PV[i]=(RV@M.T)*1+o+M@np.array([0,-14.,13.]);PV[i][:vu]=comb@M.T+o
        w,c=D['C'];h,pm=D['P'];K=[(o+M@np.array([0,0,7.]),o+M@np.array([0,-1.5,9.]),9.6,10.),(w+c@np.array([-11,0,27]),w+c@np.array([11,0,27]),9.5,9.5),(w+c@np.array([0,0,2]),w+c@np.array([0,0,22]),11.5,12.5),(h+pm@np.array([0,-3,0]),h+pm@np.array([0,-8,-30]),16,20)]
        for s in(-1,1): K+=[(w+c@np.array([s*17,0,27]),hands(t,D)[0 if s<0 else 1]*.5+(w+c@np.array([s*17,0,27]))*.5+np.array([s*6,-7,0]),6,5)]
        CV.append([list(x)+list(y)+[ra,rb] for x,y,ra,rb in K])
    CV=np.array(CV,F);ov=np.zeros((N,vu*vv,3),F);x=PV[0].copy();L.sim(vu,vv,0,RV,PV,fv,x,N,sub,1/FPS,CV.shape[1],CV,W,.040,2e-7,1.2e-6,.8,0.,2.0,ov);print('veil',np.isnan(ov).any(),np.abs(np.diff(ov,axis=0)).max())
    return ts[PRE:],out[PRE:],ov[PRE:],(nu,nv,vu,vv),R,RV
if __name__=='__main__':
    ts,A,V_,n,R,RV=run(72);np.savez('cloth_run.npz',ts=ts,dress=A,veil=V_,n=n,R=R,RV=RV)
