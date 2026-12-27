"""hands from bones: every joint has an angle, the skin is poured over the bones for every picture"""
from sdf import *
def R3(ax,a): ax=np.array(ax,float);ax/=np.linalg.norm(ax);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
class Hand:
    """frame M: column 0 to the fingers, 1 to the thumb, 2 out of the back of the hand. flex: per finger (index..little) three bends. thumb: (opposition, spread, bend, bend)"""
    def __init__(s,O,M,flex,thumb,size=1.,slim=1.,spread=.05,man=True):
        s.O,s.M,s.z,s.sl,s.man=np.array(O,float),np.array(M,float),size,slim,man;P=lambda p:s.O+s.M@(np.array(p,float)*size);s.F=[];s.P=P
        L=[(4.5,2.7,2.1),(5.0,3.1,2.2),(4.6,2.9,2.2),(3.5,2.1,1.9)];B=[(9.3,3.05,-.1),(9.6,1.0,.12),(9.15,-1.0,.02),(8.4,-2.75,-.25)];s.B=[P(b) for b in B]
        for i in range(4):
            sp=(1.5-i)*spread;d=R3((0,0,1),sp)@np.array([1.,0,0]);ax=np.cross([0,0,1],d);p=np.array(B[i]);J=[p];Dn=[];a=0
            for l,fx in zip(L[i],flex[i]): a+=fx;u=R3(ax,a)@d;Dn.append(R3(ax,a)@np.array([0,0,1.]));p=p+u*l;J.append(p)
            s.F.append(([P(j) for j in J],[s.M@n for n in Dn],[.98,.86,.78,.64] if i<3 else [.84,.74,.67,.55]))
        op,sd,b1,b2=thumb;d=np.array([math_c(sd),np.sin(sd),0]);d=R3((1,0,0),-op)@d;ax=np.cross(d,R3((1,0,0),-op)@np.array([0,0,1.]));ax/=np.linalg.norm(ax);ax=R3(d,-.5)@ax;p=np.array([2.0,2.3,-.7]);J=[p];u=d;p=p+u*4.6;J.append(p);nn=np.cross(ax,u);Dn=[nn]
        for l,b in((3.3,b1),(2.7,b2)): u=R3(ax,b)@u;p=p+u*l;J.append(p);Dn.append(np.cross(ax,u))
        s.T=([P(j) for j in J],[s.M@n for n in Dn],[1.35,1.08,.98,.80])
    def field(s,g):
        r=lambda x:x*s.z*s.sl;P=s.P;d=None;k=1.15*s.z
        for i,b in enumerate(s.B): w=P((0,1.25-i*.8,-.1));q=cap(g,w,b-s.M[:,2]*.18*s.z,r(1.45),r(1.02 if i<3 else .92));d=q if d is None else U(d,q,k)
        d=U(d,ell(g,P((4.8,-2.1,-1.0)),(3.9*s.z,1.35*s.z*s.sl,1.25*s.z),s.M),1.2);d=U(d,cap(g,P((-13,0,.2)),P((.3,.0,-.05)),r(2.75),r(1.95)),2.2)
        d=I(d,-(cap(g,P((3.5,.2,-3.4)),P((8,0,-3.2)),r(1.35))),.9)
        J,N,Ra=s.T;d=U(d,cap(g,J[0],J[1],r(Ra[0]),r(Ra[1])),1.5);t=None
        for a in(1,2): q=cap(g,J[a],J[a+1],r(Ra[a]),r(Ra[a+1]));t=q if t is None else U(t,q,.35)
        t=U(t,ell(g,J[2]+N[1]*.18,(r(1.02),)*3),.5);t=U(t,ell(g,J[3]-(J[3]-J[2])*.10-N[2]*.10,(r(.90),)*3),.5);d=U(d,t,.8);F=None
        for i,(J,N,Ra) in enumerate(s.F):
            q=None
            for a in range(3): c=cap(g,J[a],J[a+1],r(Ra[a]),r(Ra[a+1]));q=c if q is None else U(q,c,.28)
            for a in(1,2): q=U(q,ell(g,J[a]+(N[a-1]+N[a])*.08,(r(Ra[a]*.99),)*3),.7)
            for a in(0,1,2): u=(J[a+1]-J[a]);q=U(q,cap(g,J[a]+u*.28-N[a]*.13*s.z,J[a]+u*.66-N[a]*.13*s.z,r(Ra[a]*.90),r(Ra[a+1]*.93)),.8)                 # the soft side
            q=U(q,ell(g,J[0]+N[0]*.10*s.z,(r(1.10 if i<3 else .95),)*3),.7);d=U(d,q,.55 if i else .55)
        if s.man:
            for i,b in enumerate(s.B): d=U(d,cap(g,P((2.5,.9-i*.6,1.05)),b+s.M[:,2]*.75*s.z,.13,.20),.55)
        for J,N,Ra in s.F+[s.T]:                                       # skin folds over the joints
            for a in((1,2) if len(J)==4 and J is not s.T[0] else (2,)):
                u=(J[a+1]-J[a-1]);u/=np.linalg.norm(u);n=(N[a-1]+N[min(a,len(N)-1)]);n/=np.linalg.norm(n)
                for o in(-.26,0,.26): c=J[a]+u*o*s.z+n*r(Ra[a]*1.10);sd=np.cross(u,n);d=S(d,cap(g,c-sd*.42*s.z+n*.05,c+sd*.42*s.z+n*.05,.10*s.z),.26)
        nl=None
        for J,N,Ra in s.F+[s.T]:
            u=J[-1]-J[-2];l=np.linalg.norm(u);u=u/l;n=N[-1]-u*(N[-1]@u);n/=np.linalg.norm(n);sd=np.cross(n,u);M=np.stack([u,sd,n],1);ra=r(Ra[-1]);w=ra*(.80 if s.man else .74);ln=w*(1.15 if s.man else 1.55);c=J[-1]+u*ra*(-.42 if s.man else .02)+n*(ra*.88);bend=(((g.x-c[0])*sd[0]+(g.y-c[1])*sd[1]+(g.z-c[2])*sd[2])**2)*(.42/ra);X=G.__new__(G);X.x,X.y,X.z=g.x+n[0]*bend,g.y+n[1]*bend,g.z+n[2]*bend;q=ell(X,c,(ln,w,.125*s.z+.035),M);nl=q if nl is None else np.minimum(nl,q);d=S(d,ell(X,c+n*.02,(ln*.90,w*.90,.06*s.z+.03),M),.05)
        return d,nl
    def build(s,h=.13):
        A=np.array(sum([j for j,_,_ in s.F+[s.T]],[])+[s.P((-9,0,0))]);g=G(A.min(0)-2.4,A.max(0)+2.4,h);d,n=s.field(g);v,f=mesh(g,d);v2,f2=mesh(g,n);return (relax(v,f,2),f),(relax(v2,f2,2),f2)
