import os,sys;os.chdir('/tmp/rig');sys.path.insert(0,'/tmp/rig')
import cv2,numpy as np
from puppet import key,sm,lp,tps,f32
W,H=1920,804;I=cv2.imread('hands2_4x.png');K=I.shape[1]/1280     # points in units of 1280
GX,GY=np.meshgrid(np.arange(W,dtype=f32),np.arange(H,dtype=f32));NG=(97,41);SG=np.meshgrid(np.linspace(0,W-1,NG[0]),np.linspace(0,H-1,NG[1]))
# point, how it moves in a squeeze (dx,dy), how much it breathes
P=[(470,205,2,-4,1),(520,185,2,-8,1),(575,178,0,-11,1),(620,176,-6,-10,1),(668,190,-13,2,1),(705,215,-17,12,1),(738,240,-20,18,1),(764,250,-22,20,1),(700,284,-17,20,1),(640,268,-8,14,1),(560,262,0,6,1),(500,300,3,2,1),
 (590,155,4,7,1),(615,143,4,9,1),(660,160,2,11,1),(700,155,-1,12,1),(730,190,-4,12,1),                                   # knuckles over the top
 (775,262,-9,8,1),(800,250,-8,8,1),(830,280,-3,6,1),(890,318,9,-4,1),(903,335,12,-6,1),(880,380,7,-2,1),(840,350,-1,2,1),(845,330,1,1,1),  # her hand gives way
 (905,435,-30,-12,1),(885,480,-28,-14,1),(840,530,-24,-14,1),(800,600,-16,-10,1),(850,590,-20,-12,1),(800,525,-12,-8,1),(870,425,-13,-8,1),   # his fingers close from behind
 (480,430,8,1,1),(470,350,6,1,1),(620,330,1,8,1),(700,340,-6,6,1),(560,400,5,3,1),(660,420,-2,2,1),(740,440,-9,0,1),(780,500,-9,-3,1),
 (640,365,0,3,1),(520,440,4,1,1),(760,470,-7,-1,1),(780,600,-6,-3,1),(600,560,1,0,1),(450,620,1,0,1),(700,600,-3,0,1),
 (340,330,5,-2,1),(290,440,4,0,1),(380,460,5,0,1),(410,560,3,0,1),(350,640,2,0,1),(240,370,3,-1,1),(200,480,2,0,1),(230,620,1,0,1),(90,480,1,0,1),(80,680,0,0,1),(150,380,2,-1,1),
 (230,100,0,0,.3),(300,250,0,0,.35),(470,60,0,0,.3),(560,90,0,0,.3),(840,120,0,0,.3),(900,250,0,0,.25),(960,450,0,0,.3),(1010,620,0,0,.3),(60,100,0,0,.3),(90,300,0,0,.35),(1100,180,0,0,0),(1250,120,0,0,0),(1100,360,0,0,0),(1270,380,0,0,0),(1150,560,0,0,0),(1270,700,0,0,0),(1000,60,0,0,0),(1270,20,0,0,0),(1000,250,0,0,.1)]
P=np.float32(P);S=P[:,:2]*K
def grip(t,T):
    g=0
    for i,a in enumerate(T):
        u=t-a;h=(.92,.95,1.18)[i];up,ho,dn=.13,(.10,.10,.30)[i],(.26,.26,.6)[i]
        if 0<u<up+ho+dn: g=max(g,h*(float(sm(u/up)) if u<up else 1 if u<up+ho else 1-float(sm((u-up-ho)/dn))))
    return g
def soft(a,b,rx,ry,c,k,an=0):                                     # a soft spot in units of the picture
    x,y=(a-c[0])/k,(b-c[1])/k;X,Y=GX-W/2-x,GY-H/2-y;r=np.radians(an);U,V=X*np.cos(r)+Y*np.sin(r),-X*np.sin(r)+Y*np.cos(r);return np.exp(-((U*k/rx)**2+(V*k/ry)**2))
