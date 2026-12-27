# Daniel talks. He stands behind the altar line, the sea in his back, you in front of him
DP=(10,20,0,0)
def key(at,e=112000,side=-1): x,y=at[0],at[1];lamp((x+side*85,y-70,55),(x,y,-3),34,e,(1,.87,.74))
def person(R,who,wear,st,at=DP,blinks=(),seed=1,lips=None,wind=.55,loud=1.,scale=1.,k=True,e=112000):
    p=K3.Person(who,wear,at,scale);A=act(R['D'],st,blinks,seed);i=R['id'] if lips is None else lips;L=[]
    if i and TL[i]['speaker'].lower()==who: L=[Lips(i,TL[i]['say']-TL[i]['f0']/24-R['t0'])]
    S=Speak(A,L,loud);key(at,e) if k else 0
    def up(t): g=lambda x:(*S.at(x),x,wind);p.pose(*g(t),vel=(g(t-.012),g(t+.012)))
    up.p=p;return up
def bride(R,at=(0,-70,0),pose=None,ph=0): b=Standing(at,HD.get(pose));return lambda t:b.pose(ph+t*FPS)
def both(*u): return lambda t:[f(t) for f in u if f]
def dcam(l=(-40,-126,0),t=(5,0,-2),l2=None,t2=None,lens=62,at=DP,f=2.0,**k):
    o=np.array([at[0],at[1],0]);A=(tuple(o+l),tuple(o+t));B=(tuple(o+(l2 or np.array(l)*.95)),tuple(o+(t2 or t)));return dict(a=A,b=B,lens=lens,f=f,focus=(at[0],at[1]-7,0),**k)
TORN=dict(kind='full',skip=(S3.MAYA,S3.GRAN))
def d(i,st,cam_=None,blinks=(),w=1.,wear='torn',extra=None,seed=1,world=None,loud=1.,**k):
    def go(R): u=person(R,'daniel',wear,st,blinks=blinks,seed=seed,loud=loud,**k);x=extra(R) if extra else None;return both(u,x)
    shot(i,go=go,cam=cam_ or dcam(),w=w,world=world or dict(kind='sea'))
