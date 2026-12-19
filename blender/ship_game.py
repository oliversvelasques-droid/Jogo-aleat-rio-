import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'_lib.py')).read())
K=1.47
def build(L):
    reset()
    st=[-10,-8.97,-6.8];wst=[1.9*K,2.5*K,2.9*K];zst=[2.3,1.3,.44];dst=[1.3*K,1.9*K,2.2*K]
    mids=[];y=-6.8+ (L+16)/ max(1,round((L+16)/4.2));step=(L+16)/max(1,round((L+16)/4.2))
    y=-6.8+step
    end=L+9.2
    while y<end-.01:mids.append(y);y+=step
    mids.append(end)
    sb=[L+9.2+1.76,L+9.2+3.8*1.0];wb=[2.1*K,1.0*K,.05];zb=[.37,1.3,2.8]
    ys=st+mids+[L+11.0,L+12.2,L+13.0]
    W=wst+[4.4]*len(mids)+[3.1,1.5,.07]
    Z=zst+[0]*len(mids)+[.37,1.3,2.8]
    D=dst+[3.4]*len(mids)+[2.8,2.0,1.2]
    rings=[]
    for y,w,z,d in zip(ys,W,Z,D):
        rings.append([(-w,y,z),(-w*.9,y,z-d*.45),(-w*.55,y,z-d*.85),(0,y,z-d),(w*.55,y,z-d*.85),(w*.9,y,z-d*.45),(w,y,z)])
    n=7;V=[p for r in rings for p in r];F=[]
    for i in range(len(rings)-1):
        for j in range(n-1):
            a=i*n+j;F.append((a,a+1,a+1+n,a+n))
    F.append(tuple(range(n-1,-1,-1)))
    mesh('Casco',V,F,'wood')
    for sgn in(-1,1):
        for i in range(len(ys)-1):
            p0=(sgn*W[i],ys[i],Z[i]);p1=(sgn*W[i+1],ys[i+1],Z[i+1])
            bar('Corrimao',(p0[0],p0[1],p0[2]+1.1),(p1[0],p1[1],p1[2]+1.1),.08,'gold')
            bar('Barra',(p0[0],p0[1],p0[2]+.55),(p1[0],p1[1],p1[2]+.55),.05,'dark')
            bar('Faixa',(p0[0]*1.004,p0[1],p0[2]-.3),(p1[0]*1.004,p1[1],p1[2]-.3),.07,'gold')
            bar('Pilar',(p0[0],p0[1],p0[2]),(p0[0],p0[1],p0[2]+1.1),.06,'dark')
    dv=[];df=[]
    for r in rings:dv+=[(r[0][0]*.98,r[0][1],r[0][2]+.03),(r[6][0]*.98,r[6][1],r[6][2]+.03)]
    for i in range(len(rings)-1):df.append((2*i,2*i+1,2*i+3,2*i+2))
    mesh('Convés',dv,df,'deck')
    for k in range(-8,9):
        x=k*.5
        bar('Tabua',(x,-6,.05),(x,L+9,.05),.015,'dark',v=4)
    # castelo de popa
    box('Cabine',(0,-8.3,2.1),(4.4,1.7,1.1),'wood');box('Teto',(0,-8.3,3.3),(4.8,1.9,.1),'dark')
    for x in(-2.7,-1.35,0,1.35,2.7):
        box('Janela',(x,-10.05,2.2),(.4,.05,.4),'glass');box('Moldura',(x,-10.08,2.2),(.5,.03,.5),'gold')
    cyl('Lanterna',(-3.2,-9.5,3.6),.15,.5,'gold');cyl('Lanterna',(3.2,-9.5,3.6),.15,.5,'gold')
    # leme
    cyl('Leme',(0,-6.2,1.6),.65,.08,'wood',rot=(math.pi/2,0,0),v=14)
    for k in range(6):
        a=k*math.pi/3;bar('Raio',(0,-6.2,1.6),(math.cos(a)*.8,-6.2,1.6+math.sin(a)*.8),.04,'gold',v=4)
    # canhoes e cargas
    i=0;q=5.0
    while q<L:
        s=1 if i%2 else -1
        cyl('Canhao',(s*3.35,q,.55),.2,1.1,'iron',rot=(math.pi/2,0,0),v=8);cyl('Boca',(s*3.35,q+.55,.55),.25,.12,'iron',rot=(math.pi/2,0,0),v=8)
        box('Carreta',(s*3.35,q-.1,.3),(.45,.55,.1),'wood')
        ox=-s*3.4
        if i%3==0:cyl('Barril',(ox,q,.45),.4,.8,'wood',v=10);cyl('Aro',(ox,q,.3),.42,.05,'iron',v=10);cyl('Aro',(ox,q,.6),.42,.05,'iron',v=10)
        elif i%3==1:box('Caixote',(ox,q,.4),(.4,.4,.4),'deck');box('Tampa',(ox,q,.82),(.42,.42,.03),'dark')
        else:
            for k in range(3):cyl('Corda',(ox,q,.08+k*.1),.3-k*.04,.1,'rope',v=10)
        q+=5.5;i+=1
    # mastros
    def mast(x,q,h,w):
        cyl('Mastro',(x,q,h/2),.26,h,'dark',v=8)
        for zc,ht,ww in((h*.38,h*.4,w),(h*.72,h*.32,w*.8)):
            nx,nz=6,5;V=[];F=[]
            for kk in range(nz+1):
                for j in range(nx+1):
                    u=j/nx*2-1;v=kk/nz
                    V.append((x+u*ww/2*(1-.12*v),q+.9*(1-u*u)*math.sin(v*math.pi*.9+.15)+.2,zc+(v-.5)*ht))
            for kk in range(nz):
                for j in range(nx):F.append((kk*(nx+1)+j,kk*(nx+1)+j+1,(kk+1)*(nx+1)+j+1,(kk+1)*(nx+1)+j))
            o=mesh('Vela',V,F,'sail',True);o.modifiers.new('e','SOLIDIFY').thickness=.04
            bar('Verga',(x-ww/2-.4,q,zc+ht/2),(x+ww/2+.4,q,zc+ht/2),.09,'dark')
        mesh('Bandeira',[(x,q,h+.9),(x,q+1.8,h+.55),(x,q,h+.2)],[(0,1,2)],'red').modifiers.new('e','SOLIDIFY').thickness=.04
    mast(-3.0,L*.38,11,5.4);mast(3.0,L*.8,11,5.4);mast(0,-4.0,9,5.0)
    cyl('Ninho',(0,-4,8.2),1.0,.8,'wood',v=10)
    # proa
    bar('Gurupes',(0,L+10,2.6),(0,L+17,5.4),.17,'dark')
    mesh('Bujarrona',[(0,L+16.5,5.2),(0,L+11,11),(0,L+10,2.9)],[(0,1,2)],'sail').modifiers.new('e','SOLIDIFY').thickness=.04
    sph('FiguraProa',(0,L+12.5,1.3),(.5,.8,.5),'gold');box('Ancora',(3.4,L+8,.6),(.08,.08,.8),'iron')
    return os.path.join(os.path.dirname(outbase()),'navio_%d'%L)
for L in(16,20,24,26):
    p=build(L);export(p+'.glb')
    if L==20:preview(p,[('lado',(30,-8,9),(0,L/2,1.5),32),('proa',(0,-22,6),(0,L/2,2),30),('conves',(0,-1,2.2),(0,14,1.6),60)],water=-3.4,res=(800,600))
