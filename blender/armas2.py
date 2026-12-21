import bpy,os,math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'_lib.py')).read())
A=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'assets')
base=outbase()
# (arquivo, escala, posição do cabo como fração da altura)
LIST=[('Sword',.19,.17),('Sword_Big',.165,.15),('Dagger',.2,.2),('Spear',.17,.3),('Sword_2',.19,.16),('Hammer_Double',.19,.25),('Dagger_2',.17,.2)]
MAT=dict(Steel='steel',Gold='gold',LightWood='lwood',DarkWood='dwood',LightSteel='lsteel',DarkSteel='dsteel')
reset()
for n,c in dict(steel='b8c0cc',lsteel='e3e9f1',dsteel='6b7280',lwood='a9783c',dwood='5b3b22').items():
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*hx(c),1);b.inputs['Roughness'].default_value=.5;M[n]=m
objs=[]
for i,(n,sc,gp) in enumerate(LIST):
    with bpy.data.libraries.load(os.path.join(A,n+'.blend')) as (src,dst):dst.objects=list(src.objects)
    o=[x for x in dst.objects if x and x.type=='MESH'][0];bpy.context.collection.objects.link(o)
    # materiais próprios
    names=[s.material.name if s.material else '' for s in o.material_slots]
    o.data.materials.clear()
    for k in ('steel','gold','lwood','dwood','lsteel','dsteel'):o.data.materials.append(M[k])
    idx={nm:['steel','gold','lwood','dwood','lsteel','dsteel'].index(MAT[nm]) for nm in MAT}
    for p in o.data.polygons:
        p.material_index=idx.get(names[p.material_index],0) if p.material_index<len(names) else 0
    zs=[v.co.z for v in o.data.vertices];z0,z1=min(zs),max(zs)
    gz=z0+(z1-z0)*gp
    for v in o.data.vertices:v.co=(v.co.x*sc,v.co.y*sc,(v.co.z-gz)*sc)
    o.location=(0,0,0);o.rotation_euler=(0,0,0);o.scale=(1,1,1)
    o.name='w%d'%i;objs.append(o)
    bpy.context.view_layer.objects.active=o
    dm=o.modifiers.new('p','DECIMATE');dm.decimate_type='DISSOLVE';dm.angle_limit=.12
    bpy.ops.object.modifier_apply(modifier='p')
    for p in o.data.polygons:p.use_smooth=False
base_prev=base
export(base+'.glb')
# prévia lado a lado
for i,o in enumerate(objs):o.location=(i*.9-2.7,0,0)
preview(base,[('arm',(0,-7,.4),(0,0,.4),50)],bg=(.7,.8,.9,1),res=(1100,500))
print('ARMAS OK',len(objs))