SAD=dict(bin=.8,bout=.15,corner=-.15,jaw=.03)
# --- before: the good suit, laughing
d(12,[(-1,dict(head=(.04,.0,.10),gx=.10,gy=-.30,wide=.35,bin=.2,bout=.2,jaw=.02)),(.10,dict(gy=-.34)),(.55,dict(head=(-.02,.02,-.05),gx=0.,gy=.02,wide=.55,bin=.3)),(1.2,dict(head=(.0,.03,-.04)))],dcam((-34,-118,0),(4,0,-3),(-32,-108,0),lens=60),wear='suit',world=dict(kind='full',crowd=lambda g:(.0,.2*g['j'][1],.0,-1)))
d(14,[(-1,dict(head=(.0,.02,.55),gx=.25,smile=.75,squint=.5,lift=.3,jaw=.18,bin=.3,bout=.3)),(1.5,dict(head=(-.05,.05,.12),gx=-.05,smile=.9,jaw=.10)),(3.0,dict(head=(.02,-.04,-.08),gx=0.,smile=.8)),(4.4,dict(head=(-.06,.05,-.02),jaw=.24,squint=.7,smile=1.))],dcam((-46,-122,2),(4,0,-3),(-38,-112,1),lens=58),blinks=(1.45,3.3),wear='suit',loud=.9)
d(15,[(-1,dict(head=(.0,.04,-.12),smile=.75,squint=.4,bin=.2,bout=.25,jaw=.06)),(1.3,dict(head=(-.03,.06,-.06),bout=.6,smile=.6)),(2.0,dict(head=(.05,.02,-.10),bout=.2,smile=.95,squint=.6)),(3.4,dict(head=(.02,.08,-.04),jaw=.14))],dict(a=((50,-232,-20),(1,0,-11)),b=((46,-222,-19),(1,0,-10)),lens=62,f=1.8,focus=(10,13,0)),blinks=(1.9,),wear='suit',extra=lambda R:bride(R,(1,-104,-.1),'crossed',10))
d(21,[(-1,dict(head=(.20,.02,.42),gx=.15,gy=-.30,bin=.7,frown=.4,jaw=.03,corner=-.2)),(.45,dict(head=(.08,.0,.50),gx=.30,gy=-.05)),(1.2,dict(head=(.05,.0,.72),gx=.35))],dcam((-30,-116,0),(5,0,-3),(-34,-120,0),lens=62),wear='suit',seed=4)
# --- after: torn, out of breath
def pant(t0,n,D=8,lo=.1,hi=1.): return [(t0+k*.62,dict(breath=hi if k%2==0 else lo)) for k in range(n)]
def mix(*L): return sorted([x for l in L for x in l],key=lambda x:x[0])
d(33,mix(pant(-1,8),[(-1,dict(head=(.10,.02,-.10),gx=.02,bin=.95,bout=.3,wide=.45,jaw=.20)),(.95,dict(jaw=.05,head=(.0,.04,-.05))),(1.5,dict(head=(.12,.04,.10),gy=-.25,gx=.1))]),dcam((-28,-104,-1),(4,0,-3),lens=62),blinks=(.8,),loud=.9)
d(35,mix(pant(-1,9,lo=.3,hi=.8),[(-1,dict(head=(.02,.02,-.08),bin=.95,bout=.4,wide=.6,jaw=.06)),(.9,dict(head=(-.03,.06,-.12))),(1.8,dict(head=(.05,-.03,-.04),bin=1.1)),(2.6,dict(head=(-.02,.05,-.10),wide=.9))]),dcam((-26,-96,1),(3,0,-2),(-22,-86,1),lens=62),blinks=(1.5,3.1),seed=3)
d(37,[(-1,dict(head=(.0,.02,-.08),gx=.0,bin=.9,wide=.3,jaw=.04)),(.7,dict(head=(.10,.05,.16),gx=.25,gy=-.20,wide=0)),(1.4,dict(head=(.04,.06,-.06),gx=0,gy=.02,bin=1.0,corner=-.3)),(3.2,dict(head=(.16,.08,.02),gy=-.30))],dcam((-52,-112,-2),(6,0,-3),(-44,-104,-2),lens=64),blinks=(.65,2.7),seed=5)
d(39,[(-1,dict(head=(.10,.03,.80),gx=.28,bin=.1,frown=.25)),(1.25,dict(gx=-.42,head=(-.06,.05,-.16),bin=.95,bout=.75,wide=1.,jaw=.32,breath=1.)),(1.55,dict(gx=.06)),(1.95,dict(wide=.5,jaw=.16,breath=.4,bout=.35))],dcam((-30,-126,-1),(5,0,-2.4),(-27,-112,-1),lens=62),blinks=(1.2,),seed=3)
d(40,[(-1,dict(head=(.05,.05,-.14),gx=.05,bin=.8,wide=.4,jaw=.08)),(1.2,dict(head=(.24,.05,-.10),gy=-.42,gx=.06))],dcam((-26,-104,-1),(4,0,-3),lens=64),w=1.6,blinks=(.9,),seed=6)
def heel(R,up=True): import shot_heel as H;return H.heel(R,up)
shot(40,w=1.15,world=dict(kind='sea'),go=lambda R:heel(R,True),cam=dict(a=((-34,-178,DK+11),(-14,-68,DK+9)),b=((-31,-174,DK+11),(-14,-68,DK+9)),lens=62,f=2.2,focus=(-10,-78,DK+7)))
d(40,[(-1,dict(head=(.28,.05,-.12),gx=.06,gy=-.42,bin=.6)),(.30,dict(head=(.02,.09,-.08),gx=.05,gy=.04,bin=1.05,wide=.35,breath=.95)),(1.25,dict(head=(.10,.08,-.09),breath=.2))],dcam((-24,-104,-2),(4,0,-3.2),lens=62),w=1.5,blinks=(.25,),seed=7)
shot(41,w=.9,world=dict(kind='sea'),go=lambda R:heel(R,False),cam=dict(a=((-34,-178,DK+11),(-14,-68,DK+9)),b=((-36,-181,DK+11),(-14,-68,DK+9)),lens=62,f=2.2,focus=(-10,-78,DK+7)))
d(41,[(-1,dict(head=(.20,.06,-.08),gy=-.42,bin=.9,breath=.9,jaw=.08)),(.45,dict(breath=-.6,jaw=.20,gy=-.36)),(1.3,dict(head=(.04,.05,-.06),gy=.02,jaw=.04)),(2.3,dict(head=(.0,.03,-.10),wide=.4)),(3.1,dict(head=(.08,.05,.14),gx=.2,gy=-.1))],dict(a=((50,-232,-20),(1,0,-11)),b=((46,-222,-19),(1,0,-10)),lens=62,f=1.8,focus=(10,13,0)),w=2.6,blinks=(1.2,2.9),seed=8,extra=lambda R:bride(R,(1,-104,-.1),'crossed',40))
d(42,[(-1,dict(head=(.05,.02,.40),gx=.45,gy=.12,bin=.6,frown=.2)),(.95,dict(head=(.08,.05,-.02),gx=.0,gy=-.10,bin=.9)),(2.0,dict(head=(.18,.07,.05),gy=-.35)),(2.6,dict(head=(.12,.03,.30),gx=.4,gy=.05))],dcam((-40,-110,-1),(5,0,-3),(-36,-102,-1),lens=64),blinks=(.85,2.2),seed=9)
d(46,[(-1,dict(head=(-.02,.10,-.30),gx=-.2,bin=.8,wide=.7,jaw=.05,lean=(-.03,.05,-.10),pos=(-10,-3,0))),(.35,dict(head=(.0,.05,-.10),gx=.0,lean=(-.02,.01,-.02),pos=(0,0,0))),(1.2,dict(head=(-.05,.04,-.06),wide=.9))],dcam((-22,-92,0),(3,0,-2),(-20,-84,0),lens=60),blinks=(.3,),seed=10)
d(47,[(-1,dict(head=(.0,.04,-.08),bin=1.,wide=.45,jaw=.04)),(1.1,dict(head=(-.03,-.04,-.05))),(1.9,dict(head=(.08,.07,-.02),gy=-.12,bin=1.1,corner=-.3)),(2.9,dict(head=(.03,.05,-.06),gy=.03))],dcam((-50,-100,2),(5,0,-3),(-42,-90,1),lens=64),blinks=(1.0,2.6),seed=11)
d(48,[(-1,dict(head=(.0,.04,-.06),bin=.9,wide=.3)),(.5,dict(jaw=.35)),(.7,dict(jaw=.08,pucker=.5)),(.95,dict(jaw=.40,pucker=0,corner=.3)),(1.15,dict(jaw=.12)),(1.4,dict(jaw=.30,corner=0,head=(-.04,-.03,-.10))),(1.7,dict(jaw=.05)),(2.0,dict(jaw=.38,pucker=.4)),(2.3,dict(jaw=.10,pucker=0)),(2.6,dict(jaw=.3)),(2.9,dict(jaw=.05,head=(.05,.05,-.02))),(3.4,dict(jaw=.33)),(3.7,dict(jaw=.06))],dcam((-20,-86,0),(3,0,-3),(-17,-66,-1),(2,0,-1),lens=60,ease=1),blinks=(1.3,3.2),seed=12)
d(52,[(-1,dict(head=(.02,.03,-.05),bin=.8,wide=.2,jaw=.02)),(1.1,dict(gx=.25,gy=-.12)),(1.7,dict(gx=.0,gy=.02,wide=.55)),(2.9,dict(head=(.09,.04,.08),gx=.12,gy=-.3))],dcam((26,-80,0),(-4,0,-1),(22,-63,0),(-3,0,0),lens=64,ease=1),blinks=(1.05,2.6),seed=13)
d(54,[(-1,dict(head=(.06,.03,.10),gy=-.2,bin=.8,jaw=.03)),(1.9,dict(head=(-.02,.04,-.10),gy=.02,wide=.7,bin=1.,jaw=.14,breath=.9)),(2.9,dict(jaw=.05))],dict(a=((50,-232,-20),(1,0,-11)),b=((46,-222,-19),(1,0,-10)),lens=64,f=1.8,focus=(10,13,0)),blinks=(1.8,),seed=14,extra=lambda R:bride(R,(1,-104,-.1),'crossed',80))
d(55,[(-1,dict(head=(.0,.03,-.08),wide=.4,bin=1.,jaw=.10)),(1.2,dict(jaw=.0,head=(.06,.04,-.02))),(2.0,dict(head=(.10,.05,.10),gx=.2,gy=-.15)),(3.2,dict(head=(.20,.06,.16),gy=-.4,gx=.1,wide=0)),(4.1,dict(head=(.22,.05,.18)))],dcam((-22,-92,0),(3,0,-3),(-19,-74,0),lens=62),blinks=(1.1,3.0),seed=15)
d(58,mix(pant(-1,8,lo=.2,hi=.9),[(-1,dict(head=(-.04,.08,-.22),bin=1.1,bout=.5,wide=.95,jaw=.10)),(.9,dict(head=(.02,.02,-.08))),(1.8,dict(head=(-.05,.07,-.14))),(2.7,dict(jaw=.12))]),dcam((20,-82,1),(-3,0,-2),(17,-72,1),(-3,0,-2),lens=60),blinks=(1.6,),seed=16)
d(59,[(-1,dict(head=(.0,.04,-.10),bin=1.,wide=.8,jaw=.08)),(.55,dict(head=(-.10,.06,-.30),gx=-.2,wide=1.2,bout=.9,jaw=.25,breath=1.1,lean=(-.12,0,-.10),pos=(-3,-6,0)))],dcam((-30,-110,-2),(3,0,-3),(-34,-118,-2),lens=58),blinks=(.45,),seed=17,loud=1.5)
d(70,[(-1,dict(head=(.04,.05,-.06),bin=.9,wide=.1,jaw=.03,squint=.15)),(2.0,dict(head=(.0,.06,-.05),smile=.18,bin=1.)),(3.2,dict(smile=.28,squint=.3))],dcam((24,-86,0),(-4,0,-2),(19,-68,0),(-3,0,-1),lens=62,ease=1),blinks=(1.5,3.3),seed=18)
