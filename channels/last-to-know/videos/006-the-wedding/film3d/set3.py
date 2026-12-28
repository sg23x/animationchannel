"""the wedding: a wooden deck over the sea, altar with roses, clock tower, white cloth, 48 chairs, 47 guests. x to the right, the sea at +y, the grass at -y, floor z = W.DECK"""
import numpy as np,math,os;from look import *;import world as W,rig as RG,view as VW,eyes as E,hair as HH,props as PR,sdf as SD,bride as BR
from sdf import *
HERE_=os.path.dirname(os.path.abspath(__file__));F=np.float32;DK=W.DECK;sm=RG.sm;rs0=np.random.RandomState(5);C=lambda:bpy.context.scene.collection.objects
def inst(o,loc,rot=(0,0,0),sc=1.,mt=None):
    q=bpy.data.objects.new(o.name,o.data);C().link(q);q.location=loc;q.rotation_euler=rot;q.scale=(sc,)*3 if np.isscalar(sc) else sc
    if mt is not None: q.material_slots[0].link='OBJECT';q.material_slots[0].material=mt
    return q
def grid(X,Y,Z): n,m=X.shape;i,j=np.meshgrid(np.arange(n-1),np.arange(m-1),indexing='ij');return np.stack([X,Y,Z],-1).reshape(-1,3),np.stack([i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1],-1).reshape(-1,4)
def paint(): return bpy.data.materials.get('paint') or mat('paint',(.80,.77,.71),.42)
Y0,Y1,XR=-1250.,150.,520.
def deck(hole=False,y0=Y0,y1=Y1):
    m=W.wood('deck',(.30,.17,.095),(.13,.07,.04),.42,(.022,.35,.35),.35);b=W.box((0,0,-9000),(2*XR,13.6,3.2),m,.45)
    for y in np.arange(y0+7,y1,14.2):
        if hole and hole[0]<y<hole[1]: continue
        inst(b,(0,y,DK-1.6))
    W.box((0,y1+3,DK-12),(2*XR+20,8,26),m,1)
def rails(back=True,y0=Y0,y1=Y1,gap=None,center=True):
    p=paint();v,f=W.lathe([(3.4,0),(3.4,14),(2.2,15),(3.0,18),(2.0,21),(2.4,34),(3.5,46),(2.4,60),(1.9,68),(3.0,71),(2.2,74),(3.2,76),(3.2,90)],20);me=add('post',v,f,p);me.location=(0,0,-9000)
    for s in(-1,1):
        for y in np.arange(y0,y1-8,19): inst(me,(s*(XR-8),y,DK+5))
        W.box((s*(XR-8),(y0+y1)/2,DK+98),(11,y1-y0,5.5),p,1.6);W.box((s*(XR-8),(y0+y1)/2,DK+5),(8,y1-y0,4.5),p,1)
        for y in np.arange(y0,y1+1,280): W.box((s*(XR-8),y,DK+56),(14,14,114),p,1.2)
    if back and gap:                                                    # the middle piece can break away with the altar
        G_=[];g=133.5
        for x in np.arange(-XR+20,XR-10,19):
            if abs(x)<g or abs(x)>g: q=inst(me,(x,y1-8,DK+5)) if (abs(x)>g or center) else None;G_+=[q] if q and abs(x)<g else []
        for a,b in((-XR+8,-g),(g,XR-8)): W.box(((a+b)/2,y1-8,DK+98),(b-a,11,5.5),p,1.6);W.box(((a+b)/2,y1-8,DK+5),(b-a,8,4.5),p,1)
        for x in(-256,256): W.box((x,y1-8,DK+56),(14,14,114),p,1.2)
        if center: G_+=[W.box((0,y1-8,DK+98),(2*g-.6,11,5.5),p,1.2),W.box((0,y1-8,DK+5),(2*g-.6,8,4.5),p,1)]
        return G_
    if back:
        for x in np.arange(-XR+20,XR-10,19): inst(me,(x,y1-8,DK+5))
        W.box((0,y1-8,DK+98),(2*XR-16,11,5.5),p,1.6);W.box((0,y1-8,DK+5),(2*XR-16,8,4.5),p,1)
        for x in(-256,256): W.box((x,y1-8,DK+56),(14,14,114),p,1.2)
def rose_mesh(seed=0):
    rs=np.random.RandomState(seed);V=[];Q=[];n=0;L=[(5,.9,1.25,.10),(5,1.5,1.55,.34),(6,2.2,1.75,.62),(6,2.9,1.8,.95),(7,3.4,1.7,1.25)]
    for k,(m,r,h,op) in enumerate(L):
        for j in range(m):
            a=2*np.pi*(j+.5*(k%2))/m+rs.uniform(-.15,.15);w=2.6*np.pi/m*(.62);u,t=np.meshgrid(np.linspace(-1,1,7),np.linspace(0,1,7),indexing='ij');rr=r*(.35+.65*t**.7)+op*1.2*t**2.5;zz=2.1*h*t*(1-.25*u**2)-op*1.5*t**3+rs.uniform(-.1,.1);an=a+u*w*(1.-.25*t**4)*(1 if k else 1.5);rr=rr+.25*np.abs(u)**3*t+.10*np.sin(u*5+k+j)*t;v,f=grid(rr*np.cos(an),rr*np.sin(an),zz);V.append(v);Q.append(f+n);n+=len(v)
    return np.concatenate(V),np.concatenate(Q)
