"""shot r: she runs away from us along the deck, towards the low sun"""
import sys,os,time;sys.path[:0]=['/tmp/b3','.'];from look import *;import world as W,bride as B,hair as HH,props as PR,cv2
from dress import frames,hands,V,T,FPS
import sdf as SD
F=np.float32;DK=W.DECK;HERE=os.path.dirname(os.path.abspath(__file__));Q=dict(np.load(HERE+'/cloth_q.npz'));Q.update({k:Q[k].astype(F)*.005+np.stack([Q['ts']*0,V*Q['ts'],Q['ts']*0+80],-1)[:,None].astype(F) for k in('dress','veil')});nu,nv,vu,vv=[int(x) for x in Q['n']];sm=B.sm
def gridf(a,b,wrap): i,j=np.meshgrid(np.arange(b-1),np.arange(a if wrap else a-1),indexing='ij');k=(j+1)%a;return np.stack([i*a+j,i*a+k,(i+1)*a+k,(i+1)*a+j],-1).reshape(-1,4)
from scipy.ndimage import map_coordinates,spline_filter
def fine(p,a,b,wrap):                                                     # twice as many threads, smooth in between
    p=p.reshape(b,a,3);uu=np.arange(2*a if wrap else 2*a-1)/2;ww=np.arange(2*b-1)/2;q=np.concatenate([p[:,-3:],p,p[:,:3]],1) if wrap else p;off=3 if wrap else 0
    return np.stack([map_coordinates(q[...,k],np.meshgrid(ww,uu+off,indexing='ij'),order=3,mode='nearest') for k in range(3)],-1).reshape(-1,3).astype(F)
def glow(m,k=.30,col=(.95,.80,.62)):                                      # thin cloth lets the sun through
    N=m.node_tree.nodes;L=m.node_tree.links.new;b=N['Principled BSDF'];o=N['Material Output'];tr=N.new('ShaderNodeBsdfTranslucent');tr.inputs[0].default_value=(*col,1);x=N.new('ShaderNodeMixShader');x.inputs[0].default_value=k;L(b.outputs[0],x.inputs[1]);L(tr.outputs[0],x.inputs[2]);L(x.outputs[0],o.inputs[0]);return m
