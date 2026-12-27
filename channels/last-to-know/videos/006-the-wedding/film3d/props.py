"""lace, sleeves, the shoe and the hem of the dress"""
from look import *;from sdf import *;import sdf as SD
from body import noise
from scipy.ndimage import gaussian_filter
sm=lambda x:(lambda x:x*x*(3-2*x))(np.clip(x,0,1))
def lace(name='lace',scale=1.,solid=0.,col=(.86,.83,.77)):            # a net with flowers, made in the shader from the pattern coordinates (attribute "pat")
    m=mat(name,col,.7,Sheen_Weight=.3,Subsurface_Weight=.05);N,L=m.node_tree.nodes,m.node_tree.links.new;a=N.new('ShaderNodeAttribute');a.attribute_name='pat';mp=N.new('ShaderNodeVectorMath');mp.operation='SCALE';mp.inputs['Scale'].default_value=scale;L(a.outputs['Vector'],mp.inputs[0])
    M=lambda op,x,y=None,z=None:(lambda n:([L(v,n.inputs[i]) if hasattr(v,'node') else setattr(n.inputs[i],'default_value',v) for i,v in enumerate((x,y,z)) if v is not None],n.outputs[0])[1])((lambda n:(setattr(n,'operation',op),n)[1])(N.new('ShaderNodeMath')))
    sp=N.new('ShaderNodeSeparateXYZ');L(mp.outputs[0],sp.inputs[0]);x,y=sp.outputs[0],sp.outputs[1]
    net=M('MULTIPLY',M('ABSOLUTE',M('SINE',M('MULTIPLY',M('ADD',x,y),9.))),M('ABSOLUTE',M('SINE',M('MULTIPLY',M('SUBTRACT',x,y),9.))));thr=M('LESS_THAN',net,.34)
    row=M('FLOOR',y);xx=M('ADD',x,M('MULTIPLY',M('MODULO',M('ABSOLUTE',row),2.),.5));fx=M('SUBTRACT',M('FRACT',xx),.5);fy=M('SUBTRACT',M('FRACT',y),.5);rr=M('SQRT',M('ADD',M('MULTIPLY',fx,fx),M('MULTIPLY',fy,fy)));an=M('ARCTAN2',fy,fx);pet=M('ADD',.25,M('MULTIPLY',M('ABSOLUTE',M('COSINE',M('MULTIPLY',an,2.5))),.17));fl=M('LESS_THAN',rr,pet);ring=M('GREATER_THAN',M('ABSOLUTE',M('SUBTRACT',rr,.13)),.022);ve=M('GREATER_THAN',M('ABSOLUTE',M('SINE',M('MULTIPLY',an,2.5))),.10);fl=M('MULTIPLY',fl,M('MULTIPLY',ring,M('MAXIMUM',ve,M('LESS_THAN',rr,.13))));al=M('MAXIMUM',thr,fl);al=M('MAXIMUM',al,M('GREATER_THAN',sp.outputs[2],solid)) if solid else al;L(al,N['Principled BSDF'].inputs['Alpha']);h=N.new('ShaderNodeBump');h.inputs['Strength'].default_value=.5;h.inputs['Distance'].default_value=.06;L(fl,h.inputs['Height']);L(h.outputs[0],N['Principled BSDF'].inputs['Normal']);return m
def tube(A,B,r0,r1,m,n=220,k=70,fold=.18,scal=0.,pat=None,seed=0,wave=1.):      # a sleeve from A (open end) to B
    A,B=np.array(A,float),np.array(B,float);u=B-A;l=np.linalg.norm(u);u/=l;p=np.cross(u,[0,0,1.]);p/=np.linalg.norm(p);q=np.cross(p,u);a=np.linspace(0,2*np.pi,n+1);t=np.linspace(0,1,k)[:,None];rs=np.random.RandomState(seed);R=r0+(r1-r0)*t+fold*(np.sin(t*l*1.6+2.2*np.sin(a+rs.rand()*6)+rs.rand()*6)*.6+np.sin(t*l*.8+1.7*np.cos(a*2+1))*.5)*sm(t*5)**.5;s=t*l-scal*np.abs(np.sin(a*9))*(1-t)**6;v=A+s[...,None]*u+R[...,None]*(np.cos(a)[None,:,None]*p+np.sin(a)[None,:,None]*q);v=v.reshape(-1,3);i,j=np.meshgrid(np.arange(k-1),np.arange(n),indexing='ij');w=n+1;f=np.stack([i*w+j,i*w+j+1,(i+1)*w+j+1,(i+1)*w+j],-1).reshape(-1,4);o=add('sleeve',v,f,m);z=o.modifiers.new('t','SOLIDIFY');z.thickness=.10
    c=np.stack([np.broadcast_to(a*r0/ (pat or 1),(k,w)),np.broadcast_to(t*l/(pat or 1),(k,w)),np.broadcast_to(t*l,(k,w))],-1).reshape(-1,3);at=o.data.attributes.new('pat','FLOAT_VECTOR','POINT');at.data.foreach_set('vector',c.astype(np.float32).ravel());return o
