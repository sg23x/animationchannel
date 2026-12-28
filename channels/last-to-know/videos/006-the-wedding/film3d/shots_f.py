# the old woman's phone, the birthday, small cuts
def snap(H,P): return [(o,o.matrix_basis.copy()) for o in H.o+P]
def turnto(b,M,sel=None):
    for o,m in b:
        if sel is None or o in sel: o.matrix_basis=M@m
def tear(R,p,t0,r=.42):
    m=mat('tear',(.9,.95,1.),.0,Transmission_Weight=1.,IOR=1.33);d=add('drop',*B.ball((0,0,0),(r,r,r*1.35)),m);s=add('splat',*B.ball((0,0,0),(1,1,.22)),m);p=np.array(p,float)
    D0=[None]
    def up(t):
        if D0[0] is None:                                                   # the drop lies on the skin, not above it
            D0[0]=(0,0,0);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();o=mathutils.Vector(p+[0,0,5])
            for _ in range(6):
                hit,loc,nn,_i,ob,_m=bpy.context.scene.ray_cast(dg,o,(0,0,-1),distance=12)
                if hit and ob.name.startswith(('drop','splat')): o=loc-mathutils.Vector((0,0,.02));continue
                break
            if hit: p[:]=np.array(loc)-np.array(nn)*r*.02;s.rotation_mode='QUATERNION';s.rotation_quaternion=nn.to_track_quat('Z','Y');print('drop on',ob.name,tuple(loc))
        u=t-t0;h=.5*620*max(-u,0)**2;d.location=tuple(p+[0,0,h+r]);d.hide_render=not(-.38<u<0);s.hide_render=u<0;q=float(sm(min(max(u,0)/.09,1)));s.location=tuple(p);s.scale=(r*(.6+1.5*q),r*(.6+1.25*q),r*(1.6-.4*q))
    return up
def lap(p=(-98,-402,DK+62)):
    g=S3.SD.G((-24,-34,-14),(24,30,12),.5);from sdf import ell,U as U_,mesh as M_,relax as R_;d=U_(ell(g,(0,-4,-1),(21.,34,9.5)),U_(ell(g,(-9,2,-1),(10.5,28,9.5)),ell(g,(9,2,-1),(10.5,28,9.5)),9.),9.);import body as BD;v,f=M_(g,np.broadcast_to(d,g.n).astype(F));v=R_(v,f,4);z=1-np.abs(BD.noise(v,(3.5,7,3)));v[:,2]+=z*.7;return add('lap',v+np.array(p),f,mat('lapm',(.33,.24,.42),.85,Sheen_Weight=.5))
def face_down(R):
    lap();c=np.array([-97,-396,DK+79.]);lamp((-150,-330,DK+170),tuple(c),30,60000,(1,.87,.74));H,P=held('old',c,(0,-.35,1),(0,1,.35),'bars.png','granny',e=1.3,elbow=c+np.array([25,-29,-2]));b=snap(H,P);w=np.array(H.p);fw=np.array([-.83,.52,.19]);fw/=np.linalg.norm(fw);
    T_=mathutils.Matrix.Translation
    dz=[0.]
    def MM(a,j=np.zeros(3)): return T_(mathutils.Vector(w+np.array([2.0*a,0,5.5*math.sin(np.pi*a)+dz[0]*a])+j))@mathutils.Matrix.Rotation(-.52*a,4,'X')@mathutils.Matrix.Rotation(np.pi*a*.985,4,mathutils.Vector(fw))@T_(mathutils.Vector(-w))
    pc=MM(1.)@mathutils.Vector(tuple(c));lz=DK+61+9.5*math.sqrt(max(1-((pc[0]+98)/21)**2-((pc[1]+406)/34)**2,0));dz[0]=lz+2.5-pc[2];pc=MM(1.)@mathutils.Vector(tuple(c));nb_=(MM(1.).to_3x3()@mathutils.Vector((0,.330,-.944)));tr=tear(R,tuple(np.array(pc)+np.array(nb_)*.5+np.array([1.2,.6,0])),3.65)
    def up(t):
        a=float(sm((t-.75)/1.0));g=float(sm((t-1.95)/.75));j=np.array([0,0,.12*math.sin(t*1.9)])*(1-a);M=MM(a,j);turnto(b,M,set(P));turnto(b,T_((13*g,-10*g,4.5*math.sin(np.pi*g*.6)))@M,set(H.o));tr(t);R['cr'].pose(lambda q:(.60+.06*q['j'][0]+life(t,q),0,0,0))
    return up