def leaf_mesh():
    u,t=np.meshgrid(np.linspace(-1,1,5),np.linspace(0,1,8),indexing='ij');w=1.5*np.sin(np.pi*t**.8)*(1-.1*t);return grid(u*w,t*6.,-.8*(t-.4)**2*3+.35*np.abs(u))
class Flowers:
    def __init__(s):
        s.m=[];cols=[(.90,.84,.78),(.88,.62,.58),(.86,.72,.55)]
        for c in cols: m=mat('petal%d'%len(s.m),c,.62,Subsurface_Weight=.35,Subsurface_Scale=.6,Sheen_Weight=.2);s.m.append(m)
        s.r=[add('rose',*rose_mesh(k),s.m[0]) for k in range(3)];s.l=add('leaf',*leaf_mesh(),mat('leaf',(.045,.11,.035),.5,Subsurface_Weight=.15,Subsurface_Scale=.4));[setattr(o,'location',(0,0,-9000)) for o in s.r+[s.l]];s.rs=np.random.RandomState(11)
    def at(s,p,n,sc=1.,leaf=True):
        r=s.rs;q=mathutils.Vector(n).to_track_quat('Z','Y');e=(q@mathutils.Euler((r.uniform(-.4,.4),r.uniform(-.4,.4),r.uniform(0,6.3))).to_quaternion()).to_euler();inst(s.r[r.randint(3)],p,e,sc*r.uniform(.8,1.25),s.m[r.choice(3,p=[.55,.30,.15])])
        if leaf:
            for _ in range(3): d=r.normal(size=3);d=d-np.array(n)*(d@np.array(n))*.8;e=mathutils.Vector(d).to_track_quat('Y','Z').to_euler();inst(s.l,tuple(np.array(p)-np.array(n)*1.0*sc),e,sc*r.uniform(.8,1.5))
    def bunch(s,c,R,n=16,sc=1.,up=(0,0,1)):
        up=np.array(up,float)
        for i in range(n):
            d=s.rs.normal(size=3);d/=np.linalg.norm(d)
            if d@up<-.15: d=d-2*(d@up)*up
            s.at(tuple(np.array(c)+d*np.array(R if not np.isscalar(R) else (R,)*3)),tuple(d),sc)
def altar(fl,y=96.,tilt=0.):
    p=paint();O=[]
    for x in(-112,112): O.append(W.box((x,y,DK+125),(11,11,250),p,1.2));O.append(W.box((x,y,DK+8),(22,22,16),p,1.5))
    O.append(W.box((0,y,DK+252),(262,13,12),p,1.4))
    for i in range(46): x=-128+256*i/45+fl.rs.uniform(-3,3);fl.at((x,y-6-fl.rs.uniform(0,7),DK+254+fl.rs.uniform(-9,14)),(fl.rs.uniform(-.5,.5),-1,.45),1.25)
    for s in(-1,1):
        for i in range(22): z=DK+252-i*5.2;fl.at((s*112+fl.rs.uniform(-9,9),y-7-fl.rs.uniform(0,6),z),(fl.rs.uniform(-.6,.6),-1,.1),1.15*(1-.018*i))
        u,t=np.meshgrid(np.linspace(0,1,60),np.linspace(0,1,70),indexing='ij');X=s*(112-4-34*u*(1-.72*np.exp(-((t-.62)/.13)**2))*(1+.12*np.sin(t*3)));Yy=y+3+3.2*np.sin(u*26+t*2.5)*(.4+.6*t);Z=DK+248-240*t;o=add('drape',*grid(X,Yy,Z),PRglow('drape'));O.append(o)
    return O
def PRglow(n,c=(.90,.88,.84)): import runshot as R_;return bpy.data.materials.get(n) or R_.glow(mat(n,c,.75,Sheen_Weight=.4),.35)
def tower(h=4,mi=50,at=(-395,92)):
    p=paint();x,y=at;W.box((x,y,DK+130),(46,46,260),p,2);W.box((x,y,DK+18),(60,60,36),p,2);W.box((x,y,DK+262),(64,64,10),p,2);v=np.array([[-34,-34,0],[34,-34,0],[34,34,0],[-34,34,0],[0,0,40.]]);add('roof',v+[x,y,DK+267],np.array([[0,1,4,4],[1,2,4,4],[2,3,4,4],[3,0,4,4]]),mat('roof',(.10,.13,.17),.5),smooth=False)
    return clock((x,y-24.,DK+215),21.,h,mi)
