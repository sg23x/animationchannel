"""hands close: the three squeezes"""
import numpy as np,math;from look import *;import world as W,hand as HD,props as PR,bits as B
from play import spring
from sdf import *
F=np.float32
def sk(n,c): return bpy.data.materials.get(n) or mat(n,c,.45,Subsurface_Weight=.2,Subsurface_Scale=.6)
CA={}
def pair(q,o,who):
    """q her/his closing, o how far the upper hand has let go"""
    k=(round(q*30),round(o*16),who)
    if k in CA: return CA[k]
    q,o=k[0]/30,k[1]/16;a,b=HD.clasp(q,0.)
    if o>0: b=HD.Hand(b.O+np.array([0,2.2,1.6])*o,b.M,[(max(.12-.05*o,0),1.02-.62*o,.62-.36*o),(.10,1.08-.64*o,.66-.38*o),(.12,1.10-.62*o,.66-.36*o),(.20,1.02-.5*o,.6-.3*o)],(.42,.80,.12,.18),1.05,1.04,.045+.05*o,True)
    if who=='swap':
        a=HD.Hand(a.O,a.M,[(.16,.30,.20),(.20,.36,.22),(.24,.42,.24),(.30,.46,.26)],(.95,.16,.16,.2),1.02,1.03,.028,True);b=HD.Hand(b.O+np.array([0,-.9,-.25]),b.M,[(.12+.05*q,1.10+.18*q,.70+.18*q),(.10+.05*q,1.16+.18*q,.74+.18*q),(.12+.05*q,1.18+.18*q,.74+.18*q),(.20+.05*q,1.10+.2*q,.68+.18*q)],(.42+.05*q,.80-.05*q,.12+.1*q,.18+.2*q),.90,.90,.045-.03*q,False)
    CA[k]=(a.build(.115),b.build(.115));return CA[k]
class Squeeze:
    def __init__(s,at=(0,-30,-74),times=(.75,1.42,2.09),sleeve='suit',who='',pull=None,yaw=0.):
        s.at=np.array(at,float);s.who=who;s.pull=pull;s.yaw=yaw;her,him=sk('hs_her',(.66,.40,.29)),sk('hs_him',(.54,.31,.205));n1=bpy.data.materials.get('nail') or mat('nail',(.70,.40,.34),.16,Coat_Weight=.7);n2=mat('nail2',(.62,.38,.30),.35);s.m=[her,him];s.n=[n1,n2]
        if who=='swap': s.m=[him,her];s.n=[n2,n1]
        L=PR.lace('lace',1.,3.2);W1=mat('cuff',(.80,.78,.74),.7,Sheen_Weight=.2);T_=mat('dirty',(.62,.57,.49),.85,Sheen_Weight=.3);h,i=HD.clasp(0);s.st=[];P,Q=h.P,i.P
        if who!='swap': s.st.append((0,PR.tube(P((-2.2,0,.0)),P((-15,0,.3)),2.55,3.3,L,scal=.55,pat=1.55,fold=.10)))
        else: s.st+=[(0,PR.tube(P((-5.5,0,.2)),P((-20,0,.5)),3.5,4.8,T_,fold=.45,seed=7)),(1,PR.tube(Q((-2.4,0,.0)),Q((-20,0,1.)),2.6,3.9,L,scal=.55,pat=1.55,fold=.10))]
        if sleeve=='suit': from body import weave;s.st+=[(1,PR.tube(Q((-1.9,0,.0)),Q((-9,0,.1)),2.50,2.95,W1,fold=.05)),(1,PR.tube(Q((-3.3,0,.0)),Q((-22,0,1.)),2.95,5.0,weave(mat('wool',(.022,.034,.075),.82,Sheen_Weight=.55),12,.35),fold=.28,seed=4))]
        if sleeve=='torn': s.st+=[(1,PR.tube(Q((-5.5,0,.0)),Q((-24,0,1.)),3.3,5.2,T_,fold=.45,seed=4))]
        s.T=np.arange(0,7,1/240);q=np.zeros(len(s.T))
        for a in times: q[(s.T>=a)&(s.T<a+.29)]=1.75
        s.q=spring(q[:,None],[0.],4.2,.62,1/240)[:,0];s.o=[];s.k=None
        for k,o in s.st: o.rotation_euler=(0,0,yaw)
    def pose(s,t):
        q=float(np.interp(t,s.T,s.q));l=.10*math.sin(t*1.5);e=sm=lambda x:max(0,min(1,x))**2*(3-2*max(0,min(1,x)));o=e((t-s.pull)/.22) if s.pull else 0.;g=e((t-s.pull-.10)/.55) if s.pull else 0.;k=(round(q*30),round(o*16))
        if k!=s.k:
            for x in s.o: d=x.data;bpy.data.objects.remove(x);bpy.data.meshes.remove(d)
            s.o=[];s.k=k
            for j,(A,B_) in enumerate(pair(q,o,s.who)): s.o+=[add('hand',*A,s.m[j]),add('nail',*B_,s.n[j])]
            for x in s.o: x.rotation_euler=(0,0,s.yaw)
        c,z=math.cos(s.yaw),math.sin(s.yaw);dv=np.array([c,z,0])*(-26*g)+np.array([0,0,-3*g])
        for j,x in enumerate(s.o): x.location=tuple(s.at+[0,0,l]+(dv if j<2 else [0,0,.6*o]))
        for j,x in s.st: x.location=tuple(s.at+[0,0,l-(.16 if j==0 else .42)*q]+(dv if j==0 else [0,0,.6*o]))
