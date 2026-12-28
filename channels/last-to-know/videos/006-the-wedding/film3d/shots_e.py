# the beach, the hole, the message
BZ=BE.ZB
def sandset(R,wall=True,sh=9.,az=23.5,off=None):
    R['S']=S3.light(sea=False,sunaz=az,sunh=sh);b=BE.Beach(wall=wall);R['b']=b
    if off is not None:
        for o in bpy.context.scene.objects:
            if o.type in('MESH','CURVES') : o.location=(o.location[0],o.location[1]+off,o.location[2])
    return b
NO=dict(kind='none')
# 17 the ring on the railing, and down
def ring17(R):
    r=B.Ring(1.25);z0=DK+102.1;lamp((-30,90,DK+150),(0,142,DK+100),26,40000,(1,.87,.74));t1=.62;g=420.
    def up(t):
        if t<t1: h=.5*g*(t1-t)**2;y=139.;x=-1+3*(t1-t);e=(t*9,t*5,1.)
        else: u=t-t1;v=62.;h=v*u-.5*g*u*u;y=139+42*u;x=-1+3*u;e=(t1*9+u*13,t1*5-u*8,1+u*5)
        r.at((x,y,z0+h),e)
    return up
shot(17,go=ring17,world=SEA,w=.72,cam=dict(a=((-13,104,DK+113),(1,141,DK+105)),b=((-12,106,DK+113),(1,142,DK+104)),lens=58,f=3.5,focus=(0,140,DK+103)))
def fall17(R):
    b=sandset(R);r=B.Ring(1.25,1.5);S3.deck(y0=-200);S3.rails(y0=-200)
    def up(t): b.pose(t+2);u=t+.12;h=22*u+26*u*u;r.at((3.5+.004*h,166+.245*h,DK+92-h),(t*7,t*5,t*3))
    return up
shot(17,go=fall17,world=NO,w=1.,cam=dict(a=((0,158,DK+122),(10,520,BZ+300)),b=((0,162,DK+118),(12,540,BZ+260)),lens=34,f=7,focus=(20,500,BZ+500),shake=.3))
# 62 through the hole, Maya on the beach
import fallshot as FS
def hole62(R):
    b=sandset(R,False,off=500);W.sun(.2);m=BE.Small((34,1240,b.z(34,740)),0.,'u');FS.place(-420,700);fl=FS.Floor(11);FS.beam();FS.grip();lamp((-90,-160,DK+260),(0,40,DK),110,230000,(1,.88,.78))
    def up(t): b.pose(t+3);fl.pose(3.+t);w=math.sin(t*7.5);m.at((4*math.sin(t*3.7),0,2.5*abs(w)),.05*w)
    return up
shot(62,go=hole62,world=NO,cam=dict(a=((1,-22,DK+72),(11,46,DK-5)),b=((3,-10,DK+56),(10.5,42,DK-5)),lens=30,f=9,focus=(120,1000,BZ+60),shake=.35,ease=1))
# 61: the first 34 pictures are the clip he said yes to (fallshot e). then her own eyes
def hole61(R):
    b=sandset(R,False,off=500);W.sun(.2);m=BE.Small((34,1240,b.z(34,740)),0.,'u');FS.place(-420,700);fl=FS.Floor(11);FS.beam();FS.grip();lamp((-90,-160,DK+260),(0,40,DK),110,230000,(1,.88,.78))
    def up(t): b.pose(t+.7);fl.pose(FS.act.SNAP+.10+t);w=math.sin(t*7.5);m.at((4*math.sin(t*3.7),0,2.5*abs(w)),.05*w)
    return up
