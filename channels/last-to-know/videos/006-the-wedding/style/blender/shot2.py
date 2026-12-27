"""b: the heel lifts. d: the hands"""
import sys;from look import *;import world as W,hand as HD,props as PR,cv2
from play import spring
FPS=24
def sk(n,c): return mat(n,c,.45,Subsurface_Weight=.2,Subsurface_Scale=.6)
def base(w,h,spp,key=((-60,-70,60),30,60000)):
    s=scene(w,h,spp);W.sky();S=[W.sun(6),W.sun(.35)];W.railing();W.deck();sea=W.sea(3);W.sunlink(sea,S);return s
class Hands:
    Z=-74;Y=-30
    def __init__(s):
        s.m=[sk('her',(.66,.40,.29)),sk('him',(.54,.31,.205))];s.n=mat('nail',(.70,.40,.34),.16,Coat_Weight=.7);s.n2=mat('nail2',(.62,.38,.30),.35);s.o=[]
        s.st=[];L=PR.lace('lace',1.,3.2);W1=mat('cuff',(.80,.78,.74),.7,Sheen_Weight=.2);from body import weave;J=weave(mat('wool',(.022,.034,.075),.82,Sheen_Weight=.55),12,.35)
        h,i=HD.clasp(0);P=h.P;s.st+=[(0,PR.tube(P((-2.2,0,.0)),P((-15,0,.3)),2.55,3.3,L,scal=.55,pat=1.55,fold=.10))];P=i.P;s.st+=[(1,PR.tube(P((-1.9,0,.0)),P((-9,0,.1)),2.50,2.95,W1,fold=.05)),(1,PR.tube(P((-3.3,0,.0)),P((-22,0,1.)),2.95,5.0,J,fold=.28,seed=4))]
        for _,o in s.st: o.data.materials[0]=o.data.materials[0]
        s.T=np.arange(0,4,1/240);q=np.zeros(len(s.T))
        for a in(.75,1.42,2.09): q[(s.T>=a)&(s.T<a+.29)]=1.75
        s.q=spring(q[:,None],[0.],4.2,.62,1/240)[:,0]
    def pose(s,t):
        for o in s.o: d=o.data;bpy.data.objects.remove(o);bpy.data.meshes.remove(d)
        s.o=[];q=float(np.interp(t,s.T,s.q));l=.10*math.sin(t*1.5)
        for k,H in enumerate(HD.clasp(q,l)):
            A,B=H.build(.115);n=A[0];s.o+=[add('hand',*A,s.m[k]),add('nail',*B,s.n if k==0 else s.n2)]
        for o in s.o: o.location=(0,s.Y,s.Z)
        for k,o in s.st: o.location=(0,s.Y,s.Z+l-(.16 if k==0 else .42)*q)
class Heel:
    X=-6;Y=-40
    def __init__(s):
        (a,fa),(b,fb)=PR.shoe();s.b=[];M=mat('satin',(.80,.76,.70),.30,Sheen_Weight=.3,Coat_Weight=.15);S=sk('leg',(.66,.40,.29))
        for dx,dy in((0,0),(-3.5,12)): s.b.append((add('shoe',a,fa,M),add('foot',b,fb,S),a,b,dx,dy))
        v,f,p=PR.hem();L=PR.lace('hemlace',1.,9.);L.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=.1;s.h=add('hem',v,f,L);q=s.h.data.attributes.new('pat','FLOAT_VECTOR','POINT');q.data.foreach_set('vector',p.astype(np.float32).ravel())
        s.T=np.arange(0,4,1/240);q=np.where(s.T<.42,0,1.);s.q=spring(q[:,None],[0.],2.6,.55,1/240)[:,0]
    def pose(s,t):
        q=float(np.interp(t,s.T,s.q));a=.30*q+.010*math.sin(t*9)*min(q,1)
        for i,(o,fo,v,w,dx,dy) in enumerate(s.b):
            for ob,p in((o,v),(fo,w)): r=PR.liftfoot(p,a if i==0 else .02*q).astype(np.float32)+np.float32([dx+s.X,dy+s.Y,W.DECK]);ob.data.vertices.foreach_set('co',r.ravel());ob.data.update()
        v,_,_=PR.hem(t,2.6*q);s.h.data.vertices.foreach_set('co',(v+[s.X,s.Y,W.DECK]).astype(np.float32).ravel());s.h.data.update()
def setup(n,w,h,spp):
    base(w,h,spp)
    if n=='d': lamp((-50,-110,-10),(0,-30,-74),24,52000,(1,.87,.74));return Hands()
    lamp((-60,-130,-110),(-6,-40,-165),26,52000,(1,.87,.74));return Heel()
def camera(n,t):
    c=bpy.context.scene.camera;hx,hz=.22*math.sin(t*1.3+1)+.1*math.sin(t*2.9),.2*math.sin(t*1.1)
    if n=='d': loc,to,l,f=(-10+hx+t*.6,-96+t*1.2,-54+hz),(.5+.5*hx,-30,-72.6),76,1.8
    else: loc,to,l,f=(-20+hx,-122+t*2,-160.5+hz),(-9+.5*hx,-40,-163.2),60,2.0
    d=math.dist(loc,to)
    if c is None: c=cam(loc,to,l,f,d)
    c.location=loc;c.rotation_euler=(mathutils.Vector(to)-c.location).to_track_quat('-Z','Y').to_euler();c.data.lens=l;c.data.dof.focus_distance=d-3
if __name__=='__main__':
    import os,time;n=sys.argv[1];w,h,spp=eval(os.environ.get('Q','(1280,536,16)'));a,b,st=map(int,sys.argv[2:5]);O=os.environ.get('OUT','/tmp/b3/fr');os.makedirs(O,exist_ok=True);A=setup(n,w,h,spp)
    for i in range(a,b,st):
        p='%s/%s_%03d.png'%(O,n,i)
        if os.path.exists(p) and st==1: continue
        t0=time.time();t=i/FPS;A.pose(t);camera(n,t);shoot(p);print(n,i,round(time.time()-t0,1),flush=True)
