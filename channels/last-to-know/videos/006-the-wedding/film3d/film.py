"""the film: python3 film.py SHOT[,SHOT] [first last step]   pictures go to OUT/sNN_FFF.png. Shots stand in shots_*.py"""
import sys,os,time,json,math,glob;sys.path.insert(0,'.')
import numpy as np;from look import *;import beach as BE;import world as W,set3 as S3,cast3 as K3,rig as RG,bride as BR,props as PR,runshot as RS,sdf as SD
from play import Act,spring
from hand import Hand
F=np.float32;DK=W.DECK;FPS=24;sm=RG.sm;HERE=os.path.dirname(os.path.abspath(__file__));TL={x['id']:x for x in json.load(open(HERE+'/timeline3d.json'))};TL[94]=dict(id=94,n=62,f0=0,say=0,dur=0,speaker='',text='');ENV=json.load(open(HERE+'/env.json')) if os.path.exists(HERE+'/env.json') else {}
SHOTS={}
def shot(i,**k): SHOTS.setdefault(i,[]).append(k)
# ---------- acting
CH=('head','gx','gy','bin','bout','frown','wide','squint','jaw','corner','smile','pucker','lift','breath','lean','pos')
Z=dict(head=(0,0,0),lean=(0,0,0),pos=(0,0,0))
def act(D,states,blinks=(),seed=1):
    """states: [(time, {channel: value})], a channel keeps its value until it is named again"""
    K={}
    for c in CH:
        L=[(t,s[c]) for t,s in states if c in s]
        if not L or L[0][0]>-1: L=[(-9,Z.get(c,0.))]+L
        K[c]=L
    return Act(D,K,blinks,seed)
V_={'a':(.55,.10,.0),'e':(.34,.35,.0),'i':(.26,.40,.0),'o':(.46,-.15,.55),'u':(.24,-.10,.75),'y':(.24,.30,0),'m':(.0,0,.1),'b':(.0,0,.1),'p':(.0,0,.1),'f':(.06,.1,0),'v':(.06,.1,0),'w':(.12,-.1,.8),'l':(.22,.1,0),'r':(.16,0,.35),'s':(.07,.25,0),'t':(.10,.15,0),'d':(.12,.12,0),'n':(.12,.1,0),'h':(.25,.05,0),'c':(.12,.1,0),'k':(.16,.1,0),'g':(.16,.1,0)}
class Lips:
    """the mouth follows the recording: how loud it is, and which letters are due"""
    def __init__(s,i,t0=None):
        x=TL[i];s.t0=(x['say']-x['f0']/24) if t0 is None else t0;e=np.array(ENV[str(i)]);s.n=len(e);T='' .join(c for c in x['text'].lower() if c in V_ or c==' ').strip();on=e>.09;cum=np.cumsum(on)/max(on.sum(),1);w=np.array([0.35 if c==' ' else 1.5 if c in 'aeiou' else .8 for c in T]);cw=np.cumsum(w)/w.sum();idx=np.minimum(np.searchsorted(cw,cum),len(T)-1);A=np.array([V_.get(c,(.0,0,0)) for c in T]);v=A[idx]*np.clip(e*1.5,0,1)[:,None]**.6*np.where(on,1,0)[:,None];g=np.exp(-(np.arange(-6,7)/2.6)**2);g/=g.sum();s.v=np.stack([np.convolve(v[:,k],g,'same') for k in range(3)],1);s.e=np.convolve(e,g,'same')
    def __call__(s,t):
        x=(t-s.t0)*100
        if x<0 or x>=s.n-1: return 0,0,0,0
        i=int(x);q=x-i;v=s.v[i]*(1-q)+s.v[i+1]*q;return (*v,s.e[i])
class Speak:
    """an Act that also speaks"""
    def __init__(s,a,lips=(),loud=1.): s.a,s.l,s.loud=a,lips,loud
    def at(s,t):
        k,lag=s.a.at(t)
        for L in s.l:
            j,c,p,e=L(t);k['jaw']=max(k['jaw']*(1-min(1,e*2)),0)+j*s.loud if e>0 else k['jaw'];k['corner']+=c*.8;k['pucker']+=p;k['lift']+=j*.4;h=k['head'];k['head']=np.array([h[0]-e*.035*np.sin(t*9+1),h[1]+e*.012*np.sin(t*7),h[2]+e*.02*np.sin(t*5.3)]);k['bin']+=e*.12*(1+np.sin(t*6))/2
        return k,lag
