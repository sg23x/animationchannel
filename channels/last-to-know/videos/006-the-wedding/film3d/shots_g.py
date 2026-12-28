# the chain, the pull, the end
def after(fn,R):
    a=set(bpy.context.scene.objects);x=fn();return x,[o for o in bpy.context.scene.objects if o not in a and o.type!='LIGHT']
def lying(R,who,wear,st,M,arms=True,legs=True,prone=None,**k):
    """a whole bust, laid down by the matrix M (it is built at the origin, eyes at 0,0,0, face to -y)"""
    u,O=after(lambda:person(R,who,wear,st,at=(0,0,0,0),k=False,**k),R)
    v,f,mi=S3.body_mesh('ms');v=v*np.float32([1.16,1.16,1.]);v[:,2]+=4
    if prone is not None:                                                    # on his front: the legs lie flat on the floor, the shoes point back
        def bend(v,p,a,z0,z1): w=sm((z0-v[:,2])/(z0-z1))*a;y,z=v[:,1]-p[0],v[:,2]-p[1];v=v.copy();v[:,1]=p[0]+y*np.cos(w)-z*np.sin(w);v[:,2]=p[1]+y*np.sin(w)+z*np.cos(w);return v
        v=bend(v,(5,-150),1.25,-140,-154);v=bend(v,(4,-62),prone,-52,-80)
    ok=(v[f,2]<-47).all(1);TR=mat('ltr',(.055,.053,.056) if who=='owen' else (.02,.026,.048),.85,Sheen_Weight=.4);q=add('legs',v,f[ok],TR);sk=mat('lsk',SKC['owen' if who=='owen' else 'him'],.45,Subsurface_Weight=.2,Subsurface_Scale=.6);sh=mat('lsh',(.015,.013,.014),.3)
    q.hide_render=not legs;q.data.materials.append(sk if who=='daniel' else sh);q.data.polygons.foreach_set('material_index',(mi[ok]==3).astype(np.int32));O.append(q)
    if arms:
        for g in(-1,1):
            _,X=after(lambda:PR.tube((g*18,-7,-79),(g*21.5,2.5,-46),4.1,6.4,TR if who=='owen' else mat('lsl',(.70,.67,.61),.85),fold=.35,seed=3+g),R);O+=X;_,X=after(lambda:hand('owen' if who=='owen' else 'him','rest',(g*18,-7.5,-80),(-g*.05,-.10,-1),(g*.75,.65,0),g<0),R);HH_=X
            for o in X: o.data.transform(T_(o.location));o.location=(0,0,0)
            O+=X
    def up(t,D=mathutils.Matrix.Identity(4)):
        u(t)
        for o in O: o.matrix_world=D@M
    up.O=O;return up
T_=mathutils.Matrix.Translation
def Rm(*e): return mathutils.Euler(e).to_matrix().to_4x4()
# 60 the feet run. the same run as in shot 13, seen from close by
def run60(R):
    W.SUN=(math.radians(8.5),math.radians(11));W.sky();S=[W.sun(7),W.sun(.35)];RS.place();o=W.sea(20);W.sunlink(o,S);import dress;q=dict(np.load(HERE+'/cloth_q.npz'));return None
RSV,RSF,RSH=RS.V,RS.frames,RS.hands
RSQ=RS.__dict__.get('Q')
def go60(R):
    run60(R);RS.V,RS.frames,RS.hands=RSV,RSF,RSH
    if RSQ is not None: RS.Q=RSQ
    N=RS.Bride();K=lamp((0,0,0),(0,1,0),90,210000,(1,.86,.74))
    def up(t): N.pose(18+t*FPS);y=RSV*(RSQ['ts'][0]+18/FPS+t);K.location=(-150,y+80,DK+170);K.rotation_euler=(mathutils.Vector((0,y+20,DK+20))-K.location).to_track_quat('-Z','Y').to_euler()
    return up
def cam60(t): y=RSV*(RSQ['ts'][0]+18/FPS+t);return (-128+3*math.sin(t*9),y+62,DK+26+1.5*math.sin(t*13)),(-2,y+14,DK+34+1.2*math.sin(t*11))
shot(60,go=go60,world=dict(kind='none'),cam=cam60)
# 71 the crack runs on through the boards
def ctip(t): return float(np.interp(t,[0,.25,.62,1.15,1.5,2.2,2.55,3.4,3.9,5.5],[.10,.24,.27,.29,.46,.49,.68,.71,.86,.93]))
def cam71(t):
    q=np.mean([ctip(max(t-d,0)) for d in np.linspace(0,.9,12)]);y=150-580*q;s=math.exp(-3*(t%1.3))*.8;cy=y-118;cy=cy if cy>-330 else -330-34*(1-math.exp((cy+330)/34));return (150-6*t,cy+s*math.sin(t*40),DK+84),(58,y-4,DK+4)
