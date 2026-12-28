# people
def two(R,*u): return lambda t:[f(t) for f in u]
def cutarms(u,z=-46.5,side=0):
    tr=bpy.data.materials.new('gone');tr.use_nodes=True;n=tr.node_tree;t=n.nodes.new('ShaderNodeBsdfTransparent');n.links.new(t.outputs[0],n.nodes['Material Output'].inputs[0])
    for o in u.p.cl:
        if o.name.split('.')[0] in('chestarm','sleeve'):
            o.data.materials.append(tr);v=np.empty(len(o.data.vertices)*3,F);o.data.attributes['rest'].data.foreach_get('vector',v);v=v.reshape(-1,3);f=np.array([p.vertices[0] for p in o.data.polygons]);o.data.polygons.foreach_set('material_index',((v[f,2]<z)&(v[f,0]*side>=0)).astype(np.int32))
# 10 Maya pulls him along
def sled(R):
    R['sc'].render.use_motion_blur=False
    key((0,-560,-10),e=1);lamp((-150,-260,20),(0,-640,-30),70,420000,(1,.87,.74))
    M=person(R,'maya','green',[(-1,dict(head=(-.16,.05,.30),smile=1.35,corner=.4,squint=.5,jaw=.08,bin=.3,bout=.35,lift=.45,lean=(.10,0,0))),(1.3,dict(head=(-.20,-.05,-.10),jaw=.18)),(2.4,dict(head=(-.14,.06,-.50),jaw=.06)),(3.5,dict(head=(-.20,.0,.05),jaw=.18))],at=(16,-640,-8,np.pi),blinks=(1.2,3.3),k=False)
    Dn=person(R,'daniel','suit',[(-1,dict(head=(-.05,.05,.12),smile=1.35,corner=.4,squint=.6,jaw=.08,bin=.3,bout=.35,lift=.45,lean=(-.10,0,0))),(1.0,dict(head=(-.10,-.06,-.12),jaw=.2)),(2.2,dict(head=(.02,.08,.10),jaw=.08)),(3.4,dict(head=(-.08,-.05,-.08),jaw=.2))],at=(-34,-806,-84,np.pi),blinks=(.8,2.9),seed=5,k=False)
    m=mat('sheet',(.84,.82,.78),.8,Sheen_Weight=.3);n=70;u=np.linspace(0,1,n);w=np.linspace(-1,1,25);H=[hand('him','grip',(-34+g*5.5,-780,-114),(-g*.75,.35,.1),(0,1,.25),g>0,'suit',elbow=(-34+g*25,-804,-126)) for g in(-1,1)];SKR=add('skirt',*W.lathe([(12.6,0),(14.5,-14),(17,-40),(21,-80),(25,-112),(24.5,-112.4),(16.5,-40),(12,0)],64),mat('skg',(.035,.17,.085),.58,Sheen_Weight=.5));TR=mat('trs',(.022,.034,.075),.82,Sheen_Weight=.5);LG=[PR.tube((-34+g*8.5,-762,-141),(-34+g*8,-812,-150),6.4,9.,TR,fold=.5,seed=g+3) for g in(-1,1)]+[PR.tube((-34+g*8.5,-764,-141),(-34+g*10,-726,-166),6.2,4.8,TR,fold=.5,seed=g+7) for g in(-1,1)];HM=hand('maya','grip',(28,-626,-37),(-.15,-.30,.95),(.25,1,.3),True,'bare',elbow=(36.5,-642,-54));HN=hand('maya','grip',(17,-623,-44),(.62,-.10,.70),(-.2,1,.2),False,'bare',elbow=(-4.5,-642,-54));HM.o.append(add('elb',*B.ball((36.5-28,-642+626,-54+37),(4.5,4.5,4.9)),bpy.data.materials['hs_maya']));HN.o.append(add('elb',*B.ball((-4.5-17,-642+623,-54+44),(4.5,4.5,4.9)),bpy.data.materials['hs_maya']));cutarms(M);sh=add('sheet',*S3.grid(*np.meshgrid(u,w,indexing='ij'),np.zeros((n,25))),m)
    def up(t):
        k=t*2*np.pi*1.75;y=58*t;b=1.7*abs(math.sin(k))-1.;sw=1.8*math.sin(k);M.p.at=(16+sw,-640+y,-8+b,np.pi+.03*math.sin(k));M(t);j=.35*math.sin(t*31)*math.sin(t*5);Dn.p.at=(-34+2.5*math.sin(t*2.1),-806+y,-84+j,np.pi+.05*math.sin(t*2.1));Dn(t)
        for h_ in H: h_.move((2.5*math.sin(t*2.1),y,j))
        SKR.location=(16+sw,-642.5+y,-8+b-47);SKR.rotation_euler=(.05*math.sin(k+1),.05*math.sin(k),0);[o.__setattr__('location',(2.5*math.sin(t*2.1),y,j)) for o in LG];HM.move((sw,y,b));HN.move((sw,y,b))
        A=np.array([26.4+sw,-627+y,-30.5+b]);A1=np.array([27+sw,-637+y,-16.6+b]);A2=np.array([24+sw,-655+y,-25+b]);B_=np.array([-34+2.5*math.sin(t*2.1),-778+y,-112+j]);P=np.concatenate([A+(A1-A)*np.linspace(0,1,10)[:,None],A1+(A2-A1)*np.linspace(.1,1,10)[:,None],[A2+(B_-A2)*q+np.array([0,0,-14*math.sin(np.pi*q)+1.6*math.sin(q*9-t*11)*math.sin(np.pi*q)]) for q in np.linspace(.03,1,50)]]);wd=(4.2+3.*np.sin(np.pi*np.linspace(0,1,70)))*(.45+.55*sm(np.linspace(0,1,70)/.12))
        x=P[:,None,0]+wd[:,None]*w[None]*(1+.0*w);z=P[:,None,2]+1.1*np.sin(w[None]*9+3*u[:,None])*np.sin(np.pi*u)[:,None]**.3;yy=P[:,None,1]+0*w[None];B.setv(sh,np.stack([x,yy,z],-1).reshape(-1,3));R['cr'].pose(lambda g:bob(t,g))
    return up
