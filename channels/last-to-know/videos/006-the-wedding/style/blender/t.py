import bpy,time
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene;print(bpy.app.version_string,[e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items])
bpy.ops.mesh.primitive_monkey_add(location=(0,0,0));o=bpy.context.object;o.modifiers.new('s','SUBSURF').render_levels=3;bpy.ops.object.shade_smooth()
m=bpy.data.materials.new('k');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];print([i.name for i in b.inputs]);b.inputs['Base Color'].default_value=(.8,.45,.3,1);b.inputs['Subsurface Weight'].default_value=.3;o.data.materials.append(m)
bpy.ops.mesh.primitive_plane_add(size=20,location=(0,0,-1))
l=bpy.data.lights.new('a','AREA');l.energy=300;l.size=2;q=bpy.data.objects.new('a',l);s.collection.objects.link(q);q.location=(-3,-3,3);import mathutils;q.rotation_euler=(mathutils.Vector((0,0,0))-q.location).to_track_quat('-Z','Y').to_euler()
c=bpy.data.cameras.new('c');k=bpy.data.objects.new('c',c);s.collection.objects.link(k);k.location=(0,-6,0);k.rotation_euler=(1.5708,0,0);s.camera=k
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.3,.4,.6,1)
s.render.resolution_x,s.render.resolution_y=1280,536;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=16;s.cycles.use_denoising=True
try: s.cycles.denoiser='OPENIMAGEDENOISE'
except Exception as e: print(e)
s.render.filepath='/tmp/b3/t.png'
for n in(16,32):
    s.cycles.samples=n;t=time.time();bpy.ops.render.render(write_still=True);print(n,'samples',round(time.time()-t,1),'s')