math_c=np.cos
def clasp(q=0.,lift=0.):
    """his hand lies over hers and closes round it. q: 0 holding, 1 squeezing. All hands of the film stand on such angles"""
    a=-.06;u=np.array([np.cos(a),0,np.sin(a)]);v=np.array([0,-1.,0]);n=np.cross(v,u);n*=np.sign(n[2]);Mh=R3((1,0,0),.10)@np.stack([u,v,n],1)
    her=Hand((-9.6,.2,.2+lift-.16*q),Mh,[(.16+.05*q,.30+.10*q,.20+.05*q),(.20+.05*q,.36+.12*q,.22),(.24+.06*q,.42+.12*q,.24),(.30+.06*q,.46+.12*q,.26)],(.95,.16-.03*q,.16,.2+.1*q),.86,.88,.028-.02*q,False)
    u=np.array([-.10,-.985,-.10]);u/=np.linalg.norm(u);v=np.array([-1.,0,0]);v-=u*(u@v);v/=np.linalg.norm(v);n=np.cross(v,u);n*=np.sign(n[2]);Mi=np.stack([u,v,n],1)
    him=Hand((.6,11.2,4.1+lift-.42*q),Mi,[(.12+.05*q,1.02+.16*q,.62+.16*q),(.10+.05*q,1.08+.16*q,.66+.16*q),(.12+.05*q,1.10+.16*q,.66+.16*q),(.20+.05*q,1.02+.18*q,.6+.16*q)],(.42+.05*q,.80-.05*q,.12+.10*q,.18+.2*q),1.05,1.04,.045-.03*q,True);return her,him
if __name__=='__main__':
    import cv2,time;from look import *;s=scene(1000,560,10);s.world.node_tree.nodes['Background'].inputs[0].default_value=(.3,.33,.4,1);sk=mat('s',(.56,.325,.215),.45,Subsurface_Weight=.2,Subsurface_Scale=.6);s2=mat('s2',(.70,.44,.33),.42,Subsurface_Weight=.2,Subsurface_Scale=.6);nm=mat('n',(.72,.42,.36),.18,Coat_Weight=.6);t=time.time()
    for H,m in zip(clasp(0),(s2,sk)): A,B=H.build();add('h',*A,m);add('n',*B,nm)
    print(time.time()-t);lamp((-60,-60,60),(0,0,0),30,60000,(1,.88,.76));lamp((60,60,40),(0,0,0),16,80000,(1,.6,.3));I=[]
    for l in((-10,-70,34),(14,-48,55)): cam(l,(0,0,0),72);shoot('/tmp/b3/x.png');I.append(cv2.imread('/tmp/b3/x.png'))
    cv2.imwrite('/tmp/b3/h.png',np.hstack(I))