shot(10,go=sled,world=dict(kind='full',skip=(S3.MAYA,),face=dict(smile=.85,squint=.5,jaw=.10,lift=.3,gy=-.05,blink=.1),sh=13.),cam=dict(a=((-34,-452,14),(-22,-700,-44)),b=((-30,-178,14),(-22,-426,-44)),lens=42,f=3.,focus=None))
# 11 the wasp
def wasp(R):
    c=np.array([0,-60,-58.]);R['fl'].bunch(tuple(c),(9,8,7),30,1.05);[o.modifiers.new('s','SUBSURF').__setattr__('render_levels',2) for o in bpy.data.objects if o.name.startswith('rose')];S_=B.Wasp(1.9);p1=c+[1.0,-9.6,7.6];lamp((-40,-140,-10),tuple(c),24,150000,(1,.87,.74))
    def up(t):
        a=float(sm((t-.15)/1.05));L=np.array([14*(1-a)*math.cos(t*4),-6*(1-a)-5*math.sin(np.pi*a),11*(1-a)+2*math.sin(np.pi*a)]);j=(1-a)*.5*np.array([math.sin(t*37),0,math.cos(t*31)]);w=max(t-1.4,0);crawl=.9*float(sm(w/1.6));S_.at(tuple(p1+L+j+np.array([-crawl,-.15*crawl,.35*crawl])),(1.05*0+.75,.0,.55+.5*(1-a)+.35*float(sm(w/1.0))),fly=1. if a<1 else max(0,1-(t-1.2)/.12),t=t)
    return up
shot(11,go=wasp,world=dict(kind='noguests'),cam=dict(a=((-12,-106,-41),(1,-64,-52)),b=((-9,-99,-42),(1.,-66,-51.5)),lens=60,f=4,focus=(1.,-69.6,-50.5)))
# 18 Maya runs for the ring
def maya18(R):
    u=person(R,'maya','green',[(-1,dict(head=(.12,.0,.55),gx=.2,gy=-.2,wide=.5,bout=.4,smile=.3)),(.35,dict(head=(-.03,.05,-.06),gx=0,gy=.02,smile=.75,squint=.25,wide=.2)),(1.7,dict(head=(-.02,-.08,-.10),lift=.3)),(2.9,dict(head=(.05,.02,.5),smile=.9))],at=(18,10,-8,0),blinks=(.45,2.3),seed=6)
    def up(t):
        q=max(t-3.0,0);a=float(sm(q/.45));x=330*q*q if q<.55 else 330*.3025+363*(q-.55);u.p.at=(18+x,10-20*a,-8-1.5*math.sin(min(q,.25)/.25*np.pi)+1.6*abs(math.sin(q*11))*a,1.35*a);u(t)
    return up