def cam61(t): k=math.exp(-t*3.2);return (1.5+2.5*k*math.sin(t*19),-23+2*t,DK+80-8*float(sm(t/.6))+2.6*k*math.cos(t*23)),(10+4*k*math.sin(t*15+1),45,DK-5+6*k*math.sin(t*21))
cam61.lens=30
shot(61,skip=True,n=34)
shot(61,go=hole61,world=NO,cam=cam61)
# 63 the last beam
def beam63(R):
    b=sandset(R,False,off=500);FS.place(-420,700);fl=FS.Floor(11);o=FS.beam();lamp((-160,-120,DK+120),(13,54,DK-10),60,150000,(1,.87,.74));rs=np.random.RandomState(4);tm=FS.torn('spl');P=[]
    for i in range(26):
        l=rs.uniform(2,8);q=W.box((0,0,0),(rs.uniform(.25,.8),l,rs.uniform(.2,.6)),tm,.05);P.append((q,np.array([13+rs.uniform(-5,5),48+rs.uniform(-14,14),DK-13]),rs.uniform(.3,5.2) if i>9 else 1.7+rs.uniform(0,.15),rs.uniform(-30,30,2),rs.uniform(-6,6,3)))
    def up(t):
        b.pose(t+4);fl.pose(3.+t);j=sum(math.exp(-(t-a)*9)*math.sin((t-a)*70)*(t>a) for a in(1.7,4.1));o.location=(0,0,DK-.7*(t>1.7)*min((t-1.7)*30,1)-.6*(t>4.1)*min(max(t-4.1,0)*30,1)+.5*j)
        for q,p,t0,v,w in P: u=max(t-t0,0);q.location=(p[0]+v[0]*u,p[1]+v[1]*u,p[2]+(1.5 if u==0 else 0)-490*u*u);q.rotation_euler=tuple(w*u+np.array([0,0,p[0]]));q.hide_render=u==0
    return up
shot(63,go=beam63,world=NO,cam=dict(a=((-44,4,DK+58),(10,50,DK-14)),b=((-36,10,DK+48),(12,52,DK-15)),lens=36,f=5,focus=(12,50,DK-10),shake=.5))
# 64 to 68 the message
def gphone(i,L,c,cam_,w=1.,bg=True,n=(.12,.85,.45),**hk):
    def go(R):
        lamp((c[0]-50,c[1]+70,c[2]+60),c,30,52000,(1,.87,.74));H,P=held('old',c,n,(0,-.45,.9),L[0][1],'granny',**hk);a=shake(H,P,.45);s=swap(P,L);u=gran(R,[(-1,dict(head=(-.02,.02,.05),bin=1.,wide=.4,corner=-.3,jaw=.04)),(1.5,dict(head=(.04,-.03,-.06)))],blinks=(1.1,),y=-440) if bg else None
        if hk and u: cutarms(u);hand('old','rest',(-84,-414,DK+66),(-.55,.75,-.1),(0,.1,1),True,'granny',elbow=(-77.5,-444,DK+74))
        def up(t): a(t);s(t);u(t) if u else 0;R['cr'].pose(lambda g:turned(t,g))
        return up
    shot(i,go=go,cam=cam_,w=w,world=dict(kind='full',skip=BOTH))
C64=(-78,-372,DK+112);n64=np.array([.12,.85,.45]);n64/=np.linalg.norm(n64)
def pcam(d0,d1,off,lens=50,f=2.6): c=np.array(C64,float);o=np.array(off,float);return dict(a=(tuple(c+n64*d0+o*.3),tuple(c+o)),b=(tuple(c+n64*d1+o*.3),tuple(c+o)),lens=lens,f=f,focus=C64)
gphone(64,[(-1,'msg0.png')],(-92,-409,DK+90),dict(a=((-66,-262,DK+126),(-92,-420,DK+101)),b=((-68,-276,DK+124),(-92,-420,DK+99)),lens=38,f=2.8,focus=(-92,-409,DK+94)),elbow=np.array([-118.5,-444,DK+74.]))
gphone(65,[(-1,'msg0.png'),(.55,'msg1.png')],C64,pcam(52,49,(0,-1,3),52))
gphone(67,[(-1,'msg2.png'),(.7,'msg3.png')],C64,pcam(54,47,(0,.3,-.6),52))
gphone(45,[(-1,'dth.png')],C64,pcam(44,39,(.5,1,-2.2),58),bg=False)
gphone(94,[(-1,'dth.png'),(.75,'dth2.png')],C64,pcam(44,40,(.5,1,-2.2),58),bg=False)        # only in Short 2
def mayacall(R,st,blinks,wide=0,seed=3):
    b=sandset(R);x,y=(70,800);z=b.z(x,y)+158;lamp((x-80,y-90,z+50),(x,y,z),36,150000,(1,.87,.74));u=person(R,'maya','green',st,at=(x,y,z,.0),blinks=blinks,seed=seed,k=False);P=S3.phone(HERE+'/pics/call1.png',e=.6);H=hand('maya','phone',(x+13.5,y+1,z-11.5),(-.25,-.15,.95),(1.,.1,.2),True,'bare',elbow=(x+22,y-4,z-36));M0=(mathutils.Euler((-.30,.10,-1.42)).to_matrix()).to_4x4();return b,u,P,H,M0,x,y,z
