s=open('new14.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b,1)
# ---------- corte por visibilidade ----------
rep("function lookAt(p,t){const f=norm(sub(t,p)),r=norm(cross([0,1,0],f)),u=cross(f,r);cam={p,r,u,f}}",
"""let LX=1e9,LYt=1e9,LYb=1e9,CULL=0;
function lookAt(p,t){const f=norm(sub(t,p)),r=norm(cross([0,1,0],f)),u=cross(f,r);cam={p,r,u,f};LX=(Wd/2+40)/F;LYt=(Ht*CY+40)/F;LYb=(Ht*(1-CY)+40)/F}
function visV(v,r){const z=v[2];if(z<-r)return false;const zz=(z>0?z:0)+r;return Math.abs(v[0])<=zz*LX+r&&v[1]<=zz*LYt+r&&v[1]>=-zz*LYb-r}
const visW=(x,y,z,r)=>visV(toView([x,y,z]),r),visM=r=>visV(toView([M[9],M[10]+1,M[11]]),r);""")
rep("const v=w.map(toView),q=[];","const v=w.map(toView),q=[];{let a1=1,a2=1,a3=1,a4=1,ok=1;for(const p of v){if(p[2]<=NEAR){ok=0;break}if(p[0]<=LX*p[2])a1=0;if(p[0]>=-LX*p[2])a2=0;if(p[1]<=LYt*p[2])a3=0;if(p[1]>=-LYb*p[2])a4=0}if(ok&&(a1||a2||a3||a4)){CULL++;return}}")
# objetos inteiros
rep("function stickM(c,a){a=a||{};","function stickM(c,a){a=a||{};if(!a.fp&&!visM(2.6))return;")
rep("function beast(kind,col,a){a=a||{};","function beast(kind,col,a){a=a||{};if(!visM(7*(M[0]>0?Math.max(1,M[0]):1)))return;")
rep("function dinoDraw(k,col,anim,t,loop){const d=dinoGet(k),","function dinoDraw(k,col,anim,t,loop){if(!visM(7))return;const d=dinoGet(k),")
rep("function cvD(n,x,y,z,r,s){push();","function cvD(n,x,y,z,r,s){if(!visW(x,y+1,z,(CVR[n]||4)*(s||1)))return;push();")
rep("let CVP=null;const CVC={};","let CVP=null;const CVC={},CVR={Cove_Tavern:5,Watch_Tower:5,Pirate_Ship:10,Palm_Tree_A:4,Palm_Tree_B:4,Palm_Tree_Bent:4,Pier_4m:3,Fort_Wall:2.5,Rock_Arch:3,Sea_Rocks:2};")
rep(" for(const o of I.objs){const d=Math.hypot(o.x-px,o.z-pz);if(d>46)continue;"," for(const o of I.objs){const d=Math.hypot(o.x-px,o.z-pz);if(d>46)continue;if(d>7&&!visW(o.x,1.5,o.z,5))continue;")
# ---------- primeira pessoa com corpo ----------
rep("// cabeça\n {const hl0=","// cabeça\n if(!a.fp){const hl0=")
i0=s.index("if(!out&&!preview){const k=swingT>0?1-swingT/.3:0,bob=");i1=s.index("flush(w,h);M=[1,0,0,0,1,0,0,0,1,0,0,0]}",i0)+len("flush(w,h);M=[1,0,0,0,1,0,0,0,1,0,0,0]}")
s=s[:i0]+s[i1:]
rep("else{const bob=walk?Math.sin(T*9)*.05:0;lookAt([px,1.85+bob,z],[px,1.45+bob,z+5])}","else{const bob=walk?Math.sin(T*9)*.04:0;lookAt([px,1.9+bob,z-.4],[px,.7+bob,z+5])}")
rep(" if(out||preview){const c=LOOK(),"," if(true){const fp=!out&&!preview,c=LOOK(),")
rep("human(c,{sword:SWD(),swing:swingT/.3,run:1,","human(c,{fp,sword:SWD(),swing:swingT/.3,run:1,")
# ---------- dinos: de frente e andando ----------
rep("DNC[k]={j,P,an}}return DNC[k]}","for(const n in an){const A=an[n],cz=[];for(let f=0;f<A.nf;f++){let m=0;for(let v=0;v<j.nv;v++)m+=P[A.off+(f*j.nv+v)*3+2];cz.push(m/j.nv/1000)}A.cz=cz}DNC[k]={j,P,an}}return DNC[k]}")
rep("V.push([(d.P[a]+(d.P[b]-d.P[a])*u)/1000,(d.P[a+1]+(d.P[b+1]-d.P[a+1])*u)/1000,(d.P[a+2]+(d.P[b+2]-d.P[a+2])*u)/1000])}",
 "V.push([sg*(d.P[a]+(d.P[b]-d.P[a])*u)/1000,(d.P[a+1]+(d.P[b+1]-d.P[a+1])*u)/1000,sg*((d.P[a+2]+(d.P[b+2]-d.P[a+2])*u)/1000-oz)+oz*0])}")
rep("u=f-i,V=[];\n for(let v=0;v<nv;v++)","u=f-i,V=[],sg=MON3[k]?1:-1,oz=(anim==='walk'||anim==='run')&&A.cz?(A.cz[i]+(A.cz[i2]-A.cz[i])*u-A.cz[0]):0;\n for(let v=0;v<nv;v++)")
rep("dinoDraw(kind,col,kind==='lobo'?'run':'walk',T*(kind==='lobo'?1.3:.8)+ph*.1,true)","dinoDraw(kind,col,kind==='lobo'?'run':'walk',(a.stride!==undefined?a.stride/(kind==='lobo'?2.6:1.6):T*(kind==='lobo'?2.4:1.5))+ph*.05,true)")
# ---------- renderização ----------
rep("const dpr=Math.min(2,devicePixelRatio||1)","const dpr=Math.min(1.5,devicePixelRatio||1)")
rep("AMB=.4+.6*sunV();draw();hud();","AMB=.4+.6*sunV();if(!document.hidden&&!(menuCovers()))draw();hud();")
rep("let last=performance.now();function loop","function menuCovers(){const m=$('menu');return m&&m.style.display==='flex'&&!(paused&&PV.includes(page))}\nlet last=performance.now();function loop")
rep("beast(f.f,f.c,{walk:walk?1:0,phase:z*1.6,","beast(f.f,f.c,{stride:hs,walk:walk?1:0,phase:z*1.6,")
rep("beast(e.fruit.f,e.fruit.c,{walk:e.moving?1:0,phase:e.z*3,","beast(e.fruit.f,e.fruit.c,{stride:e.sd||0,walk:e.moving?1:0,phase:e.z*3,")
open('new15.html','w').write(s);print('ok')
