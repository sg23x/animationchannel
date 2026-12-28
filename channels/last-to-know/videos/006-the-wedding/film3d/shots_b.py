# the crowd, the clock, the empty places
import bits as B
def wave(t,d0,row=.16,jit=.22,w=.38): return lambda g:float(sm((t-d0-row*g['r']-jit*abs(g['j'][0]))/w))
def life(t,g): return .03*math.sin(t*1.3+g['j'][1]*9)+.02*math.sin(t*2.1+g['j'][2]*7)
SIDE=lambda g:1. if g['x']>0 else -1.
AWAY=lambda g:SIDE(g)*(.55+.25*g['j'][1])
def crowdshot(i,fn,cam_,w=1.,extra=None,**W_):
    def go(R):
        x=extra(R) if extra else None
        def up(t): R['cr'].pose(lambda g:fn(t,g));x(t) if x else 0
        return up
    shot(i,go=go,cam=cam_,w=w,world=dict(kind='full',skip=(S3.MAYA,),**W_))
crowdshot(1,lambda t,g:(.05+.58*wave(t,.12)(g)+life(t,g),.10*g['j'][1]*(1-wave(t,.12)(g)),.05*g['j'][2],0),dict(a=((70,-170,DK+168),(6,-660,DK+96)),b=((52,-205,DK+162),(6,-660,DK+96)),lens=42,f=2.6,focus=(0,-480,DK+110)))
def phones3(i=3):
    def f(t,g): return (.60+.05*g['j'][0]+life(t,g),.08*g['j'][1],.04*g['j'][2],0)
    def real(R):                                                           # the man in the middle of the picture gets real hands: here they are close
        g=min(R['cr'].g,key=lambda q:abs(q['x']-154)+abs(q['y']-4+542));sk=g['b'].material_slots[1].material;ct=g['b'].material_slots[0].material;v,fa,m=S3.body_mesh('m');cc=v[fa].mean(1);cut=np.zeros(len(fa),bool)
        for g_ in(-1,1): A_,B_=np.array([g_*23,2,-50.]),np.array([g_*7.5,-25,-55.]);t_=((cc-A_)@(B_-A_))/((B_-A_)@(B_-A_));cut|=(t_>.12)&(np.linalg.norm(cc-A_-np.clip(t_,0,1.1)[:,None]*(B_-A_),axis=1)<5.6)&(cc[:,2]>-60.5)
        ok=(m!=2)&~cut;o=add('man3',v,fa[ok],ct);o.data.materials.clear()
        for x in g['b'].material_slots: o.data.materials.append(x.material)
        o.data.polygons.foreach_set('material_index',m[ok].astype(np.int32));Q_=np.load('guest2_m.npz');[o.data.attributes.new(n_,'FLOAT','POINT').data.foreach_set('value',Q_[n_].astype(F)) for n_ in('sd','td')];L=lambda p:np.array([g['x']-p[0],g['y']-p[1],g['z']+p[2]]);DV=lambda p:np.array([-p[0],-p[1],p[2]],float)
        th=.62;n=DV((0,math.sin(th),math.cos(th)));u=DV((0,-math.cos(th),math.sin(th)));c=L((1.5,-33.5,-47));col=ct.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value
        for g_ in(-1,1): tt=np.linspace(0,1,40);p0,p1=L((g_*9.5,0,-69)),L((g_*10,-40,-68.2));lg=add('thigh',BR.tube(p0+(p1-p0)*tt[:,None],9.35-1.6*tt),BR.tubefaces(40),ct);[lg.data.attributes.new(n_,'FLOAT','POINT').data.foreach_set('value',np.full(len(lg.data.vertices),9.,F)) for n_ in('sd','td')]
        H,P=held('owen',c,n,u,'bars.png','owen',e=1.6,pose=(FX['phone'],(.10,.20,.25,.35)),elbow=L((-23,2,-49)));H2=hand('owen','rest',L((13,-24,-55.5)),DV((-.30,-1,-.10)),(0,0,1),False,'owen',elbow=L((23,2,-49)))
        for h in(H,H2):
            for q in h.o:
                if q.name.startswith(('hand','fore')): q.data.materials[0]=sk
                if q.name.startswith('sleeve'): q.data.materials[0]=ct;[q.data.attributes.new(n_,'FLOAT','POINT').data.foreach_set('value',np.full(len(q.data.vertices),9.,F)) for n_ in('sd','td')]
        a=shake(Group(H.o+H2.o,(0,0,0)),P,.22)
        def up(t):
            g['b'].hide_render=True
            for q in g['P']: q.hide_render=True
            o.matrix_world=g['b'].matrix_world;a(t)
        return up
    crowdshot(i,f,dict(a=((172,-534,DK+126),(155,-503,DK+68)),b=((169,-529,DK+120),(155,-503,DK+69)),lens=44,f=2.2,focus=(154,-506,DK+70)),extra=real)
