import bpy,sys,numpy as np,math,mathutils,warnings;warnings.filterwarnings('ignore');sys.path.insert(0,'.')
def scene(w=960,h=540,spp=12):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=spp;s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.max_bounces=5;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=2;s.cycles.transmission_bounces=4;s.cycles.caustics_reflective=s.cycles.caustics_refractive=False;s.render.resolution_x,s.render.resolution_y=w,h;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.render.use_persistent_data=True
    if sys.platform=='darwin':                                          # the owner's Mac: draw with its graphics chip
        c=bpy.context.preferences.addons['cycles'].preferences;c.compute_device_type='METAL';c.get_devices()
        for d in c.devices: d.use=d.type=='METAL'
        s.cycles.device='GPU';s.cycles.denoising_use_gpu=True
    wd=bpy.data.worlds.new('w');s.world=wd;wd.use_nodes=True;return s
def mat(n,col,rough=.5,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m
def add(n,v,fa,m,smooth=True):
    fa=np.asarray(fa)
    if fa.shape[1]==4:
        g=np.sort(fa,1)
        if (g[:,1:]==g[:,:-1]).any(): q=np.concatenate([fa[:,[0,1,2]],fa[:,[0,2,3]]]);fa=q[(q[:,0]!=q[:,1])&(q[:,1]!=q[:,2])&(q[:,0]!=q[:,2])]      # corners that fall together
    me=bpy.data.meshes.new(n);me.from_pydata([],[],[]) if 0 else None
    me.vertices.add(len(v));me.vertices.foreach_set('co',np.asarray(v,np.float32).ravel());fa=np.asarray(fa);k=fa.shape[1];me.loops.add(fa.size);me.loops.foreach_set('vertex_index',fa.ravel().astype(np.int32));me.polygons.add(len(fa));me.polygons.foreach_set('loop_start',np.arange(0,fa.size,k,dtype=np.int32))
    try: me.polygons.foreach_set('loop_total',np.full(len(fa),k,np.int32))
    except Exception: pass
    me.update(calc_edges=True);me.validate();o=bpy.data.objects.new(n,me);bpy.context.scene.collection.objects.link(o)
    if smooth: me.polygons.foreach_set('use_smooth',np.ones(len(fa),bool))
    if m: me.materials.append(m)
    a=me.attributes.new('rest','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',np.asarray(v,np.float32).ravel())
    return o
def lamp(loc,to,size,e,col=(1,1,1)):
    l=bpy.data.lights.new('l','AREA');l.size=size;l.energy=e;l.color=col;o=bpy.data.objects.new('l',l);bpy.context.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=(mathutils.Vector(to)-o.location).to_track_quat('-Z','Y').to_euler();return o
def cam(loc,to,lens=85,f=None,focus=None):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);bpy.context.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=(mathutils.Vector(to)-o.location).to_track_quat('-Z','Y').to_euler();c.lens=lens;c.clip_end=1e6;bpy.context.scene.camera=o
    if f: c.dof.use_dof=True;c.dof.aperture_fstop=f*.01;c.dof.focus_distance=focus or (mathutils.Vector(to)-o.location).length
    return o
def shoot(p): bpy.context.scene.render.filepath=p;bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    import cv2;I=[];H=np.load('head.npz')
    s=scene(560,640,10);s.world.node_tree.nodes['Background'].inputs[0].default_value=(.25,.3,.4,1);add('h',H['v'],H['f'],mat('clay',(.62,.42,.32),.55));lamp((-40,-60,40),(0,0,0),30,60000,(1,.9,.8));lamp((50,30,30),(0,0,0),20,50000,(1,.75,.5))
    for a in(0,.65,1.45): c=cam((math.sin(a)*95,-math.cos(a)*95,-3),(0,0,-3.5),95);shoot('./x.png');I.append(cv2.imread('./x.png'))
    cv2.imwrite('./v.png',np.hstack(I))