def crack71(R):
    rs=np.random.RandomState(9);n=260;y=np.linspace(-150,430,n)*-1;x=np.cumsum(rs.normal(0,1.5,n));x=x-np.linspace(0,x[-1],n);x+=26*np.sin(np.linspace(0,5,n))*.6+64
    x=x-x.min()+63
    w=np.interp(np.arange(n),np.arange(0,n,7),rs.uniform(1.0,3.4,len(np.arange(0,n,7))));m=mat('crk',(.004,.003,.003),1.);fr=mat('frsh',(.66,.44,.25),.8);V=np.zeros((n*2,3));f=np.array([[i*2,i*2+1,i*2+3,i*2+2] for i in range(n-1)]);o=add('crack',V,f,m,smooth=False);SP=[]
    for i in range(150):
        k=rs.randint(4,n-4);g=rs.choice([-1,1]);l=rs.uniform(3,11);q=W.box((0,0,0),(l,rs.uniform(.35,1.2),rs.uniform(.2,.5)),fr if rs.rand()<.65 else bpy.data.materials['deck'],.06);SP.append((q,k,g,rs.uniform(.15,.75),rs.uniform(-.5,.5),l))
    CH=[(-94,-330,3.6),(-150,-330,3.9)]
    def tip(t): return n*float(np.interp(t,[0,.25,.62,1.15,1.5,2.2,2.55,3.4,3.9,5.5],[.10,.24,.27,.29,.46,.49,.68,.71,.86,.93]))
    def up(t):
        c=tip(t);a=np.arange(n);q=np.clip((c-a)/9,0,1);W_=w*q*(1+.25*q);yy=y;V=np.empty((n*2,3));V[0::2]=np.stack([x-W_,yy+.6*np.sin(a*2.2),0*x+DK+.10],1);V[1::2]=np.stack([x+W_,yy+.6*np.sin(a*1.7),0*x+DK+.10],1);B.setv(o,V)
        for q_,k,g,an,yw,l in SP: s=float(np.clip((c-k)/4,0,1));q_.hide_render=s<=0;q_.location=(x[k]+g*(w[k]+l*.42*math.cos(an*s)),yy[k],DK+.2+l*.45*math.sin(an*s));q_.rotation_euler=(0,-g*an*s,yw)
    return up
shot(71,go=crack71,world=dict(kind='full',skip=(S3.MAYA,),crowd=lambda g:(.25,0,0,0),runner=True),cam=cam71)
# lying on the cloth. everything slides toward the grass (-y)
def cloth(R,y0=-1240.,y1=60.,wrinkle=1.): return R
def palms(yh,x0=0,who='her',sl='lace',grip=False,z=DK+3.2,dy=-1):
    O=[]
    for g in(-1,1): O.append(hand(who,'flat' if not grip else 'grip',(x0+g*17,yh-dy*2,z+(1.8 if grip else 0)),(-g*.12*1,dy,-.03),(0,0,1),(g*dy)>0,sl,elbow=(x0+g*40,yh-dy*92,z+16)))
    return O
def owenlie(R,y,x=0.,st=None,yaw=0.):
    M=T_((x,y,DK+27))@Rm(-1.05,0,np.pi+yaw);return lying(R,'owen','owen',st or [(-1,dict(head=(-.3,0,.05)))],M,blinks=(1.,),seed=3)
LOW=dict(kind='full',skip=(S3.MAYA,))
def low72(R):
    H=palms(-146);lamp((-60,-60,DK+90),(0,-110,DK),40,60000,(1,.87,.74));Ow=lying(R,'owen','owen',[(-1,dict(head=(-.55,.05,.35),bin=.8)),(2.2,dict(head=(-.62,.05,.1))),(3.4,dict(head=(-.5,0,-.1)))],T_((5,-345,DK+19))@Rm(1.36,0,0),prone=.17,blinks=(1.5,3.),seed=3)
    def up(t):
        a=[float(sm((t-1.5)/.55)),float(sm((t-2.5)/.55))]
        for k,h_ in enumerate(H): h_.move((0,-13*a[k],3.2*math.sin(np.pi*a[k])+.08*math.sin(t*3+k)))
        Ow(t);R['cr'].pose(lambda g:(.05+life(t,g),-SIDE(g)*.35,.05*g['j'][2],0))
    return up