phones3()
crowdshot(4,lambda t,g:(.62-.56*wave(t,.05,.05,.25,.4)(g)+life(t,g),AWAY(g)*wave(t,.75,.04,.5,.45)(g),.05*g['j'][2],0),dict(a=((0,-215,DK+156),(0,-640,DK+98)),b=((0,-232,DK+154),(0,-640,DK+98)),lens=38,f=2.4,focus=(0,-440,DK+110)))
turned=lambda t,g:(.10+.10*g['j'][0]+life(t,g),AWAY(g),.05*g['j'][2],0)
crowdshot(5,turned,dict(a=((46,72,DK+160),(-14,-460,DK+112)),b=((38,60,DK+160),(-14,-460,DK+112)),lens=44,f=2.6,focus=(20,-470,DK+110)),extra=lambda R:bride(R,(-6,-72,np.pi),'bouquet'))
def tick(R,h,m,s0=20):
    def up(t): u=t%1.;R['clock']['set'](h,m,s0+int(t)+float(sm(u/.09))-1)
    return up
def clockcam(k=1.): return dict(a=((-352,-86,DK+196),(-395,68,DK+213)),b=((-356,-70,DK+198),(-395,68,DK+214)),lens=47,f=4,focus=(-395,66,DK+215))
shot(6,w=1.05,world=dict(kind='noguests',clock=(4,50)),go=lambda R:tick(R,4,50),cam=clockcam())
def ribbon(R):
    r=B.Ribbon((78.,-452.,DK+88),dir=(-.55,-.85,0),seed=1)
    def up(t): r.pose(t+3);R['cr'].pose(lambda g:turned(t,g))
    return up
shot(6,w=1.2,world=dict(kind='full',skip=(S3.MAYA,)),go=ribbon,cam=dict(a=((22,-362,DK+104),(80,-458,DK+80)),b=((14,-368,DK+102),(80,-458,DK+79)),lens=52,f=2.2,focus=(78,-452,DK+86)))
shot(7,w=1.,world=dict(kind='noguests'),go=lambda R:bride(R,(-48,-40,0),'bouquet',30),cam=dict(a=((44,-330,DK+148),(4,20,DK+134)),b=((38,-306,DK+147),(4,20,DK+134)),lens=46,f=3,focus=(-40,-40,DK+140)))
def seat(i,w,az=0,dx=0):
    def go(R):
        r=B.Ribbon((78.,-452.,DK+88),dir=(-.55,-.85,0),seed=2);R['fl'].bunch((98,-428,DK+52),(7,7,5),9,.8)
        def up(t): r.pose(t+9);R['cr'].pose(lambda g:(.12+.1*g['j'][0]+life(t,g),SIDE(g)*.5*(.6+.4*g['j'][1]),.04*g['j'][2],0))
        return up
    shot(i,w=w,world=dict(kind='full',skip=(S3.MAYA,)),go=go,cam=dict(a=((30+dx,-268,DK+126),(86,-436,DK+72)),b=((38+dx,-280,DK+122),(86,-436,DK+72)),lens=50,f=2.4,focus=(98,-432,DK+62)))
seat(7,.9)
shot(38,w=1.2,world=dict(kind='noguests',clock=(4,52)),go=lambda R:tick(R,4,52,5),cam=dict(a=((-432,-92,DK+190),(-395,68,DK+213)),b=((-428,-74,DK+194),(-395,68,DK+214)),lens=47,f=4,focus=(-395,66,DK+215)))
seat(38,1.,dx=60)
shot(22,world=dict(kind='noguests'),go=lambda R:None,cam=dict(a=((0,-440,DK+118),(0,96,DK+138)),b=((0,-405,DK+122),(0,96,DK+138)),lens=46,f=5,focus=(0,96,DK+140),shake=.5))
def bob(t,g): k=9+2.5*g['j'][3];e=.6+.4*math.sin(t*1.7+g['j'][0]*5);return (-.06+.05*g['j'][0]+.05*e*math.sin(t*k+g['j'][1]*6),.45*math.sin(g['j'][1]*7+t*.8),.10*g['j'][2]+.04*math.sin(t*k*.5),-1)
crowdshot(9,bob,dict(a=((-230,-190,DK+196),(30,-640,DK+92)),b=((-120,-200,DK+186),(20,-640,DK+92)),lens=40,f=2.8,focus=(-20,-470,DK+105),ease=1),face=dict(smile=.85,squint=.5,jaw=.10,lift=.3,gy=-.05,blink=.1),sh=13.)
crowdshot(56,turned,dict(a=((-44,62,DK+160),(20,-470,DK+110)),b=((-34,44,DK+160),(20,-470,DK+110)),lens=46,f=2.6,focus=(30,-470,DK+108)),extra=lambda R:bride(R,(2,-74,np.pi),'bouquet',60))
BOTH=(S3.MAYA,S3.GRAN)
def gran(R,st,z=-52.,blinks=(),seed=4,y=-426.,k=True):
    u=person(R,'granny','granny',st,at=(-98,y,z,np.pi),blinks=blinks,seed=seed,k=False);v,f,m=S3.body_mesh('w');ok=(v[f,2]<-55.5).all(1)&(m!=2);v=v*np.float32([1.08,1.,1.]);bv,bf=B.ball((0,4.6,-57),(16.6,11.6,12.),40);ff=f[ok];f=np.concatenate([ff,bf[:,[0,1,2]]+len(v),bf[:,[0,2,3]]+len(v)]);v=np.concatenate([v,bv.astype(F)]);m=np.concatenate([m[ok],np.zeros(2*len(bf),int)]);ok=np.arange(len(f));q=add('glap',v,f,mat('glapm',(.33,.24,.42),.8,Sheen_Weight=.5));sk=bpy.data.materials.get('hs_old') or mat('glsk',SKC['old'],.45,Subsurface_Weight=.2,Subsurface_Scale=.6);q.data.materials.append(sk);q.data.materials.append(mat('gshoe2',(.02,.018,.018),.35));zc=v[f[ok]].mean(1)[:,2];q.data.polygons.foreach_set('material_index',np.where(m[ok]==3,2,np.where(zc<-88,1,0)).astype(np.int32));q.location=(-98,y+4,z);q.rotation_euler=(0,0,np.pi);u.lap=q;return u
