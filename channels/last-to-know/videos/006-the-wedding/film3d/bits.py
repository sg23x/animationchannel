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
def merge(L):
    V=[];Q=[];n=0
    for v,f in L:
        f=np.asarray(f)
        if f.shape[1]==3: f=np.concatenate([f,f[:,2:]],1)
        V.append(np.asarray(v,F));Q.append(f+n);n+=len(v)
    return np.concatenate(V),np.concatenate(Q)
def ball(c,r,n=24,rot=None): v,f=E.ball(n,int(n*.7),1.);v=v*np.array(r); v=v if rot is None else v@np.array(rot).T; return v+np.array(c),f
class Ring:
    """gold, one stone. radius .95 cm (a little larger than life, so it can be seen)"""
    def __init__(s,r=.95,k=1.):
        a=np.linspace(0,2*np.pi,97);b=np.linspace(0,2*np.pi,25);A,B=np.meshgrid(a,b,indexing='ij');w=.115;v,f=S3.grid((r+w*np.cos(B))*np.cos(A),1.5*w*np.sin(B),(r+w*np.cos(B))*np.sin(A));go=mat('gold',(.95,.60,.22),.14,Metallic=1.);di=mat('stone',(1,1,1),.0,Transmission_Weight=1.,IOR=2.1);s.o=[add('ring',v*k,f,go)]
        n=8;q=np.linspace(0,2*np.pi,n,endpoint=False);T=np.stack([.17*np.cos(q),.17*np.sin(q),0*q+.40],1);M_=np.stack([.30*np.cos(q+.39),.30*np.sin(q+.39),0*q+.27],1);v=np.concatenate([T,M_,[[0,0,0]],[[0,0,.40]]])+[0,0,r+.02];f=[]
        for i in range(n): j=(i+1)%n;f+=[[17,i,j],[i,8+i,j],[j,8+i,8+j],[8+i,16,8+j]]
        s.o.append(add('stone',v*k,np.array(f),di,smooth=False));vv=[];
        for i in range(4): a_=i*np.pi/2+.4;vv.append((BR.tube(np.linspace([0,0,r],[.29*np.cos(a_),.29*np.sin(a_),r+.38],8),np.full(8,.035),10),BR.tubefaces(8,10)))
        v,f=merge(vv);s.o.append(add('claw',v*k,f,go))
    def at(s,p,e=(0,0,0)):
        for o in s.o: o.location=p;o.rotation_euler=e