shot(18,go=maya18,world=dict(kind='noguests'),cam=dict(a=((-28,-122,-8),(22,10,-12)),b=((-24,-114,-8),(24,10,-12)),lens=52,f=2.2,focus=(18,2,-8)))
# 23 24 Owen
OP=(-52,14,-2,0)
def bookin(R,op0=1.25):
    k_=B.Book();H=hand('owen','rest',(-38.5,-33.5,-40),(-.72,-.05,.62),(.1,-1,-.35),True,'owen',elbow=(-24,-8,-58));H2=hand('owen','rest',(-68.5,-33.5,-40),(.72,-.05,.62),(-.1,-1,-.35),False,'owen',elbow=(-83,-8,-58));return k_,[H,H2]
def owen(i,st,cam_,w=1.,close=None,blinks=(),seed=1):
    def go(R):
        u=person(R,'owen','owen',st,at=OP,blinks=blinks,seed=seed);k_,H=bookin(R)
        def up(t):
            u(t);y=.15*math.sin(t*1.5);op=1.22*(1-(float(sm((t-close)/.5)) if close else 0))+.03;k_.at(mathutils.Matrix.Translation((-53.5,-31,-29+y))@mathutils.Euler((.55,0,np.pi)).to_matrix().to_4x4(),op)
            for g,h_ in zip((1,-1),H): h_.move((-g*2.0*(1.25-op)/1.22,0,y))
        return up
    shot(i,go=go,cam=cam_,w=w,world=dict(kind='noguests'))
owen(23,[(-1,dict(head=(.05,.02,.35),bin=.6,gx=.15)),(.45,dict(head=(.02,.06,-.12),gx=0,bin=.85,wide=.3)),(1.5,dict(head=(.0,-.04,.55),gx=.3))],dict(a=((-88,-112,-6),(-50,14,-9)),b=((-84,-104,-6),(-50,14,-9)),lens=50,f=2.2,focus=(-52,6,-4)),w=1.75,blinks=(.4,))
def shake23(R):
    lamp((-190,-250,DK+170),(-98,-426,DK+110),46,120000,(1,.87,.74));u=gran(R,[(-1,dict(head=(.10,.02,0),bin=.9,corner=-.3,gy=-.1)),(.12,dict(head=(.12,.02,.26))),(.38,dict(head=(.12,.02,-.24))),(.66,dict(head=(.12,.02,.18))),(.92,dict(head=(.14,.02,0)))])
    def up(t): u(t);R['cr'].pose(lambda g:turned(t,g))
    return up
shot(23,go=shake23,w=1.,world=dict(kind='full',skip=BOTH),cam=dict(a=((-76,-292,DK+122),(-100,-426,DK+115)),b=((-78,-298,DK+122),(-100,-426,DK+115)),lens=54,f=2.2,focus=(-98,-418,DK+118)))
owen(24,[(-1,dict(head=(.30,.0,.05),gy=-.35,bin=.3)),(1.4,dict(head=(-.02,.03,.30),gx=.25,gy=.05,bin=.6)),(2.6,dict(head=(.0,.05,-.10),gx=0,smile=.12,bin=.9)),(4.1,dict(head=(.26,.02,.02),gy=-.35)),(5.1,dict(head=(.10,.04,-.05),gy=-.05,bin=1.))],dict(a=((-66,-160,2),(-53,14,-20)),b=((-62,-144,2),(-53,14,-18)),lens=44,f=2.6,focus=(-52,4,-10)),close=4.0,blinks=(1.35,2.5,4.0),seed=2)
# 30 he climbs over
def rise(R):
    lamp((-70,20,-10),(8,160,-60),40,130000,(1,.87,.74));u=person(R,'daniel','torn',mix(pant(-1,12,lo=.1,hi=1.),[(-1,dict(head=(.30,.0,.10),gy=.2,bin=1.,jaw=.25,frown=.3,squint=.3)),(1.1,dict(head=(.10,.05,.05),gy=.05,squint=0,wide=.3)),(2.0,dict(head=(-.02,.06,-.10),wide=.7,jaw=.18)),(3.0,dict(head=(.03,.02,-.06)))]),at=(6,166,-100,0),blinks=(1.0,2.7),seed=9,k=False);H=[hand('him','hook',(x,152.5,DK+102.2),(yaw,-1,.22),(0,.22,1),x<0,'shirt',elbow=(x*1.05,176,DK+76)) for x,yaw in((27,.10),(-16,-.08))]
    def up(t):
        a=float(sm((t-.1)/1.5));p=5*math.sin(t*3.1)*(1-a)*a;u.p.at=(6+.8*math.sin(t*1.7),166-4*a,-112+58*a+p*.4+.5*math.sin(t*2.6),0);u(t)
    return up