def mc(i,st,blinks,cam_,w=1.,seed=3):
    def go(R):
        b,u,P,H,M0,x,y,z=mayacall(R,st,blinks,seed=seed)
        def up(t):
            b.pose(t+i);u(t);M=M0.copy();M.translation=(x+10.2,y-1,z-3.5)
            for o in P: o.matrix_world=M
        return up
    shot(i,go=go,cam=cam_,w=w,world=NO)
YB=800
mc(66,[(-1,dict(head=(-.24,.05,.10),gy=.25,bin=1.1,bout=.4,wide=.7,jaw=.08,breath=.5)),(1.5,dict(head=(-.28,-.04,.02),wide=.9)),(2.5,dict(head=(-.24,.03,.06)))],(.4,2.7),dict(a=((40,682,BZ+118),(74,800,BZ+136)),b=((43,690,BZ+118),(74,800,BZ+137)),lens=48,f=2.6,focus=(72,792,BZ+140)))
# 68 far below: she stands on the sand with the phone at her ear. then the board that breaks off
def far68(R):
    b=sandset(R);m=BE.Small((60,790,b.z(60,790)),0.,'p');S3.deck(y0=-200);S3.rails(y0=-200);rs=np.random.RandomState(3);bd=W.box((0,0,0),(96,13.4,3.2),bpy.data.materials['deck'],.3)
    def up(t): b.pose(t+7);m.at((2*math.sin(t*2),0,0),.02*math.sin(t*3));u=max(t-1.2,0);bd.location=(-90+12*u,205+40*u,DK-20-300*u*u);bd.rotation_euler=(3.1*u,1.7*u,.5+2.2*u);bd.hide_render=t<1.2
    return up
shot(68,go=far68,world=NO,cam=dict(a=((-20,176,DK+66),(20,690,BZ+130)),b=((-16,180,DK+60),(24,700,BZ+110)),lens=36,f=8,focus=(60,790,BZ+100),shake=.3))
# 84 two black shoes in the sand
def lshoe():
    from sdf import G,ell,path,U,S,mesh,relax;g=G((-6,-21,-.3),(6,11,13),.17);d=ell(g,(0,3.6,4.2),(3.7,4.9,4.6));d=U(d,path(g,[(0,2,6.6),(.1,-5,5.2),(-.2,-12,2.9)],[3.7,3.6,3.2],2),3);d=U(d,ell(g,(-.3,-12.5,2.6),(4.2,6.6,2.7)),2);op=ell(g,(0,3.2,11.5),(2.9,5.2,6.0));d=S(d,op,.5);d=np.maximum(d,-g.z+.9);so=np.maximum(np.maximum(d-.35,g.z-1.5),-g.z);v,f=mesh(g,d);v=relax(v,f,4);v2,f2=mesh(g,np.maximum(np.minimum(ell(g,(0,3.6,1),(4.0,5.2,40)),np.minimum(ell(g,(-.3,-10.5,1),(4.5,8.8,40)),ell(g,(0,-3,1),(3.6,8,40)))),np.maximum(g.z-1.5,-g.z)));return (v,f),(relax(v2,f2,3),f2)
