"""small things of the film: ribbon, table, ring, wasp, laptop, cake, truck, beach"""
import numpy as np,math;from look import *;import world as W,set3 as S3,bride as BR,eyes as E,props as PR
F=np.float32;DK=W.DECK
def setv(o,v): o.data.vertices.foreach_set('co',np.asarray(v,F).ravel());o.data.update()
class Ribbon:
    """a satin bow whose two tails fly in the wind. p: the knot"""
    def __init__(s,p,L=34.,w=3.4,col=(.80,.77,.72),dir=(-.8,-.6,0),seed=0):
        s.p,s.L,s.w,s.d=np.array(p,float),L,w,np.array(dir,float)/np.linalg.norm(dir);m=bpy.data.materials.get('satinb') or mat('satinb',col,.32,Sheen_Weight=.5,Subsurface_Weight=.1);s.T=[];s.k=seed
        for i in range(2): v,f=s.tail(0,i);o=add('tail',v,f,m);o.modifiers.new('s','SOLIDIFY').thickness=.08;s.T.append(o)
        for g in(-1,1):
            u,t=np.meshgrid(np.linspace(0,1,40),np.linspace(-1,1,9),indexing='ij');a=u*2*np.pi;r=6.5*np.sin(a/2);X=g*r*np.abs(np.cos((a-np.pi)/2*.55));Z=2.6*np.sin(a)*np.sin(a/2)+1.2;Y=t*w*.5*(.35+.65*np.sin(a/2));v,f=S3.grid(X,Y-1.,Z);o=add('bow',v+s.p,f,m);o.modifiers.new('s','SOLIDIFY').thickness=.08
        v,f=E.ball(20,16,1.);add('knot',v*[1.5,1.3,1.4]+s.p+[0,-1,0],f,m)
    def tail(s,t,i):
        n=70;u=np.linspace(0,1,n);k=s.k+i*2.1;g=.75+.25*np.sin(t*1.1+k);lift=(.10+.26*g)*(1-.25*i);y=u*s.L*(1-.18*i);ph=6.5*t-u*9+k;am=(1.+4.2*u)*u**.6;d=s.d;side=np.cross(d,[0,0,1.]);c=s.p+d*(y*np.cos(lift*1.2))[:,None]*1.+np.array([0,0,1.])*(-y*(.95-1.5*lift)+.7*am*np.sin(ph))[:,None]*1.+side*(am*.8*np.sin(ph*.8+1))[:,None];c=s.p+(c-s.p)*(y/np.maximum(np.linalg.norm(c-s.p,axis=1),1e-3))[:,None]
        T=np.gradient(c,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;N=np.cross(T,side);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;tw=.5*np.sin(ph*.6+k)*u;B=side*np.cos(tw)[:,None]+N*np.sin(tw)[:,None];q=np.linspace(-.5,.5,7);V=c[:,None]+B[:,None]*(q*s.w)[None,:,None];V=V+T[:,None]*((np.abs(q)*2*1.6*np.exp(-((1-u)*14))[:,None]))[...,None];a,b=np.meshgrid(np.arange(n-1),np.arange(6),indexing='ij');return V.reshape(-1,3),np.stack([a*7+b,(a+1)*7+b,(a+1)*7+b+1,a*7+b+1],-1).reshape(-1,4)
    def pose(s,t):
        for i,o in enumerate(s.T): setv(o,s.tail(t,i)[0])
def table(c,r=30.,h=78.):
    """round table with a white cloth. returns the height of its top"""
    n=160;a=np.linspace(0,2*np.pi,n,endpoint=False);R=[];Z=[]
    for q in np.linspace(0.,1,10): R.append(np.full(n,r*q));Z.append(np.zeros(n))
    for q in np.linspace(.02,1,24): R.append(r+1.2*min(q*8,1)+q*(4.+3.4*np.sin(a*11+.7*np.sin(a*3)))*1.);Z.append(np.full(n,-q*h*.72))
    R,Z=np.array(R),np.array(Z);v=np.stack([c[0]+R*np.cos(a),c[1]+R*np.sin(a),c[2]+h+Z],-1).reshape(-1,3);m=len(R);i,j=np.meshgrid(np.arange(m-1),np.arange(n),indexing='ij');f=np.stack([i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n],-1).reshape(-1,4);add('tcloth',v,f,mat('tcloth',(.82,.80,.76),.85,Sheen_Weight=.3));return c[2]+h
def lay(P,p,yaw=0.):                                                       # a phone flat on its back, screen up
    for o in P: o.location=p;o.rotation_euler=(-math.pi/2,0,yaw)