def disc(r,n=64,z=0.): a=np.linspace(0,2*np.pi,n,endpoint=False);v=np.concatenate([[[0,0,0]],np.stack([r*np.cos(a),0*a,r*np.sin(a)],1)]);return v,np.array([[0,1+i,1+(i+1)%n,1+(i+1)%n] for i in range(n)])
def clock(c,r,h,mi,face=(0,-1,0)):
    fm=mat('dial',(.86,.83,.74),.35,Coat_Weight=.4);bk=mat('hand',(.015,.014,.016),.35);go=mat('brass',(.42,.27,.09),.28,Metallic=1.);D={}
    v,f=disc(r);f=np.array([[a,c_,b,b] for a,b,c_,_ in f]);add('dial',v+c,f,fm);a=np.linspace(0,2*np.pi,97);t=np.linspace(0,2*np.pi,17);A,T=np.meshgrid(a,t,indexing='ij');R_=r*1.05+r*.08*np.cos(T);add('ring',*(lambda v,f:(v+c,f))(*grid(R_*np.cos(A),-r*.08*np.sin(T)-.3,R_*np.sin(A))),go)
    for k in range(60):
        a=k*np.pi/30;L=.13*r if k%5==0 else .05*r;w=.035*r if k%5==0 else .012*r;o=W.box((0,0,0),(w,.25,L),bk,.02);o.location=(c[0]+math.sin(a)*(r*.88-L/2),c[1]-.35,c[2]+math.cos(a)*(r*.88-L/2));o.rotation_euler=(0,a,0)
    def hand(L,w,y): v=np.array([[-w*.6,0,-L*.18],[w*.6,0,-L*.18],[w,0,L*.12],[0,0,L],[-w,0,L*.12],[-w*.6,-.5,-L*.18],[w*.6,-.5,-L*.18],[w,-.5,L*.12],[0,-.5,L],[-w,-.5,L*.12]],float);f=np.array([[5,6,7,9],[9,7,8,8],[0,5,9,4],[4,9,8,3],[3,8,7,2],[2,7,6,1],[1,6,5,0]]);o=add('zeiger',v,f,bk,smooth=False);o.location=(c[0],c[1]+y,c[2]);return o
    D['h']=hand(.52*r,.045*r,-.5);D['m']=hand(.80*r,.030*r,-1.1);D['s']=hand(.84*r,.010*r,-1.7);add('nabe',*(lambda v,f:(v*.055*r+np.array([c[0],c[1]-1.7,c[2]]),f))(*E.ball(16,12,1.)),go)
    def st(H,M,Sx=0.): D['h'].rotation_euler=(0,(H%12+M/60)*np.pi/6,0);D['m'].rotation_euler=(0,(M+Sx/60)*np.pi/30,0);D['s'].rotation_euler=(0,Sx*np.pi/30,0)
    st(h,mi);D['set']=st;return D
def runner(y0=-1240.,y1=70.,w=112.,z=.7,bump=1.):
    n,m=60,900;x=np.linspace(-w/2,w/2,n);y=np.linspace(y0,y1,m);X,Yy=np.meshgrid(x,y,indexing='ij');Z=DK+z+bump*(.35*np.sin(Yy*.045+X*.06)+.5*np.maximum(0,np.sin(Yy*.013+1.7*np.sin(X*.03)))**6*2.2+.2*np.sin(X*.33+Yy*.02));o=add('runner',*grid(X,Yy,Z),mat('runner',(.84,.82,.78),.8,Sheen_Weight=.3,Subsurface_Weight=.05));return o
def chair_mesh():
    P=[];B=lambda c,s,r=(0,0,0):P.append((c,s,r))
    for x in(-19,19): B((x,-16,22.5),(3,3,47),(.12,0,0));B((x,17,45),(3,3,92),(-.10,0,0))
    B((0,0,45),(42,40,3));
    for z in(62,72,82,91): B((0,20.5+(z-45)*.10,z),(38,2,6),(-.10,0,0))
    B((0,-16,16),(38,2,2.5));B((0,14,16),(38,2,2.5));import bmesh;b=bmesh.new()
    for c,s,r in P: M=mathutils.Matrix.Translation(c)@mathutils.Euler(r).to_matrix().to_4x4()@mathutils.Matrix.Diagonal((*s,1));q=bmesh.ops.create_cube(b,size=1,matrix=M)
    me=bpy.data.meshes.new('chair');b.to_mesh(me);b.free();me.materials.append(paint());o=bpy.data.objects.new('chair',me);C().link(o);o.location=(0,0,-9000);return o
SEATS=[(sx*x,-430.-r*112.,r) for r in range(6) for sx in(-1,1) for x in(98,154,210,266)];MAYA=(98,-430.,0);GRAN=(-98,-430.,0)
def offarm(c):                                                            # how far a point is from the skin of the forearms and hands on the lap: the dress keeps its colour elsewhere
    D=[]
    for g in(-1,1):
        for a,b,ra,rb in(((g*19.8,2,-50),(g*7.5,-25,-55),4.1,3.5),((g*7.5,-25,-55),(g*3.6,-33,-55),3.5,3.2)): a,b=np.array(a,float),np.array(b,float);t=np.clip(((c-a)@(b-a))/((b-a)@(b-a)),0,1);D.append(np.linalg.norm(c-a-t[:,None]*(b-a),axis=1)-ra-(rb-ra)*t)
    return np.min(D,axis=0)
