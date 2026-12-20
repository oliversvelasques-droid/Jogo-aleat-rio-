import bpy,os,sys
A=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'assets')
def dump(tag):
    print('=====',tag)
    for o in bpy.data.objects:
        d=o.dimensions
        extra=''
        if o.type=='MESH':
            extra='tris~%d mats=%s'%(sum(len(p.vertices)-2 for p in o.data.polygons),[m.name for m in o.data.materials if m])
        if o.type=='ARMATURE':
            extra='bones=%d'%len(o.data.bones)
        print(' ',o.type,o.name,'dim=(%.2f,%.2f,%.2f)'%(d.x,d.y,d.z),'loc=(%.2f,%.2f,%.2f)'%tuple(o.location),extra)
    print('  actions:',[(a.name,tuple(int(x) for x in a.frame_range)) for a in bpy.data.actions])
    print('  images:',[i.name for i in bpy.data.images])
for n in ['Sword','Sword_Big','Dagger','Spear','Sword_2','Hammer_Double','Dagger_2','Trex']:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.wm.open_mainfile(filepath=os.path.join(A,n+'.blend'));dump(n)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.wm.obj_import(filepath=os.path.join(A,'Trex.obj'));dump('Trex.obj')
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=os.path.join(A,'Velociraptor.fbx'));dump('Velociraptor.fbx')
img=bpy.data.images.load(os.path.join(A,'Atlas_Pirate.png'));print('ATLAS',img.size[:])
