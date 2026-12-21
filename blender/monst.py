import bpy,os,math,json,base64,struct,sys
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'_bake.py')).read())
A=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'assets','monsters')
base=sys.argv[sys.argv.index('--')+1]
def hexc(c):return '#%02x%02x%02x'%tuple(int(max(0,min(1,v))**(1/2.2)*255+.5) for v in c[:3])
def bake(name,ratio,pick,out):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=os.path.join(A,name+'.glb'))
    arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0];me=max([o for o in bpy.data.objects if o.type=='MESH'],key=lambda o:len(o.data.polygons))
    for o in bpy.data.objects:o.select_set(False)
    arm.data.pose_position='REST'
    dup=me.copy();dup.data=me.data.copy();bpy.context.collection.objects.link(dup)
    for m in list(dup.modifiers):
        if m.type=='ARMATURE':dup.modifiers.remove(m)
    bpy.context.view_layer.objects.active=dup;dup.select_set(True)
    # cor por face a partir da paleta (qualquer nó de imagem do material)
    mt=dup.material_slots[0].material if dup.material_slots else None
    img=None;col=(.8,.8,.8)
    if mt and mt.use_nodes:
        for nd in mt.node_tree.nodes:
            if nd.type=='TEX_IMAGE' and nd.image:img=nd.image
    print('IMG',name,img.name if img else None,img.size[:] if img else None)
    uv=dup.data.uv_layers.active.data;fc=[]
    for p in dup.data.polygons:
        if img:
            u=sum(uv[l].uv[0] for l in p.loop_indices)/p.loop_total;v=sum(uv[l].uv[1] for l in p.loop_indices)/p.loop_total
            c=sample(img,u%1.0,v%1.0)
        else:c=col
        fc.append(hexc(c))
    mats=list(dict.fromkeys(fc))
    dup.data.materials.clear()
    for k in range(len(mats)):dup.data.materials.append(bpy.data.materials.new('k%d'%k))
    for p,c in zip(dup.data.polygons,fc):p.material_index=mats.index(c)
    import bmesh
    bm=bmesh.new();bm.from_mesh(dup.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);bm.to_mesh(dup.data);bm.free()
    if ratio<1:
        dm=dup.modifiers.new('d','DECIMATE');dm.ratio=ratio;bpy.ops.object.modifier_apply(modifier='d')
    am=dup.modifiers.new('a','ARMATURE');am.object=arm
    dup.parent=me.parent;dup.matrix_world=me.matrix_world
    me.hide_viewport=True;me.hide_render=True
    arm.data.pose_position='POSE'
    def snap():
        e=dup.evaluated_get(bpy.context.evaluated_depsgraph_get());m=e.to_mesh();mw=dup.matrix_world
        P=[mw@v.co for v in m.vertices];e.to_mesh_clear();return P
    bpy.context.scene.frame_set(1)
    rest=snap();zmin=min(p.z for p in rest);cy=sum(p.y for p in rest)/len(rest);cx=sum(p.x for p in rest)/len(rest)
    print('MON',name,'dim',max(p.x for p in rest)-min(p.x for p in rest),max(p.y for p in rest)-min(p.y for p in rest),max(p.z for p in rest)-zmin,'tris',len(dup.data.polygons),'mats',mats,[a.name for a in bpy.data.actions])
    faces=[]
    for p in dup.data.polygons:
        vs=list(p.vertices)
        for k in range(1,len(vs)-1):faces.append((vs[0],vs[k],vs[k+1],p.material_index))
    frames={}
    for an,(act,nf) in pick.items():
        a=[x for x in bpy.data.actions if x.name.startswith(act)][0]
        arm.animation_data_create();arm.animation_data.action=a
        f0,f1=int(a.frame_range[0]),int(a.frame_range[1]);arr=[]
        for k in range(nf):
            f=f0+(f1-f0)*k/nf if an in('idle','walk') else f0+(f1-f0)*k/(nf-1)
            bpy.context.scene.frame_set(int(f),subframe=f-int(f));P=snap()
            for q in P:arr+=[int(round(-(q.x-cx)*1000)),int(round((q.z-zmin)*1000)),int(round(-(q.y-cy)*1000))]
        frames[an]=arr
    data=dict(mats=mats,faces=[list(f) for f in faces],nv=len(rest),anims={k:len(v)//(3*len(rest)) for k,v in frames.items()})
    allp=[];[allp.extend(frames[k]) for k in data['anims']]
    data['p']=base64.b64encode(struct.pack('<%dh'%len(allp),*allp)).decode()
    json.dump(data,open(out,'w'));print('DINO',name,'verts',len(rest),'faces',len(faces),data['anims'],'bytes',os.path.getsize(out))
P={'idle':('Idle',8),'walk':('Walk',10),'attack':('Attack',10),'death':('Death',8)}
bake('Wolf',.42,P,base+'_wolf.json')
bake('Slime',.55,P,base+'_slime.json')
bake('Mimic',.45,P,base+'_mimic.json')