def body_mesh(kind):
    fn=f'guest2_{kind}.npz'
    if os.path.exists(fn): Q=np.load(fn);return Q['v'],Q['f'],Q['m']
    st=kind[1:] in('s','u','p');ar=kind[1:];g=SD.G((-46 if ar=='u' else -30,-62 if not st else -44,-124 if not st else -168),(46 if ar=='u' else 30,20,-7 if ar not in('u','p') else 44),.62);w=kind[0]=='w';k=.86 if w else 1.;d=ell(g,(0,4,-46),(16.5*k,11*k,24));d=U(d,ell(g,(0,3,-34),(17*k,11.*k,14)),5);d=U(d,path(g,[(-17.5*k,4,-26),(0,4.4,-20.5),(17.5*k,4,-26)],[6*k,5*k,6*k],3),5);d=U(d,ell(g,(0,5,-68),(18,13,10)),5)
    if w: d=both(lambda s:ell(g,(s*4.6,-3.2,-39),(6.0,4.4,6.4)),g,d,6)
    body=d;arms=both(lambda s:path(g,[(s*19*k,5,-27),(s*23*k,2,-50),(s*7.5,-25,-55)] if ar not in('u','p') or (ar=='p' and s>0) else ([(s*18*k,4,-24),(s*29*k,1,-2),(s*24,-2,26)] if ar=='u' else [(s*19*k,5,-27),(s*24*k,-6,-46),(s*10,-6,-9)]),[5.4*k,4.7*k,3.5*k],2),g,d*0+9,.1);legs=both(lambda s:path(g,[(s*9,2,-69),(s*10,-40,-68),(s*9.5,-43,-113)],[9.5,7.8,5.0],3),g,d*0+9,.1)
    if w and not st: legs=U(legs,ell(g,(0,-20,-69),(17,26,8)),6)
    if st: legs=both(lambda s:path(g,[(s*8,4,-69),(s*8.6,3,-112),(s*9,6,-157)],[9.3,7.0,4.6],3),g,d*0+9,.1)
    if st and w: legs=U(legs,path(g,[(0,4,-66),(0,4,-104)],[14.5,14.],5),5)
    shoe=both(lambda s:ell(g,(s*9.5,-48,-118) if not st else (s*9.6,1,-161),(4.6,11,4.2)),g,d*0+9,.1);all_=U(U(body,arms,3),legs,4);nk=path(g,[(0,1.9,-8),(0,2.4,-22)],[4.7*k,5.6*k]);hands=both(lambda s:ell(g,(s*24,-2,32),(3.4,2.2,6.)) if ar=='u' else (ell(g,(s*9.6,-6,-3),(2.4,3.6,5.)) if ar=='p' and s<0 else None) if ar=='u' or (ar=='p' and s<0) else U(ell(g,(s*4.6,-30,-55.5),(3.0,5.0,2.2)),path(g,[(s*3.2,-33,-55),(s*2.6,-37,-53.5)],[1.5,.9]),1),g,d*0+9,.1)
    V=[];Q=[];M=[];n=0
    for i,x in enumerate((all_,nk,hands,shoe)):
        v,f=mesh(g,np.broadcast_to(x,g.n).astype(F));v=relax(v,f,3)
        if i==0: import body as BD;nn=v-np.array([0,3,-50]);nn/=np.linalg.norm(nn,axis=1,keepdims=True);v=v+nn*((1-np.abs(BD.noise(v,(4,5,3))))*1.0)[:,None]
        mi=np.full(len(f),i)
        if i==0:
            import body as BD;c=v[f].mean(1);x,y,z_=c.T;fr=y<2
            if not w: sv=(BD.poly(x,z_,[(-5.2,-18),(5.2,-18),(.4,-47),(-.4,-47)])<0)&fr&(y>-16);mi[sv]=4;mi[sv&(np.abs(x)<1.1+.045*(-z_-19))&(z_<-21.5)]=5;mi[(z_<(-61.5 if not st else -70))&~((y<-14)&(z_>-60))]=6
            else: mi[(BD.poly(x,z_,[(-9,-18),(9,-18),(5,-26.5),(0,-28.5),(-5,-26.5)])<0)&fr]=4;mi[(z_>-60.5)&(z_<-45.5)&(y<-11)]=4;mi[(z_<-45.5)&(y<-11)&(offarm(c)>1.1)&(mi==4)&(z_<-52)]=0;mi[((z_>-60.5)&(z_<-43)&(np.abs(x)>17.5)) if ar!='u' else ((np.abs(x)>16.5)&(z_>-19))]=4;mi[(z_<(-84 if not st else -112))]=4
        V.append(v);Q.append(f+n);M.append(mi);n+=len(v)
    v,f,m=np.concatenate(V).astype(F),np.concatenate(Q),np.concatenate(M);import body as BD;x,y,z_=v.T
    if w: a=BD.poly(x,z_,[(-9,-14),(9,-14),(5,-26.5),(0,-28.5),(-5,-26.5)]);sd=np.where(y<2.5,a,9.);td=sd*0+9
    else: a=BD.poly(x,z_,[(-6.6,-14),(6.6,-14),(.4,-47),(-.4,-47)]);sd=np.where((y<2.5)&(y>-18),a,9.);td=np.where(sd<3,np.maximum(np.abs(x)-(1.1+.045*(-z_-19)),z_+20.5),9.)
    m=np.where((m==4)&(v[f].mean(1)[:,2]>-49)&(v[f].mean(1)[:,1]<3)&(np.abs(v[f].mean(1)[:,0])<10)&(v[f].mean(1)[:,1]>-17),0,m);m=np.where(m==5,0,m) if not w else m;np.savez(fn,v=v,f=f,m=m,sd=sd,td=td);return v,f,m