shot(30,go=rise,world=SEA,cam=dict(a=((-22,18,-56),(6,160,-62)),b=((-17,32,-55),(6,160,-60)),lens=50,f=2.2,focus=(6,156,-58)))
# 31 the shirt, the foot
def chest31(R): return person(R,'daniel','torn',mix(pant(-1,8,lo=.0,hi=1.1),[(-1,dict(head=(.05,.03,-.05),bin=.8,jaw=.1))]),seed=3)
shot(31,go=chest31,w=1.,world=SEA,cam=dict(a=((-27.6,-102.4,-22.5),(5.6,16,-24.5)),b=((-30,-100,-14),(5,16,-15)),lens=54,f=2.6,focus=(10,8,-28),ease=1))
def foot31(R):
    k=(10,-6,DK);F1=B.barefoot(True);F2=B.barefoot(False);tr=mat('trou',(.018,.024,.045),.85,Sheen_Weight=.4);lamp((-70,-110,DK+70),(8,-10,DK+6),30,60000,(1,.87,.74))
    for O_,x,y,r in((F1,1,-12,.10),(F2,23,4,-.14)):
        for o in O_: o.location=(x,y,DK);o.rotation_euler=(0,0,r)
    for x,y,s_ in((1,-12,1),(23,4,2)): PR.tube((x,y+2.2,DK+13),(x,y+3,DK+50),6.3,8.6,tr,fold=.55,seed=s_,scal=1.2)
    B.stain((3,-26,DK+.2),5.5,2);B.stain((-9,-34,DK+.2),1.3,3);B.stain((11,-33,DK+.2),.9,4)
    for j,(x,y) in enumerate(((16,38),(-4,70))): B.stain((x,y,DK+.2),3.2,5+j)
    return lambda t:None
shot(31,go=foot31,w=1.15,world=SEA,cam=dict(a=((-46,-104,DK+30),(9,-12,DK+7)),b=((-40,-96,DK+26),(8,-13,DK+6)),lens=52,f=2.2,focus=(2,-22,DK+4)))
OTS=dict(a=((50,-232,-20),(1,0,-11)),b=((46,-222,-19),(1,0,-10)),lens=62,f=1.8,focus=(10,13,0))
d(32,mix(pant(-1,8,lo=.1,hi=1.),[(-1,dict(head=(.04,.04,-.08),bin=1.,wide=.6,jaw=.14)),(1.4,dict(head=(.14,.03,.12),gy=-.25))]),OTS,blinks=(.9,),seed=21,extra=lambda R:bride(R,(1,-104,-.1),'dress',10))
d(36,mix(pant(-1,8,lo=.3,hi=.8),[(-1,dict(head=(.02,.03,-.08),bin=1.,wide=.6,jaw=.05)),(1.3,dict(head=(.10,.05,.10),gx=.2,gy=-.2,wide=.1))]),OTS,blinks=(1.2,),seed=22,extra=lambda R:bride(R,(1,-104,-.1),'held',70))
GR=dict(kind='noguests',altar=False)
def d87(R):
    y=-1420;lamp((-85,y-70,-10),(0,y,-3),34,112000,(1,.87,.74));S3.blades((0,y+120),200,30000,9.);return person(R,'daniel','torn',[(-1,dict(head=(.12,.10,-.02),bin=.7,wide=0,jaw=.05,gy=-.15,breath=.6)),(.9,dict(head=(.0,.10,-.08),gy=.02)),(2.3,dict(smile=.35,squint=.25,bin=.9)),(2.9,dict(head=(.08,.12,-.02)))],at=(4,y,-60,0),blinks=(.8,2.2),seed=23,k=False)
shot(87,go=d87,world=GR,cam=dict(a=((-34,-1534,-58),(8,-1420,-63)),b=((-30,-1524,-58),(8,-1420,-63)),lens=62,f=2.,focus=(4,-1427,-60)))