shot(8,go=face_down,world=dict(kind='full',skip=BOTH),cam=dict(a=((-122,-330,DK+122),(-98,-396,DK+76)),b=((-117,-338,DK+114),(-98,-396,DK+75)),lens=48,f=2.6,focus=(-97,-393,DK+77)))
# 44
shot(44,w=.48,world=dict(kind='noguests',clock=(4,54)),go=lambda R:tick(R,4,54,40),cam=dict(a=((-352,-86,DK+196),(-395,68,DK+213)),b=((-357,-66,DK+199),(-395,68,DK+214)),lens=50,f=4,focus=(-395,66,DK+215)))
def read44(R):
    lamp((-190,-250,DK+170),(-98,-426,DK+110),46,110000,(1,.87,.74));u=gran(R,[(-1,dict(head=(.34,.0,.02),gy=-.34,bin=.9,bout=.2,corner=-.3,squint=.2)),(1.3,dict(head=(.36,.02,.10),gx=.05)),(2.4,dict(head=(.12,.03,.22),gy=.05,wide=.4,squint=0)),(3.5,dict(head=(.36,.0,.0),gy=-.34,wide=0))],blinks=(.7,2.3,3.4),y=-440);cutarms(u);c=(-98,-411,DK+92);H,P=held('old',c,(0,-.86,.55),(0,.55,.86),'msg4.png','granny',right=True,elbow=np.array([-77.5,-444,DK+74.]));H2=hand('old','phone',(-109,-408,DK+82),(.62,.1,.75),(0,.6,-.55),False,'granny',elbow=(-118.5,-444,DK+74));lamp((-98,-416,DK+94),(-98,-436,DK+118),6,1500,(.95,.97,1));a=shake(H,P,.4);b2=[(o,o.location.copy()) for o in H2.o]
    def up(t):
        u(t);a(t)
        for o,l in b2: o.location=(l[0]+.2*math.sin(t*1.7),l[1],l[2]+.2*math.sin(t*2.3+1))
        R['cr'].pose(lambda g:turned(t,g))
    return up
shot(44,w=1.,go=read44,world=dict(kind='full',skip=BOTH),cam=dict(a=((-52,-288,DK+122),(-99,-426,DK+106)),b=((-58,-306,DK+121),(-99,-426,DK+107)),lens=50,f=2.6,focus=(-98,-428,DK+114)))
# 53
d(53,mix(pant(-1,6,lo=.0,hi=1.),[(-1,dict(head=(.1,.03,.05),bin=.8))]),dict(a=((-4,-62,-27),(20,10,-36)),b=((-2,-54,-29),(21,10,-37)),lens=58,f=2.4,focus=(20,12,-36)),w=1.,seed=31)
seat(53,.95,dx=30)
# 57 the old hand on the chair
def hand57(R):
    lap((-98,-402,DK+60));p=np.array([-77,-410,DK+48.]);lamp((-20,-330,DK+130),tuple(p),30,60000,(1,.87,.74));H=hand('old','hook',p+[1.2,-9.2,3.0],(-.12,1,-.12),(.10,.12,1),False,'granny',elbow=p+np.array([3,-37,24]));tr=tear(R,tuple(p+[.8,-1.4,4.35]),1.15,.40)
    def up(t): j=.05*math.sin(t*23)*(.6+.4*math.sin(t*2));H.move((j,0,.03*math.sin(t*31)));tr(t);R['cr'].pose(lambda g:turned(t,g))
    return up