LC=dict(a=((-3,-38,DK+48),(2,-300,DK+14)),b=((-3,-50,DK+42),(2,-300,DK+15)),lens=25,f=3,focus=(0,-140,DK+6))
shot(72,go=low72,world=LOW,cam=LC)
def low73(R):
    lamp((-120,-160,DK+110),(6,-205,DK+15),50,110000,(1,.87,.74));Ow=lying(R,'owen','owen',[(-1,dict(head=(-.62,.05,.05),bin=.9)),(1.,dict(head=(-.55,.04,-.08))),(2.2,dict(head=(-.35,.02,.0),gy=-.3))],T_((6,-205,DK+20))@Rm(1.33,0,0),prone=.20,blinks=(.6,2.1),seed=4)
    def up(t):
        Ow(t)
        R['cr'].pose(lambda g:(.08+life(t,g),-SIDE(g)*.3,.05*g['j'][2],0))
    return up
shot(73,go=low73,world=LOW,cam=dict(a=((70,-300,DK+36),(10,-196,DK+20)),b=((62,-306,DK+33),(9,-196,DK+20)),lens=50,f=3,focus=(4,-212,DK+20)))
def low74(R):
    H=palms(-190,grip=True);lamp((-60,-60,DK+90),(0,-110,DK),40,60000,(1,.87,.74))
    def up(t):
        for k,h_ in enumerate(H): h_.move((.15*math.sin(t*9+k),.2*math.sin(t*11),.1*math.sin(t*13)))
        R['cr'].pose(lambda g:(.10+.45*wave(t,1.7,.10,.8,.7)(g)+life(t,g),-SIDE(g)*(.55 if g['r']<3 else .3),.05*g['j'][2],-1,0,.55*wave(t,1.7,.10,.8,.7)(g) if abs(g['x'])<120 else .15*wave(t,2.0,.1,.8,.7)(g)))
    return up
shot(74,go=low74,world=LOW,cam=dict(a=((3,-40,DK+48),(0,-300,DK+27)),b=((2,-52,DK+45),(0,-300,DK+29)),lens=25,f=4,focus=(0,-330,DK+60)))
# 75 the chain
def chain75(R):
    SL=[('him','suit'),('old','granny'),('owen','owen'),('maya','bare'),('him','suit')];lamp((-150,-520,DK+160),(0,-600,DK+60),60,160000,(1,.87,.74));H=[]
    for k in range(7):
        g=-1 if k%2 else 1;y=-470-62*k;w_,s_=SL[k%5];H.append((g,.10*k,hand(w_,'grip',(g*62,y,DK+15),(-g*.96,.10*(-1)**k,-.25),(.0,.2,1),g>0,s_,elbow=(g*90,y+4,DK+40))))
    n,m=40,160;x=np.linspace(-56,56,n);y=np.linspace(-1000,-380,m);X,Yy=np.meshgrid(x,y,indexing='ij');cl=add('lift',*S3.grid(X,Yy,X*0),mat('runner2',(.84,.82,.78),.8,Sheen_Weight=.3))
    def up(t):
        lf=np.zeros_like(X);p=0
        for g,d,h_ in H: a=float(sm((t-.15-d*1.3)/.5));q=max(t-2.0,0);pu=5*float(sm(q/.5))*(.6+.4*math.sin(q*4+d*3));h_.move((g*24*(1-a)+g*pu*.35,-pu,17*(1-a)));y_=h_.p[1];lf=np.maximum(lf,a*(11+.25*pu)*np.exp(-((Yy-y_+pu)/26)**2)*sm((np.abs(X)-22)/32)*(np.sign(X)==g))
        Z=DK+1.4+lf+.35*np.sin(Yy*.05+X*.06)+.9*float(sm((t-2)/.4))*np.abs(np.sin(X*.16+1.5*np.sin(Yy*.02)));B.setv(cl,np.stack([X,Yy-5*float(sm((t-2)/.5)),Z],-1).reshape(-1,3));R['cr'].pose(lambda g:(.45+life(t,g),0,.05*g['j'][2],-1,0,.55 if abs(g['x'])<120 else .35))
    return up
