# hands and phones
import shot_hands as SH
SEA=dict(kind='sea')
def sq(i,cam_,w=1.,world=SEA,**k):
    def go(R): at=k.get('at',(0,-30,-74));lamp((at[0]-50,at[1]-80,at[2]+64),at,24,52000,(1,.87,.74));s=SH.Squeeze(**k);return s.pose
    shot(i,go=go,cam=cam_,w=w,world=world)
sq(16,dict(a=((-10,-96,-54),(.5,-30,-72.6)),b=((-7,-90,-54),(.5,-30,-72.8)),lens=70,f=1.8,focus=(0,-33,-72)),times=(1.0,1.75,2.5),sleeve='suit')
sq(43,dict(a=((-30,-92,-50),(-1,-30,-73)),b=((-26,-87,-51),(-1,-30,-73)),lens=66,f=1.8,focus=(0,-33,-72)),times=(.7,1.35,2.0),sleeve='torn',pull=2.95)
sq(88,dict(a=((-24,-1484,-52),(-1,-1420,-73)),b=((-19,-1479,-52),(-1,-1420,-73)),lens=68,f=1.8,focus=(0,-1423,-72)),world=dict(kind='noguests',altar=False),at=(0,-1420,-74),times=(1.1,1.8,2.5),sleeve='torn',yaw=.12)
# --- a phone in a hand. c: middle of the screen, n: toward the eye, u: up on the screen
def held(who,c,n,u,img,sleeve='lace',e=1.7,right=True,pose='phone',P=None,elbow=None):
    n=np.array(n,float);n/=np.linalg.norm(n);u=np.array(u,float);u-=n*(u@n);u/=np.linalg.norm(u);r=np.cross(u,n);c=np.array(c,float);g=1 if right else -1;P=P or S3.phone(HERE+'/pics/'+img,e=e);M=mathutils.Matrix(np.stack([r,-n,u],1).tolist()).to_4x4();M.translation=c
    for o in P: o.matrix_world=M
    w=c+g*r*10.4-u*9.4-n*(3.5 if who!='him' else 5.0);H=hand(who,pose,w,u*.55-g*r*.83+n*.06,-n,right,sleeve,elbow=elbow if elbow is not None else w-u*24+g*r*9-n*3);return H,P
def shake(H,P,A=.25,k=0.):
    b=[(o,o.location.copy()) for o in H.o+P]
    def up(t,d=(0,0,0)):
        j=(A*.5*math.sin(t*1.7+k),A*.4*math.sin(t*1.2+k),A*.5*math.sin(t*2.3+1+k))
        for o,l in b: o.location=(l[0]+j[0]+d[0],l[1]+j[1]+d[1],l[2]+j[2]+d[2])
    return up
def swap(P,L):
    """other pictures on the screen: [(time, picture)]"""
    im=[(a,bpy.data.images.load(HERE+'/pics/'+f)) for a,f in L];nd=next(x for x in P[1].material_slots[0].material.node_tree.nodes if x.type=='TEX_IMAGE')
    def up(t):
        for a,i in im:
            if t>=a: nd.image=i
    return up
def eyecam(c,n,u=0,d=46,lens=60,off=(0,0,0),f=2.,push=.06): c,n=np.array(c,float),np.array(n,float);n=n/np.linalg.norm(n);o=np.array(off,float);return dict(a=(tuple(c+o+n*d),tuple(c+o)),b=(tuple(c+o+n*d*(1-push)),tuple(c+o)),lens=lens,f=f,focus=tuple(c))
def screen(i,who,c,n,u,L,sleeve,w=1.,world=SEA,cam_=None,**k):
    def go(R): lamp((c[0]-40,c[1]-60,c[2]+70),c,28,42000,(1,.87,.74));H,P=held(who,c,n,u,L[0][1],sleeve,**k);a=shake(H,P);b=swap(P,L);return lambda t:(a(t),b(t))
    shot(i,go=go,cam=cam_ or eyecam(c,n),w=w,world=world)
N=(-.05,-.80,.60);U=(0,.6,.80)
screen(20,'him',(6,-4,-40),N,U,[(-1,'come0.png'),(.55,'come1.png'),(1.15,'come2.png')],'suit',cam_=eyecam((6,-4,-40),N,d=44,off=(1,0,1)))
screen(26,'her',(2,-30,-38),N,U,[(-1,'call1.png'),(1.15,'call2.png')],'lace')
def tableshot(i,L,buzz=None,w=1.,cam_=None,take=None,on=True):
    def go(R):
        c=(62,-60,DK);z=B.table(c);P=S3.phone(HERE+'/pics/'+L[0][1],e=1.6 if on else 0.);p=np.array([60,-66,z+.45]);B.lay(P,tuple(p),.25);R['fl'].bunch((76,-52,z+5),(9,8,7),24,1.);lamp((20,-130,z+70),tuple(p),26,38000,(1,.87,.74));s=swap(P,L)
        H=None
        if take: H=hand('him','hold',p+[13,-6,2.5],(-.92,.40,-.12),(.0,.15,1.),True,'suit',elbow=p+[38,-16,10]);
        def up(t):
            s(t);on_=buzz and any(a<t<a+.75 for a in buzz);d=.10*math.sin(t*150)*bool(on_);tk=0
            if H: a=sm((t-take)/.5);b=sm((t-take-.6)/.7);H.move(((1-a)*34+10*b,(1-a)*-18-8*b,(1-a)*9+20*b));tk=b
            B.lay(P,tuple(p+[d+10*tk,-8*tk,20*tk]),.25+.012*math.sin(t*170)*bool(on_))
        return up
    c=np.array([60,-64,DK+78]);shot(i,go=go,w=w,world=dict(kind='noguests'),cam=cam_ or dict(a=(tuple(c+[-10,-46,34]),tuple(c+[3,2,2])),b=(tuple(c+[-9,-43,32]),tuple(c+[3,2,2])),lens=52,f=2.2,focus=tuple(c)))