# ---------- hands
FX=dict(rest=[(.22,.35,.22),(.26,.40,.25),(.30,.44,.27),(.35,.46,.28)],flat=[(.03,.08,.05)]*4,grip=[(.95,1.15,.60),(.98,1.2,.62),(1.0,1.2,.62),(1.02,1.15,.6)],hold=[(.62,.62,.40),(.66,.66,.42),(.72,.70,.45),(.80,.72,.45)],fist=[(1.2,1.5,.9)]*4,phone=[(-.06,.10,.20),(-.03,.28,.66),(-.02,.32,.70),(.02,.38,.72)],thumb=[(1.25,1.5,.9),(1.28,1.5,.9),(1.3,1.5,.9),(1.32,1.45,.9)],grab=[(.75,1.15,.8),(.78,1.18,.82),(.8,1.2,.82),(.86,1.15,.8)],wrap=[(.60,1.0,.70),(.62,1.05,.72),(.66,1.05,.72),(.72,1.0,.7)],reach=[(.10,.22,.15),(.06,.18,.12),(.10,.22,.15),(.18,.28,.18)],hook=[(.35,1.25,.75),(.36,1.3,.78),(.38,1.3,.78),(.42,1.25,.75)])
TH=dict(rest=(.55,.45,.15,.2),flat=(.25,.75,.08,.1),grip=(1.1,.55,.35,.4),hold=(.85,.62,.10,.15),fist=(1.0,.35,.55,.6),phone=(.10,.20,.25,.35),thumb=(-.15,1.25,-.05,-.12),grab=(1.05,.62,.4,.4),wrap=(1.05,.62,.30,.30),reach=(.30,.70,.10,.12),hook=(.45,.50,.15,.2))
SKC=dict(her=(.66,.40,.29),him=(.54,.31,.205),old=(.62,.42,.33),maya=(.66,.40,.29),owen=(.60,.36,.27))
RH_=os.environ.get('RH','1')=='1'                                         # 28 December: 'right' gave a left hand, the thumb was on the wrong side
def frame(fwd,up,right):                                                 # col0 to the fingers, col1 to the thumb, col2 out of the back of the hand
    f=np.array(fwd,float);f/=np.linalg.norm(f);u=np.array(up,float);u-=f*(u@f);u/=np.linalg.norm(u);t=np.cross(u,f);return np.stack([f,-t if right!=RH_ else t,u],1)