def bun_hair(H,n=9000,k=14,seed=4):                                      # combed back from the real hairline into a knot
    rs=np.random.RandomState(seed);v=H['v'];ok=np.where(HH.hairline(v)&(v[:,2]>-4))[0];p=v[rs.choice(ok,n)]+rs.normal(0,.10,(n,3));c,A=HH.SK;B=np.array([0,8.6,11.2]);un=lambda q:q/np.linalg.norm(q,axis=-1,keepdims=True);a=(p-c)/A;l=np.linalg.norm(a,axis=1)[:,None,None];b=un(((B-c)/A)[None]);u=np.linspace(0,1,k)[None,:,None];w=u**.85;d=un(un(a)[:,None]*(1-w)+b[:,None]*w);P=c+d*A*(l*(1-w)+w*1.02+.02+.06*np.sin(np.pi*u)*(.8+.4*np.sin(np.round(p[:,:1]*1.5)*9))[:,None]);m=2600;ax=un(rs.normal(size=(m,3))*[1.,.7,1.]);e1=un(np.cross(ax,[.3,.9,.2]));e2=np.cross(ax,e1);th=rs.uniform(0,6.3,m)[:,None]+np.linspace(0,1.9,k)[None];r=(3.7+rs.normal(0,.12,m))[:,None,None]
    return np.concatenate([P,B+[0,1.6,.4]+(np.cos(th)[...,None]*e1[:,None]+np.sin(th)[...,None]*e2[:,None])*r*np.array([1.1,.85,1.])]).astype(F)