shot(57,go=hand57,world=dict(kind='full',skip=BOTH),w=.85,cam=dict(a=((-40,-352,DK+84),(-80,-410,DK+50)),b=((-44,-358,DK+80),(-80,-410,DK+50)),lens=52,f=2.6,focus=(-77,-408,DK+51)))
# --- the birthday
def flame(p,s=1.):
    a=np.linspace(0,np.pi,24);r=.55*np.sin(a)**1.2*(1-.45*(1-np.cos(a))/2);z=1.9*(1-np.cos(a))/2;v=BR.tube(np.stack([0*z,0*z,z],1),r+.004,16);m=bpy.data.materials.get('flame')
    if not m: m=mat('flame',(1,.5,.15),.5);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(1.,.46,.12,1);b.inputs['Emission Strength'].default_value=26.
    o=add('flame',v*s,BR.tubefaces(24,16),m);o.location=p;return o
def room(R,on=True):
    s=R['sc'];w=s.world;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(.010,.008,.012,1);b.inputs[1].default_value=1.;W.box((0,0,-78),(150,95,5),W.wood('table',(.16,.085,.045),(.07,.035,.02),.35,(.02,.3,.3),.3),1.);wl=mat('wall',(.16,.095,.075),.9);W.box((0,330,0),(1400,6,700),wl,1);W.box((0,0,-190),(1400,900,4),mat('fl',(.08,.045,.03),.5),1)
    rs=np.random.RandomState(8);m=mat('bulb',(1,.6,.25),.5);bb=m.node_tree.nodes['Principled BSDF'];bb.inputs['Emission Color'].default_value=(1.,.55,.20,1);bb.inputs['Emission Strength'].default_value=14.
    for r_ in range(3):
        for i in range(26): x=-420+i*33+rs.uniform(-6,6);z=95-38*r_+26*((x%280)/140-1)**2;q=add('bulb',*B.ball((x,310,z),(2.6,2.6,2.6),12),m)
def cake(R,n=9):
    ic=mat('icing',(.80,.70,.62),.45,Subsurface_Weight=.3,Subsurface_Scale=1.);z0=-75.4;P=[(0,0),(15,0),(15.6,.4),(15.6,10.),(15.2,11.2),(14.,11.8),(0,11.8)];o=add('cake',*W.lathe(P,96),ic);o.location=(0,0,z0);pl=add('plate',*W.lathe([(0,0),(17,0),(20,1.1),(20.3,1.4),(17,.6),(0,.5)],64),mat('plate',(.75,.74,.72),.15));pl.location=(0,0,z0-.6);rd=mat('berry',(.40,.02,.03),.2,Coat_Weight=.6);wx=[mat('wax%d'%i,c,.4,Subsurface_Weight=.3,Subsurface_Scale=.5) for i,c in enumerate(((.75,.30,.28),(.80,.66,.35),(.35,.52,.62)))];C_=[]
    for i in range(16): a=i*2*np.pi/16;q=add('berry',*B.ball((13*math.cos(a),13*math.sin(a),z0+12.6),(1.25,1.25,1.15),16),rd)
    for i in range(n): a=i*2*np.pi/n+.2;x,y=8*math.cos(a),8*math.sin(a);q=add('candle',BR.tube(np.linspace([x,y,z0+11.5],[x,y,z0+19],6),np.full(6,.42),14),BR.tubefaces(6,14),wx[i%3]);C_.append((x,y,z0+19.2))
    for x,y,z in C_: add('wick',BR.tube(np.linspace([x,y,z-.4],[x,y,z+.7],4),np.full(4,.07),8),BR.tubefaces(4,8),mat('wk',(.01,.01,.01),.9))
    return C_
def smoke(C_):
    m=mat('smoke',(.7,.65,.6),1.,Alpha=.10);O=[]
    for x,y,z in C_: O.append((add('smoke',BR.tube(np.linspace([0,0,0],[0,0,24],40),np.linspace(.12,1.5,40),10),BR.tubefaces(40,10),m),x,y,z))
    def up(u):
        for k,(o,x,y,z) in enumerate(O):
            o.hide_render=u<=0
            if u>0: q=np.linspace(0,1,40);h=min(u*16,30);c=np.stack([x+q**1.3*(2.6*np.sin(q*5-u*2.4+k)+1.0*np.sin(q*11-u*4+k*2)),y+q**1.3*1.8*np.cos(q*4-u*2+k),z+.5+q*h],1);B.setv(o,BR.tube(c,(.08+.55*q)*(1+.2*u),10));
        m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=max(0,.05*(1-u/3.2))
    return up
