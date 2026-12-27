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
    crowdshot(i,f,dict(a=((172,-534,DK+126),(155,-503,DK+68)),b=((169,-529,DK+120),(155,-503,DK+69)),lens=44,f=2.2,focus=(154,-506,DK+70)))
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
crowdshot(57,lambda t,g:(.22+.16*g['j'][0]+life(t*.6,g),.5*AWAY(g),.05*g['j'][2],0),dict(a=((-150,-250,DK+140),(40,-560,DK+98)),b=((-132,-262,DK+137),(44,-560,DK+98)),lens=44,f=3.,focus=(-98,-430,DK+110)),w=1.)
def stand(t,g,t0=0.):
    d=t0+.10*g['r']+.9*abs(g['j'][0]);q=float(sm((t-d)/.95));p=min(max((t-d)/.95,0),1);return (.10*math.sin(math.pi*p)+.03+life(t,g),.12*g['j'][1],.04*g['j'][2],-1,44*float(sm(max(p-.18,0)/.82)),.52*math.sin(math.pi*p**.8))
crowdshot(82,lambda t,g:stand(t,g,1.7 if g['x']!=-98 or g['y']<-420-20 else .15),dict(a=((-40,-215,DK+146),(-60,-560,DK+128)),b=((-20,-190,DK+158),(-30,-560,DK+146)),lens=42,f=4,focus=(-60,-450,DK+130),ease=1))
crowdshot(91,lambda t,g:(.03+.55*wave(t,1.0,.12,.4)(g)+life(t,g),.08*g['j'][1],.04*g['j'][2],-1,44),dict(a=((60,-190,DK+176),(0,-640,DK+146)),b=((46,-215,DK+172),(0,-640,DK+144)),lens=42,f=4,focus=(0,-470,DK+150)))
shot(90,world=dict(kind='noguests',altar=False,ry=-300),go=lambda R:(S3.blades((0,-1380),260,60000,9.),bride(R,(6,-1330,0),'bouquet',20))[1],cam=dict(a=((-34,-1520,DK+150),(20,-900,DK+118)),b=((-30,-1500,DK+150),(20,-900,DK+118)),lens=44,f=3,focus=(6,-1330,DK+130)))
