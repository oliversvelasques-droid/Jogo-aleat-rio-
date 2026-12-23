import bpy,os,sys,re,mathutils
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
base=sys.argv[sys.argv.index('--')+1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=os.path.join(root,'mercadinho/assets/All/Models/All.fbx'))
KEEP=re.compile(r'^(Water|potato_chips|bread|Canned_food|Milk|Flour|Rice|Sauce|Cooking_oil|Donuts|Frozen|Soap_powder|Shampoo|toothpaste|Toilet_paper|Paper_rolls|Chemical|Magazine|Video_player|TV|Radio|Basket|Trash_can|Mop|Broom|Plants|Paintings|Popcorn|Fried_chicken|Hot_dog|Burger|Eggs|Hand_soap|Lamps|Sliced_pizza|Waffle|Control|Book|Bote|Coffee_maker|Microwave)(_\d+)?$')
keep=[];
for o in list(bpy.data.objects):
    if o.type=='MESH' and KEEP.match(o.name):keep.append(o)
    else:bpy.data.objects.remove(o,do_unlink=True)
bpy.ops.object.select_all(action='DESELECT')
for o in keep:
    o.parent=None
    o.select_set(True)
bpy.context.view_layer.objects.active=keep[0]
bpy.ops.object.make_single_user(object=True,obdata=True)
bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
for o in keep:
    me=o.data
    if not me.vertices:continue
    xs=[v.co.x for v in me.vertices];ys=[v.co.y for v in me.vertices];zs=[v.co.z for v in me.vertices]
    me.transform(mathutils.Matrix.Translation(( -(min(xs)+max(xs))/2,-(min(ys)+max(ys))/2,-min(zs))))
    o.location=(0,0,0)
    for p in me.polygons:p.use_smooth=False
print('PROPS',len(keep),sorted(o.name for o in keep))
bad=[(i.name,i.size[:]) for i in bpy.data.images if i.size[0]==0]
print('IMGS bad',bad,'ok',[(i.name,i.size[:]) for i in bpy.data.images][:5])
bpy.ops.export_scene.gltf(filepath=base+'.glb',export_format='GLB',export_normals=False,export_cameras=False,export_lights=False,export_apply=True,export_image_format='AUTO')
print('PROPS OK',os.path.getsize(base+'.glb'))