tableshot(2,[(-1,'lock0.png')],on=False)
tableshot(19,[(-1,'lock0.png'),(.45,'lock1.png')],buzz=(.45,1.45),take=2.35)
# --- his hand comes over the railing, from outside
def rail(R):
    lamp((-60,50,DK+190),(10,142,DK+100),34,70000,(1,.87,.74));O=[]
    for x,yaw in((26,.10),(-14,-.08)): O.append(hand('him','hook',(x,152.5,DK+102.2),(yaw,-1,.22),(0,.22,1),x<0,'shirt',elbow=(x*1.12,190,DK+72)))
    def up(t):
        for H,t0 in zip(O,(.95,2.55)):
            a=sm((t-t0)/.30);b=math.sin(min(max((t-t0-.30)/.35,0),1)*math.pi)*math.exp(-2*max(t-t0-.3,0));H.move((0,(1-a)*7,(1-a)*-52+(9*math.sin(a*math.pi) if a<1 else 0)-.5*b))
    return up
shot(29,go=rail,world=SEA,cam=dict(a=((-34,28,DK+124),(6,142,DK+102)),b=((-26,44,DK+122),(6,142,DK+102)),lens=54,f=2.2,focus=(10,140,DK+102)))
# --- he holds both her wrists
def wrists(R):
    c=np.array([0,-30,-62.]);lamp((-55,-90,10),tuple(c),28,52000,(1,.87,.74));A=[];
    for g in(-1,1):
        w=c+[g*9.5,-3,0];hand('her','rest',w,(-g*.10,1,.12),(g*.12,-.1,1),g>0,'lace',elbow=w+np.array([g*8,-30,-8]));A.append((g,hand('him','wrap',w+[g*9.2,3.2,3.4],(-g*.96,-.30,-.12),(g*.12,0,1),g<0,'shirt',elbow=w+np.array([g*26,30,8]))))
    def up(t):
        a=sm((t-.15)/.38)
        for g,H in A: H.move((g*16*(1-a),14*(1-a),9*(1-a)+.12*math.sin(t*2)))
    return up
shot(34,go=wrists,world=SEA,cam=dict(a=((-6,-92,-14),(0,-26,-62)),b=((-5,-87,-16),(0,-26,-62)),lens=50,f=2.2,focus=(0,-30,-60)))
# --- the phone goes into Owen's hand
def give(R):
    c=np.array([14,-30,-52.]);lamp((-40,-100,10),tuple(c),28,46000,(1,.87,.74));P=S3.phone(HERE+'/pics/call2.png',e=0.);M=(mathutils.Euler((-math.pi/2+.10,0,.9)).to_matrix()).to_4x4();O=hand('owen',([(-.10,.16,.12),(-.12,.14,.10),(-.10,.16,.12),(-.06,.22,.16)],(-.05,.85,.05,.05)),c+[12.5,8.5,-2.5],(-.88,-.46,.04),(0,0,-1),False,'owen',elbow=c+np.array([42,24,-6]));H=hand('her','flat',c+[-11.5,-7,3.2],(.86,.50,-.10),(0,.12,1),False,'lace',elbow=c+np.array([-40,-22,6]))
    def up(t):
        a=sm((t-.35)/.9);b=sm((t-2.0)/.9);y=.12*math.sin(t*1.6);H.move((-20*(1-a)-24*b,-13*(1-a)-15*b,7*(1-a)+5*b+y));O.move((0,0,.10*math.sin(t*1.3)-.4*b+3*sm((t-3.0)/1.2)))
        M.translation=mathutils.Vector(c+[0,0,.55]+np.array([-20*(1-a),-13*(1-a),7*(1-a)+(.10*math.sin(t*1.3)+3*sm((t-3.0)/1.2) if b>0 else y)]))
        for o in P: o.matrix_world=M
    return up
shot(27,go=give,world=SEA,cam=dict(a=((-10,-88,-22),(14,-30,-53)),b=((-6,-84,-22),(15,-30,-52)),lens=52,f=2.2,focus=(14,-32,-52)))
# --- both hands take the dress
shot(28,go=lambda R:(lamp((-90,-190,-10),(0,-70,-70),34,90000,(1,.87,.74)),bride(R,(0,-70,0),'take',50))[1],world=SEA,cam=dict(a=((-58,-14,-62),(-6,-66,-84)),b=((-52,-10,-64),(-6,-66,-86)),lens=40,f=2.4,focus=(-20,-66,-80)))
# --- the phone at her ear
def ear(R):
    b=bride(R,(0,-70,0),'ear',12);P=S3.phone(HERE+'/pics/call1.png',e=1.2);import stand
    def up(t):
        b(t);D=stand.frames((12+t*24)/24.);h=D['H'][0];M=(mathutils.Euler((-.35,.12,-1.35)).to_matrix()).to_4x4();M.translation=mathutils.Vector((h[0]+9.2,-70+h[1]+1.5,DK+h[2]+1.));
        for o in P: o.matrix_world=M
    return up
shot(25,go=ear,world=SEA,cam=dict(a=((52,-210,-14),(6,-66,-27)),b=((48,-202,-14),(6,-66,-27)),lens=62,f=2.2,focus=(8,-70,-28)))