def pat(o,p): a=o.data.attributes.new('pat','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',np.asarray(p,F).ravel())
class Bride:
    def __init__(s):
        s.o={};R=B.torso_parts();sk=mat('skin',(.66,.40,.29),.45,Subsurface_Weight=.2,Subsurface_Scale=.7);sat=mat('satin',(.80,.77,.72),.34,Sheen_Weight=.4,Coat_Weight=.12);L1=PR.lace('lace',1.);s.R={k:v[0].astype(F) for k,v in R.items()}
        for k,m in(('skin',sk),('bodice',sat),('lace',L1),('head',sk)): s.o[k]=add(k,*R[k],m)
        v=s.R['lace'];pat(s.o['lace'],np.stack([np.arctan2(v[:,1],v[:,0])*13/1.7,v[:,2]/1.7,v[:,2]],1))
        s.HP=B.hair_strands();s.o['hair']=HH.curves('hair',s.HP,.030,.012,HH.hair_mat(.42,.60,.28,.25))
        # skirt: satin with a wide lace edge. veil: thin net with a lace edge
        D=mat('skirt',(.93,.90,.85),.42,Sheen_Weight=.5,Subsurface_Weight=.12,Subsurface_Scale=1.);glow(D);s.o['dress']=add('dress',fine(Q['dress'][0],nu,nv,1),gridf(2*nu,2*nv-1,1)[:2*nu*(2*nv-2-24)],D)
        E=PR.lace('edge',1.);nu2,nv2=2*nu,2*nv-1;s.edge=np.arange(nu2*(nv2-31),nu2*nv2);s.o['edge']=add('edge',fine(Q['dress'][0],nu,nv,1)[s.edge],gridf(nu2,31,1),E);jj,ii=np.meshgrid(np.arange(nu2),np.arange(31));pat(s.o['edge'],np.stack([jj*58*6.283/nu2/3.0,ii*.61/3.0,ii],-1).reshape(-1,3))
        N=mat('net',(.90,.88,.86),.8,Alpha=.30,Sheen_Weight=.3);s.o['veil']=add('veil',fine(Q['veil'][0],vu,vv,0),gridf(2*vu-1,2*vv-1,0),N);a_,b_=2*vu-1,2*vv-1;ii,jj=np.meshgrid(np.arange(b_),np.arange(a_),indexing='ij');s.vb=np.arange(a_*(b_-16),a_*b_);s.o['vedge']=add('vedge',np.zeros((len(s.vb),3)),gridf(a_,16,0),E);pat(s.o['vedge'],np.stack([jj*100/a_/3.,ii*.6/3.,ii],-1).reshape(-1,3)[s.vb])
        s.S={}
        for sd in(-1,1):
            (v,f),(nvx,nf)=B.fist(sd);s.S[sd]=(v.astype(F),nvx.astype(F));s.o['h%d'%sd]=add('hand',v,f,sk);s.o['n%d'%sd]=add('nail',nvx,nf,mat('nail',(.72,.42,.36),.16,Coat_Weight=.7))
            fa=B.tubefaces(40);s.o['a%d'%sd]=add('arm',np.zeros((40*26,3)),fa,sk);s.o['s%d'%sd]=add('sleeve',np.zeros((40*26,3)),fa,L1);i,j=np.meshgrid(np.arange(40),np.arange(26),indexing='ij');pat(s.o['s%d'%sd],np.stack([j*6.283/26*3.6/1.5,i*1.35/1.5,i],-1).reshape(-1,3));s.o['l%d'%sd]=add('leg',np.zeros((40*26,3)),fa,sk)
        (a,fa),(b,fb)=PR.shoe();k=(b[:,2]<17)[fb].all(1);s.sh=(a.astype(F),b.astype(F))
        for sd in(-1,1): s.o['sh%d'%sd]=add('shoe',a,fa,sat);s.o['ft%d'%sd]=add('foot',b,fb[k],sk)
    def pts(s,t):
        D=frames(t);h,pm=D['P'];w,cm=D['C'];o,hm=D['H'];O={}
        for k in('skin','bodice','lace'):
            v=s.R[k];lo=sm((9-v[:,2:])/14);up=sm((v[:,2:]-31)/9);a=w+v@cm.T;b=h+(v+[0,0,13.])@pm.T;c=o+(v-[0,-1.5,38.])@hm.T;O[k]=a*(1-lo)*(1-up)+b*lo+c*up
        O['head']=o+s.R['head']@hm.T;p=s.HP.reshape(-1,3);O['hair']=o+p@hm.T;H=hands(t,D)
        for i,sd in enumerate((-1,1)):
            S=w+cm@np.array([sd*15.6,.2,25.6]);hd=H[i]+np.array([sd*2.,-3.0,5.0]);d=hd-S;l=min(np.linalg.norm(d),50.5);u=d/np.linalg.norm(d);U_,L_=26.5,24.5;x=(U_**2-L_**2+l*l)/(2*l);pv=np.array([sd*.55,-1.,-.1]);pv-=u*(pv@u);pv/=np.linalg.norm(pv);E=S+u*x+pv*np.sqrt(max(U_**2-x*x,0));wr=S+u*l
            cl=B.bend(S-(E-S)*.10,E,wr);r=np.interp(np.linspace(0,1,40),[0,.12,.45,.52,.68,1],[3.0,3.95,3.6,3.5,3.4,2.25]);O['a%d'%sd]=B.tube(cl,r);O['s%d'%sd]=B.tube(cl,r+.20)
            fx=(wr-E)/np.linalg.norm(wr-E);fz=np.array([sd*1.,-.35,.15]);fz-=fx*(fz@fx);fz/=np.linalg.norm(fz);fy=np.cross(fz,fx);M=np.stack([fx,fy,fz],1);v,n=s.S[sd]
            O['h%d'%sd]=wr+(v*[1,sd*1. if 0 else 1,1])@M.T;O['n%d'%sd]=wr+n@M.T
            hh,kn,an,b,pit,_=D['legs'][i];cl=B.bend(hh,kn,an+(kn-an)*.02);O['l%d'%sd]=B.tube(cl,np.interp(np.linspace(0,1,40),[0,.45,.55,.68,.95,1],[8.2,5.6,5.0,5.5,3.0,2.9]))
            flat=float(np.clip(1-(b[2]-1.2)/7,0,1)) if b[2]>-2.5 else 0.                      # on the floor the toes stay down
            for k,v in(('sh%d'%sd,s.sh[0]),('ft%d'%sd,s.sh[1])): X=v[:,0]-.8;Z=v[:,2];wv=sm((2.6-v[:,0])/4.2);an_=pit*(wv+(1-wv)*(1-flat));c,q=np.cos(an_),np.sin(an_);O[k]=np.stack([b[0]-v[:,1],b[1]+X*c+Z*q,b[2]-1.2-X*q+Z*c],1)
        return O
    def cl(s,x):                                                           # cloth between two pictures
        x=np.clip(x,0,len(Q['ts'])-1.001);i=int(x);q=x-i;f=lambda A:A[i]*(1-q)+A[i+1]*q;d=fine(f(Q['dress']),nu,nv,1);v=fine(f(Q['veil']),vu,vv,0);return dict(dress=d,edge=d[s.edge],veil=v,vedge=v[s.vb]-np.array([0,.25,0],F))
    def pose(s,x):
        t=Q['ts'][0]+x/FPS;e=.012;A=s.pts(t)|s.cl(x);P0=s.pts(t-e)|s.cl(x-e*FPS);P1=s.pts(t+e)|s.cl(x+e*FPS)
        for k,o in s.o.items():
            a=o.data;p=A[k].astype(F)
            if k=='edge': n=p-np.array([0,V*t-6,0],F);n[:,2]=0;n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-6;p=p+n*.35
            p[:,2]+=DK;q=a.attributes.get('velocity') or a.attributes.new('velocity','FLOAT_VECTOR','POINT');q.data.foreach_set('vector',((P1[k]-P0[k])/(2*e)).astype(F).ravel())
            if hasattr(a,'curves'): a.attributes['position'].data.foreach_set('vector',p.ravel());o.update_tag();a.update_tag()
            else: a.vertices.foreach_set('co',p.ravel());a.update()
