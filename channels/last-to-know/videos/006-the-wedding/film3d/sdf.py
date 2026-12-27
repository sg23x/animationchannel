"""Sculpting with distances. Centimetres. x = viewer's right, y = depth (minus = towards the camera), z = up. Everything here is made of formulas."""
import numpy as np
from skimage.measure import marching_cubes
f=np.float32
class G:                                                          # a grid of points
    def __init__(s,lo,hi,h): s.lo,s.h=np.array(lo,f),h;n=[int((b-a)/h)+1 for a,b in zip(lo,hi)];s.x,s.y,s.z=np.meshgrid(*[np.arange(k,dtype=f)*h+a for k,a in zip(n,lo)],indexing='ij',sparse=True);s.n=n
def ell(g,c,r,rot=None):
    x,y,z=g.x-c[0],g.y-c[1],g.z-c[2]
    if rot is not None: R=rot;x,y,z=R[0,0]*x+R[1,0]*y+R[2,0]*z,R[0,1]*x+R[1,1]*y+R[2,1]*z,R[0,2]*x+R[1,2]*y+R[2,2]*z
    k0=np.sqrt((x/r[0])**2+(y/r[1])**2+(z/r[2])**2);k1=np.sqrt((x/r[0]**2)**2+(y/r[1]**2)**2+(z/r[2]**2)**2);return k0*(k0-1)/np.maximum(k1,1e-6)
def cap(g,a,b,ra,rb=None,flat=None):                                # a bone with two radii
    rb=ra if rb is None else rb;a,b=np.array(a,f),np.array(b,f);d=b-a;px,py,pz=g.x-a[0],g.y-a[1],g.z-a[2];t=np.clip((px*d[0]+py*d[1]+pz*d[2])/max(float(d@d),1e-9),0,1);return np.sqrt((px-t*d[0])**2+(py-t*d[1])**2+(pz-t*d[2])**2)-(ra+(rb-ra)*t)
def path(g,P,R,k=.0):
    o=None
    for a,b,ra,rb in zip(P,P[1:],R,R[1:]): q=cap(g,a,b,ra,rb);o=q if o is None else (np.minimum(o,q) if k<=0 else U(o,q,k))
    return o
def U(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k;return np.minimum(a,b)-h*h*h*k/6
def S(a,b,k): return -U(-a,b,k)                                     # a without b
def I(a,b,k): return -U(-a,-b,k)
def mir(p): return (-p[0],p[1],p[2])
def both(fn,g,d,k,op=U):
    for s in(1,-1): d=op(d,fn(s),k)
    return d
def mesh(g,d,step=1):
    v,fa,n,_=marching_cubes(np.broadcast_to(d,g.n).astype(f),0,spacing=(g.h,)*3,step_size=step);return v+g.lo,fa[:,::-1].copy()
def relax(v,fa,n=4,lam=.55):                                          # even out the net, so that no sliver catches the light
    import scipy.sparse as sp;e=np.r_[fa[:,[0,1]],fa[:,[1,2]],fa[:,[2,0]]];N=len(v);A=sp.coo_matrix((np.ones(len(e)*2),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),(N,N)).tocsr();A.data[:]=1;D=1/np.maximum(np.asarray(A.sum(1)).ravel(),1)
    for i in range(n): v=v+((A@v)*D[:,None]-v)*(lam if i%2==0 else -lam*.96)
    return v
def rot(ax,a):
    c,s=np.cos(a),np.sin(a);return np.array({'x':[[1,0,0],[0,c,-s],[0,s,c]],'y':[[c,0,s],[0,1,0],[-s,0,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[ax],f)