shot(75,go=chain75,world=dict(kind='full',skip=(S3.MAYA,),runner=False),cam=dict(a=((-30,-395,DK+82),(14,-590,DK+10)),b=((-18,-430,DK+92),(12,-650,DK+14)),lens=36,f=3.4,focus=(30,-540,DK+18)))
# 76 the pull: chair legs go by
def pullpos(t): return 26*max(t-.35,0)**1.25+3.2*math.sin(t*5.2)*float(sm((t-.3)/.5))
def pull76(R):
    H=palms(-352,grip=True);Ow=lying(R,'owen','owen',[(-1,dict(head=(-.5,0,0)))],T_((4,-520,DK+19))@Rm(1.40,0,0),prone=.13,seed=6);k=lamp((-60,-250,DK+90),(0,-310,DK),40,60000,(1,.87,.74))
    def up(t):
        d=pullpos(t);k.location=(-60,-250-d,DK+90)
        for j,h_ in enumerate(H): h_.move((.2*math.sin(t*9+j),-d,.12*math.sin(t*17)))
        Ow(t,T_((0,-d,.3*math.sin(t*15))));R['cr'].pose(lambda g:(.40+life(t,g),-SIDE(g)*.2,.05*g['j'][2],-1,0,.45+.12*math.sin(t*5.2+g['j'][0])))
    return up
def cam76(t): d=pullpos(t);s=float(sm((t-.3)/.5));return (3+1.2*math.sin(t*4)*s,-238-d,DK+46+1.0*math.sin(t*10.4)*s),(1,-500-d,DK+24)
cam76.lens=25
shot(76,go=pull76,world=LOW,cam=cam76)
# 77 Owen on the grass
GY=-1420.
def grass(R,c=(0,GY),n=60000,r=230): S3.blades((c[0],c[1]),r,n,9.);S3.blades((c[0],c[1]-10),90,26000,11.,seed=4)
def o77(R):
    grass(R);lamp((-120,GY-140,DK+100),(0,GY,DK+30),60,150000,(1,.87,.74));Ow=lying(R,'owen','owen',mix(pant(-1,8,lo=.0,hi=1.1),[(-1,dict(head=(-.30,.0,.2),bin=.9,jaw=.2,gy=.2)),(1.0,dict(head=(-.45,.05,-.30),jaw=.12)),(2.2,dict(head=(-.20,.03,.12),bin=.7,bout=.2))]),T_((0,GY,DK+42))@Rm(.62,0,.25),blinks=(.8,2.4),seed=7,arms=False)
    return Ow