class Wasp:
    """1.6 cm long, head at -y"""
    def __init__(s,k=1.):
        N=60;u=np.linspace(0,1,N);r=.27*np.sin(np.pi*np.clip(u*.97+.02,0,1))**.75*(1-.35*u);c=np.stack([0*u,.12+u*.95,-.22*u**1.6],1);v=BR.tube(c,r,28);f=BR.tubefaces(N,28);m=mat('wasp',(.8,.5,.03),.28,Coat_Weight=.5);nt=m.node_tree;a=nt.nodes.new('ShaderNodeAttribute');a.attribute_name='rest';x=nt.nodes.new('ShaderNodeSeparateXYZ');w=nt.nodes.new('ShaderNodeMath');w.operation='SINE';mu=nt.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=33/k;rm=nt.nodes.new('ShaderNodeValToRGB');e=rm.color_ramp.elements;e[0].position=.46;e[0].color=(.012,.010,.010,1);e[1].position=.54;e[1].color=(.86,.50,.03,1);L=nt.links.new;L(a.outputs['Vector'],x.inputs[0]);L(x.outputs[1],mu.inputs[0]);L(mu.outputs[0],w.inputs[0]);ad=nt.nodes.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.5;ad.inputs[2].default_value=.5;L(w.outputs[0],ad.inputs[0]);L(ad.outputs[0],rm.inputs[0]);L(rm.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
        s.o=[add('abd',v*k,f,m)];bk=mat('waspb',(.014,.011,.010),.35,Coat_Weight=.4);ye=mat('waspy',(.80,.46,.03),.35);P=[ball((0,-.13,.03),(.20,.27,.20)),ball((0,-.52,-.02),(.19,.12,.17))]
        for g in(-1,1):
            P.append((BR.tube(np.array([[g*.06,-.60,.08],[g*.12,-.74,.22],[g*.2,-.98,.12]]),np.array([.022,.02,.018]),8),BR.tubefaces(3,8)))
            for j,(y,dy) in enumerate(((-.28,-.25),(-.13,.05),(.0,.35))): P.append((BR.tube(np.array([[g*.10,y,-.10],[g*.36,y+dy*.5,.10],[g*.52,y+dy*.9,-.22],[g*.62,y+dy*1.3,-.40]]),np.array([.035,.032,.022,.014]),8),BR.tubefaces(4,8)))
        v,f=merge(P);s.o.append(add('wb',v*k,f,bk));v,f=merge([ball((g*.13,-.55,.03),(.075,.09,.12)) for g in(-1,1)]);s.o.append(add('we',v*k,f,mat('waspe',(.03,.012,.008),.12)));v,f=merge([ball((g*.10,-.02,.17),(.05,.14,.05)) for g in(-1,1)]);s.o.append(add('wy',v*k,f,ye));wm=mat('wing',(.75,.62,.42),.12,Transmission_Weight=.85,Alpha=.45);s.w=[]
        for g in(-1,1):
            a=np.linspace(0,1,20);w_=.16*np.sin(np.pi*a**.7)+.015;v=np.concatenate([np.stack([g*w_,a*1.02,0*a],1),np.stack([-g*w_*.35,a*1.02,0*a],1)]);f=np.array([[i,i+1,21+i,20+i] for i in range(19)]);o=add('wing',v*k,f,wm);s.w.append((o,g))
        s.k=k
    def at(s,p,e=(0,0,0),fly=1.,t=0.):
        M=mathutils.Matrix.Translation(p)@mathutils.Euler(e).to_matrix().to_4x4()
        for o in s.o: o.matrix_world=M
        for o,g in s.w: o.matrix_world=M@mathutils.Matrix.Translation((g*.10*s.k,-.12*s.k,.20*s.k))@mathutils.Euler((.25+.25*fly,g*(.9*math.sin(t*310)*fly),-g*(.25+1.1*fly)),'YXZ').to_matrix().to_4x4()
def barefoot(blood=True,k=1.):
    """a man's foot on the floor, toes at -y, 27 cm. origin under the ankle"""
    from sdf import G,ell,cap,path,U,S,mesh,relax;g=G((-8,-23,-.4),(8,9,26),.16);d=path(g,[(0,2.2,26),(0,2.0,15),(0,1.6,9)],[4.6,3.5,3.7],2);d=U(d,ell(g,(0,4.2,3.4),(3.3,3.9,3.6)),2.5);d=U(d,path(g,[(.2,-1,6.6),(-.2,-7,4.4),(-.6,-13,2.5)],[3.6,3.3,2.5],2),3);d=U(d,ell(g,(-.3,-11.5,2.0),(4.7,5.0,1.9)),2)
    for s in(1,-1): d=U(d,ell(g,(s*3.1,1.8,8.6 if s>0 else 7.8),(1.3,1.4,1.4)),1.2)
    T=[(-3.0,-15.2,1.55,-20.0,1.35),(-1.05,-16.0,1.0,-19.9,.95),(.55,-15.7,.95,-19.0,.88),(2.0,-14.9,.90,-17.7,.82),(3.3,-13.6,.86,-16.1,.80)];N=[]
    for x,y0,r0,y1,r1 in T: q=U(cap(g,(x,y0,r0+.25),(x+(x*.02),(y0+y1)/2,r1+.75),r0,r1*.93),cap(g,(x+(x*.02),(y0+y1)/2,r1+.75),(x,y1+r1,r1*.95),r1*.93,r1*.98),.4);d=U(d,q,.7)
    d=np.maximum(d,-g.z+.02);v,f=mesh(g,d);v=relax(v,f,4);m=mat('foot',(.54,.31,.205),.45,Subsurface_Weight=.2,Subsurface_Scale=.6);O=[add('barefoot',v*k,f,m)];nm=mat('toenail',(.62,.40,.32),.3);P=[]
    for x,y0,r0,y1,r1 in T: P.append(ball((x,y1+r1*.95,r1*1.83),(r1*.62,r1*.62,.10),16))
    v,f=merge(P);O.append(add('tn',v*k,f,nm))
    if blood:
        N_=m.node_tree.nodes;L=m.node_tree.links.new;a=N_.new('ShaderNodeAttribute');a.attribute_name='rest';n=N_.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.42;n.inputs['Detail'].default_value=5;L(a.outputs['Vector'],n.inputs['Vector']);ds=N_.new('ShaderNodeVectorMath');ds.operation='DISTANCE';ds.inputs[1].default_value=(-3.0,-6.0,3.6);L(a.outputs['Vector'],ds.inputs[0]);mm=N_.new('ShaderNodeMath');mm.operation='MULTIPLY_ADD';mm.inputs[1].default_value=-11;L(n.outputs[0],mm.inputs[0]);L(ds.outputs['Value'],mm.inputs[2]);r=N_.new('ShaderNodeMapRange');r.inputs[1].default_value=-1.2;r.inputs[2].default_value=.6;r.inputs[3].default_value=.92;r.inputs[4].default_value=0;L(mm.outputs[0],r.inputs[0]);n2=N_.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=.3;n2.inputs['Detail'].default_value=8;L(a.outputs['Vector'],n2.inputs['Vector']);cr=N_.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].position=.45;e[0].color=(.54,.31,.205,1);e[1].position=.72;e[1].color=(.26,.16,.10,1);L(n2.outputs[0],cr.inputs[0]);x=N_.new('ShaderNodeMix');x.data_type='RGBA';L(r.outputs[0],x.inputs[0]);L(cr.outputs[0],x.inputs[6]);x.inputs[7].default_value=(.23,.014,.010,1);L(x.outputs[2],N_['Principled BSDF'].inputs['Base Color'])
    return O