def candles(R,C_,tb=None):
    fl=[flame(c) for c in C_];L=lamp((0,0,-48),(0,40,0),7,0,(1,.55,.22));L2=lamp((0,-6,-50),(0,-60,0),7,0,(1,.55,.22));rs=np.random.RandomState(3).uniform(0,6,(9,3));sk=smoke(C_)
    def up(t):
        on=0
        for k,(o,c) in enumerate(zip(fl,C_)):
            off=(tb+.05*k*(1 if k<5 else .6)+.12) if tb is not None else 1e9;w=0 if tb is None else float(sm((t-tb+.35)/.35));a=max(0,1-max(t-off,0)/.10);o.hide_render=a<=0;on+=a;f=1+.10*math.sin(t*13+rs[k,0])+.07*math.sin(t*23+rs[k,1]);o.scale=(1+.3*w,1+.3*w,max(f*(1-.35*w)*a,.01));o.rotation_euler=(-1.0*w-.05*math.sin(t*9+k),.08*math.sin(t*7+rs[k,2]),0)
        e=on/9*(1+.05*math.sin(t*15)+.04*math.sin(t*27));L.data.energy=60000*e;L2.data.energy=26000*e;sk(t-tb-.3 if tb is not None else -1)
    return up
INS=dict(kind='none')
def bday(R,tb=None,dn=True,laptop=None):
    room(R);C_=cake(R);c=candles(R,C_,tb);lamp((-150,-60,90),(0,60,-10),60,120000,(1,.72,.48));lamp((160,250,80),(20,60,0),40,190000,(1,.62,.35));return c
def b49(R):
    c=bday(R,2.55);D_=person(R,'daniel','suit',[(-1,dict(head=(.10,.05,-.55),smile=1.2,corner=.3,squint=.5,jaw=.06,bin=.2,bout=.3,gx=-.1,gy=-.1)),(1.2,dict(head=(.0,-.05,-.30),jaw=.16)),(2.3,dict(head=(.16,.06,-.50),gy=-.3,jaw=.05)),(3.0,dict(head=(-.04,.05,-.35),jaw=.2))],at=(33,30,-31,-.30),blinks=(1.1,2.9),k=False)
    return lambda t:(c(t),D_(t))
shot(49,go=b49,world=INS,cam=dict(a=((-12,-108,-31),(9,6,-43.5)),b=((-10,-100,-33),(9,6,-44)),lens=36,f=3.6,focus=(6,6,-52)))
def b50(R):
    c=bday(R,None);X=[]
    for k,(w_,o_,x,y,z,yw) in enumerate((('granny','granny',-58,50,-36,.35),('owen','owen',-14,74,-28,.08),('daniel','suit',34,52,-28,-.25))): st=[(-1,dict(head=(.05,.05*(-1)**k,-.1+.1*k),smile=1.,squint=.5,jaw=.08,lift=.2,bin=.3,bout=.4,gy=-.15))]+[(.32*j+.09*k-.8,dict(jaw=(.34 if j%2 else .10),head=(.02+.06*(j%2),.07*math.sin(j*.9+k),-.1+.1*k+.05*math.sin(j*.7)))) for j in range(13)];X.append(person(R,w_,o_,st,at=(x,y,z,yw),blinks=(.6+.5*k,2.),seed=k+2,k=False))
    return lambda t:(c(t),[x(t) for x in X])