NO=[np.random.RandomState(9+i).normal(0,2.6,(H,W,1)).astype(f32) for i in range(5)];VG=(1-.30*(((GX-W*.52)/(W*.55))**2*.6+((GY-H*.45)/(H*.62))**2*.45).clip(0,1))[...,None].astype(f32)
def frame(t,T=(1.55,2.17,2.79),end=4.4):
    g=grip(t,T);b=np.sin(t*1.75);u=float(sm(t/end));w=lp(1075,960,u)-9*g;cx=lp(622,612,u)+2.2*np.sin(t*.9);cy=lp(352,340,u)+1.8*np.sin(t*1.2)+1.6*g*np.sin(t*47);k=w/W
    tr=.55*g*np.sin(t*61);D=P[:,:2]+P[:,2:4]*g*1.0+np.c_[P[:,4]*(1.1*np.sin(t*.8)+tr),P[:,4]*(3.4*b+tr*.6)];D=D*K
    x,y=(cx+(SG[0]-W/2)*k)*K,(cy+(SG[1]-H/2)*k)*K;m=cv2.resize(tps(D.astype(f32),S,x,y,reg=.6),(W,H),interpolation=cv2.INTER_CUBIC)
    X,Y=m[...,0]/K,m[...,1]/K;sea=np.clip((X-905)/30,0,1)*np.clip((Y-205)/25,0,1)*np.clip((345-Y)/15,0,1);m[...,0]+=sea*(2.2*np.sin(Y*.35+t*2.6)+1.4*np.sin(X*.08-t*2))*K*.5;m[...,1]+=sea*1.2*np.sin(X*.09+t*2.2)*K*.5
    o=cv2.remap(I,m[...,0],m[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(f32);c=(cx,cy);q=min(1,g)
    # what pressure does: a dark line where the skin gives way, light on the stretched knuckles, blood out of her fingers
    d=.34*q*soft(716,291,50,8,c,k,26)+.42*q*soft(640,283,60,9,c,k,-6)+.45*q*soft(852,436,12,60,c,k,24)+.12;d=d-.12
    o*=(1-np.clip(d,0,.8))[...,None];l=q*(.20*soft(575,196,46,12,c,k,-8)+.17*soft(700,232,30,11,c,k,32)+.13*soft(640,172,26,10,c,k)+.15*soft(845,345,26,34,c,k));o=o+(255-o)*l[...,None]*np.float32([.62,.8,1])
    # tendons, drawn line by line
    if False:
        lay=np.zeros((H,W),f32);tr2=lambda p:((np.array(p)-c)/k+[W/2,H/2])
        for a,e,bow in(((330,452),(452,300),-10),((352,500),(470,372),-9),((300,420),(420,262),-8),((372,548),(462,452),-6)):
            A,E=np.array(a,float),np.array(e,float);n=np.array([-(E-A)[1],(E-A)[0]])/np.linalg.norm(E-A);U=np.linspace(0,1,24);C=np.array([tr2(A+(E-A)*v+n*bow*4*v*(1-v)) for v in U]);N=np.gradient(C,axis=0);N=np.c_[-N[:,1],N[:,0]]/np.linalg.norm(N,axis=1)[:,None];h=(np.sin(U*np.pi)**.8*3.6)[:,None];cv2.fillPoly(lay,[np.int32(np.r_[C+N*h,(C-N*h)[::-1]]*16)],1.,cv2.LINE_AA,4)
        o=o*(1-lay[...,None]*q*.72)
    fl=np.exp(-(((GX-W*1.0)/760)**2+((GY+40)/420)**2))[...,None]*(.10+.02*np.sin(t*1.4));o=o+(255-o)*fl*np.float32([.35,.66,1.0]);o=o*VG+NO[int(t*12)%5];return np.clip(o,0,255).astype(np.uint8)
if __name__=='__main__': cv2.imwrite(sys.argv[1],np.vstack([np.hstack([cv2.resize(frame(float(x)),(960,402),interpolation=cv2.INTER_AREA) for x in sys.argv[i:i+2]]) for i in range(2,len(sys.argv),2)]))
