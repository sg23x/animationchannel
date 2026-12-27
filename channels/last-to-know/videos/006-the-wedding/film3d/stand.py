"""the bride stands: her dress and veil in a light wind. 144 pictures that can be used again and again"""
import numpy as np,ctypes,sys,dress
from gait import sm,TH,SH,FPS,ankle
from dress import rot,F
def frames(t):
    D={};sw=.6*np.sin(t*.9);hz=93.+.25*np.sin(t*1.6);D['hip']=np.array([sw,0.,hz]);D['twist']=.02*np.sin(t*.7);D['roll']=.012*np.sin(t*.9);D['lean']=.02+.012*np.sin(t*1.6);D['ctwist']=-.02*np.sin(t*.7);D['look']=0;J=[]
    for s in(0,1):
        sg=-1 if s==0 else 1;b=np.array([sg*6.5,13.,1.2]);p=.06;a=ankle(b,p);h=D['hip']+np.array([sg*8.5,0,0]);d=a-h;l=min(np.linalg.norm(d),TH+SH-.3);u=d/np.linalg.norm(d);f=np.array([0,1.,.1]);f-=u*(f@u);f/=np.linalg.norm(f);x=(TH**2-SH**2+l*l)/(2*l);J.append((h,h+u*x+f*np.sqrt(max(TH**2-x*x,0)),h+u*l,b,p,l))
    D['legs']=J;pel=rot('z',D['twist'])@rot('x',-D['lean']*.55);che=rot('z',D['ctwist'])@rot('x',-D['lean']);h=D['hip'];w=h+pel@np.array([0,0,13.]);D['P']=(h,pel);D['C']=(w,che);D['H']=(w+che@np.array([0,0,32.])+che@np.array([0,-1.5,6.]),rot('x',-D['lean']*.5));return D
def hands(t,D): return [D['hip']+np.array([s*24.,4.,2.]) for s in(-1,1)]
if __name__=='__main__':
    dress.L=dress.L or ctypes.CDLL('./cloth.so');L=dress.L;P,B8=dress.P,dress.B8;L.sim.argtypes=[ctypes.c_int]*3+[P,P,B8,P]+[ctypes.c_int]*2+[ctypes.c_float,ctypes.c_int,P,P]+[ctypes.c_float]*6+[P];dress.PRE=70
    ts,A,V,n,R,RV=dress.run(144,frames=frames,hands=hands,T0=0.,free=True,wind=(55,-70,8));off=np.array([0,0,80.]);D={k:np.round((v-off)/.005) for k,v in(('dress',A),('veil',V))};print({k:abs(v).max() for k,v in D.items()});np.savez_compressed('cloth_s.npz',ts=ts,n=n,**{k:v.astype(np.int16) for k,v in D.items()})
