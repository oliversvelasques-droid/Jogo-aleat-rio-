import bpy, bmesh, math, sys
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
def mat(name,col,rough=.8,emit=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough
    if emit:
        b.inputs['Emission Color'].default_value=(*col,1);b.inputs['Emission Strength'].default_value=emit
    return m
def hx(h):
    h=h.lstrip('#');return tuple((int(h[i:i+2],16)/255)**2.2 for i in(0,2,4))
M={k:mat(k,hx(v)) for k,v in dict(wood='7a4a24',dark='3b2412',deck='b9884f',gold='f2b632',sail='f3e6c4',red='c8283a',iron='2b2f38',rope='b59a63',glass='7fd0ff',blue='1e5a9c').items()}
def finish(o,m,smooth=True):
    o.data.materials.append(M[m])
    if smooth:
        for p in o.data.polygons:p.use_smooth=True
    return o
def box(n,loc,sc,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(location=loc,rotation=rot);o=bpy.context.object;o.name=n;o.scale=sc
    bpy.ops.object.transform_apply(scale=True);return finish(o,m,False)
def cyl(n,loc,r,h,m,rot=(0,0,0),v=16):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=h,location=loc,rotation=rot);o=bpy.context.object;o.name=n;return finish(o,m)
def sph(n,loc,sc,m):
    bpy.ops.mesh.primitive_uv_sphere_add(location=loc,segments=20,ring_count=12);o=bpy.context.object;o.name=n;o.scale=sc;bpy.ops.object.transform_apply(scale=True);return finish(o,m)
def mesh(n,verts,faces,m):
    me=bpy.data.meshes.new(n);me.from_pydata(verts,[],faces);me.update();o=bpy.data.objects.new(n,me);bpy.context.collection.objects.link(o);return finish(o,m,False)
# ---------- casco (loft) ----------
ys=[-6.2,-5.5,-4,-2,0,2,4,5.4,6.6]
W=[1.9,2.5,2.9,3.0,3.0,2.8,2.1,1.0,.05]     # meia largura no convés
Z=[1.6,.9,.3,0,0,0,.25,.9,1.9]              # elevação do convés (proa e popa sobem)
D=[1.3,1.9,2.2,2.3,2.3,2.2,1.9,1.4,.8]      # profundidade
rings=[]
for y,w,z,d in zip(ys,W,Z,D):
    rings.append([(-w,y,z),(-w*.9,y,z-d*.45),(-w*.55,y,z-d*.85),(0,y,z-d),(w*.55,y,z-d*.85),(w*.9,y,z-d*.45),(w,y,z)])
V=[p for r in rings for p in r];F=[]
n=7
for i in range(len(rings)-1):
    for j in range(n-1):
        a=i*n+j;F.append((a,a+1,a+1+n,a+n))
F.append(tuple(range(n-1,-1,-1)))  # popa
hull=mesh('Casco',V,F,'wood')
# bordas / amuradas / convés
def bar(n,a,b,r,m):
    a=Vector(a);b=Vector(b);d=b-a
    bpy.ops.mesh.primitive_cylinder_add(vertices=8,radius=r,depth=d.length,location=(a+b)/2)
    o=bpy.context.object;o.name=n;o.rotation_euler=d.to_track_quat('Z','Y').to_euler();return finish(o,m)
for sgn in(-1,1):
    for i in range(len(ys)-1):
        p0=(sgn*W[i],ys[i],Z[i]);p1=(sgn*W[i+1],ys[i+1],Z[i+1])
        bar('Corrimao',(p0[0],p0[1],p0[2]+1.1),(p1[0],p1[1],p1[2]+1.1),.07,'gold')
        bar('Barra',(p0[0],p0[1],p0[2]+.6),(p1[0],p1[1],p1[2]+.6),.045,'dark')
        bar('Faixa',(p0[0]*1.004,p0[1],p0[2]-.25),(p1[0]*1.004,p1[1],p1[2]-.25),.06,'gold')
    for i in range(len(ys)-1):
        for t in (0,.5):
            y=ys[i]+(ys[i+1]-ys[i])*t;w=W[i]+(W[i+1]-W[i])*t;z=Z[i]+(Z[i+1]-Z[i])*t
            bar('Pilar',(sgn*w,y,z),(sgn*w,y,z+1.1),.05,'dark')
    box('MuroCasco',(sgn*W[4],0,.25),(.04,6.0,.28),'dark')
dv=[];df=[]
for r in rings:dv+= [(r[0][0]*.98,r[0][1],r[0][2]+.03),(r[6][0]*.98,r[6][1],r[6][2]+.03)]
for i in range(len(rings)-1):df.append((2*i,2*i+1,2*i+3,2*i+2))
mesh('Convés',dv,df,'deck')
for i in range(len(ys)-1):
    for k in range(-5,6):
        x0=k*.5;a=(x0,ys[i],Z[i]+.05);b=(x0,ys[i+1],Z[i+1]+.05)
        if abs(x0)<min(W[i],W[i+1])*.95:bar('Tabua',a,b,.012,'dark')
# janelas e castelo de popa
box('Cabine',(0,-4.6,1.35),(2.2,1.45,.8),'wood');box('TetoCabine',(0,-4.6,2.2),(2.45,1.65,.09),'dark')
box('PopaConvés',(0,-5.3,1.65),(2.0,.4,.15),'deck')
for x in(-1.3,-.45,.45,1.3):
    box('Janela',(x,-6.05,1.45),(.26,.05,.26),'glass');box('Moldura',(x,-6.07,1.45),(.32,.03,.32),'gold')
# lanterna
cyl('Lanterna',(0,-6.0,2.6),.12,.4,'gold');sph('Luz',(0,-6.0,2.9),(.15,.15,.15),'gold')
# ---------- mastros e velas ----------
def mast(x,y,h,r):
    cyl('Mastro',(x,y,h/2+.2),r,h,'dark',v=12);cyl('Ponta',(x,y,h+.3),r*.6,.5,'dark',v=10)
def sail(y,zc,wd,ht,bulge=.5):
    # vela quadrada com barriga, lado voltado para a proa
    nx,nz=10,8;V=[];F=[]
    for k in range(nz+1):
        for j in range(nx+1):
            u=j/nx*2-1;v=k/nz
            V.append((u*wd/2*(1-.12*v),y+bulge*(1-u*u)*math.sin(v*math.pi*.9+.15),zc+(v-.5)*ht))
    for k in range(nz):
        for j in range(nx):F.append((k*(nx+1)+j,k*(nx+1)+j+1,(k+1)*(nx+1)+j+1,(k+1)*(nx+1)+j))
    o=mesh('Vela',V,F,'sail')
    sol=o.modifiers.new('esp','SOLIDIFY');sol.thickness=.03
    for p in o.data.polygons:p.use_smooth=True
    return o
for name,y,h,wd in(('Grande',-.8,10.5,5.6),('Proa',3.4,8.8,4.6),('Popa',-4.3,8.2,4.2)):
    mast(0,y,h,.2)
    levels=[(h*.34,h*.52),(h*.6,h*.46)] if name=='Grande' else [(h*.4,h*.5),(h*.72,h*.36)]
    for zc,ht in levels:
        w_=wd*(1 if zc<h*.55 else .8)
        sail(y+.05,zc+.3,w_,ht)
        cyl('Verga',(0,y,zc+.3+ht/2),.07,w_+.5,'dark',rot=(0,math.pi/2,0),v=10)
        cyl('VergaB',(0,y,zc+.3-ht/2),.06,w_*.9,'dark',rot=(0,math.pi/2,0),v=10)
    # bandeira vermelha
    o=mesh('Bandeira',[(0,y,h+.5),(1.4,y,h+.25),(0,y,h)],[(0,1,2)],'red');sol=o.modifiers.new('e','SOLIDIFY');sol.thickness=.03
# ninho de corvo
cyl('Ninho',(0,-.8,8.4),.8,.7,'wood',v=14);cyl('NinhoBorda',(0,-.8,8.8),.85,.08,'gold',v=14)
# gurupés (bujarrona)
cyl('Gurupes',(0,7.2,2.6),.12,3.2,'dark',rot=(math.radians(-78),0,0),v=10)
o=mesh('Bujarrona',[(0,8.5,3.2),(0,5.6,7.2),(0,5.2,3.0)],[(0,1,2)],'sail');o.modifiers.new('e','SOLIDIFY').thickness=.03
# ---------- detalhes ----------
for i,y in enumerate((-2.6,-.9,.8,2.4)):
    for sgn in(-1,1):
        x=sgn*2.3
        cyl('Canhao',(x,y,.45),.17,1.0,'iron',rot=(0,math.pi/2,0),v=12);cyl('CanhaoBoca',(x+sgn*.5,y,.45),.21,.14,'iron',rot=(0,math.pi/2,0),v=12)
        cyl('RodaC',(x-sgn*.1,y,.2),.14,.1,'wood',rot=(0,math.pi/2,0),v=10);box('Carreta',(x-sgn*.15,y,.28),(.5,.22,.1),'wood')
for x,y in((1.6,-2.4),(1.1,-2.9),(-1.6,2.0),(-1.9,2.7),(1.5,1.2)):
    cyl('Barril',(x,y,.45),.34,.7,'wood',v=14);cyl('Aro',(x,y,.3),.355,.05,'iron',v=14);cyl('Aro2',(x,y,.6),.355,.05,'iron',v=14)
for x,y in((-.7,2.0),(.9,3.8)):box('Caixote',(x,y,.35),(.38,.38,.32),'deck');box('CaixaTampa',(x,y,.69),(.4,.4,.03),'dark')
# leme
cyl('LemeAro',(0,-3.6,1.9),.55,.07,'wood',rot=(math.pi/2,0,0),v=20)
for k in range(8):
    a=k*math.pi/4;cyl('LemeRaio',(math.cos(a)*.55,-3.6,1.9+math.sin(a)*.55),.035,.35,'gold',rot=(math.pi/2,0,a),v=6)
cyl('LemeEixo',(0,-3.6,1.9),.1,.2,'gold',rot=(math.pi/2,0,0),v=10)
# âncora
cyl('AncoraHaste',(2.9,3.6,.9),.06,.9,'iron',v=8);cyl('AncoraBarra',(2.9,3.6,1.25),.04,.5,'iron',rot=(0,math.pi/2,0),v=8)
# figura de proa
sph('FiguraProa',(0,6.9,2.3),(.35,.55,.35),'gold')
# ---------- exportar ----------
out=sys.argv[sys.argv.index('--')+1]
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath=out+'.glb',export_format='GLB',use_selection=False)
# ---------- renderizar ----------
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=24;sc.cycles.device='CPU';sc.cycles.use_denoising=False
sc.render.resolution_x=900;sc.render.resolution_y=640;sc.render.film_transparent=False
w=bpy.data.worlds.new('w');w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.78,1,1);sc.world=w
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,0,-2.0));o=bpy.context.object;o.data.materials.append(M['blue'])
bpy.ops.object.light_add(type='SUN',location=(8,-6,12),rotation=(math.radians(50),0,math.radians(35)));bpy.context.object.data.energy=4
def shot(name,loc,tgt):
    bpy.ops.object.camera_add(location=loc);c=bpy.context.object
    c.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();c.data.lens=35;sc.camera=c
    sc.render.filepath=out+'_'+name+'.png';bpy.ops.render.render(write_still=True)
shot('lado',(22,-16,9),(0,.5,4.2));shot('popa',(-9,-20,8),(0,0,3.5));shot('proa',(8,19,6),(0,0,3.5))