def shoe(h=.11):
    g=SD.G((-19.5,-4.2,-.6),(8.5,4.2,30),h);Y=SD.G.__new__(SD.G);Y.x,Y.y,Y.z=g.x,g.y*1.0,g.z
    e=lambda c,r,R=None:ell(g,c,r,R);ft=path(g,[(-13.6,0,30),(-13.7,0,16),(-13.4,0,11)],[3.6,2.75,3.0],1.);ft=U(ft,e((-14.4,0,8.9),(2.9,2.55,2.9)),1.5)
    for c,r,k in(((-9.2,0,8.4),(5.6,2.5,2.6),3),((-3.6,.1,5.3),(5.4,3.05,2.3),3),((1.0,.1,2.75),(4.2,3.35,1.75),2.2),((4.2,-.15,1.9),(3.3,2.75,1.15),1.6)): ft=U(ft,e(c,r,rot('y',{-9.2:.42,-3.6:.50,1.0:.30,4.2:.10}[c[0]])),k)
    ft=both(lambda s:e((-13.6,s*2.45,13.2),(1.0,.75,1.1)),g,ft,1.0);ft=S(ft,cap(g,(-16.4,2.4,12.8),(-16.0,2.2,19),.55),1.1);ft=S(ft,cap(g,(-16.4,-2.4,12.8),(-16.0,-2.2,19),.55),1.1)
    top=np.interp(np.broadcast_to(g.x,(g.n[0],1,1)),[-18,-15.5,-12,-7,-3,-.6,.2,9],[11.6,11.2,8.6,6.6,5.2,4.6,9,9])-.10*0
    out=ft-.24;sh=np.maximum(out,g.z-top);sh=np.maximum(sh,-(ft+.25));sh=U(sh,np.maximum(ft-.10,-(ft+.6))+0*g.x,0.0001) if 0 else sh
    bot=np.interp(np.broadcast_to(g.x,(g.n[0],1,1)),[-18,-15,-11,-6,-1.5,1.5,5,7.6],[6.3,6.3,5.7,3.1,.75,.35,.40,.75]);sole=np.maximum(np.maximum(out-.12,g.z-bot-.42),bot-g.z);sh=np.minimum(sh,sole);heel=path(g,[(-15.2,0,7.0),(-15.0,0,3.6),(-14.8,0,.3)],[2.0,.85,.58],.5);heel=np.maximum(np.maximum(heel,-g.z+.02),g.z-top);sh=U(sh,heel,.9);sh=np.maximum(sh,-g.z+.02)
    foot=np.maximum(ft,-(ft+1.5));O=[]
    for d in(sh,foot): v,f=mesh(g,gaussian_filter(np.broadcast_to(d,g.n).astype(np.float32),.8));O.append((relax(v,f,8),f))
    return O
def liftfoot(v,a,hold=(.8,0,.6)):                                      # up on the ball of the foot, the toes stay down
    w=sm((2.6-v[:,0])/4.2);c=np.cos(a*w);s=np.sin(a*w);x,z=v[:,0]-hold[0],v[:,2]-hold[2];o=v.copy();o[:,0]=hold[0]+x*c+z*s;o[:,2]=hold[2]-x*s+z*c;return o
def hem(t=0.,up=0.,n=900,k=130):                                       # the edge of the dress, folds and wind
    a=np.linspace(-np.pi,np.pi,n+1);u=np.linspace(0,1,k)[:,None];R0=16+17*(1-u)**1.3;fo=sum(A*np.sin(m*a+p+w*t+.9*np.sin(2*a+p)) for m,A,p,w in((7,1.7,.3,.9),(11,1.35,1.9,1.3),(17,.7,4.,1.7),(5,1.3,2.2,.7)))*(1-u*.72);x=(R0+fo)*np.cos(a)*1.0-6;y=(R0+fo)*np.sin(a)*.80+3;z=15.5+60*u+up*(1-u)*.7+1.1*np.sin(4*a+1.1*t)*(1-u)**3-.35*np.abs(np.sin(a*46))*(1-u)**20
    swing=(1-u)**2*(1.3*np.sin(t*1.7)+.7*np.sin(t*2.9+1));x=x+swing;v=np.stack([x,y,z],-1).reshape(-1,3);i,j=np.meshgrid(np.arange(k-1),np.arange(n),indexing='ij');w=n+1;f=np.stack([i*w+j,i*w+j+1,(i+1)*w+j+1,(i+1)*w+j],-1).reshape(-1,4);pat=np.stack([np.broadcast_to(a*34/1.5,(k,w)),np.broadcast_to(60*u/1.5,(k,w)),np.broadcast_to(60*u,(k,w))],-1).reshape(-1,3);return v,f,pat
