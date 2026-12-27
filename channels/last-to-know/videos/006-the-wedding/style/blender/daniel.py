"""Daniel's head, neck and ears as one sculpture"""
from sdf import *
EYE=(3.42,-5.26,-.15);ER=1.97;W0=1.70
def lids(x,open=1.):                                                # x: from the nose outwards, about the middle of the eye. Upper and lower edge of the opening
    u=np.clip(x/W0,-1,1);base=.13*u-.10;return base+.62*np.maximum(1-np.abs(u+.10)**2.6,0)**.7*open,base-.60*np.maximum(1-np.abs(u-.12)**2.3,0)**.8
def head(h=.12):
    g=G((-10,-12.3,-33),(10,12.3,13.6),h);m=lambda s,p:(p[0]*s,p[1],p[2])
    d=ell(g,(0,1.9,4.2),(7.45,9.1,8.0));d=U(d,ell(g,(0,-1.7,3.4),(6.75,6.75,6.6)),3)
    d=U(d,ell(g,(0,-1.75,-2.7),(6.1,5.9,5.8)),3)
    d=both(lambda s:path(g,[m(s,(6.0,1.7,-1.8)),m(s,(5.0,.55,-5.7)),m(s,(3.05,-3.9,-8.1)),m(s,(1.05,-6.15,-9.0))],[1.25,1.15,1.15,1.25],2),g,d,2.6)
    d=both(lambda s:ell(g,m(s,(2.65,-4.1,-5.0)),(2.7,2.7,3.1),rot('y',-s*.2)),g,d,2.6)                    # flesh of the cheeks
    d=both(lambda s:ell(g,m(s,(3.75,-1.6,-4.4)),(2.25,3.5,3.7)),g,d,2.6)
    d=U(d,ell(g,(0,-6.3,-8.9),(1.95,1.5,1.4)),1.9)
    d=both(lambda s:ell(g,m(s,(4.5,-4.2,-2.6)),(1.9,1.7,1.5),rot('y',s*.3)),g,d,2.6)
    d=both(lambda s:path(g,[m(s,(1.1,-7.25,1.6)),m(s,(3.0,-7.2,2.05)),m(s,(5.1,-5.75,1.85)),m(s,(6.1,-3.9,.7))],[.75,.92,.82,.6],1),g,d,2.0)
    d=both(lambda s:ell(g,m(s,(3.2,-8.3,-.5)),(2.4,1.55,1.4),rot('y',-s*.05)),g,d,1.5,S)
    d=U(d,path(g,[(0,-7.0,2.1),(0,-7.6,.3),(0,-8.85,-2.3),(0,-9.45,-3.35)],[.60,.60,.68,.76],.8),1.4)
    d=U(d,ell(g,(0,-9.5,-3.5),(.86,.78,.68)),.7);d=both(lambda s:ell(g,m(s,(.92,-8.35,-3.75)),(.58,.98,.58)),g,d,.95);d=both(lambda s:ell(g,m(s,(.55,-8.7,-3.55)),(.62,.75,.50)),g,d,.5)
    d=both(lambda s:ell(g,m(s,(.55,-8.85,-4.38)),(.24,.36,.24),rot('z',-s*.25)),g,d,.22,S)
    d=U(d,ell(g,(0,-6.25,-6.0),(3.0,1.85,2.3)),2.0);d=S(d,cap(g,(0,-8.55,-4.75),(0,-8.42,-5.4),.15),.5)
    up=None;k=.06
    for s in(1,-1):
        q=path(g,[(0,-7.95,-6.10),(s*.55,-8.02,-6.00),(s*1.5,-7.72,-6.14),(s*2.75,-6.72,-6.42)],[.29,.33,.31,.20],.35);up=q if up is None else U(up,q,.3)
    d=U(d,up,.42);lo=path(g,[(-2.7,-6.7,-6.64),(-1.35,-7.6,-6.90),(0,-7.92,-7.02),(1.35,-7.6,-6.90),(2.7,-6.7,-6.64)],[.20,.38,.48,.38,.20],.35);d=U(d,lo,.42)
    d=U(d,ell(g,(0,-5.85,-7.9),(2.4,1.35,1.5)),1.6)
    zz=np.abs(g.z-(-6.52-.004*g.x**2-.035*np.exp(-(g.x/.6)**2)+.012*np.abs(g.x)))-.105*np.sqrt(np.clip(1-(g.x/2.8)**2,.0,1));wx=np.abs(g.x)-2.7;d=np.maximum(d,-np.maximum(np.maximum(zz,wx),g.y+5.4));d=np.maximum(d,-ell(g,(0,-4.6,-6.6),(2.9,2.6,1.3)))
    for s in(1,-1):
        # the ear in its own frame: q sideways out of the head, p to the front, w up
        c=m(s,(7.05,1.7,-1.1));an=.30;px,py,pz=(g.x-c[0])*s,g.y-c[1],g.z-c[2];es=.84;q=(px*np.cos(an)-py*np.sin(an))/es;p=-(px*np.sin(an)+py*np.cos(an))/es;pz=pz/es;w=pz*np.cos(.16)-p*np.sin(.16);p=pz*np.sin(.16)+p*np.cos(.16)
        wd=1.62-.30*np.clip(-w/2.8,0,1)-.45*np.clip(-w/2.8,0,1)**2;rr=np.sqrt((p/wd)**2+(w/2.95)**2);sh=(rr-1)*1.5;e=U(sh,np.abs(q-.35-.10*rr**2)-.20,0) if 0 else -U(-sh,-(np.abs(q-.45-.28*rr**2)-.22),.3)
        hel=np.sqrt(((rr-.93)*1.55)**2+(q-.80)**2)-.25;hel=np.where((w<-1.7),hel+(-1.7-w)*.5,hel);e=U(e,hel,.3)
        ah=np.sqrt(((np.sqrt(((p+.05)/(wd*.62))**2+((w+.15)/1.95)**2)-1)*1.1)**2+(q-.72)**2)-.20;ah=np.where(p>.35,ah+(p-.35)*1.2,ah);e=U(e,ah,.35)
        e=U(e,np.sqrt((p-1.12)**2+((w+.45)/1.4)**2+(q-.55)**2)-.42,.3);e=U(e,np.sqrt((p-.25)**2+((w+2.45)/1.1)**2+((q-.55)*1.3)**2)-.55,.5)
        d=U(d,e*es,.75)
    d=U(d,path(g,[(0,1.7,-5.5),(0,2.0,-13),(0,2.5,-24)],[4.5,4.55,5.8],1),2.6);d=both(lambda s:path(g,[m(s,(5.5,2.4,-4.5)),m(s,(3.9,-.9,-12)),m(s,(1.4,-2.7,-19.5))],[.9,1.0,.8],1),g,d,2.4)
    d=U(d,ell(g,(0,-2.35,-13.2),(.95,1.0,1.3)),1.8)
    from body import torso
    d=U(d,torso(g),3.0);d=S(d,cap(g,(0,-4.2,-21.5),(0,-8.5,-33),.5),1.6);d=both(lambda s:path(g,[m(s,(1.2,-2.7,-21.3)),m(s,(4.5,-2.0,-20.9)),m(s,(10,1.2,-20.0))],[.7,.6,.6],.5),g,d,2.6)     # chest and collar bones
    # eyelids: skin over the eyeball, then the opening
    for s in(1,-1):
        X,Y,Z=(g.x-s*EYE[0])*s,g.y-EYE[1],g.z-EYE[2];r=np.sqrt(X*X+Y*Y+Z*Z);d=U(d,np.maximum(r-ER-.17,Y-.4),1.0)
        zu,zl=lids(X);fold=np.exp(-((Z-(zu+.30))/.12)**2)*np.exp(-(np.abs(X)/1.45)**6)*(Y<-.6);d=d+.07*fold           # the fold of the lid
        op=np.maximum(np.maximum(Z-zu,zl-Z),np.maximum(np.abs(X)-W0,Y+.1));d=np.maximum(d,-op);d=np.maximum(d,-(r-ER-.015))
    return g,d,np.minimum(up,lo)