def shoes84(R):
    b=sandset(R);x,y=30,640;z=b.z(x,y);(v,f),(v2,f2)=lshoe();M=mat('leath',(.012,.011,.012),.22,Coat_Weight=.6);S_=mat('sole',(.03,.02,.015),.7);so=mat('sock',(.03,.03,.035),.95)
    for k,(dx,r) in enumerate(((-5.4,.05),(5.4,-.04))):
        for q in(add('shoe_',v,f,M),add('sole_',v2,f2,S_)): q.location=(x+dx,y,z-.6+.4*k);q.rotation_euler=(.03,0,np.pi+r);q.scale=(1 if k else -1,1,1)
        for j in range(4): PR.tube((x+dx-1.8,y+5.2+j*1.5,z+6.9-j*.55),(x+dx+1.8,y+5.2+j*1.5,z+6.9-j*.55),.16,.16,M,n=10,k=8,fold=0)
    lamp((x-50,y+70,z+70),(x,y,z),36,60000,(1,.87,.74));return b.pose
b84=BZ-3.6
shot(84,go=shoes84,world=NO,w=1.25,cam=dict(a=((-26,716,b84+62),(29,655,b84+3)),b=((-14,706,b84+46),(29,654,b84+4)),lens=52,f=3,focus=(30,646,b84+6)))
def climber(R):
    from sdf import G,ell,path,U,mesh,relax;import hair as HH;H=dict(np.load('low_man.npz'));sh=mat('csh',(.70,.67,.61),.8);sk=mat('csk',(.54,.31,.205),.5);tr=mat('ctr',(.02,.025,.045),.85);h=add('ch',H['v'],H['f'],sk);hr=HH.curves('chr',HH.comb(H,n=2600)[0].astype(F),.08,.03,HH.hair_mat(.92,.3));O=[];ST=34.;P_=.66
    def bend2(a,c,l,o):                                                    # shoulder a, hand c, two bones of length l, elbow pushed to o
        d=c-a;n=np.linalg.norm(d);n2=min(n,2*l-.5);h_=math.sqrt(max(l*l-(n2/2)**2,0));u=d/n;q=o-u*(o@u);q/=np.linalg.norm(q);return a+u*n2/2+q*h_
    def hold(i,k,e,hi):                                                    # height of hand or foot i over the body, k whole steps done, e the way through this one
        own=(k%2)==i;last=k if own else k-1;z1=hi+ST*(last+1)
        if own: return (z1-2*ST)*(1-e)+z1*e
        return z1
    def up(t,b):
        for o in O: d=o.data;bpy.data.objects.remove(o);bpy.data.meshes.remove(d)
        O.clear();u=t/P_+.3;k=int(u);f=u-k;e=float(sm((f-.10)/.45));bo=k+float(sm((f-.30)/.62));zb=ST*bo;x=30+3.5*math.sin(bo*np.pi);z=DK-740+zb;y=b.wall_y(30,z)+19;g=G((-48,-34,-172),(48,24,48),1.05);A=lambda *q:np.array(q,float);T=[];L=[];HF=[]
        for i,s_ in((0,1),(1,-1)):
            hz=hold(i,k,e,28.)-zb;fz=hold(1-i,k,e,-122.)-zb;out=5*math.sin(np.pi*e)*((k%2)==i);ha=A(s_*21,-15+out,hz);sd=A(s_*18,3,-26);el=bend2(sd,ha,27.,A(s_*1.,.5,-.6));T.append(path(g,[sd,el,ha],[5.6,4.6,3.4],2));HF.append(ell(g,ha+A(0,-1,3),(3.2,2.6,5.)));out2=5*math.sin(np.pi*e)*((k%2)==1-i);fo=A(s_*13,-9+out2,fz);hp=A(s_*8,4,-70);kn=bend2(hp,fo,46.,A(s_*.8,-1.,.2));L.append(path(g,[hp,kn,fo],[9.,6.8,4.4],3));HF.append(ell(g,fo+A(0,-5,-3),(4.,8.5,3.2)))
        to=U(U(ell(g,(0,4,-46),(16.5,11,24)),path(g,[(-17,4,-26),(0,4.4,-20.5),(17,4,-26)],[6,5,6],3),5),ell(g,(0,5,-68),(15,11,10)),5)
        sh_=U(np.minimum(T[0],T[1]),to,4)
        for d,m_ in((np.maximum(sh_,-g.z-70),sh),(U(np.minimum(*L),ell(g,(0,5,-70),(15.5,11.5,11)),4),tr),(np.minimum(np.minimum(*HF[:2]),np.minimum(*HF[2:])),sk),(path(g,[(0,2,-6),(0,3,-24)],[5,6]),sk)): v,f_=mesh(g,np.broadcast_to(d,g.n).astype(F));O.append(add('cl_',relax(v,f_,3),f_,m_))
        for q in O+[h,hr]: q.location=(x,y,z);q.rotation_euler=(0,.07*math.sin(bo*np.pi),0)
        h.rotation_euler=(-.35,.07*math.sin(bo*np.pi),.25*math.sin(bo*1.3));hr.rotation_euler=h.rotation_euler
    return up