def g82(R):
    lamp((-190,-250,DK+190),(-98,-426,DK+150),46,150000,(1,.87,.74));u=gran(R,[(-1,dict(head=(.10,.02,.05),bin=.6,bout=.2)),(.3,dict(head=(.34,.0,.02),lean=(.30,0,0))),(1.0,dict(lean=(.12,0,0),head=(.10,0,0))),(1.5,dict(lean=(0,0,0),head=(-.03,.03,-.05),wide=.2))],blinks=(.35,1.9))
    def up(t):
        p=min(max((t-.35)/1.25,0),1);u.lap.hide_render=t>.45;u.p.at=(-98,-426+26*float(sm(p)),-52+43*float(sm(max(p-.15,0)/.85)),np.pi);u(t);R['cr'].pose(lambda g:(.06+life(t,g),AWAY(g)*(1-.8*wave(t,1.2)(g)),.05*g['j'][2],0))
    return up
shot(82,go=g82,world=dict(kind='full',skip=BOTH),cam=dict(a=((-58,-252,DK+126),(-106,-560,DK+116)),b=((-54,-262,DK+158),(-106,-560,DK+165)),lens=54,f=2.4,focus=(-98,-412,DK+140),ease=1),w=1.)
def g57(R):
    lamp((-190,-250,DK+170),(-98,-426,DK+110),46,120000,(1,.87,.74));u=gran(R,[(-1,dict(head=(.20,.0,-.35),gy=-.2,bin=.9,bout=.1,corner=-.3)),(1.0,dict(head=(.10,.02,-.05),gx=.1,gy=.05,wide=.3)),(1.9,dict(head=(.32,.03,.10),gy=-.35,bin=1.))],blinks=(.9,1.8))
    def up(t): u(t);R['cr'].pose(lambda g:(.22+.16*g['j'][0]+life(t*.6,g),.5*AWAY(g),.05*g['j'][2],0))
    return up
shot(57,go=g57,world=dict(kind='full',skip=BOTH),w=1.,cam=dict(a=((-150,-250,DK+140),(40,-560,DK+98)),b=((-132,-262,DK+137),(44,-560,DK+98)),lens=44,f=3.,focus=(-98,-430,DK+110)))
def settle(t,g): p=min(max((t+.55-.14*g['r']-.5*abs(g['j'][0]))/1.0,0),1);return (.03+life(t,g),.10*g['j'][1],.04*g['j'][2],-1,-26*(1-float(sm(p))),.30*(1-float(sm(p))))
crowdshot(82,settle,dict(a=((70,-150,DK+176),(-6,-640,DK+140)),b=((44,-170,DK+180),(-6,-640,DK+142)),lens=40,f=3,focus=(0,-400,DK+150)),w=1.15,standing=True)
crowdshot(91,lambda t,g:(.03+.55*wave(t,1.0,.12,.4)(g)+life(t,g),.08*g['j'][1],.04*g['j'][2],0),dict(a=((-60,-150,DK+182),(0,-640,DK+138)),b=((-44,-185,DK+178),(0,-640,DK+138)),lens=40,f=3,focus=(0,-410,DK+150)),standing=True)
shot(90,world=dict(kind='noguests',altar=False,ry=-300),go=lambda R:(S3.blades((0,-1380),260,60000,9.),bride(R,(6,-1330,0),'bouquet',20))[1],cam=dict(a=((-34,-1520,DK+150),(20,-900,DK+118)),b=((-30,-1500,DK+150),(20,-900,DK+118)),lens=44,f=3,focus=(6,-1330,DK+130)))