_hc={}
def hand(who,pose,wrist,fwd,up,right,sleeve=None,h=.15,elbow=None,size=None,spread=.05):
    man=who in('him','old','owen');Hd=Hand((0,0,0),np.eye(3),FX[pose] if isinstance(pose,str) else pose[0],TH[pose] if isinstance(pose,str) else pose[1],size or (.86 if who in('her','maya') else 1.03 if who=='him' else .92),.88 if who in('her','maya') else 1.03 if who=='him' else .92,spread,man);k=(who,str(pose),size,spread,h)
    if k not in _hc: _hc[k]=Hd.build(h)
    (v,f),(nv,nf)=_hc[k];f=f if elbow is None else f[(v[f,0]>-3.2*(size or 1.)).any(1)];M=frame(fwd,up,right);sk=bpy.data.materials.get('hs_'+who) or mat('hs_'+who,SKC[who],.45,Subsurface_Weight=.2,Subsurface_Scale=.6);nm=bpy.data.materials.get('hn_'+who) or mat('hn_'+who,(.70,.40,.34) if not man else (.60,.38,.30),.2,Coat_Weight=.6)
    v2=v@M.T;n2=nv@M.T;fl=np.linalg.det(M)<0;o=[add('hand',v2,f[:,::-1] if fl else f,sk),add('nail',n2,nf[:,::-1] if fl else nf,nm)]
    if who=='old':                                                       # veins and spots
        N=sk.node_tree.nodes
        if len(N)<4: L=sk.node_tree.links.new;a=N.new('ShaderNodeAttribute');a.attribute_name='rest';n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.7;n.inputs['Detail'].default_value=4;L(a.outputs['Vector'],n.inputs['Vector']);r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.60;e[0].color=(*SKC['old'],1);e[1].position=.72;e[1].color=(.36,.20,.13,1);L(n.outputs[0],r.inputs[0]);L(r.outputs[0],N['Principled BSDF'].inputs['Base Color']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.5;b.inputs['Distance'].default_value=.12;L(n.outputs[0],b.inputs['Height']);L(b.outputs[0],N['Principled BSDF'].inputs['Normal'])
    if sleeve:
        e=np.array(elbow,float)-np.array(wrist,float) if elbow is not None else -np.array(fwd,float)/np.linalg.norm(fwd)*26;SL=dict(lace=('lace',(.6,3.0)),shirt=((.74,.71,.66),(1.9,5.0)),suit=((.022,.034,.075),(2.7,5.2)),owen=((.060,.058,.060),(2.7,5.2)),granny=((.36,.26,.44),(1.4,4.2)),bare=None);S=SL[sleeve];sc=(size or 1.)*(1. if man else .9)
        if sleeve!='bare':
            ln=np.linalg.norm(e);t=np.linspace(0,1,40);st=S[1][0]/ln;cl=e*(st+(1-st)*t)[:,None];r=(2.55+(4.9-2.55)*t**.8)*sc+(.18 if sleeve=='lace' else .55)
            if sleeve!='lace': r=r+.22*np.sin(t*34)*np.sin(t*np.pi)
            m=PR.lace('lace',1.) if S[0]=='lace' else mat('sl',S[0],.8,Sheen_Weight=.4);q=add('sleeve',BR.tube(cl,r),BR.tubefaces(40),m);q.modifiers.new('t','SOLIDIFY').thickness=.12;o.append(q)
            if S[0]=='lace': i,j=np.meshgrid(np.arange(40),np.arange(26),indexing='ij');RS.pat(q,np.stack([j*6.283/26*3./1.4,i*ln/40/1.4,i],-1).reshape(-1,3))
            if sleeve in('suit','owen'): o.append(add('cuff',BR.tube(e*(np.linspace(1.5/ln,5/ln,12))[:,None],np.full(12,2.95*sc)),BR.tubefaces(12),mat('cuffm',(.80,.78,.74),.7)))
        t=np.linspace(0,1,40);o.append(add('fore',BR.tube(e*(.02+.98*t)[:,None],(2.2+(4.2-2.2)*t**.8)*sc*(.92 if not man else 1.)),BR.tubefaces(40),sk))
    for q in o: q.location=tuple(wrist)
    return Group(o,wrist)
class Group:
    def __init__(s,o,p): s.o,s.p=o,np.array(p,float)
    def move(s,d=(0,0,0),rot=None):
        for q in s.o: q.location=tuple(s.p+np.array(d));q.rotation_euler=rot or (0,0,0)
    def hide(s,h=True):
        for q in s.o: q.hide_render=h
# ---------- the bride in any place, standing, with the cloth of stand.py
class Standing(RS.Bride):
    def __init__(s,at=(0,-70,0),hands=None,cloth='cloth_s.npz',off=(0,0,80.)):
        Q=dict(np.load(HERE+'/'+cloth));Q.update({k:Q[k].astype(F)*.005+np.array(off,F) for k in('dress','veil')});import stand;RS.Q=Q;RS.V=0.;RS.frames=stand.frames;s.h=hands or stand.hands;RS.hands=lambda t,D:s.h(t,D);s.at=at;super().__init__()
    def pose(s,x):
        n=len(RS.Q['ts'])-2;x=n-abs(n-(x%(2*n)));super().pose(x);c,q=np.cos(s.at[2]),np.sin(s.at[2]);R=F([[c,q,0],[-q,c,0],[0,0,1]])
        for k,o in s.o.items():
            a=o.data;ca=hasattr(a,'curves');m=len(a.points) if ca else len(a.vertices);p=np.empty(m*3,F);(a.attributes['position'].data.foreach_get('vector',p) if ca else a.vertices.foreach_get('co',p));p=p.reshape(-1,3)@R+F([s.at[0],s.at[1],0]);(a.attributes['position'].data.foreach_set('vector',p.ravel()) if ca else a.vertices.foreach_set('co',p.ravel()));v=a.attributes['velocity'];w=np.empty(m*3,F);v.data.foreach_get('vector',w);v.data.foreach_set('vector',(w.reshape(-1,3)@R).ravel())
            if ca: o.update_tag();a.update_tag()
            else: a.update()
HD=dict(crossed=lambda t,D:[D['hip']+np.array([9.,20.,24.]),D['hip']+np.array([-9.,22.,20.])],bouquet=lambda t,D:[D['hip']+np.array([-4.,24.,14.]),D['hip']+np.array([4.,25.,12.])],ear=lambda t,D:[D['hip']+np.array([-20.,12.,2.]),D['H'][0]+np.array([14.0,1.,-4.])],take=lambda t,D:[D['hip']+np.array([-23.+7*sm((t%6-2.2)/.6),12.,-3.-3*sm((t%6-2.6)/.8)]),D['hip']+np.array([23.-7*sm((t%6-2.3)/.6),12.,-3.-3*sm((t%6-2.7)/.8)])],held=lambda t,D:[D['hip']+np.array([-11.,34.,16.]),D['hip']+np.array([11.,34.,16.])],dress=lambda t,D:[D['hip']+np.array([-23.,12.,-3.]),D['hip']+np.array([23.,12.,-3.])])
# ---------- the camera
def look_at(c,l,t): c.location=l;c.rotation_euler=(mathutils.Vector(t)-c.location).to_track_quat('-Z','Y').to_euler()
def camera(cs,D):
    a,b=cs.get('a'),cs.get('b',cs.get('a'));l=cs.get('lens',50);k=cs.get('shake',1.)
    def f(t):
        q=t/max(D,.01);q=sm(q) if cs.get('ease') else q;m=lambda u,v:tuple(np.array(u)*(1-q)+np.array(v)*q);L,T=m(a[0],b[0]),m(a[1],b[1]);d=math.dist(L,T);j=k*d*.0030;sx,sy=j*math.sin(t*1.3+1)+.6*j*math.sin(t*2.9),.8*j*math.sin(t*1.1)+.5*j*math.sin(t*3.3+2);return (L[0]+sx,L[1],L[2]+sy),(T[0]+.5*sx,T[1],T[2]+.4*sy)
    return f
WORLD={}
def world(kind,**k):
    s=scene(*k['q']);s.render.use_motion_blur=True;s.render.motion_blur_shutter=.4;s.render.fps=FPS;R=dict(sc=s)
    if kind in('full','noguests','hole'):
        R['S']=S3.light(sunaz=k.get('az',23.5),sunh=k.get('sh',8.));S3.deck(hole=k.get('hole'));R.update(gapO=S3.rails(gap=k.get('gap') or not k.get('altar',True),center=k.get('altar',True)) or []);R['fl']=S3.Flowers();R.update(altar=S3.altar(R['fl'])) if k.get('altar',True) else 0;R['clock']=S3.tower(*k.get('clock',(4,50)));S3.runner(y1=k.get('ry',70.)) if k.get('runner',True) else 0;S3.land() if k.get('land',True) else 0
        if kind!='noguests': R['cr']=S3.Crowd(skip=k.get('skip',(S3.MAYA,S3.GRAN)),phones=k.get('phones',True),face=k.get('face'),standing=k.get('standing',False));R['cr'].pose(k.get('crowd',lambda g:(.05+.08*g['j'][0],.10*g['j'][1],.05*g['j'][2],0)))
        lamp((-320,260,DK+520),(0,-600,DK+90),300,k.get('fill',1.6e6),(1,.82,.62))
    elif kind=='sea': R['S']=S3.light(sunaz=k.get('az',23.5));S3.deck(y0=-420);S3.rails(y0=-420)
    return R
TV={44:[(1.,0,0),(1.28,0,9)],1:[(1.3,-105,8)],4:[(1.3,-105,8)],15:[(1.75,0,5)],32:[(1.75,0,5)],36:[(1.75,0,5)],41:[(1.,0,0),(1.75,0,5)],54:[(1.75,0,5)],31:[(1.45,0,4),(1.,0,0)],29:[(.60,-4,49)],34:[(.80,0,0)],5:[(1.2,0,0)],56:[(1.0,95,0)],57:[(1.35,0,4),(1.,0,0)],82:[(1.1,0,6),(1.3,-105,0)],91:[(1.3,-105,0)],53:[(1.35,2,6),(1.,0,0)],50:[(.82,0,0)],60:[(.72,0,-34)],45:[(1.42,0,3)],94:[(1.42,0,3)],65:[(1.42,0,3)],67:[(1.42,0,3)],20:[(1.42,0,3)],26:[(1.35,0,3)],93:[(1.42,0,3)],92:[(1.3,0,3)]}                                                                     # tall pictures (9:16): shot -> list per cut of (lens factor, target shift x, z)
def tall(cs,i,ci):
    """the same shot for a phone: the camera turns to what is sharp, and comes as close as the narrow picture needs"""
    k,dx,dz=(TV.get(i,[])+[(1.,0,0)]*9)[ci][:3]
    if not isinstance(cs,dict):
        def f(t): l,g=cs(t);return l,(g[0]+dx,g[1],g[2]+dz)
        f.lens=getattr(cs,'lens',38)*k;return f
    c=dict(cs);fp=c.get('focus');o=[]
    for n in 'ab':
        l,g=[np.array(q,float) for q in c.get(n,c['a'])];
        if fp is not None and not callable(fp): v=g-l;d=np.linalg.norm(v);u=v/d;w=np.array(fp,float)-l;p=l+u*(w@u);s_=(np.array(fp,float)-p);s_[2]*=.25;g=l+(p+s_*.8-l)*(d/max(w@u,1e-6))
        g=g+np.array([dx,0,dz]);c[n]=(tuple(l),tuple(g))
    c['lens']=c.get('lens',50)*k;return c
def film(ids,OUT,q,a=0,b=None,st=1,cuts=None):
    os.makedirs(OUT,exist_ok=True)
    for i in ids:
        N=TL[i]['n'];L=SHOTS[i];tot=sum(c.get('w',1.) for c in L);n0=0
        for ci,c in enumerate(L):
            n=c['n'] if 'n' in c else round(N*c.get('w',1.)/tot);n=N-n0 if ci==len(L)-1 else n;fr=[f for f in range(n0,n0+n) if f>=a and (b is None or f<b) and (f-a)%st==0 and not (st==1 and os.path.exists('%s/s%02d_%03d.png'%(OUT,i,f)))];f0=n0;n0+=n
            if c.get('skip') or not fr or (cuts is not None and ci not in cuts): continue
            bpy.context.scene.camera=None if bpy.context.scene else None;t0=time.time();w=dict(c.get('world',{}));kind=w.pop('kind','full');cs=c['cam'];l0,t0_=cs['a'] if isinstance(cs,dict) else cs(0.);qq=(q[0],q[1],max(int(q[2]*.72),3)) if kind=='full' and q[2]>8 else q;R=world(kind,q=qq,**w);R.update(D=n/FPS,t0=f0/FPS,id=i,n=n);up=c['go'](R) or (lambda t:None);cs=c['cam'];cs=tall(cs,i,ci) if q[1]>q[0] else cs;cm=camera(cs,n/FPS) if isinstance(cs,dict) else cs;l,t_=cm(0.);co=cam(l,t_,cs.get('lens',50) if isinstance(cs,dict) else getattr(cs,'lens',38),cs.get('f',2.8) if isinstance(cs,dict) else 2.8,10);s=R['sc']
            fo=cs.get('focus') if isinstance(cs,dict) else None
            for f in fr:
                t=(f-f0)/FPS;t1=time.time();up(t);s.frame_set(10);p='%s/s%02d_%03d.png'%(OUT,i,f)
                for d in(0,-1,1):
                    l,t_=cm(t+d/FPS);look_at(co,l,t_);er=co.rotation_euler.copy();er0=er.copy() if d==0 else er0;er.make_compatible(er0);co.rotation_euler=er;co.keyframe_insert('location',frame=10+d);co.keyframe_insert('rotation_euler',frame=10+d)
                l,t_=cm(t);fp=fo(t) if callable(fo) else fo;co.data.dof.focus_distance=math.dist(l,fp) if fp is not None else math.dist(l,t_);s.frame_set(10);shoot(os.path.abspath(p));print('s%02d'%i,f,round(time.time()-t1,1),flush=True)
def load():
    for f in sorted(glob.glob(HERE+'/shots_*.py')): exec(compile(open(f).read(),f,'exec'),globals())
if __name__=='__main__' and sys.argv[1] in('e','r'):                      # the two clips of before, tall: the floor breaks, the bride runs
    load();q=eval(os.environ['Q']);O=os.environ['OUT'];os.makedirs(O,exist_ok=True)
    if sys.argv[1]=='e': FS.film('e',0,34,1,O,q)
    else: RS.V,RS.frames,RS.hands,RS.Q=RSV,RSF,RSH,RSQ;RS.film(0,60,1,O,q)
elif __name__=='__main__':
    load();ids=[int(x) for x in sys.argv[1].split(',')] if sys.argv[1]!='all' else sorted(SHOTS);r=[int(x) for x in sys.argv[2:5]];q_=eval(os.environ.get('Q','(640,268,6)'));ne=json.load(open(HERE+'/need.json')) if q_[1]>q_[0] and os.path.exists(HERE+'/need.json') else {}
    if len(ids)==1 and str(ids[0]) in ne and not r: r=ne[str(ids[0])]+[1]
    film(ids,os.environ.get('OUT','o'),eval(os.environ.get('Q','(640,268,6)')),*(r if len(r)==3 else ()))
