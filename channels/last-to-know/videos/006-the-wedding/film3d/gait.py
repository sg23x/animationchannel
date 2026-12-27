"""how she runs. Feet stand still on the boards while they carry her, everything else follows. cm, z up, floor = 0, she runs towards +y"""
import numpy as np
sm=lambda x:(lambda x:x*x*(3-2*x))(np.clip(x,0,1))
FPS=24;T=.70;V=300.;DUTY=.36;STEP=V*T/2;TH,SH=43.,41.;ANK=13.                    # one double step, speed, share on the ground, thigh, shin, ankle over the floor in heels
def foot(t,s):
    """ball of the foot, ankle, pitch of the shoe. s=0 left, 1 right"""
    ph=t/T+.5*s;k=np.floor(ph);u=ph-k;y0=V*T*(k-.5*s)+24;y1=y0+V*T;x=(-1 if s==0 else 1)*5.5
    if u<DUTY: q=u/DUTY;pit=.10+.75*sm((q-.45)/.55);return np.array([x,y0,1.2]),pit                       # planted, the heel comes up
    q=(u-DUTY)/(1-DUTY);y=y0+(y1-y0)*(sm(q)*.55+.45*q**1.15);z=1.2+38*np.sin(np.pi*min(1,q**.72))**1.25*(1-.35*q)+0*q;pit=.85+.75*np.sin(np.pi*min(1,q*1.25)) if q<.8 else .85*(1-sm((q-.75)/.25))+.10;pit=.85*(1-sm((q-.55)/.45))+.10*sm((q-.55)/.45)+.75*np.sin(np.pi*np.clip(q*1.5,0,1));return np.array([x,y,z]),pit
def ankle(b,p): # shoe: from the ball back and up to the ankle. pitch turns the shoe round the ball
    a=np.array([0,-13.5,11.8]);c,s=np.cos(-p+.0),np.sin(-p+.0);c,s=np.cos(p),np.sin(p);return b+np.array([0,a[1]*c+a[2]*s,-a[1]*s+a[2]*c])
def body(t):
    ph=t/T;w=2*np.pi;D={};bob=3.4*np.cos(2*w*(ph-DUTY/2-.0)+np.pi);D['hip']=np.array([1.6*np.sin(w*(ph-DUTY/2)+np.pi/2)*-1,V*t+3*np.sin(2*w*ph),90+bob])
    D['twist']=.13*np.sin(w*ph+.3);D['roll']=.07*np.cos(w*(ph-DUTY/2));D['lean']=.20+.03*np.sin(2*w*ph);D['ctwist']=-.17*np.sin(w*ph+.1);D['look']=-.8*D['ctwist']
    J=[]
    for s in(0,1):
        b,p=foot(t,s);a=ankle(b,p);h=D['hip']+np.array([(-1 if s==0 else 1)*8.5*np.cos(D['twist']),(-1 if s==0 else 1)*8.5*np.sin(D['twist']),(-1 if s==0 else 1)*8.5*D['roll']]);d=a-h;l=np.linalg.norm(d);L=min(l,TH+SH-.3)
        if l>L: a=h+d/l*L if b[2]>1.3 else a
        d=a-h;l=min(np.linalg.norm(d),TH+SH-.05);u=d/np.linalg.norm(d);f=np.array([0,1.,.25]);f-=u*(f@u);f/=np.linalg.norm(f);x=(TH**2-SH**2+l*l)/(2*l);kn=h+u*x+f*np.sqrt(max(TH**2-x*x,0));J.append((h,kn,a,b,p,np.linalg.norm(a-h)))
    D['legs']=J;return D
if __name__=='__main__':
    import cv2;W=np.zeros((420,1800,3),np.uint8)+30;mx=0
    for i in range(18):
        t=1+i/24;D=body(t);o=60+i*98
        for s,c in((0,(255,160,60)),(1,(80,200,255))):
            h,k,a,b,p,l=D['legs'][s];mx=max(mx,l);P=[(int(o+(q[1]-V*t)*1.),int(330-q[2]*1.6)) for q in(h,k,a,b)]
            for q,r in zip(P,P[1:]): cv2.line(W,q,r,c,3,cv2.LINE_AA)
        hp=D['hip'];sh=hp+np.array([0,np.sin(D['lean'])*48,np.cos(D['lean'])*48]);cv2.line(W,(int(o+(hp[1]-V*t)),int(330-hp[2]*1.6)),(int(o+(sh[1]-V*t)),int(330-sh[2]*1.6)),(200,200,200),3,cv2.LINE_AA)
    cv2.line(W,(0,330),(1800,330),(90,90,90),1);cv2.imwrite('g.png',W);print('longest leg',mx,'of',TH+SH)
