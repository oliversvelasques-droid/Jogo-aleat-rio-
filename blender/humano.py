import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'_lib.py')).read())
reset()
def newmat(name,col):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*hx(col),1);b.inputs['Roughness'].default_value=.8;M[name]=m
for n,c in dict(detail='8a5a22',pants='2b3146',boot='3a2416',buckle='ffd23f').items():newmat(n,c)
def loft(name,rings,m,n=8,cap=True):
    V=[];F=[]
    for z,rx,ry,*r in rings:
        cy=r[0] if r else 0
        for i in range(n):
            a=i/n*math.tau;V.append((rx*math.cos(a),cy+ry*math.sin(a),z))
    for k in range(len(rings)-1):
        for i in range(n):
            a=k*n+i;b=k*n+(i+1)%n;F.append((a,b,b+n,a+n))
    if cap:
        for k,flip in((0,1),(len(rings)-1,0)):
            z,rx,ry,*r=rings[k];cy=r[0] if r else 0;V.append((0,cy,z));c=len(V)-1
            for i in range(n):
                a=k*n+i;b=k*n+(i+1)%n;F.append((c,b,a) if flip else (c,a,b))
    return mesh(name,V,F,m)
def blob(name,loc,sc,m,seg=8,ring=5):return sph(name,loc,sc,m,seg,ring)
def blk(name,loc,sc,m):return box(name,loc,sc,m)
def join(name,objs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0];bpy.ops.object.join();o=bpy.context.object;o.name=name
    # um material por peça: mantém os materiais de cada objeto
    return o
P={}
# --- tronco (origem = quadril) ---
t=[]
t.append(loft('t1',[(-.16,.22,.17),(-.1,.25,.19),(0,.25,.19)],M['pants'],10))
t.append(loft('t2',[(0,.256,.2),(.09,.256,.2)],M['detail'],10))
t.append(loft('t3',[(.09,.235,.18),(.24,.255,.19),(.4,.31,.215),(.54,.325,.215),(.6,.25,.17)],M['cloth'],10))
t.append(blk('buckle',(0,.205,.045),(.06,.03,.05),M['buckle']))
t.append(blob('yoke',(0,0,.56),(.34,.14,.1),M['cloth'],10,5))
P['Torso']=join('Torso',t)
# --- cabeça (origem = centro da cabeça) + pescoço ---
h=[]
h.append(loft('neck',[(-.5,.1,.1),(-.35,.088,.088),(-.18,.09,.09)],M['skin'],8))
h.append(loft('collar',[(-.52,.135,.135),(-.46,.12,.12)],M['detail'],10))
h.append(blob('skull',(0,0,0),(.24,.23,.26),M['skin'],10,7))
h.append(blob('chin',(0,.09,-.17),(.12,.11,.09),M['skin'],8,4))
h.append(blob('cheekL',(.13,.14,-.05),(.07,.07,.07),M['skin'],6,4))
h.append(blob('cheekR',(-.13,.14,-.05),(.07,.07,.07),M['skin'],6,4))
P['Head']=join('Head',h)
# --- braço: origem no ombro, vai para baixo ---
a=[]
a.append(blob('delt',(0,0,0),(.12,.12,.12),M['cloth'],8,5))
a.append(loft('up',[(0,.1,.1),(-.14,.092,.092),(-.28,.08,.08)],M['cloth'],8))
a.append(loft('cuff',[(-.25,.088,.088),(-.28,.088,.088)],M['detail'],8))
P['ArmUp']=join('ArmUp',a)
f=[]
f.append(loft('fore',[(0,.075,.075),(-.14,.07,.07),(-.26,.06,.06)],M['skin'],8))
f.append(blob('palm',(0,.012,-.3),(.065,.05,.06),M['skin'],8,4))
for i,x in enumerate((-.04,-.013,.013,.04)):f.append(blk('f%d'%i,(x,.05,-.34),(.012,.016,.032),M['skin']))
f.append(blk('th',(.07,.02,-.3),(.018,.02,.035),M['skin']))
P['ArmLow']=join('ArmLow',f)
# --- perna: origem no quadril ---
l=[loft('thigh',[(0,.125,.125),(-.2,.115,.115),(-.42,.095,.095)],M['pants'],8),blob('knee',(0,.02,-.42),(.1,.1,.09),M['pants'],8,4)]
P['LegUp']=join('LegUp',l)
b=[loft('calf',[(0,.095,.095),(-.15,.085,.085),(-.24,.075,.075)],M['pants'],8),
   loft('shaft',[(-.2,.1,.1),(-.3,.108,.108),(-.38,.11,.11)],M['boot'],8),
   blob('foot',(0,.07,-.4),(.115,.2,.085),M['boot'],8,5),
   blk('sole',(0,.08,-.485),(.12,.215,.018),M['detail']),
   blk('toecap',(0,.24,-.42),(.1,.05,.05),M['boot'])]
P['LegLow']=join('LegLow',b)
# nada de rotação/escala pendente
for o in P.values():
    bpy.context.view_layer.objects.active=o;o.select_set(True)
    bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
base=outbase()
export(base+'.glb')
tri=sum(len(o.data.polygons) for o in P.values());print('POLIGONOS',tri)
# --- pré-visualização montada ---
def put(src,loc,nm):
    o=src.copy();o.data=src.data;o.name=nm;bpy.context.collection.objects.link(o);o.location=loc;return o
Z=.8
for s in(-1,1):
    put(P['LegUp'],(s*.15,0,Z+.02),'a');put(P['LegLow'],(s*.15,0,Z+.02-.42),'b')
    put(P['ArmUp'],(s*.37,0,Z+.56),'c');put(P['ArmLow'],(s*.37,0,Z+.56-.28),'d')
put(P['Torso'],(0,0,Z),'e');put(P['Head'],(0,0,Z+1.15),'f')
preview(base,[('frente',(0,-6,1.5),(0,0,1.2),50),('lado',(6,0,1.5),(0,0,1.2),50),('cabeca',(1.6,-2.2,2.1),(0,0,1.95),60)],bg=(.6,.8,1,1),res=(500,700))
