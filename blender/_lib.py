import bpy, math, sys
from mathutils import Vector
def hx(h):
    h=h.lstrip('#');return tuple((int(h[i:i+2],16)/255)**2.2 for i in(0,2,4))
COLORS=dict(wood='7a4a24',dark='3b2412',deck='b9884f',gold='f2b632',sail='f3e6c4',red='c8283a',iron='2b2f38',rope='b59a63',glass='7fd0ff',blue='1e5a9c',skin='c98e65',cloth='1f9e8f',hair='2a1b12',hat='222831',white='f4f4f4',eye='111111',metal='dfe6ef',leather='5b3b22')
M={}
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);M.clear()
    for k,v in COLORS.items():
        m=bpy.data.materials.new(k);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
        b.inputs['Base Color'].default_value=(*hx(v),1);b.inputs['Roughness'].default_value=.8;M[k]=m
def finish(o,m,smooth=True):
    o.data.materials.append(M[m])
    if smooth:
        for p in o.data.polygons:p.use_smooth=True
    return o
def box(n,loc,sc,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(location=loc,rotation=rot);o=bpy.context.object;o.name=n;o.scale=sc
    bpy.ops.object.transform_apply(scale=True);return finish(o,m,False)
def cyl(n,loc,r,h,m,rot=(0,0,0),v=10):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=h,location=loc,rotation=rot);o=bpy.context.object;o.name=n;return finish(o,m)
def sph(n,loc,sc,m,seg=12,rings=8):
    bpy.ops.mesh.primitive_uv_sphere_add(location=loc,segments=seg,ring_count=rings);o=bpy.context.object;o.name=n;o.scale=sc;bpy.ops.object.transform_apply(scale=True);return finish(o,m)
def mesh(n,verts,faces,m,smooth=False):
    me=bpy.data.meshes.new(n);me.from_pydata(verts,[],faces);me.update();o=bpy.data.objects.new(n,me);bpy.context.collection.objects.link(o);return finish(o,m,smooth)
def bar(n,a,b,r,m,v=4):
    a=Vector(a);b=Vector(b);d=b-a
    bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=d.length,location=(a+b)/2)
    o=bpy.context.object;o.name=n;o.rotation_euler=d.to_track_quat('Z','Y').to_euler();return finish(o,m)
def export(path,small=False):
    bpy.ops.object.select_all(action='SELECT')
    if small:bpy.ops.export_scene.gltf(filepath=path,export_format='GLB',use_selection=False,export_normals=False,export_texcoords=False,export_cameras=False,export_lights=False)
    else:bpy.ops.export_scene.gltf(filepath=path,export_format='GLB',use_selection=False)
def preview(path,shots,bg=(.55,.78,1,1),water=None,res=(700,700)):
    sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=16;sc.cycles.device='CPU';sc.cycles.use_denoising=False
    sc.render.resolution_x,sc.render.resolution_y=res
    w=bpy.data.worlds.new('w');w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=bg;sc.world=w
    if water is not None:
        bpy.ops.mesh.primitive_plane_add(size=120,location=(0,0,water));bpy.context.object.data.materials.append(M['blue'])
    bpy.ops.object.light_add(type='SUN',location=(8,-6,12),rotation=(math.radians(50),0,math.radians(35)));bpy.context.object.data.energy=4
    for name,loc,tgt,lens in shots:
        bpy.ops.object.camera_add(location=loc);c=bpy.context.object
        c.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();c.data.lens=lens;sc.camera=c
        sc.render.filepath=path+'_'+name+'.png';bpy.ops.render.render(write_still=True)
def outbase():return sys.argv[sys.argv.index('--')+1]
