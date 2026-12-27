import act,numpy as np;import ctypes,dress
dress.L=dress.L or ctypes.CDLL('/tmp/b3/run/cloth.so');L=dress.L;P,B8=dress.P,dress.B8;L.sim.argtypes=[ctypes.c_int]*3+[P,P,B8,P]+[ctypes.c_int]*2+[ctypes.c_float,ctypes.c_int,P,P]+[ctypes.c_float]*6+[P]
NF=46;ts,A,V_,n,R,RV=dress.run(NF,frames=act.frames,hands=act.hands,T0=-.12,hole=(-36,36,14,81,act.SNAP+.12))
off=np.array([0,20,50.]);D={k:np.round((v-off)/.005) for k,v in(('dress',A),('veil',V_))};print({k:abs(v).max() for k,v in D.items()});np.savez_compressed('cloth_f.npz',ts=ts,n=n,**{k:v.astype(np.int16) for k,v in D.items()})
