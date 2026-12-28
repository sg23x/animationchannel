"""the beach under the deck, and the rock wall the deck stands on. x right, the open sea at +y"""
import numpy as np,math;from look import *;import world as W,set3 as S3
from scipy.ndimage import gaussian_filter as gf
F=np.float32;DK=W.DECK;ZB=DK-1500.;sm=lambda t:(lambda q:q*q*(3-2*q))(np.clip(t,0,1))
def ridge(rs,n,m,L):
    h=np.zeros((n,m))
    for sc,am in L: g=gf(rs.normal(size=(n,m)),sc,mode='wrap');g/=g.std();h+=am*(1-np.abs(g))
    return (h-h.mean())/h.std()
def rock(name='brock',sc=.03,k=1.):
    rk=mat(name,(.12,.10,.085),.8);N=rk.node_tree.nodes;L=rk.node_tree.links.new;a=N.new('ShaderNodeAttribute');a.attribute_name='rest';no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=sc;no.inputs['Detail'].default_value=10;no.inputs['Roughness'].default_value=.62;L(a.outputs['Vector'],no.inputs['Vector']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=1.;b.inputs['Distance'].default_value=.5/sc;L(no.outputs[0],b.inputs['Height']);L(b.outputs[0],N['Principled BSDF'].inputs['Normal']);r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].color=(.040*k,.034*k,.032*k,1);e[1].color=(.19*k,.165*k,.150*k,1);e[0].position=.36;e[1].position=.68;L(no.outputs[0],r.inputs[0]);L(r.outputs[0],N['Principled BSDF'].inputs['Base Color']);return rk