shot(77,go=o77,world=GR,cam=dict(a=((-44,GY-128,DK+24),(0,GY,DK+37)),b=((-40,GY-122,DK+26),(0,GY,DK+38)),lens=52,f=2.8,focus=(0,GY-12,DK+36)))
# 78 the cloth tears
def tear78(R):
    n,m=130,90;rs=np.random.RandomState(5);ed=np.cumsum(rs.normal(0,.55,n));ed-=np.linspace(ed[0],ed[-1],n);ed+=1.1*np.sin(np.arange(n)*.9)+.7*rs.normal(size=n);x=np.linspace(-56,56,n);M=mat('run3',(.84,.82,.78),.8,Sheen_Weight=.3);O=[];y0=-330
    for s_ in(1,-1): u=np.linspace(0,1,m)**1.6;X,U=np.meshgrid(x,u,indexing='ij');Y=y0+ed[:,None]*(1-U)+s_*U*190;O.append((add('half',*S3.grid(X,Y,X*0+DK+1.),M),X,U,Y,s_))
    TH=[]
    for i in range(80): k=rs.randint(2,n-2);TH.append((rs.uniform(-54,54),rs.uniform(2,8),rs.uniform(0,6)))
    th=add('threads',*B.merge([(BR.tube(np.linspace([a,y0,DK+1.5],[a,y0-1,DK+1.5],5),np.full(5,.09),6),BR.tubefaces(5,6)) for a,_,_ in TH]),M);H=[hand('him','grip',(g*19+4,-292,DK+4.6),(-g*.1,-1,-.03),(0,0,1),g<0,'shirt',elbow=(g*32+4,-238,DK+15)) for g in(-1,1)];HB=[hand('her','flat',(g*16-4,-372,DK+3.4),(g*.12,1,-.03),(0,0,1),g>0,'lace',elbow=(g*32-4,-440,DK+30)) for g in(-1,1)];lamp((-80,-250,DK+110),(0,-330,DK),44,80000,(1,.87,.74))
    def up(t):
        a=float(np.interp(t,[0,.5,.9,1.25,1.9,2.4,5.2],[-.25,.05,.30,.36,.78,1.25,1.3]));op=float(sm((t-2.1)/.9))*17+max(t-2.6,0)*1.5
        for o,X,U,Y,s_ in O:
            g=np.clip((a*112-(X+56))/40,0,1);gap=(3.8*g+op*np.clip(g*1.4,0,1))*(1-U)**.7;cur=2.6*g*np.exp(-((U*190)/7)**2);Z=DK+1.+cur+.3*np.sin(Y*.05+X*.07)+(1.1*np.abs(np.sin(X*.11+1.3*np.sin(U*6))))*np.exp(-U*3);B.setv(o,np.stack([X,Y+s_*gap*.5+(op*.5*s_*0),Z],-1).reshape(-1,3))
        V=[]
        for x_,l,p in TH: g=np.clip((a*112-(x_+56))/40,0,1);G_=3.8*g+op*min(g*1.4,1);s_=1 if p>3 else -1;L_=min(l,G_*.9);c=np.linspace([x_,y0+s_*(G_*.5+.3),DK+1.6],[x_+.8*math.sin(t*4+p),y0+s_*(G_*.5-L_),DK+1.1],5);V.append(BR.tube(c,np.full(5,.09),6))
        B.setv(th,np.concatenate(V))
        for h_ in H: h_.move((0,op*.55,.1*math.sin(t*20)*(a>0)))
        for k,h_ in enumerate(HB): q=float(sm((t-3.0-.15*k)/.5));h_.move((0,-op*.5+(34+op)*q*1.0,8*math.sin(np.pi*q)+3.2*q))
    return up
shot(78,go=tear78,world=dict(kind='full',skip=(S3.MAYA,),runner=False),cam=dict(a=((64,-394,DK+78),(0,-330,DK)),b=((40,-398,DK+92),(0,-326,DK)),lens=34,f=5,focus=(0,-330,DK+2)))
# 79 80 Daniel on the wrong piece
def dl(R,i,st,blinks,fall=False,drag=0):
    lamp((-90,-300,DK+80),(0,-190,DK+20),44,120000,(1,.87,.74));D_=lying(R,'daniel','torn',st,T_((2,-196,DK+22))@Rm(1.30,0,0),blinks=blinks,seed=8,arms=False,legs=fall);HD_=[hand('him','reach',(g*15+2,-243,DK+7),(-g*.06,-1,.02),(0,0,1),g<0,'shirt',elbow=(g*20+2,-205,DK+14)) for g in(-1,1)];HB=[hand('her','wrap',(g*17+2,-262,DK+12),(-g*.05,1,-.32),(0,.3,1),g>0,'lace',elbow=(g*25+2,-288,DK+20)) for g in((-1,1) if not fall else ())]
    AO=[]
    if fall: AO=[(o,o.matrix_basis.copy()) for o in bpy.context.scene.objects if (o.name.split('.')[0] in('rose','leaf','drape') and o.location[2]>-5000) or o in R.get('altar',[]) or o in R.get('gapO',[])]
    def up(t):
        d=drag*max(t-.4,0)**1.2+(1.5*math.sin(t*6)*float(sm((t-.3)/.4)) if drag else 0);D_(t,T_((0,-d,.2*math.sin(t*9))))
        for h_ in HD_+HB: h_.move((.1*math.sin(t*13),-d,.1*math.sin(t*17)))
        if fall:
            q=max(t-.9,0);a=min(.055*q+.30*max(q-.7,0)**2.4,2.2);dz=-190*max(q-1.75,0)**2;P_=T_((0,150,DK))@T_((0,26*max(q-1.5,0),dz))@mathutils.Matrix.Rotation(-a,4,'X')@T_((0,-150,-DK))
            for o,m in AO: o.matrix_world=P_@m
    return up
