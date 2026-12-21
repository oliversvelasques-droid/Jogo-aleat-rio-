import bpy,os,math,json,base64,struct
A=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'assets')
base=outbase=None
import sys
base=sys.argv[sys.argv.index('--')+1]
def hexcol(m):
    if m and m.use_nodes:
        b=m.node_tree.nodes.get('Principled BSDF')
        if b:
            c=b.inputs['Base Color'].default_value;return '#%02x%02x%02x'%tuple(int(max(0,min(1,v))**(1/2.2)*255+.5) for v in c[:3])
    c=m.diffuse_color;return '#%02x%02x%02x'%tuple(int(max(0,min(1,v))**(1/2.2)*255+.5) for v in c[:3])
def bake(name,blend,fbx,ratio,scale,pick,out):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if blend:bpy.ops.wm.open_mainfile(filepath=os.path.join(A,blend))
    else:bpy.ops.import_scene.fbx(filepath=os.path.join(A,fbx))
    arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0];me=[o for o in bpy.data.objects if o.type=='MESH'][0]
    for o in bpy.data.objects:o.select_set(False)
    arm.data.pose_position='REST'
    # decimação no repouso
    dup=me.copy();dup.data=me.data.copy();bpy.context.collection.objects.link(dup)
    for m in list(dup.modifiers):
        if m.type=='ARMATURE':dup.modifiers.remove(m)
    bpy.context.view_layer.objects.active=dup;dup.select_set(True)
    dm=dup.modifiers.new('d','DECIMATE');dm.ratio=ratio;bpy.ops.object.modifier_apply(modifier='d')
    am=dup.modifiers.new('a','ARMATURE');am.object=arm
    dup.parent=me.parent;dup.matrix_world=me.matrix_world
    me.hide_viewport=True;me.hide_render=True
    arm.data.pose_position='POSE'
    mats=[hexcol(m) for m in dup.data.materials];print(name,'mats',mats)
    tris=[]
    dep=bpy.context.evaluated_depsgraph_get()
    def snap():
        e=dup.evaluated_get(bpy.context.evaluated_depsgraph_get());m=e.to_mesh();mw=dup.matrix_world
        P=[mw@v.co for v in m.vertices];e.to_mesh_clear();return P
    # frente: onde estão os olhos (material preto)
    bpy.context.scene.frame_set(1)
    rest=snap();bl=[i for i,m in enumerate(dup.data.materials) if m and ('Black' in m.name)]
    ey=[rest[v].y for p in dup.data.polygons if p.material_index in bl for v in p.vertices]
    sgn=1 if (sum(ey)/max(1,len(ey)))>(sum(p.y for p in rest)/len(rest)) else -1
    zmin=min(p.z for p in rest)
    cy=sum(p.y for p in rest)/len(rest)
    faces=[]
    for p in dup.data.polygons:
        vs=list(p.vertices)
        for k in range(1,len(vs)-1):faces.append((vs[0],vs[k],vs[k+1],p.material_index))
    frames={}
    for an,(act,nf) in pick.items():
        a=[x for x in bpy.data.actions if x.name.endswith(act)][0]
        arm.animation_data_create();arm.animation_data.action=a
        f0,f1=int(a.frame_range[0]),int(a.frame_range[1]);arr=[]
        for k in range(nf):
            f=f0+(f1-f0)*k/nf if an!='attack' and an!='death' else f0+(f1-f0)*k/(nf-1)
            bpy.context.scene.frame_set(int(f),subframe=f-int(f));P=snap()
            for q in P:arr+= [int(round(-q.x*scale*1000)),int(round((q.z-zmin)*scale*1000)),int(round((q.y-cy)*sgn*scale*1000))]
        frames[an]=arr
    data=dict(mats=mats,faces=[list(f) for f in faces],nv=len(rest),anims={k:len(v)//(3*len(rest)) for k,v in frames.items()})
    allp=[];[allp.extend(frames[k]) for k in data['anims']]
    data['p']=base64.b64encode(struct.pack('<%dh'%len(allp),*allp)).decode()
    json.dump(data,open(out,'w'));print('DINO',name,'verts',len(rest),'faces',len(faces),'frames',data['anims'],'bytes',os.path.getsize(out))
bake('trex','Trex.blend',None,.5,.17,{'idle':('TRex_Idle',8),'walk':('TRex_Walk',12),'run':('TRex_Run',10),'attack':('TRex_Attack',12),'death':('TRex_Death',8)},base+'_trex.json')
bake('raptor',None,'Velociraptor.fbx',.6,.2,{'idle':('Velociraptor_Idle',8),'walk':('Velociraptor_Walk',12),'run':('Velociraptor_Run',8),'attack':('Velociraptor_Attack',10),'death':('Velociraptor_Death',8)},base+'_raptor.json')