SKIN=[(.60,.36,.25),(.52,.30,.20),(.40,.22,.14),(.24,.125,.075),(.64,.42,.31),(.33,.18,.11)]
class Crowd:
    """47 guests. head(i) turns: pitch down, yaw. No instance is a copy of its neighbour"""
    def __init__(s,skip=(MAYA,GRAN),chairs=True,only=None,phones=True,face=None,standing=False):
        rs=np.random.RandomState(21);ch=chair_mesh();s.g=[];s.old=None;V={};SK=[]
        for i,c in enumerate(SKIN): m=mat('gskin%d'%i,c,.5,Subsurface_Weight=.12,Subsurface_Scale=.8);SK.append(m)
        TX=[mat('gt%d'%i,c,.8,Sheen_Weight=.4) for i,c in enumerate([(.03,.045,.09),(.05,.05,.055),(.16,.13,.10),(.10,.12,.14),(.28,.24,.19),(.02,.02,.025)])];DR=[mat('gd%d'%i,c,.6,Sheen_Weight=.4) for i,c in enumerate([(.42,.16,.18),(.12,.22,.40),(.50,.36,.14),(.36,.20,.42),(.20,.36,.34),(.55,.42,.40),(.30,.07,.10)])];WH=mat('gwhite',(.80,.78,.74),.7);BK=mat('gshoe',(.02,.018,.018),.35);HM=[HH.hair_mat(a,b,.34,.3) for a,b in((.92,.3),(.75,.5),(.50,.7),(.30,.7),(.03,.1),(.20,.5))]
        H={k:dict(np.load(f'low_{k}.npz')) for k in('man','owen','maya','granny')};import cast3 as K
        for h in H.values():                                                 # the head carries a piece of shoulder: narrow, so that it stays inside the clothes when the head turns
            q=h['v'];w=np.clip((-13.5-q[:,2])/2.5,0,1);r=np.hypot(q[:,0],q[:,1]-3.5);k_=1-w*(1-np.minimum(1,5.2/np.maximum(r,1e-6)));h['v']=q.copy();h['v'][:,0]*=k_;h['v'][:,1]=3.5+(q[:,1]-3.5)*k_
        BR_={}
        for k,h in H.items():
            V[k]=add('gh_'+k,RG.Skin(h['v']).pose(face or dict(blink=.26,gy=-.18)),h['f'],SK[0]);V[k].location=(0,0,-9000);bp=np.concatenate([HH.brows(h,g,n=150) for g in(1,-1)]+[HH.lashes(g,n=30) for g in(1,-1)][:0]);BR_[k]=HH.curves('gbrow',bp.astype(F),.040 if k in('man','owen') else .026,.012,HM[0]);BR_[k].location=(0,0,-9000)
        hs={'man':HH.comb(H['man'],n=2600)[0],'long':K.long_hair(H['maya'],n=4600,k=18),'thin':K.owen_hair(H['owen']),'bun':None};b=bun_hair(H['granny']);hs['bun']=b;hs['long']=hs['long'][:, :14];HO={k:HH.curves('ghair_'+k,p.astype(F),.075 if k!='bun' else .13,.03 if k!='bun' else .08,HM[0]) for k,p in hs.items()}
        for o in HO.values(): o.location=(0,0,-9000)
        BO={k:[] for k in 'mw'}
        for k in 'mw': v,f,m=body_mesh(k+('s' if standing else ''));o=add('gb_'+k,v,f,TX[0]);[o.data.materials.append(x) for x in(SK[0],SK[0],BK,SK[0],BK,TX[0])];Q_=np.load('guest2_%s.npz'%(k+('s' if standing else '')));[o.data.attributes.new(n_,'FLOAT','POINT').data.foreach_set('value',Q_[n_].astype(F)) for n_ in('sd','td')];o.data.polygons.foreach_set('material_index',m.astype(np.int32));o.location=(0,0,-9000);BO[k]=o
        ev,ef=E.ball(20,14,E.ER);r=np.hypot(ev[:,0],ev[:,2]);s.em=[E.eye_mat(iris=c,rim=tuple(q*.2 for q in c)) for c in((.10,.05,.02),(.055,.17,.23),(.10,.15,.05))];eo=add('geye',ev,ef,s.em[0]);eo.location=(0,0,-9000);s.ph=phone(HERE_+'/pics/bars_r.png',e=1.6);[setattr(o,'location',(0,0,-9000)) for o in s.ph]
        FM_={}
        def FT(k,hgt):                                                       # everybody sits at a different height: the lower legs are as long as they must be, the soles stand on the floor
            q=round(hgt/1.4)*1.4
            if (k,q) not in FM_:
                o=BO[k];me=o.data.copy();c=np.empty(len(me.vertices)*3,F);me.vertices.foreach_get('co',c);c=c.reshape(-1,3);zz=c[:,2];lo=zz.min();zz[:]=np.where(zz<-74,-74+(zz+74)*(q-.3-74)/(-lo-74),zz);me.vertices.foreach_set('co',c.ravel());me.update();n_=bpy.data.objects.new('gb_%s_%d'%(k,round(q*10)),me);C().link(n_);n_.location=(0,0,-9000);FM_[k,q]=n_
            return FM_[k,q]
        for i,(x,y,r_) in enumerate(SEATS):
            rs=np.random.RandomState(700+i)
            if chairs: inst(ch,(x,y,DK),(0,0,np.pi+rs.uniform(-.04,.04)))
            wm=rs.rand()<.5;old=rs.rand()<.28
            if (x,y,r_) in skip or (only and not only(x,y,r_)): rs.rand(6);continue
            GR=(x,y,r_)==GRAN;wm,old=(True,True) if GR else (wm,old);sk=SK[rs.choice(6,p=[.32,.22,.14,.10,.14,.08])];hk=('granny' if old else 'maya') if wm else ('owen' if old else 'man');st=('bun' if (old or rs.rand()<.45) else 'long') if wm else ('thin' if old else 'man');hm=HM[4] if old else HM[rs.choice([0,0,1,1,2,3,5])];hm=HM[0] if (sk in(SK[2],SK[3],SK[5]) and not old) else hm;z=DK+120+rs.uniform(-5,4)*(1)-(5 if wm else 0);yaw=np.pi+rs.uniform(-.06,.06);y0_=y;y=y+(34 if standing else 0);z=z+(46 if standing else 0);b=inst(FT('w' if wm else 'm',z-DK),(x,y+4,z),(0,0,yaw));b.scale=(rs.uniform(.94,1.08),1,1)
            ct=(DR if wm else TX)[rs.randint(7 if wm else 6)];ct,sk=(DR[3],SK[4]) if GR else (ct,sk)
            def cmat(a,b,c):
                key='cb_%s_%s_%s'%(a.name,b.name,c.name)
                if key in bpy.data.materials: return bpy.data.materials[key]
                col=lambda q:tuple(q.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value);mm=mat(key,(1,1,1),.78,Sheen_Weight=.4);N_=mm.node_tree.nodes;L_=mm.node_tree.links.new;pr=None
                for n_,cc in(('sd',col(b)),('td',col(c))):
                    at=N_.new('ShaderNodeAttribute');at.attribute_name=n_;mr=N_.new('ShaderNodeMapRange');mr.inputs[1].default_value=-.10;mr.inputs[2].default_value=.10;mr.inputs[3].default_value=1.;mr.inputs[4].default_value=0.;L_(at.outputs['Fac'],mr.inputs[0]);mx=N_.new('ShaderNodeMix');mx.data_type='RGBA';L_(mr.outputs[0],mx.inputs[0]);mx.inputs[6].default_value=col(a);mx.inputs[7].default_value=cc
                    if pr: L_(pr.outputs[2],mx.inputs[6])
                    pr=mx
                L_(pr.outputs[2],N_['Principled BSDF'].inputs['Base Color']);return mm
            for j,m in enumerate((ct,sk,sk,BK,sk if wm else WH,DR[rs.randint(7)],ct if rs.rand()<.5 else TX[5])) if 0 else enumerate((ct,sk,sk,BK,sk if wm else WH,DR[(i*3)%7],ct if i%2 else TX[5])): b.material_slots[j].link='OBJECT';b.material_slots[j].material=m if j else cmat(ct,sk if wm else WH,DR[(i*3)%7])
            e=bpy.data.objects.new('neck',None);C().link(e);hd=inst(V[hk],(0,0,0),mt=sk);hr=inst(HO[st],(0,0,0),mt=hm);ey=[inst(BR_[hk],(0,0,0),mt=HM[4] if old else HM[1])]+[inst(eo,(sg*E.EYE[0],E.EYE[1],E.EYE[2]),mt=s.em[(0 if sk in(SK[2],SK[3],SK[5]) else i%3)*(rs.randint(3)>=0)]) for sg in(-1,1)]
            for o in [hd,hr]+ey: o.parent=e;o.location=tuple(np.array(o.location)-np.array([0,2.4,-11.5]))
            P=None
            if phones: P=[inst(o,(0,0,0)) for o in s.ph]
            s.g.append(dict(w=b.scale[0],e=e,x=x,y=y+4,z=z,yaw=yaw,r=r_,P=P,j=rs.uniform(-1,1,4),b=b))
    def pose(s,f):
        """f(guest)-> pitch, yaw, tilt, phone height 0 lap .. 1 up"""
        for g in s.g:
            q=f(g);pi,ya,ti,ph=q[:4];up=q[4] if len(q)>4 else 0.;le=q[5] if len(q)>5 else 0.;T0=mathutils.Matrix.Translation((g['x'],g['y'],g['z']+up))@mathutils.Matrix.Rotation(g['yaw'],4,'Z');B0=T0@mathutils.Matrix.Translation((0,0,-68))@mathutils.Matrix.Rotation(le,4,'X')@mathutils.Matrix.Translation((0,0,68))
            if up==0 and (abs(le)>.02 or 'own' in g):                        # who leans forward leans from the hips: legs, lap and hands stay where they are
                if 'own' not in g:
                    me=g['b'].data.copy();c=np.empty(len(me.vertices)*3,F);me.vertices.foreach_get('co',c);c=c.reshape(-1,3);ms=[(x.link,x.material) for x in g['b'].material_slots];g['b'].data=me
                    for x,(l,m_) in zip(g['b'].material_slots,ms):
                        x.link=l
                        if l=='OBJECT': x.material=m_
                    g['own']=c;w=np.clip((c[:,2]+61)/20,0,1);g['ow']=w*w*(3-2*w)
                c=g['own'];a=g['ow']*le;y,z=c[:,1],c[:,2]+68;d=c.copy();d[:,1]=y*np.cos(a)-z*np.sin(a);d[:,2]=y*np.sin(a)+z*np.cos(a)-68;g['b'].data.vertices.foreach_set('co',d.ravel());g['b'].data.update();g['b'].matrix_world=T0@mathutils.Matrix.Diagonal((g['w'],1,1,1))
            else: g['b'].matrix_world=B0@mathutils.Matrix.Diagonal((g['w'],1,1,1))
            M=B0@mathutils.Matrix.Translation((0,2.4,-11.5))@mathutils.Euler((pi,ti,ya),'YXZ').to_matrix().to_4x4();g['e'].matrix_world=M
            if g['P']:
                Mp=mathutils.Matrix.Translation((g['x'],g['y'],g['z']+up))@mathutils.Matrix.Rotation(g['yaw'],4,'Z')@mathutils.Matrix.Translation((0,-34,-51+ph*3))@mathutils.Euler((-.95,0,g['j'][3]*.1)).to_matrix().to_4x4()
                for o in g['P']: o.matrix_world=Mp;o.hide_render=ph<0