shot(50,go=b50,world=INS,cam=dict(a=((-26,-120,-24),(-8,40,-42)),b=((-14,-114,-25),(-6,40,-42)),lens=37,f=3.4,focus=(-10,60,-30)))
def b51(R):
    c=bday(R,-.35);g=mat('alu',(.42,.42,.44),.32,Metallic=.9);k_=mat('blk',(.012,.012,.014),.3);x,y,zt=25,32,-75.3;kb=W.box((x,y-12,zt+.9),(35,24,1.6),g,.4);fw,fh=35.,22.6;T_=mathutils.Matrix.Translation((x,y,zt+13.4))@mathutils.Euler((0,0,0)).to_matrix().to_4x4()
    for cx,cz,w_,h_ in((0,fh/2-.5,fw,1.1),(0,-fh/2+.7,fw,1.5),(-fw/2+.45,0,.9,fh),(fw/2-.45,0,.9,fh)): q=W.box((0,0,0),(w_,.7,h_),k_,.1);q.matrix_world=T_@mathutils.Matrix.Translation((cx,0,cz))
    sc_=.38;zc=zt+13.4;rm=mat('rm',(.42,.34,.28),.9);W.box((x,y+17,zc),(fw,.5,fh),rm,.05)
    for cx,cz,w_,h_ in((0,fh/2,fw,.4),(0,-fh/2,fw,.4),(-fw/2,0,.4,fh),(fw/2,0,.4,fh)): W.box((x+cx,y+8.7,zc+cz),(w_,16.4,h_),rm,.05)
    nm=mat('night',(.02,.03,.06),.5);nb=nm.node_tree.nodes['Principled BSDF'];nb.inputs['Emission Color'].default_value=(.10,.17,.32,1);nb.inputs['Emission Strength'].default_value=1.3;wx,wz=x-8.6,zc+2.6;W.box((wx,y+16.6,wz),(11,.3,12.5),nm,.05);wf=mat('wf',(.7,.68,.64),.5)
    for cx,cz,w_,h_ in((0,6.5,12.4,.8),(0,-6.5,12.4,.8),(-5.8,0,.8,13),(5.8,0,.8,13),(0,0,.45,13),(0,.5,11,.45)): W.box((wx+cx,y+16.2,wz+cz),(w_,.5,h_),wf,.05)
    rs=np.random.RandomState(4);sn=mat('snow',(.9,.93,1.),.8);sb=sn.node_tree.nodes['Principled BSDF'];sb.inputs['Emission Color'].default_value=(.8,.88,1,1);sb.inputs['Emission Strength'].default_value=1.4;S_=[(add('fl',*B.ball((0,0,0),(1,1,1),8),sn),rs.uniform(-5.2,5.2),rs.uniform(0,12),rs.uniform(.10,.22),rs.uniform(2.2,4.2),rs.uniform(0,6)) for _ in range(46)];y0=y-8.4+.0
    M=person(R,'maya','green',[(-1,dict(head=(.0,.06,.10),smile=1.35,corner=.45,jaw=.10,squint=.45,bin=.0,bout=.6))]+[(.33*j-.6,dict(jaw=.30 if j%2 else .08,head=(-.03+.05*(j%2),.09*math.sin(j*.8),.08*math.sin(j*.6)))) for j in range(16)],at=(x+4.6,y+8.5,zc+3.2,-.06),scale=sc_,blinks=(.9,2.6),k=False);lamp((x-3,y+2.2,zc+8),(x+4,y+8.5,zc+2),7,5200,(1,.86,.70));lamp((x+13,y+13,zc+8),(x+4,y+8.5,zc+2),5,600,(.7,.8,1))
    bo=mat('shell',(.004,.004,.005),.9)
    for cx,cz,w_,h_ in((0,fh/2+.4,fw+1.2,.3),(-fw/2-.4,0,.3,fh+1),(fw/2+.4,0,.3,fh+1)): W.box((x+cx,y+8.9,zc+cz),(w_,16.6,h_),bo,.02)
    for o in bpy.context.scene.objects:
        if o.type=='LIGHT': o.visible_camera=False;o.visible_glossy=False;o.visible_transmission=False
    gl=W.box((0,0,0),(fw-1.6,.05,fh-2.2),mat('glass',(1,1,1),.03,Transmission_Weight=1.,IOR=1.02,Alpha=.12),.01);gl.matrix_world=T_@mathutils.Matrix.Translation((0,-.1,0))
    def up(t):
        c(t);M(t)
        for o,fx,fz,r_,v,ph in S_: o.location=(wx+fx+.5*math.sin(t*1.1+ph),y+16.35,wz+6-((fz+v*t)%12));o.scale=(r_,)*3
    return up
shot(51,go=b51,world=INS,cam=dict(a=((4,-68,-50),(12,24,-62)),b=((17,-34,-53),(23,30,-62)),lens=40,f=4.5,focus=(25,32,-60),ease=1))