class Beach:
    Y1=1050.                                                            # here the water starts
    def __init__(s,wall=True,seed=4):
        rs=np.random.RandomState(seed);n,m=420,380;x=np.linspace(-2600,2600,n);y=np.linspace(-300,2400,m);X,Y=np.meshgrid(x,y,indexing='ij');h=6*ridge(rs,n,m,[(14,1),(5,.4)])*(1-.88*sm((Y-640)/280))+ZB-.09*np.maximum(Y-600,0)+3*gf(rs.normal(size=(n,m)),2)
        sa=mat('sand',(.52,.38,.25),.9);N=sa.node_tree.nodes;L=sa.node_tree.links.new;a=N.new('ShaderNodeAttribute');a.attribute_name='rest';no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=.045;no.inputs['Detail'].default_value=12;no.inputs['Roughness'].default_value=.7;L(a.outputs['Vector'],no.inputs['Vector']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.55;b.inputs['Distance'].default_value=6;L(no.outputs[0],b.inputs['Height']);L(b.outputs[0],N['Principled BSDF'].inputs['Normal']);w=N.new('ShaderNodeAttribute');w.attribute_name='wet';mx=N.new('ShaderNodeMix');mx.data_type='RGBA';L(w.outputs['Fac'],mx.inputs[0]);mx.inputs[6].default_value=(.52,.38,.25,1);mx.inputs[7].default_value=(.20,.145,.10,1);L(mx.outputs[2],N['Principled BSDF'].inputs['Base Color']);mr=N.new('ShaderNodeMapRange');mr.inputs[3].default_value=.88;mr.inputs[4].default_value=.22;L(w.outputs['Fac'],mr.inputs[0]);L(mr.outputs[0],N['Principled BSDF'].inputs['Roughness'])
        o=add('sand',*S3.grid(X,Y,h),sa);q=o.data.attributes.new('wet','FLOAT','POINT');q.data.foreach_set('value',sm((Y-s.Y1+150+40*np.sin(X*.006))/120).astype(F).ravel());s.sx,s.sy,s.sh=x,y,h
        wm=mat('surf',(.05,.13,.14),.10,Specular_IOR_Level=.6);N=wm.node_tree.nodes;L=wm.node_tree.links.new;a=N.new('ShaderNodeAttribute');a.attribute_name='foam';mx=N.new('ShaderNodeMix');mx.data_type='RGBA';fn=N.new('ShaderNodeTexNoise');fn.inputs['Scale'].default_value=.03;fn.inputs['Detail'].default_value=9;fn.inputs['Roughness'].default_value=.75;g=N.new('ShaderNodeNewGeometry');L(g.outputs['Position'],fn.inputs['Vector']);ma=N.new('ShaderNodeMath');ma.operation='MULTIPLY_ADD';ma.inputs[1].default_value=2.2;m0=N.new('ShaderNodeMath');m0.operation='MULTIPLY';m0.inputs[1].default_value=-1.7;L(fn.outputs[0],m0.inputs[0]);L(a.outputs['Fac'],ma.inputs[0]);L(m0.outputs[0],ma.inputs[2]);ma.use_clamp=True;L(ma.outputs[0],mx.inputs[0]);mx.inputs[6].default_value=(.035,.11,.125,1);mx.inputs[7].default_value=(.86,.84,.80,1);L(mx.outputs[2],N['Principled BSDF'].inputs['Base Color'])
        nx,ny=360,420;s.X,s.Y=np.meshgrid(np.linspace(-2600,2600,nx),np.concatenate([np.linspace(s.Y1-260,2600,300),np.geomspace(2620,60000,120)]),indexing='ij');s.n=gf(rs.normal(size=(nx,ny)),(3,2));s.n/=s.n.std();s.n2=gf(rs.normal(size=(nx,ny)),(16,3));s.n2/=s.n2.std();s.w=add('surf',*S3.grid(s.X,s.Y,s.X*0+ZB-60),wm);s.w.data.attributes.new('foam','FLOAT','POINT');s.pose(0)
        rk=rock(sc=.02,k=.95);s.rk=rk
        if wall:
            n,m=760,300;u=np.linspace(-2600,2600,n);v=np.linspace(0,1,m);U,V=np.meshgrid(u,v,indexing='ij');r=ridge(rs,n,m,[(22,1.),(10,.55),(4.5,.3),(2,.14)]);Zz=ZB-40+(DK-40-ZB+40)*V;C2=gf(rs.normal(size=(n,m)),(4.5,34),mode='wrap');C2/=C2.std();C2=1-1.6*np.abs(C2);ST=np.abs(((V*9.3+.5*np.sin(U*.0013+2)+.35*np.sin(U*.006))%1)-.5)*2;Yy=70-110*V+210*(1-V)**2.6+(r*48+40*ST**1.5)*(.25+.75*np.sin(np.pi*np.clip(V,.02,1))**.6)+60*np.sin(U*.0021+1)+46*C2*(.3+.7*np.sin(np.pi*np.clip(V,.03,1))**.5);s.wu,s.wy,s.wz=u,Yy,Zz;s.wall=add('cliff',*S3.grid(U,Yy,Zz+r*14*(V<.97)),rk);S3.blades((0,0),1,2) if 0 else None;b_=add('cliffback',*S3.grid(*np.meshgrid(np.linspace(-2600,2600,4),np.linspace(-1600,-60,4),indexing='ij'),np.full((4,4),DK-40.)),mat('gr2',(.06,.10,.025),.9))
        import eyes as E;s.S=[]
        for k in range(5): v,f=E.ball(80,56,1.);import body as BD;z=.30*(1-np.abs(BD.noise(v+k*5,(.42,)*3)))+.14*(1-np.abs(BD.noise(v+k*3,(.17,)*3,1)));o=add('stone_',v*(.72+z[:,None])*np.array([1.2,.9,.72]),f,rock('srock%d'%k,2.2,.9));o.location=(0,0,-90000);s.S.append(o)
        for i in range(120):
            xx=rs.uniform(-2400,2400);yy=250+abs(rs.normal(0,190));r_=rs.uniform(14,75)*(1.4 if yy<330 else .7)
            if abs(xx-60)<330 and yy>430: continue
            S3.inst(s.S[i%5],(xx,yy,s.z(xx,yy)+r_*.12),(rs.uniform(-.3,.3),rs.uniform(-.3,.3),rs.uniform(0,6)),r_)
    def z(s,x,y): return float(s.sh[np.argmin(abs(s.sx-x)),np.argmin(abs(s.sy-y))])
    def wall_y(s,x,z): i=np.argmin(abs(s.wu-x));w=[np.interp(z,s.wz[k],s.wy[k]) for k in range(max(i-4,0),i+5)];return float(max(w))
    def pose(s,t):
        X,Y=s.X,s.Y;run=70*np.sin(t*.55)+22*np.sin(X*.004+t*.3)+18*s.n2[:,:1];d=Y-(s.Y1+run);z=ZB-.09*np.maximum(Y-600,0)-6+np.where(d<0,-40,0)+np.clip(d,0,60)*.12;wv=np.zeros_like(X)
        for k,(L_,A,sp,ph) in enumerate(((420,34,95,0),(260,15,70,2),(120,6,45,4))): p=(Y+sp*t+30*np.sin(X*.002+k))/L_*2*np.pi+ph;wv+=A*(.5+.5*np.sin(p))**2.4*sm(d/500)
        z=np.where(d>0,np.maximum(z,ZB-46)+wv,z);p=(Y+95*t+30*np.sin(X*.002))/420*2*np.pi;fo=.9*np.exp(-np.maximum(d,0)/55)*(d>-8)+.75*np.clip(np.sin(p-.9),0,1)**5*np.exp(-np.maximum(d-120,0)/700)*(d>60)+.22*np.exp(-np.maximum(d,0)/260)+.08*s.n;a=s.w.data;a.vertices.foreach_set('co',np.stack([X,Y,z],-1).astype(F).ravel());a.attributes['foam'].data.foreach_set('value',np.clip(fo,0,1).astype(F).ravel());a.update()
class Small:
    """a whole person seen from far: Maya in green, arms up, or a phone at the ear"""
    def __init__(s,p,yaw=0.,arms='u',k=1.):
        import rig as RG,cast3 as K,hair as HH;v,f,m=S3.body_mesh('w'+arms);G=mat('mgreen',(.035,.17,.085),.6,Sheen_Weight=.4);SK=bpy.data.materials.get('mskin') or mat('mskin',(.66,.40,.29),.5,Subsurface_Weight=.1);H=dict(np.load('low_maya.npz'));o=add('mb',v,f,G)
        for x in(SK,SK,SK,SK,SK,G): o.data.materials.append(x)
        o.data.polygons.foreach_set('material_index',m.astype(np.int32));h=add('mh',H['v'],H['f'],SK);hr=HH.curves('mhair',K.long_hair(H,n=5000,k=18).astype(F),.08,.03,HH.hair_mat(.50,.75,.34,.3));s.o=[o,h,hr];s.b=np.array(p,float);s.yaw=yaw;s.at()
    def at(s,d=(0,0,0),rx=0.):
        for o in s.o: o.location=tuple(s.b+np.array(d)+[0,0,163]);o.rotation_euler=(rx,0,s.yaw)
