"""she steps, the boards give way, she falls on one knee. y forward, floor = 0, the hole lies at y 12 to 82"""
import sys;sys.path[:0]=['/tmp/b3/run','/tmp/b3','.'];import numpy as np
from gait import sm,TH,SH,FPS
from dress import rot
LAND,CREAK,SNAP=.50,.66,.80;HOLE=(12.,83.)                                  # seconds
def fall(t,z0,g=981.,z1=-1e9,t0=SNAP): u=max(t-t0,0);return max(z0-.5*g*u*u,z1)
def frames(t):
    q=sm(t/LEAD) if 0 else sm((t+.25)/(LAND+.25));D={}
    # right foot (stays), left foot (steps into the hole)
    kn=sm((t-SNAP-.02)/.34);A=np.array([5.5,-28.,1.2]);pa=.12+.85*sm((t-.05)/.6)+.45*kn
    by=-62+107*(q*.6+.4*np.clip((t+.25)/(LAND+.25),0,1));bz=1.2+11*np.sin(np.pi*np.clip((t+.25)/(LAND+.25),0,1))**1.1;pb=.55*(1-sm((t+.25)/.35))+.02
    if t>=LAND: by=45.;bz=1.2;pb=.02+.06*sm((t-LAND)/.1)
    if t>CREAK: bz-=1.6*sm((t-CREAK)/.10)+.8*np.sin((t-CREAK)*60)*np.exp(-(t-CREAK)*9)*(t<SNAP)
    hz=95-2.0*np.sin(np.pi*np.clip((t+.1)/.7,0,1));hy=-24+32*sm((t+.25)/1.0);u=max(t-SNAP,0)
    if u>0:
        bz=max(-.4-.5*981*u*u,-41+4*np.exp(-(max(u-.29,0))*7)*np.cos(max(u-.29,0)*22)-4*0);pb=.08+.9*sm(u/.25)
        z1=50.5;zf=93.5-.5*830*u*u;ti=np.sqrt(2*(93.5-z1)/830);hz=zf if u<ti else z1-3.2*np.exp(-(u-ti)*9)*np.sin((u-ti)*20);hy=8-0*sm(u/.35)
    B=np.array([-5.5,by-8*sm(u/.3),bz]);tw=.10*np.cos(q*np.pi)*(1-kn);D['hip']=np.array([1.5*np.cos(q*np.pi)-1.0*kn,hy,hz]);D['twist']=tw;D['roll']=-.05*np.sin(np.pi*q)+.10*kn;D['lean']=.07+.45*sm(u/.4);D['ctwist']=-tw;D['look']=0
    from gait import ankle
    J=[]
    for s,(b,p) in enumerate(((B,pb),(A,pa))):
        a=ankle(b,p);sg=-1 if s==0 else 1;h=D['hip']+np.array([sg*8.5*np.cos(tw),sg*8.5*np.sin(tw),sg*8.5*D['roll']]);d=a-h;l=np.linalg.norm(d)
        if l>TH+SH-.4: a=h+d/l*(TH+SH-.4);b=a-(ankle(b,p)-b);d=a-h;l=TH+SH-.4
        if l<9: l=9
        uu=d/np.linalg.norm(d);f=np.array([0,1.,.15]);f-=uu*(f@uu);f/=np.linalg.norm(f);x=(TH**2-SH**2+l*l)/(2*l);k=h+uu*x+f*np.sqrt(max(TH**2-x*x,0));J.append((h,k,a,b,p,l))
    D['legs']=J;pel=rot('z',tw)@rot('y',D['roll']*.8)@rot('x',-D['lean']*.55);che=rot('z',-tw)@rot('x',-D['lean']);h=D['hip'];w=h+pel@np.array([0,0,13.]);D['P']=(h,pel);D['C']=(w,che);hea=rot('x',-D['lean']*.8);D['H']=(w+che@np.array([0,0,32.])+che@np.array([0,-1.5,6.]),hea);return D
def hands(t,D):
    O=[]
    for s in(-1,1): p=D['hip']+D['P'][1]@np.array([s*24.,12.,6.]);O.append(p)
    return O
if __name__=='__main__':
    import cv2;W=np.zeros((330,2000,3),np.uint8)+30
    for n,t in enumerate(np.linspace(-.1,1.5,16)):
        D=frames(t);o=60+n*122;cv2.line(W,(o-40,250),(o+12,250),(90,90,90),1);cv2.line(W,(o+83,250),(o+88,250),(90,90,90),1)
        for s,c in((0,(255,160,60)),(1,(80,200,255))):
            h,k,a,b,p,l=D['legs'][s];P=[(int(o+q[1]),int(250-q[2]*1.6)) for q in(h,k,a,b)]
            for q,r in zip(P,P[1:]): cv2.line(W,q,r,c,3,cv2.LINE_AA)
        cv2.putText(W,'%.2f'%t,(o-30,20),0,.45,(200,)*3,1)
    cv2.imwrite('g.png',W);print([round(frames(t)['legs'][1][1][2],1) for t in(.8,1.0,1.1,1.2,1.4)])
