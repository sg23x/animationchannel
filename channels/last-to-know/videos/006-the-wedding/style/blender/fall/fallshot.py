"""shot e: the boards break under her shoe. shot f: her own eyes, down through the hole"""
import sys,os,time;sys.path[:0]=['/tmp/b3/run','/tmp/b3','.']
from look import *;import runshot as R,world as W,act,boards as BO,props as PR,bride as B,cv2
from hand import Hand
from scipy.ndimage import gaussian_filter,zoom
F=np.float32;DK=W.DECK;HERE=os.path.dirname(os.path.abspath(__file__));FPS=24;sm=B.sm;X0=185;PI_=BO.PITCH
def q():
    Q=dict(np.load(HERE+'/cloth_f.npz'));Q.update({k:Q[k].astype(F)*.005+np.array([0,20,50.],F) for k in('dress','veil')});return Q
def torn(name='torn'):
    m=mat(name,(.3,.17,.095),.55);N=m.node_tree.nodes;L=m.node_tree.links.new;a=N.new('ShaderNodeAttribute');a.attribute_name='rest';mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.022,.35,.35);L(a.outputs['Vector'],mp.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1;n.inputs['Detail'].default_value=6;n.inputs['Distortion'].default_value=.6;L(mp.outputs[0],n.inputs['Vector']);r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.32;e[0].color=(.13,.07,.04,1);e[1].position=.66;e[1].color=(.30,.17,.095,1);L(n.outputs[0],r.inputs[0])
    n2=N.new('ShaderNodeTexNoise');mp2=N.new('ShaderNodeMapping');mp2.inputs['Scale'].default_value=(.12,2.6,2.6);L(a.outputs['Vector'],mp2.inputs[0]);L(mp2.outputs[0],n2.inputs['Vector']);r2=N.new('ShaderNodeValToRGB');e=r2.color_ramp.elements;e[0].position=.3;e[0].color=(.42,.24,.12,1);e[1].position=.7;e[1].color=(.86,.62,.38,1);L(n2.outputs[0],r2.inputs[0]);fr=N.new('ShaderNodeAttribute');fr.attribute_name='fresh';x=N.new('ShaderNodeMix');x.data_type='RGBA';L(fr.outputs['Fac'],x.inputs[0]);L(r.outputs[0],x.inputs[6]);L(r2.outputs[0],x.inputs[7]);L(x.outputs[2],N['Principled BSDF'].inputs['Base Color']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.4;b.inputs['Distance'].default_value=.25;L(n.outputs[0],b.inputs['Height']);L(b.outputs[0],N['Principled BSDF'].inputs['Normal']);return m
class Floor:
    def __init__(s,seed=7,shift=None):
        s.b=BO.Break(seed);f,fr=s.b.mesh();rs=np.random.RandomState(1);rest=np.concatenate([q_['v']+np.asarray(q_.get('off',rs.uniform(-900,900,3)),F) for q_ in s.b.P]);v=s.b.at(0);s.o=add('broken',v,f,torn(),smooth=False);s.o.data.attributes['rest'].data.foreach_set('vector',rest.astype(F).ravel());s.o.data.shade_flat();a=s.o.data.attributes.new('fresh','FLOAT','POINT');a.data.foreach_set('value',fr)
    def pose(s,t,off=(0,0)):
        g=lambda x:s.b.at(x);p=g(t);e=.010;a=s.o.data;ve=(g(t+e)-g(t-e))/(2*e);ve[np.linalg.norm(ve,axis=1)>2500]=0;p=p+np.array([0,0,DK],F);a.vertices.foreach_set('co',p.ravel());q_=a.attributes.get('velocity') or a.attributes.new('velocity','FLOAT_VECTOR','POINT');q_.data.foreach_set('vector',ve.astype(F).ravel());a.update()
def place(y0=-420,y1=1500):
    m=W.wood('deck',(.30,.17,.095),(.13,.07,.04),.42,(.022,.35,.35),.35);k0=int((y0-19.1)/PI_)
    for y in np.arange(BO.HOLE[0]+PI_*.5+k0*PI_,y1,PI_):
        if BO.HOLE[0]<y<BO.HOLE[1]:
            pass
        else: W.box((0,y,DK-1.6),(2*X0+30,13.4,3.2),m,.45)
    j=W.wood('beam',(.24,.15,.09),(.10,.06,.04),.75,(.35,.022,.35),.6)
    for sg in(-1,1):
        for o in(0,110): W.box((sg*(BO.J+4+o),(y0+y1)/2,DK-11),(8,y1-y0,15),j,.8)
    p=mat('paint',(.80,.77,.71),.42);v,f=W.lathe([(3.4,0),(3.4,14),(2.2,15),(3.0,18),(2.0,21),(2.4,34),(3.5,46),(2.4,60),(1.9,68),(3.0,71),(2.2,74),(3.2,76),(3.2,90)]);me=add('post',v,f,p);me.location=(X0,0,DK+5)
    for s in(-1,1):
        for y in np.arange(y0,y1,19): o=bpy.data.objects.new('post',me.data);bpy.context.scene.collection.objects.link(o);o.location=(s*X0,y,DK+5)
        W.box((s*X0,(y0+y1)/2,DK+98),(11,y1-y0,5.5),p,1.6);W.box((s*X0,(y0+y1)/2,DK+5),(8,y1-y0,4.5),p,1)
        for y in np.arange(y0+40,y1,285): W.box((s*X0,y,DK+56),(14,14,114),p,1.2)
def beam():                                                             # the one beam that is left, cracked almost through
    V_,F_,R_,Q_=[],[],[],[];n=0
    for L_,y0,ends,h,dz,til,sd in((100,-12.5,(0,1),9.6,-9.4,-.022,31),(128,107,(1,0),9.6,-9.4,.016,32),(232,54,(0,0),3.6,-16.4,0,33)):
        v,f,fr=BO.piece(L_,ends,sd,M=26,K=8,N=40);r=v+np.array([sd*37.,0,0],F);v=v*np.array([1,10.5/13.4,h/3.2]);v=np.stack([v[:,1]*-1,v[:,0],v[:,2]],1);v[:,2]+=v[:,1]*til;v+=np.array([13,y0,dz-(1.6 if sd<33 else 1.)]);V_.append(v);F_.append(f+n);R_.append(r);Q_.append(fr);n+=len(v)
    o=add('beam',np.concatenate(V_),np.concatenate(F_),torn('beam2'),smooth=False);o.data.shade_flat();o.data.attributes['rest'].data.foreach_set('vector',np.concatenate(R_).astype(F).ravel());a=o.data.attributes.new('fresh','FLOAT','POINT');a.data.foreach_set('value',np.concatenate(Q_));o.location=(0,0,DK);return o
class Depth:
    """rocks and white water, 16 metres down"""
    ZW=-1600.
    def __init__(s):
        rs=np.random.RandomState(12);n=520;s.x=np.linspace(-1700,1700,n);s.y=np.linspace(-1300,2500,n);X,Y=np.meshgrid(s.x,s.y,indexing='ij');h=np.zeros((n,n))
        for sc,am in((90,1.),(44,.62),(21,.34),(10,.17),(4.5,.08)): g=gaussian_filter(rs.normal(size=(n,n)),sc/2.2,mode='wrap');g/=g.std();h+=am*(1-np.abs(g))
        h=(h-h.mean())/h.std();s.h=h*230-60-.10*np.clip(Y-300,0,None)+190*np.exp(-((X+420)/420)**2-((Y-120)/500)**2);i,j=np.meshgrid(np.arange(n-1),np.arange(n-1),indexing='ij');f=np.stack([i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1],-1).reshape(-1,4);s.n=n
        rk=mat('rock',(.085,.072,.064),.55);N=rk.node_tree.nodes;L=rk.node_tree.links.new;a=N.new('ShaderNodeAttribute');a.attribute_name='rest';no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=.035;no.inputs['Detail'].default_value=9;L(a.outputs['Vector'],no.inputs['Vector']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.9;b.inputs['Distance'].default_value=14;L(no.outputs[0],b.inputs['Height']);L(b.outputs[0],N['Principled BSDF'].inputs['Normal']);r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].color=(.030,.026,.026,1);e[1].color=(.20,.155,.12,1);e[0].position=.35;e[1].position=.7;L(no.outputs[0],r.inputs[0]);L(r.outputs[0],N['Principled BSDF'].inputs['Base Color']);add('rocks',np.stack([X,Y,s.h+s.ZW],-1).reshape(-1,3),f,rk)
        wm=mat('water',(.016,.085,.105),.12,Specular_IOR_Level=.6);N=wm.node_tree.nodes;L=wm.node_tree.links.new;a=N.new('ShaderNodeAttribute');a.attribute_name='foam';x=N.new('ShaderNodeMix');x.data_type='RGBA';ge=N.new('ShaderNodeNewGeometry');fn=N.new('ShaderNodeTexNoise');fn.inputs['Scale'].default_value=.055;fn.inputs['Detail'].default_value=8;fn.inputs['Roughness'].default_value=.72;L(ge.outputs['Position'],fn.inputs['Vector']);m1=N.new('ShaderNodeMath');m1.operation='MULTIPLY_ADD';m1.inputs[1].default_value=1.9;L(a.outputs['Fac'],m1.inputs[0]);m0=N.new('ShaderNodeMath');m0.operation='MULTIPLY';m0.inputs[1].default_value=-1.75;L(fn.outputs[0],m0.inputs[0]);L(m0.outputs[0],m1.inputs[2]);m1.use_clamp=True;L(m1.outputs[0],x.inputs[0]);x.inputs[6].default_value=(.016,.085,.105,1);x.inputs[7].default_value=(.86,.88,.88,1);L(x.outputs[2],N['Principled BSDF'].inputs['Base Color']);mr=N.new('ShaderNodeMapRange');mr.inputs[3].default_value=.10;mr.inputs[4].default_value=.9;L(a.outputs['Fac'],mr.inputs[0]);L(mr.outputs[0],N['Principled BSDF'].inputs['Roughness']);s.X,s.Y=X,Y;s.w=add('water',np.stack([X,Y,X*0+s.ZW],-1).reshape(-1,3),f,wm);s.w.data.attributes.new('foam','FLOAT','POINT');s.g=[(lambda g:g/g.std())(gaussian_filter(rs.normal(size=(n,n)),k,mode='wrap')) for k in(3.,3.,7,1.3)]
    def pose(s,t):
        X,Y=s.X,s.Y;ph=t*1.5;w=26*np.sin(Y*.0085+X*.0032+ph*1.3)+15*np.sin(Y*.017-X*.009+ph*1.9+1)+7*np.sin(Y*.04+X*.031+ph*3);r=lambda g,a,b:np.roll(np.roll(g,int(a),0),int(b),1);z=w-10;d=s.h-z;sh=np.exp(-np.clip(-d,0,None)/62)*(d<25);n1=r(s.g[0],t*5,-t*9)+r(s.g[1],-t*4,-t*7);net=np.exp(-np.abs(n1)*1.7);fo=np.clip(sh*1.35+net*.85*sm((r(s.g[2],0,-t*4)+.5)/1.4)+.25*sh*s.g[3]-.18,0,1);a=s.w.data;a.vertices.foreach_set('co',np.stack([X,Y,z+s.ZW+fo*6],-1).astype(F).ravel());a.attributes['foam'].data.foreach_set('value',fo.astype(F).ravel());a.update()
def grip():
    sk=mat('skinh',(.66,.40,.29),.45,Subsurface_Weight=.2,Subsurface_Scale=.6);nm=mat('nail',(.72,.42,.36),.16,Coat_Weight=.7);L1=PR.lace('laceh',1.);O=[]
    for sg in(-1,1):
        c,s_=np.cos(sg*.16),np.sin(sg*.16);u=np.array([-s_*1.,c,-.05]);u/=np.linalg.norm(u);v=np.array([-sg*c,-sg*s_,0.]);n=np.array([0,0,1.]);H=Hand((sg*27,-.5,2.3),np.stack([u,v,n],1),[(.10,.95,.62),(.08,1.0,.66),(.10,1.0,.66),(.16,.95,.62)],(.35,.62,.12,.15),.86,.88,.10,False);A,N_=H.build(.12);O+=[add('hand',*A,sk),add('nail',*N_,nm)]
        w=np.array([sg*27.,-.5,2.3]);e=w+np.array([sg*8.,-22.,15.]);cl=np.linspace(w+(e-w)*.05,e,40);r=np.linspace(2.35,3.7,40);o=add('sl',B.tube(cl,r),B.tubefaces(40),L1);i,j=np.meshgrid(np.arange(40),np.arange(26),indexing='ij');R.pat(o,np.stack([j*6.283/26*3./1.4,i*.7/1.4,i],-1).reshape(-1,3));O.append(o)
    for o in O: o.location=(0,0,DK)
def cam_e(x):
    t=x/FPS;u=max(t-.12-act.SNAP,0);k=2.6*np.exp(-u*7)*np.sin(u*46)*(u>0);return (-150+7*t,-112+9*t,DK+33+k+.4*math.sin(t*2)),(4,34+2*t,DK+(15-7*sm((u)/.4))+k*1.4)
def cam_f(x): t=x/FPS;k=np.exp(-t*3.2);return (1.5+2.5*k*math.sin(t*19),-25+3*t,DK+74-9*sm(t/.5)+2.6*k*math.cos(t*23)),(5+4*k*math.sin(t*15+1),50,DK-62+7*k*math.sin(t*21))
def film(n,a,b,st,OUT,qu):
    W.SUN=(math.radians(8.5),math.radians(11));s=scene(*qu);W.sky();S=[W.sun(7),W.sun(.35)];place(*((-420,1500) if n=='e' else (-420,700)));s.render.use_motion_blur=True;s.render.motion_blur_shutter=.4;s.render.fps=FPS
    if n=='e':
        W.SEA=-9000.;sea=W.sea(20);W.sunlink(sea,S);R.Q=q();R.frames,R.hands,R.V=act.frames,act.hands,0.;N=R.Bride();fl=Floor();beam();lamp((-260,-330,DK+300),(0,30,DK+20),150,430000,(1,.86,.74));cf=cam_e;lens=43
    else: d=Depth();fl=Floor(11);beam();grip();lamp((-90,-160,DK+260),(0,40,DK),110,230000,(1,.88,.78));lamp((300,900,DK-300),(0,300,DK-1600),500,2.2e7,(1,.72,.48));cf=cam_f;lens=25
    c=cam(*cf(0),lens)
    for i in range(a,b,st):
        p='%s/%s_%03d.png'%(OUT,n,i);t0=time.time()
        if os.path.exists(p) and st==1: continue
        t=-.12+i/FPS
        if n=='e': N.pose(i);fl.pose(t)
        else: d.pose(i/FPS+3);fl.pose(act.SNAP+.10+i/FPS)
        s.frame_set(10)
        for dd in(-1,0,1): l,to=cf(i+dd);c.location=l;c.rotation_euler=(mathutils.Vector(to)-c.location).to_track_quat('-Z','Y').to_euler();c.keyframe_insert('location',frame=10+dd);c.keyframe_insert('rotation_euler',frame=10+dd)
        s.frame_set(10);shoot(os.path.abspath(p));print(n,i,round(time.time()-t0,1),flush=True)
if __name__=='__main__': film(sys.argv[1],*map(int,sys.argv[2:5]),sys.argv[5],eval(os.environ.get('Q','(960,402,6)')))
