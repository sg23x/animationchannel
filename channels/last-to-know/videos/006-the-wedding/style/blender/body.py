"""his clothes: every layer is a shell around the body, cut out with patterns like a tailor does"""
from sdf import *
import bpy
from scipy.ndimage import map_coordinates,gaussian_filter
def poly(X,Z,P):                                                     # distance to a flat pattern piece
    P=np.array(P,f);d=None;s=1.
    for i in range(len(P)):
        a,b=P[i],P[i-1];e=b-a;wx,wz=X-a[0],Z-a[1];t=np.clip((wx*e[0]+wz*e[1])/(e@e),0,1);q=(wx-e[0]*t)**2+(wz-e[1]*t)**2;d=q if d is None else np.minimum(d,q);c1,c2,c3=Z>=a[1],Z<b[1],e[0]*wz>e[1]*wx;s=s*np.where((c1&c2&c3)|(~c1&~c2&~c3),-1.,1.)
    return s*np.sqrt(d)
R0=np.random.RandomState(3);NZ=[gaussian_filter(R0.normal(0,1,(48,48,48)),1.6,mode='wrap') for _ in range(4)];NZ=[(n/n.std()).astype(f) for n in NZ]
def noise(v,sc,k=0): return map_coordinates(NZ[k],((v/np.array(sc))%48).T,order=1,mode='grid-wrap')
def torso(g):
    m=lambda s,p:(p[0]*s,p[1],p[2]);d=ell(g,(0,3.5,-39),(16.5,10.6,21));d=both(lambda s:ell(g,m(s,(7.2,-2.2,-33)),(8.2,5.5,7.0)),g,d,4)
    d=U(d,path(g,[(-17.5,4,-25.2),(-6,4.2,-20.8),(6,4.2,-20.8),(17.5,4,-25.2)],[5.2,4.2,4.2,5.2],3),5);d=both(lambda s:path(g,[m(s,(19,4,-26.5)),m(s,(22,4.5,-44)),m(s,(23,2,-66))],[5.6,5.0,4.4]),g,d,3);return d
def neck(g): return path(g,[(0,1.7,-8),(0,2.0,-13),(0,2.6,-24)],[4.6,4.7,6.2],1)
def clothes(h=.2):
    g=G((-29,-13,-52),(29,19,-10),h);T=torso(g);N=neck(g);X,Z=g.x,g.z;fr=g.y-3;O={}
    sh=lambda F,a,b:np.maximum(a-F,F-b);cut=lambda d,p,k=.25:I(d,p,k)
    B=U(T,np.where(g.z<-15,N,9),3)
    op=np.maximum(poly(X,Z,[(-3.9,-13),(3.9,-13),(1.0,-30),(-.6,-31)]),fr);shirt=S(sh(B,-1.2,.62),op,.3);shirt=np.maximum(shirt,g.z+17.2+.22*(g.y-2));O['shirt']=shirt
    NN=neck(g);top=-13.9+.16*(g.y-2);col=np.maximum(sh(NN,.1,.75),np.maximum(g.z-top-.9,-g.z-19.5));col=S(col,np.maximum(np.abs(X)-1.7-.22*np.maximum(-14-Z,0),fr),.25)
    leaf=None
    for s in(1,-1):
        P=[(s*1.6,-13.6),(s*9,-11.0),(s*9,-17.6),(s*6.7,-18.6),(s*5.1,-22.2),(s*2.6,-17.0)];q=np.maximum(cut(sh(U(NN,T,3.5),.6,1.36),poly(X,Z,P)),fr-2);leaf=q if leaf is None else np.minimum(leaf,q)
    bk=np.maximum(sh(NN,.6,1.36),np.maximum(np.maximum(Z-top-.75,-Z-17.4),-(fr+.2)));O['shirt']=np.minimum(np.minimum(O['shirt'],col),np.minimum(leaf,bk))
    J=T;V=np.maximum(poly(X,Z,[(-7.2,-10),(7.2,-10),(7.6,-20),(.8,-49),(-1.2,-49),(-7.6,-20)]),fr);jac=S(sh(J,-.6,1.6),V,.35);jac=np.maximum(jac,-ell(g,(0,2.2,-15),(7.4,7.6,8.2)));O['jacket']=jac;lp=None
    for s in(1,-1):
        A=[(s*6.6,-17.0),(s*8.6,-19.5),(s*11.2,-27.2),(s*9.3,-28.6),(s*5.2,-27.6)];Bq=[(s*5.4,-28.0),(s*9.3,-29.1),(s*12.6,-28.2),(s*11.4,-34),(s*1.2,-50),(s*.2,-48.8)]
        lift=1.75+.03*np.maximum(np.abs(X)-6,0);q=np.minimum(cut(sh(J,lift-.5,lift+.42),poly(X,Z,A)),cut(sh(J,lift-.5,lift+.40),poly(X,Z,Bq)));q=np.maximum(q,fr-1);lp=q if lp is None else np.minimum(lp,q)
    cb=np.maximum(sh(U(T,N,3),1.3,1.9),np.maximum(np.maximum(Z+15.2+.1*g.y,-Z-20.5),np.maximum(-(fr-.5),np.abs(X)-8.2)));O['lapel']=np.minimum(lp,cb);OUT={}
    for k,d in O.items():
        d=gaussian_filter(np.broadcast_to(d,g.n).astype(f),1.1,truncate=2);v,fa=mesh(g,d);v=relax(v,fa,8);n=np.zeros_like(v);fn=np.cross(v[fa[:,1]]-v[fa[:,0]],v[fa[:,2]]-v[fa[:,0]])
        for i in range(3): np.add.at(n,fa[:,i],fn)
        n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9);q=v@np.array([[1,0,.35],[0,1,0],[-.35,0,1]]).T;z=1-np.abs(noise(q,(3.6,4.5,1.6)))**1.0*1.0;z2=noise(v,(5,5,4),1);w=.55
        v=v+n*((z*.55+z2*.5)*w)[:,None]*np.clip((-v[:,2]-13)/8,.15,1)[:,None];OUT[k]=(v,fa)
    return OUT
def weave(m,sc,st):
    N=m.node_tree.nodes;L=m.node_tree.links.new;tc=N.new('ShaderNodeAttribute');tc.attribute_name='rest';n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=2;L(tc.outputs['Vector'],n.inputs['Vector']);u=N.new('ShaderNodeBump');u.inputs['Strength'].default_value=st;u.inputs['Distance'].default_value=.05;L(n.outputs[0],u.inputs['Height']);L(u.outputs[0],N['Principled BSDF'].inputs['Normal']);return m
def dress(C):
    from look import mat,add
    w=weave(mat('shirt',(.80,.78,.74),.75,Sheen_Weight=.25,Subsurface_Weight=.08,Subsurface_Scale=.5),9,.12);j=weave(mat('wool',(.022,.034,.075),.82,Sheen_Weight=.55,Sheen_Roughness=.4),12,.35);l=weave(mat('wool2',(.017,.027,.062),.8,Sheen_Weight=.5,Sheen_Roughness=.4),12,.35)
    return [add('shirt',*C['shirt'],w),add('jacket',*C['jacket'],j),add('lapel',*C['lapel'],l)]
if __name__=='__main__':
    import time;t=time.time();C=clothes();np.savez('/tmp/b3/cloth.npz',**{k+i:a for k,(v,fa) in C.items() for i,a in(('v',v),('f',fa))});print({k:v[0].shape for k,v in C.items()},time.time()-t)
