import bpy,os
def px(img):
    w,h=img.size;d=list(img.pixels);return w,h,d
_IM={}
def sample(img,u,v):
    if img.name not in _IM:_IM[img.name]=px(img)
    w,h,d=_IM[img.name];x=min(w-1,max(0,int(u*w)));y=min(h-1,max(0,int(v*h)));i=(y*w+x)*4;return d[i],d[i+1],d[i+2]
def q(c):return tuple(int(round(max(0,min(1,v))**(1/2.2)*31))for v in c)
def basecolor_img(mat):
    if not mat or not mat.use_nodes:return None,(.8,.8,.8)
    b=mat.node_tree.nodes.get('Principled BSDF');img=None;col=(.8,.8,.8)
    if b:
        col=tuple(b.inputs['Base Color'].default_value[:3])
        l=b.inputs['Base Color'].links
        if l and l[0].from_node.type=='TEX_IMAGE':img=l[0].from_node.image
    return img,col
def bakecolors(o,MC):
    me=o.data
    if not me.uv_layers:return
    uv=me.uv_layers.active.data;slots=[basecolor_img(s.material) for s in o.material_slots]
    cache={};ids=[]
    for p in me.polygons:
        img,col=slots[p.material_index] if p.material_index<len(slots) else (None,(.8,.8,.8))
        if img:
            u=sum(uv[l].uv[0] for l in p.loop_indices)/p.loop_total;v=sum(uv[l].uv[1] for l in p.loop_indices)/p.loop_total
            c=sample(img,u%1.0,v%1.0)
        else:c=col
        k=q(c)
        if k not in MC:
            m=bpy.data.materials.new('c%02d_%02d_%02d'%k);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*[(x/31)**2.2 for x in k],1);b.inputs['Roughness'].default_value=.8;MC[k]=m
        ids.append(k)
    me.materials.clear();order={}
    for k in dict.fromkeys(ids):order[k]=len(order);me.materials.append(MC[k])
    for p,k in zip(me.polygons,ids):p.material_index=order[k];p.use_smooth=False