def place():
    m=W.wood('deck',(.30,.17,.095),(.13,.07,.04),.42,(.022,.35,.35),.35);X=185
    for y in np.arange(-500,3300,14.2): W.box((0,y,DK-1.6),(2*X+30,13.6,3.2),m,.45)
    p=mat('paint',(.80,.77,.71),.42);v,f=W.lathe([(3.4,0),(3.4,14),(2.2,15),(3.0,18),(2.0,21),(2.4,34),(3.5,46),(2.4,60),(1.9,68),(3.0,71),(2.2,74),(3.2,76),(3.2,90)]);me=add('post',v,f,p);me.location=(X,0,DK+5)
    L=[(s*X,y) for s in(-1,1) for y in np.arange(-500,3290,19)]+[(x,3290) for x in np.arange(-X,X,19)]
    for x,y in L: o=bpy.data.objects.new('post',me.data);bpy.context.scene.collection.objects.link(o);o.location=(x,y,DK+5)
    for s in(-1,1): W.box((s*X,1400,DK+98),(11,3800,5.5),p,1.6);W.box((s*X,1400,DK+5),(8,3800,4.5),p,1)
    W.box((0,3290,DK+98),(2*X,11,5.5),p,1.6)
    rs=np.random.RandomState(4)
    for s in(-1,1):
        for y in np.arange(-430,3290,285): W.box((s*X,y,DK+56),(14,14,114),p,1.2);W.box((s*X,y,DK+114),(18,18,4),p,1.2)
    n=900;c=np.stack([rs.normal(0,75,n).clip(-170,170),rs.uniform(200,3000,n),np.full(n,DK+.35)],-1);a=rs.uniform(0,6.3,n);l=rs.uniform(1.6,2.7,n);vs=[];k=9
    for i in range(n): u=np.linspace(0,2*np.pi,k,endpoint=False);x=np.cos(u)*l[i];y=np.sin(u)*l[i]*.72;z=.12*(x*x+y*y)*rs.uniform(.3,1.6);ca,sa=np.cos(a[i]),np.sin(a[i]);vs.append(c[i]+np.stack([x*ca-y*sa,x*sa+y*ca,z],-1))
    fa=np.concatenate([np.array([[i*k,i*k+j,i*k+j+1] for j in range(1,k-1)]) for i in range(n)]);add('petals',np.concatenate(vs),fa,mat('petal',(.86,.70,.68),.6,Subsurface_Weight=.3,Subsurface_Scale=.5))
def cam_at(x):
    t=x/FPS;y=V*(Q['ts'][0]+t);T_=2*np.pi/T;b=1.0*math.sin(2*T_*t+.5);sw=1.5*math.sin(T_*t);return (-118+22*t+sw,y-455+9*t,DK+112+b),(8+.6*sw,y+30,DK+77+.5*b)
def film(a,b,st,OUT,q):
    W.SUN=(math.radians(8.5),math.radians(11));s=scene(*q);W.sky();S=[W.sun(7),W.sun(.35)];place();sea=W.sea(20);W.sunlink(sea,S);s.render.use_motion_blur=True;s.render.motion_blur_shutter=.32;s.render.fps=FPS;K=lamp((0,0,0),(0,1,0),140,520000,(1,.86,.74));N=Bride();c=cam((0,0,0),(0,1,0),37,2.8,470)
    for i in range(a,b,st):
        p='%s/r_%03d.png'%(OUT,i);t0=time.time()
        if os.path.exists(p) and st==1: continue
        N.pose(i);s.frame_set(10)
        for d in(-1,0,1):
            l,to=cam_at(i+d);c.location=l;c.rotation_euler=(mathutils.Vector(to)-c.location).to_track_quat('-Z','Y').to_euler();c.keyframe_insert('location',frame=10+d);c.keyframe_insert('rotation_euler',frame=10+d)
        l,to=cam_at(i);K.location=(l[0]-170,l[1]-60,DK+330);K.rotation_euler=(mathutils.Vector((to[0],to[1],DK+90))-K.location).to_track_quat('-Z','Y').to_euler();s.frame_set(10);shoot(os.path.abspath(p));print('r',i,round(time.time()-t0,1),flush=True)
if __name__=='__main__': film(*map(int,sys.argv[1:4]),sys.argv[4],eval(os.environ.get('Q','(960,402,8)')))