def warp(v):
    """the proportions of the face: brow to nose = nose to chin = hairline to brow, jaw narrower than the cheekbones"""
    sm=lambda x:(lambda x:x*x*(3-2*x))(np.clip(x,0,1));x,y,z=v.T.copy();ax=np.abs(x);s=np.sign(x)
    hd=1-sm((-12.2-z)/3.6);dz=1.2*sm((-11.5-z)/5.5)
    out=sm((ax-2.4)/3.0);jaw=sm((-3.0-z)/4.6)*(1-sm((-13.5-z)/4))
    dx=-.30*out*jaw+.38*np.exp(-((z+1.9)/2.0)**2)*sm((ax-3.8)/2)*(y<1)+.30*sm((z-2)/3)*sm((ax-3)/3)
    return np.stack([x+s*dx,y,z+dz],1)
if __name__=='__main__':
    import time;t=time.time();g,d,l=head();v,fa=mesh(g,d);v=relax(v,fa,2);v=warp(v);print(v.shape,fa.shape,round(time.time()-t,1),'s')
    ix=tuple(np.clip(((v-g.lo)/g.h).round().astype(int),0,np.array(g.n)-1).T);np.savez('/tmp/b3/head.npz',v=v,f=fa,lip=np.broadcast_to(l,g.n)[ix])