def wr79(R):
    lamp((-60,-330,DK+90),(0,-250,DK),40,70000,(1,.87,.74));A=[];B2=[]
    for g in(-1,1): w=np.array([g*12+2,-246,DK+7.]);A.append(hand('him','reach',w,(-g*.04,-1,.02),(0,0,1),g<0,'bare',elbow=w+np.array([g*8,46,6])));B2.append((g,hand('her','wrap',w+[g*9.0,1.2,4.3],(-g*.96,.28,-.10),(g*.12,0,1),g>0,'lace',elbow=w+np.array([g*26,-34,16]))))
    def up(t):
        a=float(sm((t-.05)/.30))
        for g,h_ in B2: h_.move((g*9*(1-a)+.1*math.sin(t*21),-8*(1-a),7*(1-a)))
    return up
shot(79,go=wr79,w=.62,world=dict(kind='noguests',ry=-262),cam=dict(a=((-10,-322,DK+68),(2,-250,DK+6)),b=((-9,-318,DK+65),(2,-250,DK+6)),lens=42,f=3,focus=(2,-252,DK+9)))
shot(79,go=lambda R:dl(R,79,mix(pant(-1,8,lo=.2,hi=.9),[(-1,dict(head=(-.62,.05,.0),gy=.2,bin=1.1,wide=.8,jaw=.12)),(1.4,dict(head=(-.55,-.03,.05),bin=1.))]),(1.1,)),world=dict(kind='noguests',ry=-262),cam=dict(a=((-22,-322,DK+34),(3,-200,DK+31)),b=((-18,-314,DK+33),(3,-200,DK+31)),lens=68,f=2.6,focus=(2,-208,DK+26)))
shot(80,go=lambda R:dl(R,80,mix(pant(-1,9,lo=.2,hi=1.),[(-1,dict(head=(-.55,.05,.0),gy=.15,bin=1.,wide=.5,jaw=.15)),(1.7,dict(head=(-.60,.02,.35),gx=.3,wide=.9)),(3.2,dict(head=(-.60,.04,.0),gx=0,wide=1.))]),(.8,3.),True,26),world=dict(kind='noguests',ry=-262,gap=True),cam=dict(a=((-34,-400,DK+58),(4,-60,DK+44)),b=((-30,-540,DK+58),(4,-60,DK+50)),lens=22,f=5,focus=(2,-250,DK+30)))
# 81 grass under the hands
def g81(R):
    grass(R);lamp((-70,GY+80,DK+90),(0,GY,DK),44,190000,(1,.87,.74));H=[hand('her','flat',(g*13,GY,DK-1.4),(-g*.16,-1,-.08),(0,0,1),g<0,'lace',elbow=(g*21,GY+27,DK+10)) for g in(-1,1)];h3=hand('him','flat',(37,GY+6,DK-1.),(-.28,-1,-.08),(0,0,1),True,'shirt',elbow=(52,GY+33,DK+9))
    def up(t):
        for k,h_ in enumerate(H): h_.move((0,0,.25*math.sin(t*3.6+k*.2)))
        a=float(sm((t-3.7)/.7));h3.move((-14*a+8,2-3*a,6*math.sin(np.pi*a)+2.6*a))
    return up
