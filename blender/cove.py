import bpy,os,sys,math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'_lib.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'_bake.py')).read())
A=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'assets')
base=outbase()
def pack(folder,names,tag,cols=8,gap=6):
    bpy.ops.wm.read_factory_settings(use_empty=True);MC={};info=[]
    for i,n in enumerate(names):
        before=set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=os.path.join(A,folder,n+'.glb'))
        new=[o for o in bpy.data.objects if o not in before]
        root=bpy.data.objects.new(tag+str(i),None);bpy.context.collection.objects.link(root)
        for o in new:
            if o.parent is None:o.parent=root
        meshes=[o for o in new if o.type=='MESH']
        for o in meshes:bakecolors(o,MC)
        mn=[1e9]*3;mx=[-1e9]*3
        for o in meshes:
            for v in o.bound_box:
                w=o.matrix_world@__import__('mathutils').Vector(v)
                for k in range(3):mn[k]=min(mn[k],w[k]);mx[k]=max(mx[k],w[k])
        tris=sum(len(p.vertices)-2 for o in meshes for p in o.data.polygons)
        print('PACK',tag,i,n,'dim=(%.2f,%.2f,%.2f)'%tuple(mx[k]-mn[k] for k in range(3)),'min=(%.2f,%.2f,%.2f)'%tuple(mn),'tris',tris,'mats',len(set(m.name for o in meshes for m in o.data.materials)))
        root.location=((i%cols)*gap,-(i//cols)*gap,0)
    export(base+'_'+tag+'.glb')
    return MC
names=sorted(f[:-4] for f in os.listdir(os.path.join(A,'cove')) if f.endswith('.glb'))
pack('cove',names,'c')
sw=sorted((f[:-4] for f in os.listdir(os.path.join(A,'swordtember')) if f.endswith('.glb')),key=lambda s:int(s.split('-')[0]))
pack('swordtember',sw,'s',cols=10,gap=3)
preview(base+'_sw',[('all',(14,-26,10),(14,-5,1),60)],bg=(.7,.8,.9,1),res=(1200,700))
