import os,bmesh
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'_lib.py')).read())
reset()
SW=[
('reta','#9a8f86',.6,.07,None,0,0),('reta','#c7ccd6',.64,.075,None,0,0),('larga','#b9bfc9',.5,.15,None,0,0,'#3b2a1a'),
('florete','#e6ecf5',.8,.035,'#b8c0cc',0,0),('curva','#dfe6ef',.66,.07,None,0,0),('serrilhada','#b8c0cc',.62,.09,None,0,0),
('reta','#f0f4fa',.72,.085,'#ffd23f',0,0),('reta','#ff8fa3',.66,.08,'#ffd8e0',0,0),('katana','#bfe9ff',.8,.045,'#2f6bd8',0,0),
('larga','#c9d1dd',.95,.2,'#6d441f',0,0),('fogo','#ff6a2a',.7,.08,None,1,0),('cristal','#9fe8ff',.72,.1,None,1,0),
('curva','#4b2f7a',.9,.09,'#1b1b22',1,0),('trovao','#ffe23f',.85,.07,None,1,0),('lua','#ffb02e',.8,.09,'#3b1648',1,0),
('katana','#4fc3ff',1.0,.06,'#ffd23f',1,1),('reta','#ffffff',1.05,.1,'#ffd23f',1,1)]
def newmat(name,col,glow=False):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*hx(col),1);b.inputs['Roughness'].default_value=.4;M[name]=m
def blade(L,w,bend,m,edge=False,taper=.75,belly=0,t=.012):
    n=10;V=[];F=[]
    for k in range(n+1):
        s=k/n;z=.19+s*L
        ww=w*(1+belly*math.sin(s*math.pi)) if s<taper else w*max(.02,(1-s)/(1-taper))
        x=bend*s*s*L
        tt=t*(1-.5*s)
        V+= [(x-ww,0,z),(x+(ww*.2 if edge else 0),tt*(1.6 if edge else 1),z),(x+ww,0,z),(x,-tt,z)]
        if edge: V[-4]=(x-ww*.9,0,z) 
    for k in range(n):
        a=k*4
        for j in range(4):F.append((a+j,a+(j+1)%4,a+4+(j+1)%4,a+4+j))
    F.append((0,3,2,1))
    return mesh('Lamina',V,F,m)
def build(i,sp):
    st,col,L,w,gd,glow,aura=sp[:7];grip=sp[7] if len(sp)>7 else '#5b3b22'
    newmat(f'lam{i}',col);newmat(f'luz{i}',col);newmat(f'gd{i}',gd or '#d9a520');newmat(f'gr{i}',grip);newmat(f'jo{i}','#ff3b5c')
    bl=f'lam{i}';parts=[]
    def reg(o):parts.append(o);return o
    # cabo e pomo
    reg(cyl('Cabo',(0,0,.08),.03,.17,f'gr{i}',v=8))
    for k in range(4):reg(cyl('Fita',(0,0,.03+k*.04),.034,.012,'dark',v=8))
    reg(sph('Pomo',(0,0,-.02),(.05,.05,.05),f'gd{i}',8,6))
    # guarda
    if st in('katana','curva'):reg(cyl('Tsuba',(0,0,.18),.09,.02,f'gd{i}',v=14))
    elif st=='larga':reg(box('Guarda',(0,0,.18),(.2,.03,.03),f'gd{i}'))
    elif i>=6 and st=='reta' or st=='lua' or st=='trovao':
        reg(box('Guarda',(0,0,.18),(.17,.035,.03),f'gd{i}'))
        for s in(-1,1):reg(bar('Asa',(s*.16,0,.18),(s*.24,0,.26),.025,f'gd{i}',v=6))
        reg(sph('Gema',(0,0,.2),(.035,.035,.035),f'jo{i}',8,6))
    else:reg(box('Guarda',(0,0,.18),(.12 if st!='florete' else .08,.025,.025),f'gd{i}'))
    # lamina
    if st=='cristal':
        newmat(f'luz{i}','#9fe8ff');reg(blade(L,w,0,f'luz{i}',belly=.9,taper=.55,t=.03))
    elif st=='curva':reg(blade(L,w,.1,bl,edge=True))
    elif st=='katana':reg(blade(L,w,.045,bl,edge=True,taper=.85))
    elif st=='larga':reg(blade(L,w,0,bl,taper=.6))
    elif st=='florete':reg(blade(L,w,0,bl,taper=.95,t=.008))
    elif st=='fogo':
        reg(blade(L,w,0,bl,taper=.8))
        for k in range(6):
            x=((k%3)-1)*.03;z=.25+k*L/6.5
            reg(bar('Chama',(x,0,z),(x*1.6,0,z+.17),.035-.002*k,f'luz{i}',v=5))
    elif st=='trovao':
        pts=[(0,0,.19)];xs=[.07,-.07,.07,-.07,.05,0]
        for k,x in enumerate(xs):pts.append((x,0,.19+(k+1)*L/6))
        for a,b in zip(pts,pts[1:]):reg(bar('Raio',a,b,.03,f'luz{i}',v=5))
    elif st=='lua':
        R=L*.62;prev=None
        for k in range(10):
            a=-1.0+k*.22;p=(R*(math.cos(a)-.45)*.9+0.03,0,.2+R*(math.sin(a)+1.0)*.9)
            if prev:reg(bar('Arco',prev,p,.04,f'luz{i}',v=6))
            prev=p
        reg(bar('Haste',(0,0,.19),(0,0,.28),.03,f'gd{i}',v=6))
    else:
        reg(blade(L,w,0,bl,taper=.62))
        if st=='serrilhada':
            for k in range(6):
                z=.3+k*L/7;reg(bar('Dente',(w,0,z),(w+.045,0,z-.035),.014,bl,v=4))
    if aura:
        for k in range(6):reg(sph('Brilho',(math.sin(k*2.2)*.05,0,.3+k*L/6.5),(.025,.025,.025),f'luz{i}',6,4))
    # agrupa sob um vazio chamado swN
    root=bpy.data.objects.new(f'sw{i}',None);bpy.context.collection.objects.link(root)
    for o in parts:o.parent=root
for i,sp in enumerate(SW):build(i,sp)
# materiais de brilho começam com "luz"
export(outbase()+'.glb')
# visual de teste: grade 6x3
sc=bpy.context.scene
for i in range(len(SW)):
    r=bpy.data.objects['sw%d'%i];r.location=((i%6)*.9-2.2,0,-(i//6)*1.5+1.3)
preview(outbase(),[('grade',(0,-11,-.3),(0,0,-.2),50)],bg=(.12,.14,.2,1),res=(1100,560))
