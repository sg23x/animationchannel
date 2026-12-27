"""the place: a wooden deck on a cliff over the sea, one hour before sunset. Everything is made of formulas"""
from look import *
from sdf import rot
DECK=-172.;SEA=-9000.;SUN=(math.radians(6.),math.radians(23.5))         # height, direction from straight behind him to the right
def nodes(m): return m.node_tree.nodes,m.node_tree.links.new
def sky():
    w=bpy.context.scene.world;N,L=w.node_tree.nodes,w.node_tree.links.new;bg=N['Background'];tc=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');L(tc.outputs['Generated'],sp.inputs[0])
    r=N.new('ShaderNodeValToRGB');e=r.color_ramp;e.interpolation='EASE';S=[(0,(.98,.46,.22)),(.035,(.88,.45,.30)),(.09,(.50,.37,.43)),(.18,(.22,.30,.50)),(1,(.07,.17,.42))];e.elements[0].position,e.elements[0].color=0,(*S[0][1],1);e.elements[1].position,e.elements[1].color=1,(*S[-1][1],1)
    for p,c in S[1:-1]: x=e.elements.new(p);x.color=(*c,1)
    L(sp.outputs[2],r.inputs[0])
    # clouds: noise seen in perspective on a ceiling
    di=N.new('ShaderNodeMath');di.operation='MAXIMUM';di.inputs[1].default_value=.03;L(sp.outputs[2],di.inputs[0]);a=[]
    for i in(0,1): q=N.new('ShaderNodeMath');q.operation='DIVIDE';L(sp.outputs[i],q.inputs[0]);ad=N.new('ShaderNodeMath');ad.operation='ADD';ad.inputs[1].default_value=.05;L(di.outputs[0],ad.inputs[0]);L(ad.outputs[0],q.inputs[1]);a.append(q.outputs[0])
    cb=N.new('ShaderNodeCombineXYZ');L(a[0],cb.inputs[0]);L(a[1],cb.inputs[1]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.5;n.inputs['Detail'].default_value=8;n.inputs['Roughness'].default_value=.58;n.inputs['Distortion'].default_value=.4;L(cb.outputs[0],n.inputs['Vector'])
    cr=N.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.46;cr.color_ramp.elements[1].position=.66;L(n.outputs[0],cr.inputs[0]);mx=N.new('ShaderNodeMix');mx.data_type='RGBA';fd=N.new('ShaderNodeMapRange');fd.interpolation_type='SMOOTHSTEP';fd.inputs[1].default_value=.012;fd.inputs[2].default_value=.075;fd.inputs[4].default_value=.8;L(sp.outputs[2],fd.inputs[0]);mf=N.new('ShaderNodeMath');mf.operation='MULTIPLY';L(fd.outputs[0],mf.inputs[0]);L(cr.outputs[0],mf.inputs[1]);L(mf.outputs[0],mx.inputs[0]);L(r.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(1.15,.52,.36,1)
    # glow round the sun
    d=N.new('ShaderNodeVectorMath');d.operation='DOT_PRODUCT';L(tc.outputs['Generated'],d.inputs[0]);d.inputs[1].default_value=sundir();p=N.new('ShaderNodeMath');p.operation='POWER';p.use_clamp=True;p.inputs[1].default_value=26;L(d.outputs['Value'],p.inputs[0]);g=N.new('ShaderNodeMix');g.data_type='RGBA';g.blend_type='ADD';L(p.outputs[0],g.inputs[0]);L(mx.outputs[2],g.inputs[6]);g.inputs[7].default_value=(2.6,1.15,.42,1);p2=N.new('ShaderNodeMath');p2.operation='POWER';p2.use_clamp=True;p2.inputs[1].default_value=2600;L(d.outputs['Value'],p2.inputs[0]);g2=N.new('ShaderNodeMix');g2.data_type='RGBA';g2.blend_type='ADD';L(p2.outputs[0],g2.inputs[0]);L(g.outputs[2],g2.inputs[6]);lp=N.new('ShaderNodeLightPath');cm=N.new('ShaderNodeMapRange');cm.inputs[3].default_value=.02;cm.inputs[4].default_value=1;L(lp.outputs['Is Camera Ray'],cm.inputs[0]);sc=N.new('ShaderNodeVectorMath');sc.operation='SCALE';sc.inputs[0].default_value=(60,34,14);L(cm.outputs[0],sc.inputs['Scale']);L(sc.outputs[0],g2.inputs[7]);g2.clamp_result=False;g2.clamp_factor=True;L(g2.outputs[2],bg.inputs[0]);bg.inputs[1].default_value=.55
def sunlink(sea,suns):                                                 # the sea gets its own, softer sun
    c=bpy.data.collections.new('water');c.objects.link(sea);d=bpy.data.collections.new('notwater');d.objects.link(sea);d.collection_objects[0].light_linking.link_state='EXCLUDE';suns[0].light_linking.receiver_collection=d;suns[1].light_linking.receiver_collection=c
def sundir(): h,a=SUN;return (math.sin(a)*math.cos(h),math.cos(a)*math.cos(h),math.sin(h))
def sun(e=8):
    l=bpy.data.lights.new('sun','SUN');l.energy=e;l.angle=.02;l.color=(1,.60,.30);o=bpy.data.objects.new('sun',l);bpy.context.scene.collection.objects.link(o);o.rotation_euler=(-mathutils.Vector(sundir())).to_track_quat('-Z','Y').to_euler();return o
W=[(np.random.RandomState(9).uniform(-.9,.9,40)[i],l) for i,l in enumerate(np.geomspace(260,5200,40))]
def sea(t=0.,o=None):
    n,m=420,520;y=np.geomspace(3000,3.2e6,m);a=np.linspace(-1,1,n);X=(a[:,None]*y[None]*.9);Y=np.broadcast_to(y[None],X.shape);Z=np.zeros_like(X);dx=np.gradient(y)[None]
    for i,(an,l) in enumerate(W):
        k=2*np.pi/l;c,s=math.sin(an),math.cos(an);w=math.sqrt(981*k);A=l*.0125*np.clip((l/dx-2.5)/3,0,1);ph=k*(X*c+Y*s)+w*t+i*1.7;Z=Z+A*(np.sin(ph)+.22*np.cos(2*ph))
    v=np.stack([X,Y,Z+SEA],-1).reshape(-1,3)
    if o: o.data.vertices.foreach_set('co',v.astype(np.float32).ravel());o.data.update();return o
    i,j=np.meshgrid(np.arange(n-1),np.arange(m-1),indexing='ij');q=np.stack([i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1],-1).reshape(-1,4)
    M=mat('sea',(.010,.050,.075),.30,Specular_IOR_Level=.6,IOR=1.33);N,L=nodes(M);tc=N.new('ShaderNodeTexCoord');no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=.0042;no.inputs['Detail'].default_value=9;no.inputs['Roughness'].default_value=.62;L(tc.outputs['Object'],no.inputs['Vector']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.8;b.inputs['Distance'].default_value=90;L(no.outputs[0],b.inputs['Height']);L(b.outputs[0],N['Principled BSDF'].inputs['Normal']);return add('sea',v,q,M)
def lathe(P,n=28):                                                    # a turned post from its outline (radius, height)
    P=np.array(P,float);k=len(P);u=np.linspace(0,k-1,k*6);import scipy.interpolate as si;R=np.interp(u,range(k),P[:,0]);Zz=np.interp(u,range(k),P[:,1]);a=np.linspace(0,2*np.pi,n,endpoint=False);v=np.stack([R[:,None]*np.cos(a),R[:,None]*np.sin(a),Zz[:,None]*np.ones(n)],-1).reshape(-1,3);i,j=np.meshgrid(np.arange(len(u)-1),np.arange(n),indexing='ij');return v,np.stack([i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j],-1).reshape(-1,4)
def box(c,s,m,bev=.6):
    x=bpy.data.meshes.new('box');import bmesh;b=bmesh.new();bmesh.ops.create_cube(b,size=1);[setattr(q,'co',mathutils.Vector((q.co.x*s[0],q.co.y*s[1],q.co.z*s[2]))) for q in b.verts];bmesh.ops.bevel(b,geom=list(b.edges),offset=bev,segments=2,affect='EDGES',profile=.6);b.to_mesh(x);b.free();o=bpy.data.objects.new('box',x);bpy.context.scene.collection.objects.link(o);o.location=c;x.materials.append(m);return o
def wood(name,a,b,rough=.6,scale=(.05,.9,.9),gain=.5,axis='y'):
    m=mat(name,a,rough);N,L=nodes(m);tc=N.new('ShaderNodeTexCoord');oi=N.new('ShaderNodeObjectInfo');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=scale;ad=N.new('ShaderNodeVectorMath');ad.operation='ADD';L(tc.outputs['Object'],ad.inputs[0]);mu=N.new('ShaderNodeVectorMath');mu.operation='SCALE';mu.inputs['Scale'].default_value=1;cx=N.new('ShaderNodeCombineXYZ');k=N.new('ShaderNodeMath');k.operation='MULTIPLY';k.inputs[1].default_value=900;L(oi.outputs['Random'],k.inputs[0]);[L(k.outputs[0],cx.inputs[i]) for i in range(3)];L(cx.outputs[0],ad.inputs[1]);L(ad.outputs[0],mp.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1;n.inputs['Detail'].default_value=6;n.inputs['Distortion'].default_value=.6;L(mp.outputs[0],n.inputs['Vector']);r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.32;r.color_ramp.elements[0].color=(*b,1);r.color_ramp.elements[1].position=.66;r.color_ramp.elements[1].color=(*a,1);L(n.outputs[0],r.inputs[0])
    h=N.new('ShaderNodeHueSaturation');vv=N.new('ShaderNodeMapRange');vv.inputs[3].default_value=.72;vv.inputs[4].default_value=1.2;L(oi.outputs['Random'],vv.inputs[0]);L(vv.outputs[0],h.inputs['Value']);L(r.outputs[0],h.inputs['Color']);L(h.outputs[0],N['Principled BSDF'].inputs['Base Color']);u=N.new('ShaderNodeBump');u.inputs['Strength'].default_value=gain;u.inputs['Distance'].default_value=.25;L(n.outputs[0],u.inputs['Height']);L(u.outputs[0],N['Principled BSDF'].inputs['Normal']);return m
def railing(y=62,x0=-420,x1=420):
    p=mat('paint',(.80,.77,.71),.42);v,f=lathe([(3.4,0),(3.4,14),(2.2,15),(3.0,18),(2.0,21),(2.4,34),(3.5,46),(2.4,60),(1.9,68),(3.0,71),(2.2,74),(3.2,76),(3.2,90)]);me=add('post',v,f,p);me.location=(x0,y,DECK+5)
    for x in np.arange(x0+17,x1,17): o=bpy.data.objects.new('post',me.data);bpy.context.scene.collection.objects.link(o);o.location=(x,y,DECK+5)
    box((0,y,DECK+98),(x1-x0,11,5.5),p,1.6);box((0,y,DECK+5),(x1-x0,8,4.5),p,1)
    for x in(-250,-80,250): box((x,y,DECK+55),(13,13,112),p,1.2);box((x,y,DECK+113),(17,17,4),p,1.2)
def deck(y0=-420,y1=72,x0=-330,x1=330):
    m=wood('deck',(.30,.17,.095),(.13,.07,.04),.42,(.35,.022,.35),.35)
    for i,x in enumerate(np.arange(x0,x1,13.6)): box((x,(y0+y1)/2,DECK-1.6),(13.1,y1-y0,3.2),m,.45)
