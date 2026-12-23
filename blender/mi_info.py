import bpy,os,sys
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=os.path.join(root,'mercadinho/assets/All/Models/All.fbx'))
for o in bpy.data.objects:
    if o.type!='MESH':
        print('MI',o.name,'type',o.type,'parent',o.parent.name if o.parent else '-');continue
    d=o.dimensions;t=sum(len(p.vertices)-2 for p in o.data.polygons)
    ims=[]
    for ms in o.material_slots:
        m=ms.material
        if m and m.use_nodes:
            for n in m.node_tree.nodes:
                if n.type=='TEX_IMAGE' and n.image:ims.append(os.path.basename(n.image.filepath or n.image.name))
    print('MI',o.name,'par',o.parent.name if o.parent else '-','dim %.2f %.2f %.2f'%tuple(d),'loc %.1f %.1f %.1f'%tuple(o.matrix_world.translation),'tris',t,'mats',[ms.material.name if ms.material else None for ms in o.material_slots],'img',ims)