shot(81,go=g81,world=GR,cam=dict(a=((-22,GY+58,DK+58),(3,GY-6,DK-2)),b=((-16,GY+50,DK+52),(5,GY-5,DK-1)),lens=42,f=3,focus=(0,GY-8,DK)))
# 83 five o'clock, the red truck
shot(83,w=1.,world=dict(kind='noguests',clock=(5,0)),go=lambda R:tick(R,5,0,0),cam=dict(a=((-436,-92,DK+190),(-395,68,DK+213)),b=((-430,-66,DK+194),(-395,68,DK+214)),lens=50,f=4,focus=(-395,66,DK+215)))
def truck(R):
    rd=mat('tred',(.42,.012,.010),.22,Coat_Weight=.8);wh=mat('twh',(.78,.77,.74),.3,Coat_Weight=.4);bl=mat('tbl',(.012,.012,.014),.5);gl=mat('tgl',(.02,.03,.04),.05,Coat_Weight=1.);ch=mat('tch',(.6,.6,.62),.2,Metallic=1.);O=[];A=lambda c,s,m,r=2.:O.append(W.box((0,0,0),s,m,r)) or O[-1].__setattr__('location',c) or O[-1]
    P=[(c,s,m,r) for c,s,m,r in[((0,0,95),(205,560,60),rd,8),((0,95,175),(200,360,110),rd,8),((0,-175,165),(196,170,92),rd,14),((0,-190,186),(199,120,44),gl,6),((0,-262,176),(170,4,44),gl,3),((0,95,150),(207,350,12),wh,2),((0,-268,100),(150,10,34),bl,3),((0,-276,72),(210,14,22),ch,4),((0,60,238),(120,300,14),ch,3),((104,120,185),(3,130,70),ch,2),((104,-20,185),(3,110,70),ch,2),((-104,120,185),(3,130,70),ch,2),((-104,-20,185),(3,110,70),ch,2),((0,-175,220),(150,28,16),bl,5)]]
    for c,s,m,r in P: A(c,s,m,r)
    bm=mat('blue',(.05,.10,.9),.2);bb=bm.node_tree.nodes['Principled BSDF'];bb.inputs['Emission Color'].default_value=(.08,.22,1,1)
    for x in(-48,48): A((x,-175,232),(42,24,14),bm,6)
    hm=mat('hl',(1,1,.9),.2);hb=hm.node_tree.nodes['Principled BSDF'];hb.inputs['Emission Color'].default_value=(1,.9,.7,1);hb.inputs['Emission Strength'].default_value=9.
    for x in(-78,78): A((x,-272,100),(28,8,22),hm,5)
    WH=[]
    for x in(-97,97):
        for y in(-165,190):
            v,f=W.lathe([(0,-14),(26,-14),(28,-13),(44,-14),(47,-10),(47,10),(44,14),(28,13),(26,14),(0,14)],48);q=add('whl',v,f,bl);v2,f2=W.lathe([(0,-15),(20,-15),(24,-12),(24,12),(20,15),(0,15)],24);q2=add('rim',v2,f2,ch);WH.append((q,x,y));WH.append((q2,x,y))
    def at(p,yaw,roll,dip,t):
        M=T_(p)@mathutils.Matrix.Rotation(yaw,4,'Z');bm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=40. if (t*2.6)%1<.5 else 2.
        for o,(c,_,_,_) in zip(O,P+[((x,-175,232),0,0,0) for x in(-48,48)]+[((x,-272,100),0,0,0) for x in(-78,78)]): o.matrix_world=M@T_((0,0,60))@mathutils.Matrix.Rotation(dip,4,'X')@T_((0,0,-60))@T_(c)
        for q,x,y in WH: q.matrix_world=M@T_((x,y,47))@mathutils.Matrix.Rotation(roll,4,'X')@mathutils.Matrix.Rotation(math.pi/2,4,'Y')
    return at
def t83(R):
    grass(R,(60,-1560),70000,300);T1=truck(R);lamp((-500,-2300,DK+500),(150,-1900,DK+80),200,1.6e6,(1,.84,.66))
    def up(t):
        T=1.35;u=min(t,T);s=430*(u-u*u/(2*T));e=430*T/2;dip=.030*math.exp(-3*max(t-T,0))*math.cos(9*max(t-T,0))*float(sm((t-.5)/.6));y=-2120;x=520-s;T1((x,y+.12*s,DK-9),-math.pi/2+.18,s/47,dip,t)
    return up
shot(83,w=1.1,go=t83,world=dict(kind='noguests',altar=False),cam=dict(a=((40,-1450,DK+62),(150,-2120,DK+112)),b=((34,-1456,DK+62),(130,-2120,DK+112)),lens=26,f=5,focus=(230,-2100,DK+100)))

# 92 93 your phone in Owen's jacket
def last(i,L,c,cam_,who='owen',w=1.):
    def go(R):
        lamp((c[0]-50,c[1]-70,c[2]+60),c,30,52000,(1,.87,.74));H,P=held(who,c,(-.05,-.80,.60),(0,.6,.80),L[0][1],'owen' if who=='owen' else 'lace',e=1.5);a=shake(H,P,.35);s_=swap(P,L);grass(R,(0,GY+60),40000,200);return lambda t:(a(t),s_(t))
    shot(i,go=go,cam=cam_,w=w,world=dict(kind='noguests',altar=False))
C92=(4,GY,DK+118)
last(92,[(-1,'black.png'),(.22,'foto0.png')],C92,eyecam(C92,(-.05,-.80,.60),d=64,lens=52))
last(93,[(-1,'foto0.png'),(.75,'foto1.png'),(2.3,'foto2.png')],C92,eyecam(C92,(-.05,-.80,.60),d=47,lens=56,off=(0,.1,.2),push=.10),who='her')
