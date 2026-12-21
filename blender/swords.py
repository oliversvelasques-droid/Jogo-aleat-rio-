import bpy,os,sys,math,mathutils
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'_lib.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'_bake.py')).read())
A=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'assets','swordtember_fbx')
base=outbase()
# virar: índices (0-based) que precisam girar 180 graus (ponta p/ baixo)
FLIP=set(int(x) for x in os.environ.get('SWFLIP','').split(',') if x)
names=sorted((f[:-4] for f in os.listdir(A) if f.endswith('.fbx')),key=lambda s:int(s.split('-')[0]))
bpy.ops.wm.read_factory_settings(use_empty=True);MC={};out=[]
V=mathutils.Vector
for i,n in enumerate(names):
    before=set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=os.path.join(A,n+'.fbx'))
    new=[o for o in bpy.data.objects if o not in before]
    meshes=[o for o in new if o.type=='MESH']
    for o in meshes:bakecolors(o,MC)
    others=[o.name for o in new if o.type!='MESH']
    bpy.ops.object.select_all(action='DESELECT')
    for o in meshes:o.select_set(True)
    bpy.context.view_layer.objects.active=meshes[0]
    bpy.ops.object.make_single_user(object=True,obdata=True,material=False,animation=False)
    bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM')
    bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    if len(meshes)>1:bpy.ops.object.join()
    o=bpy.context.view_layer.objects.active
    for nm in others:
        if nm in bpy.data.objects:bpy.data.objects.remove(bpy.data.objects[nm])
    me=o.data
    mn=[min(v.co[k] for v in me.vertices) for k in range(3)];mx=[max(v.co[k] for v in me.vertices) for k in range(3)]
    dim=[mx[k]-mn[k] for k in range(3)];ax=dim.index(max(dim))
    # eixo longo -> Z
    if ax==0:R=mathutils.Matrix.Rotation(math.radians(90),4,'Y')
    elif ax==1:R=mathutils.Matrix.Rotation(math.radians(-90),4,'X')
    else:R=mathutils.Matrix.Identity(4)
    if i in FLIP:R=mathutils.Matrix.Rotation(math.pi,4,'X')@R
    me.transform(R)
    mn=[min(v.co[k] for v in me.vertices) for k in range(3)];mx=[max(v.co[k] for v in me.vertices) for k in range(3)]
    L=mx[2]-mn[2];sc=1.05/L
    # cabo a 20% da base; centro em x,y
    cx=(mn[0]+mx[0])/2;cy=(mn[1]+mx[1])/2;gz=mn[2]+L*.2
    me.transform(mathutils.Matrix.Translation((-cx,-cy,-gz)))
    me.transform(mathutils.Matrix.Scale(sc,4))
    bpy.context.view_layer.objects.active=o
    tris=sum(len(p.vertices)-2 for p in me.polygons)
    dm=o.modifiers.new('p','DECIMATE');dm.decimate_type='DISSOLVE';dm.angle_limit=.1;bpy.ops.object.modifier_apply(modifier='p')
    tris2=sum(len(p.vertices)-2 for p in me.polygons)
    if tris2>900:
        dm=o.modifiers.new('c','DECIMATE');dm.ratio=900/tris2;bpy.ops.object.modifier_apply(modifier='c')
    for p in me.polygons:p.use_smooth=False
    t3=sum(len(p.vertices)-2 for p in me.polygons)
    wd=[max(v.co[k] for v in me.vertices)-min(v.co[k] for v in me.vertices) for k in range(3)]
    print('SW',i,n,'axis',ax,'dimold','(%.2f,%.2f,%.2f)'%tuple(dim),'w=(%.2f,%.2f)'%(wd[0],wd[1]),'tris',tris,tris2,t3,'mats',len(me.materials))
    o.name='x%d'%i;out.append(o)
export(base+'.glb',True)
for i,o in enumerate(out):o.location=((i%10)*.8-3.6,0,-(i//10)*1.6+1.6)
preview(base,[('all',(0,-13,.2),(0,0,.2),55)],bg=(.28,.34,.44,1),res=(1600,1000))
print('SWORDS OK',len(out))