def stain(p,r=6.,seed=1,col=(.13,.006,.005)):
    rs=np.random.RandomState(seed);a=np.linspace(0,2*np.pi,90,endpoint=False);q=1+sum(rs.uniform(-.24,.24)/k**.8*np.sin(k*a+rs.uniform(0,6)) for k in range(2,8));v=[[p[0],p[1],p[2]+.12]]+[[p[0]+r*x*np.cos(t)*1.3,p[1]+r*x*np.sin(t),p[2]+.03] for x,t in zip(q,a)];f=np.array([[0,1+i,1+(i+1)%90] for i in range(90)]);return add('stain',np.array(v),f,bpy.data.materials.get('bld') or mat('bld',(.075,.004,.003),.22,Coat_Weight=.15))
class Book:
    def __init__(s,w=10.,h=14.5):
        cm=mat('bcov',(.10,.022,.020),.55,Sheen_Weight=.2);pm=mat('page',(.80,.75,.64),.8);s.o=[];B=lambda x,y0,y1,z,m:W.box((0,(y1-y0)/2,0),(w-.6 if m is pm else w,y1-y0,h-.6 if m is pm else h),m,.12) if 1 else add('b',*S3.rbox(w if m is cm else w-.6,h if m is cm else h-.6,y1-y0,.3,3),m,smooth=False)
        s.a=[B(0,0,.35,0,cm),B(0,0,.9,0,pm)];s.b=[B(0,0,.35,0,cm),B(0,0,.9,0,pm)];s.w=w
    def at(s,M,op):
        """M: spine, x to the right page, -y toward the reader. op: half opening angle"""
        for g,L in((1,s.a),(-1,s.b)):
            R_=M@mathutils.Matrix.Rotation(g*(math.pi/2-op),4,'Z')
            for o,y in zip(L,(.8,.0)): o.matrix_world=R_@mathutils.Matrix.Translation((g*s.w/2,y,0))