def rbox(w,h,d,r=1.,n=6):                                                  # a slab with round corners, lying in x-z, front at -y
    a=np.concatenate([np.linspace(q*np.pi/2,(q+1)*np.pi/2,n) for q in range(4)]);cx=np.repeat([1,-1,-1,1],n)*(w/2-r);cz=np.repeat([1,1,-1,-1],n)*(h/2-r);x=cx+r*np.cos(a);z=cz+r*np.sin(a);m=len(a);R_=[(1-.25/w*2*0,-d/2+.12,.97),(1,-d/2+.3,1.),(1,d/2-.3,1.),(1,d/2-.12,.97)];V=[np.stack([x*s,np.full(m,y),z*s],1) for _,y,s in R_];V=np.concatenate(V+[[[0,-d/2+.12,0]],[[0,d/2-.12,0]]]);f=[]
    for k in range(3): f+=[[k*m+j,(k+1)*m+j,(k+1)*m+(j+1)%m,k*m+(j+1)%m] for j in range(m)]
    f+=[[4*m,j,(j+1)%m,(j+1)%m] for j in range(m)]+[[4*m+1,3*m+(j+1)%m,3*m+j,3*m+j] for j in range(m)];return V,np.array(f)
def screen_mat(img=None,col=(.75,.85,1.),e=2.2):
    m=mat('scr',(.01,.01,.012),.08,Coat_Weight=1.);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Emission Strength'].default_value=e;b.inputs['Emission Color'].default_value=(*col,1)
    if img is not None:
        N=m.node_tree.nodes;L=m.node_tree.links.new;t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath(img));a=N.new('ShaderNodeAttribute');a.attribute_name='uvw';L(a.outputs['Vector'],t.inputs[0]);L(t.outputs[0],b.inputs['Emission Color'])
    return m
def phone(img=None,w=7.4,h=15.6,e=2.2,on=True):
    o=add('phone',*rbox(w,h,.85),bpy.data.materials.get('pbody') or mat('pbody',(.02,.02,.024),.25,Coat_Weight=.6));a=w/2-.35;b=h/2-.4;v=np.array([[-a,-.43,-b],[a,-.43,-b],[a,-.43,b],[-a,-.43,b]]);q=add('screen',v,np.array([[0,1,2,3]]),screen_mat(img,e=e if on else 0.),smooth=False);t=q.data.attributes.new('uvw','FLOAT_VECTOR','POINT');t.data.foreach_set('vector',np.array([[0,0,0],[1,0,0],[1,1,0],[0,1,0]],F).ravel());return [o,q]