def wide85(y=(-40,1010,BZ+120)): return None
def beachwide(i,w,cam_,climb=None,altar=False):
    def go(R):
        b=sandset(R);S3.deck(y0=-300);S3.rails(y0=-300)
        m=None
        if climb: m=climber(R)
        def up(t):
            b.pose(t+i)
            if m: m(t,b)
        return up
    shot(i,go=go,cam=cam_,w=w,world=NO)
beachwide(85,1.,dict(a=((-900,2700,BZ+240),(60,300,BZ+590)),b=((-850,2740,BZ+250),(60,300,BZ+600)),lens=25,f=8,focus=(0,500,BZ+100),shake=.3))

climb86=True
beachwide(86,1.,dict(a=((-190,960,DK-930),(24,150,DK-700)),b=((-200,980,DK-920),(24,150,DK-600)),lens=44,f=6,focus=(30,170,DK-680),shake=.6),climb=climb86)
def wreck89(R):
    b=sandset(R);O0=set(bpy.context.scene.objects);fl=S3.Flowers();S3.altar(fl);N_=[o for o in bpy.context.scene.objects if o not in O0 and o.location[2]>-5000];rs=np.random.RandomState(6);x,y=90,690;z=b.z(x,y);M=mathutils.Matrix.Translation((x+20,y+70,z+14))@mathutils.Euler((1.50,.05,.5)).to_matrix().to_4x4()@mathutils.Matrix.Translation((0,-96,-DK))
    for o in N_:
        J=mathutils.Matrix.Translation(rs.normal(0,3,3))@mathutils.Euler(rs.normal(0,.03,3)).to_matrix().to_4x4() if not o.name.startswith(('rose','leaf')) else mathutils.Matrix.Translation(rs.normal(0,5,3)*np.array([1,1,.3]));o.matrix_world=M@o.matrix_basis@J
    for i in range(34): a=rs.uniform(0,6.3);q=rs.uniform(60,260);xx,yy=x+q*math.cos(a),y+.7*q*math.sin(a);fl.at((xx,yy,b.z(xx,yy)+1.5),(rs.uniform(-.5,.5),rs.uniform(-.5,.5),1),1.3,leaf=rs.rand()<.5)
    m=bpy.data.materials.get('deck') or W.wood('deck',(.30,.17,.095),(.13,.07,.04),.42,(.022,.35,.35),.35)
    for i in range(16): xx,yy=x+rs.uniform(-210,190),y+rs.uniform(-120,150);q=W.box((0,0,0),(rs.uniform(60,190),13.4,3.2),m,.4);q.location=(xx,yy,b.z(xx,yy)+rs.uniform(1,16));q.rotation_euler=(rs.uniform(-.25,.25),rs.uniform(-.22,.22),rs.uniform(0,3.1))
    lamp((x-260,y+200,z+320),(x,y,z),160,900000,(1,.84,.68));return b.pose
shot(89,go=wreck89,world=NO,cam=dict(a=((-190,985,BZ+128),(70,700,BZ+18)),b=((-130,1000,BZ+150),(74,700,BZ+22)),lens=34,f=5,focus=(60,740,BZ+20)))