def land():
    """grass behind the deck, hills and trees far away"""
    rs=np.random.RandomState(3);n=260;x=np.linspace(-9000,9000,n);y=np.linspace(Y0-9000,Y0+2,n);X,Yy=np.meshgrid(x,y,indexing='ij');d=(Y0-Yy)/9000;from scipy.ndimage import gaussian_filter as gf;h=gf(rs.normal(size=(n,n)),14);h/=h.std();h2=gf(rs.normal(size=(n,n)),4);h2/=h2.std();Z=DK-8+(1500*sm((d-.35)/.6)+420*h*sm((d-.2)/.4)+22*h2*sm(d/.05));gm=mat('grass',(.075,.135,.030),.9);N=gm.node_tree.nodes;L=gm.node_tree.links.new;a=N.new('ShaderNodeAttribute');a.attribute_name='rest';no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=.010;no.inputs['Detail'].default_value=9;L(a.outputs['Vector'],no.inputs['Vector']);r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.35;e[0].color=(.040,.080,.018,1);e[1].position=.68;e[1].color=(.15,.19,.050,1);L(no.outputs[0],r.inputs[0]);L(r.outputs[0],N['Principled BSDF'].inputs['Base Color']);add('land',*grid(X,Yy,Z),gm)
    tm=mat('tree',(.018,.036,.010),.95);T=[];LV=[];lm=mat('leafy',(.085,.135,.030),.6,Subsurface_Weight=.0);NN=lm.node_tree.nodes;hi=NN.new('ShaderNodeHairInfo');cr=NN.new('ShaderNodeValToRGB');ee=cr.color_ramp.elements;ee[0].color=(.050,.095,.018,1);ee[1].color=(.17,.20,.045,1);lm.node_tree.links.new(hi.outputs['Random'],cr.inputs[0]);lm.node_tree.links.new(cr.outputs[0],NN['Principled BSDF'].inputs['Base Color'])
    for k in range(4): v,f=E.ball(130,90,1.);import body as BD;nz=.30*(1-np.abs(BD.noise(v*1.+k*5,(.33,)*3)))+.17*(1-np.abs(BD.noise(v+k*3,(.13,)*3,1)))+.09*BD.noise(v+k,(.05,)*3,2);vv=v*(.80+nz[:,None])*np.array([1,1,1.1]);T.append(add('tree',vv*.97,f,tm));T[-1].location=(0,0,-9000);nl=70000;q=vv[rs.randint(len(vv),size=nl)]+rs.normal(0,.022,(nl,3));o_=q/np.linalg.norm(q,axis=1,keepdims=True);d_=o_*.35+rs.normal(0,.6,(nl,3));d_/=np.linalg.norm(d_,axis=1,keepdims=True);LP=(q[:,None]+d_[:,None]*(np.linspace(-.02,.034,3)[None,:,None])).astype(F);LV.append(HH.curves('leaves',LP,.0125,.004,lm));LV[-1].location=(0,0,-9000)
    for i in range(170): xx=rs.uniform(-8500,8500);dd=rs.uniform(.30,.95);ii=np.argmin(abs(x-xx));jj=np.argmin(abs(y-(Y0-9000*dd)));r=rs.uniform(130,360);L_=(xx,y[jj],Z[ii,jj]+r*.8);E_=(0,0,rs.uniform(0,6));S_=(r,r,r*rs.uniform(.9,1.5));inst(T[i%4],L_,E_,S_);inst(LV[i%4],L_,E_,S_)
def blades(c,R,n=26000,h=7.,seed=1,z=None):                               # real blades of grass round a point
    rs=np.random.RandomState(seed);a=rs.uniform(0,6.3,n);r=R*np.sqrt(rs.rand(n));p=np.stack([c[0]+r*np.cos(a),c[1]+r*np.sin(a),np.full(n,DK-8.5 if z is None else z)],-1);d=rs.normal(0,.35,(n,2));l=h*rs.uniform(.5,1.3,n);u=np.linspace(0,1,5)[None,:,None];P=p[:,None]+np.concatenate([d*l[:,None],l[:,None]],1)[:,None]*u+np.concatenate([d*l[:,None]*.8,-l[:,None]*.35],1)[:,None]*u**2;m=mat('blade',(.11,.19,.04),.55,Subsurface_Weight=.2,Subsurface_Scale=.3);return HH.curves('blades',P.astype(F),.16,.03,m)
def light(key=1.,sea=True,sunaz=23.5,sunh=8.,e=7.,view='sea'):
    W.SUN=(math.radians(sunh),math.radians(sunaz));W.sky();S=[W.sun(e),W.sun(.35)]
    if sea: o=W.sea(3);W.sunlink(o,S);S.append(o)
    return S
if __name__=='__main__':
    import cv2,sys,time;t0=time.time();s=scene(960,402,8);S=light();deck();rails();fl=Flowers();altar(fl);tower();runner();cr=Crowd();land();print('built',time.time()-t0);cr.pose(lambda g:(.62+.1*g['j'][0],.1*g['j'][1],.05*g['j'][2],0));lamp((-300,200,DK+500),(0,-600,DK+90),300,3.0e6,(1,.80,.60));I=[]
    for loc,to,l in(((40,-120,DK+165),(10,-700,DK+92),40),((-30,-250,DK+140),(-190,-560,DK+95),46)): cam(loc,to,l,3.,430);t0=time.time();shoot('x.png');print(time.time()-t0);I.append(cv2.imread('x.png'))
    cv2.imwrite('p.png',np.vstack(I))
