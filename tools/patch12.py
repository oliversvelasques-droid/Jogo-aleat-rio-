import base64,json
s=open('new11.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b,1)
B=lambda p:base64.b64encode(open(p,'rb').read()).decode()
MC=open('/tmp/rm/mc/mocap.json').read()
W2=B('/home/claude/jr/models/armas2.glb')
DT=open('/home/claude/jr/models/dinos_trex.json').read();DR=open('/home/claude/jr/models/dinos_raptor.json').read()
i0=s.index("const h_=c.chapeu;",s.index("function stick(c,a)"));i1=s.index(" pop();pop();pop()}\nfunction human_old")
hats=s[i0:i1].replace("pop();pop();pop()}","").rstrip()
# ---------------- mocap ----------------
mc_js="""
// ===== animação por captura de movimento (biblioteca CC0) =====
const MCD=(()=>{const j=JSON.parse(String.raw`"""+MC+"""`),bin=atob(j.d),u=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)u[i]=bin.charCodeAt(i);const D=new Int16Array(u.buffer),o={};let off=0;for(const k in j.a){const n=j.a[k][0];o[k]={n,dur:j.a[k][1],d:D.subarray(off,off+n*72)};off+=n*72}return o})();
function mcPose(k,t,loop){const A=MCD[k];let f;if(loop){const L=A.n-1;f=(((t/A.dur)%1)+1)%1*L}else f=Math.max(0,Math.min(A.n-1,t/A.dur*(A.n-1)));const i=Math.floor(f),i2=Math.min(A.n-1,loop?(i+1)%(A.n-1):i+1),u=f-i,V=[];for(let v=0;v<24;v++){const a=(i*24+v)*3,b=(i2*24+v)*3;V.push([(A.d[a]+(A.d[b]-A.d[a])*u)/1000,(A.d[a+1]+(A.d[b+1]-A.d[a+1])*u)/1000,(A.d[a+2]+(A.d[b+2]-A.d[a+2])*u)/1000])}return V}
const v3n=v=>{const l=Math.hypot(v[0],v[1],v[2])||1;return[v[0]/l,v[1]/l,v[2]/l]},v3x=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
function basis(o,r,u,f){mul([r[0],u[0],f[0],r[1],u[1],f[1],r[2],u[2],f[2],o[0],o[1],o[2]])}
function animFor(c,a){const sw=a.swing||0,w=a.walk||0,fist=a.sword&&a.sword.fist;
 if(a.dead){const A=MCD.death;return['death',Math.min(A.dur,(a.gone||0)*1.5),false]}
 if(a.castp!==undefined)return['cast',a.castp,false];
 if(a.armsUp)return['castidle',T,true];
 if(sw>0){const k=1-sw;if(a.sword&&!fist||(a.weapon&&!RANGED[a.weapon]&&a.weapon!=='bomba'))return['swatk',(.12+.62*k)*MCD.swatk.dur,false];if(a.sword&&fist)return['punch1',k*MCD.punch1.dur,false];return['punch2',k*MCD.punch2.dur,false]}
 if(a.aim&&!a.noArm)return['aim',MCD.aim.dur,false];
 if(a.flashHit)return['hit',.12,false];
 if(w>0)return[a.run?'run':'walk',T*(a.run?1.15:1.05)+(a.phase||0)*.13,true];
 if(a.sword&&!fist||(a.weapon&&!RANGED[a.weapon]))return['swidle',T+(a.phase||0)*.2,true];
 return['idle',T*.9+(a.phase||0)*.3,true]}
function stickM(c,a){a=a||{};const[an,t,lp]=animFor(c,a),V=mcPose(an,t,lp),K=c.stk||c.roupa||'#15171c',D=c.detalhe||'#8a5a22',HC=c.hatc||'#1b1b22',lo=a.lod===1,n=lo?5:7,dk=mix(K,'#000000',.5),hero=c.stk==='#15171c',wp=a.weapon||'',blink=(T+(a.phase||0)*.7)%3.3<.13;
 const[H,NB,HC_,shR,elR,wrR,shL,elL,wrL,hipR,knR,anR,hipL,knL,anL,tR,tL,lat,up,hu,haR,hsR,haL,hsL]=V;
 push();
 for(const[h,k,an_,tt]of[[hipR,knR,anR,tR],[hipL,knL,anL,tL]]){segment(h,k,.055,.05,K,{},n);segment(k,an_,.05,.044,K,{},n);ball(k[0],k[1],k[2],.056,.056,.056,K,{},6,3);ball(an_[0]+tt[0]*.09,an_[1]-.015+tt[1]*.09,an_[2]+tt[2]*.09,.07,.05,.13,dk,{},7,4)}
 segment(H,NB,.085,.07,K,{},n);ball(H[0],H[1],H[2],.095,.075,.085,K,{},7,4);segment(shL,shR,.048,.048,K,{},n);
 // referencial do tronco
 {const f=v3n(v3x(lat,up));push();basis(H,lat,up,f);
  if(hero&&!lo){tube(.105,.105,.06,'#6b4a2a',{},8);box(0,.02,.105,.07,.05,.02,'#ffd23f',{bias:-.3});face([[-.12,.03,.11],[.0,.03,.11],[-.06,-.3,.12]],'#2b2b33',{bias:-.2});face([[.0,.03,.11],[.12,.03,.11],[.07,-.26,.12]],'#2b2b33',{bias:-.2});face([[-.1,.03,-.11],[.1,.03,-.11],[0,-.32,-.12]],'#2b2b33',{bias:-.2})}
  if(c.capa){const f_=Math.sin(T*4)*.08;face([[-.2,.6,-.12],[.2,.6,-.12],[.38,-.45,-.4+f_],[-.38,-.45,-.4+f_]],c.capa)}
  pop()}
 for(const[s,sh,el,wr,ha,hs]of[[1,shR,elR,wrR,haR,hsR],[-1,shL,elL,wrL,haL,hsL]]){if(s<0&&a.noArm)continue;
  segment(sh,el,.045,.04,K,{},n);segment(el,wr,.04,.036,K,{},n);ball(sh[0],sh[1],sh[2],.06,.06,.06,K,{},6,3);ball(wr[0]+ha[0]*.03,wr[1]+ha[1]*.03,wr[2]+ha[2]*.03,.066,.066,.066,K,{},6,4);
  push();const y=[-ha[0],-ha[1],-ha[2]],z0=v3n(hs),dd_=z0[0]*y[0]+z0[1]*y[1]+z0[2]*y[2],zz=v3n([z0[0]-y[0]*dd_,z0[1]-y[1]*dd_,z0[2]-y[2]*dd_]),x=v3x(y,zz);
  basis(wr,x,y,zz);
  if(s>0&&wp){move(0,-.05,0);weapon(wp,a)}
  if(s>0&&a.sword&&!a.sword.fist){move(0,-.06,0);rx(HOLDX);drawSword(a.sword)}
  if(s<0&&hero&&!wp&&!(a.sword&&!a.sword.fist)){push();move(0,-.07,0);tube(.026,.03,.09,'#9aa3b0',{},5);segment([0,0,0],[0,-.1,.06],.02,.02,'#cfd6e0',{},4);segment([0,-.1,.06],[0,-.2,0],.02,.012,'#cfd6e0',{},4);pop()}
  if(s<0&&wp==='escudo'){move(-.1,.08,0);ry(-1.2);ball(0,0,.06,.3,.36,.06,'#8d96a6',{},10,5);ball(0,0,.12,.11,.13,.05,D,{},8,4)}
  if(s<0&&wp==='adaga'){move(0,-.05,0);rx(1.7);tube(.03,.03,.1,'#5b3b22',{},5);move(0,.1,0);tube(.05,0,.32,'#dfe6ef',{},4)}
  pop()}
 // cabeça
 {const hl0=v3n(lat),hd=v3n(hu),dd=hl0[0]*hd[0]+hl0[1]*hd[1]+hl0[2]*hd[2],hl=v3n([hl0[0]-hd[0]*dd,hl0[1]-hd[1]*dd,hl0[2]-hd[2]*dd]),f=v3n(v3x(hl,hd));
  segment(NB,HC_,.04,.045,K,{},6);push();basis(HC_,hl,hd,f);rx(a.nod||0);
  ball(0,0,0,.24,.26,.23,K,{},lo?7:10,lo?5:7);
  for(const s of[-1,1]){if(c.tapa&&s<0){ball(-.1,.04,.205,.085,.08,.03,'#0d0d10',{bias:-.45},8,4);segment([-.24,.12,.1],[.22,.17,.12],.016,.016,'#8b1e1e',{bias:-.3},3)}else eye(s*.1,.04,.19,.085,'#111111',blink||a.dead,a.glow);
   if(!hero&&a.angry!==false){push();move(s*.1,.15,.2);rz(s*.42);box(0,0,0,.15,.035,.03,dk,{bias:-.35});pop()}}
  if(a.shout)ball(0,-.12,.21,.06,.05,.02,'#111111',{bias:-.3},6,3);
  """+hats+"""
  pop()}
 pop()}
"""
rep("function human(c,a){return stick(c,a)}","const HOLDX=1.57;\n"+mc_js+"function human(c,a){return stickM(c,a)}")
# ---------------- armas ----------------
W2JS="""
const W2B='"""+W2+"""';let W2P=null;const W2C={};
function w2Tris(i){if(!W2P)W2P=glbParse(W2B);if(!W2C[i]){const L=glbBake({nodes:W2P.nodes,meshes:W2P.meshes,roots:W2P.roots.filter(r=>W2P.nodes[r].name==='w'+i)});for(const f of L)f.t=f.t.map(p=>[-p[0],p[1],-p[2]]);W2C[i]=L}return W2C[i]}
SW.push({n:'Lança do Caçador',r:2,m:1.9,p:1500,st:'lanca',col:'#c3cad6',L:1.5,w:.05,reach:1.6,spd:1.25,d:'Alcance longo: acerta de mais longe, mas é lenta.',mod:3,sc:1},
 {n:'Martelo Duplo',r:3,m:2.7,p:3600,st:'martelo',col:'#9aa3b0',L:1,w:.2,spd:1.6,s:.35,k:1,d:'Pesado e lento. Atordoa e acerta dois inimigos.',mod:5,sc:1},
 {n:'Adaga Veloz',r:1,m:.85,p:600,st:'adaga',col:'#dfe6ef',L:.5,w:.05,spd:.55,c:.22,d:'Rápida e crítica. Golpes curtos em sequência.',mod:2,sc:1});
const FIST={n:'Punhos',r:0,m:1,fist:true,L:0,w:0,col:'#ffffff',d:'Sem espada: soco esticado de longe.'};
const swModel=sd=>sd.mod!==undefined?sd.mod:(sd.st==='larga'||sd.st==='serrilhada')?1:sd.st==='florete'?6:(sd.st==='curva'||sd.st==='lua')?4:sd.st==='katana'?0:(SW.indexOf(sd)%2?4:0);
function drawSwordNew(sd){if(sd.fist)return;const m=swModel(sd),col=sd.col||'#c7ccd6',gl=!!sd.glow,gd=sd.guard||'#d9a520',gr=sd.grip||'#8a5a2b',sc=sd.sc||Math.max(.75,Math.min(1.5,(sd.L||.7)/.75));
 const C={steel:col,lsteel:mix(col,'#ffffff',.45),dsteel:mix(col,'#000000',.4),gold:gd,lwood:gr,dwood:mix(gr,'#000000',.4)};push();scale(sc);for(const f of w2Tris(m)){const bl=f.mat==='steel'||f.mat==='lsteel'||f.mat==='dsteel';face(f.t,C[f.mat]||f.col,{glow:gl&&bl})}pop()}
"""
rep("function swordTris(i){",W2JS+"function swordTris(i){")
rep("function drawSword(sd){const si=SW.indexOf(sd);if(si>=0){for(const f of swordTris(si))face(f.t,f.col,{glow:f.mat.startsWith('luz')});return}","function drawSword(sd){if(sd.fist)return;return drawSwordNew(sd);const si=SW.indexOf(sd);if(si>=0){for(const f of swordTris(si))face(f.t,f.col,{glow:f.mat.startsWith('luz')});return}")
rep("const SWD=()=>SW[(page==='swshop'&&viewSw!=null)?viewSw:(S.sw||0)]||SW[0];","const SWD=()=>(page==='swshop'&&viewSw!=null)?(SW[viewSw]||SW[0]):(S.sw===-1?FIST:(SW[S.sw||0]||SW[0]));")
# ---------------- ataque: sem soco com espada + combo ----------------
rep("if(e&&Math.hypot(e.x-px,e.z-z)<3.2){cdA=.42;swingT=.3;slash(e);","{const sd_=SWD();if(!sd_.fist){cdA=.42*(sd_.spd||1);swingT=.3;combo=(T-lastSw<.9?combo+1:0)%3;lastSw=T;if(e&&Math.hypot(e.x-px,e.z-z)<3.2+(sd_.reach||0)){slash(e);{const f_=fruit();if(f_)burst(e.x,1.3,e.z-.3,f_.c,8+f_.r*3)}}return}}\n if(e&&Math.hypot(e.x-px,e.z-z)<3.2){cdA=.42;swingT=.3;slash(e);")
rep("let castT=0,trailT=0;","let castT=0,trailT=0,combo=0,lastSw=-9;")
# primeira pessoa: pose de combo + rastro
rep("push();move(0,.02,.04);rx(.55+k*1.6);drawSword(SWD());pop();pop()}","push();move(0,.02,.04);swPose(swingT>0?1-swingT/.3:0,combo);drawSword(SWD());pop();pop()}")
rep("function swordTris(i){","""function swPose(s,c){if(!(swingT>0)){rx(.55);return}const e=s*s*(3-2*s),b=Math.sin(s*3.1416);
 if(c===0){move(.5-1.05*e,.25-.45*e,.3*b);rz(.95-2*e);rx(.3+1.4*e)}
 else if(c===1){move(-.6+1.2*e,.1-.2*e,.3*b);rz(-.95+2*e);rx(.3+1.3*e)}
 else{move(0,.6-1.05*e,.4*b);rx(-.6+2.5*e);rz(.15*b)}}
function swTrail(){if(!(swingT>0)||SWD().fist)return;const s=1-swingT/.3,sd=SWD(),col=sd.col||'#ffffff',c=combo,P=u=>c===0?[.75-1.6*u,.65-1.1*u+.2*Math.sin(u*3.14),1.5]:c===1?[-.8+1.7*u,.55-1*u+.2*Math.sin(u*3.14),1.5]:[.05*Math.sin(u*6),.95-1.4*u,1.55+.2*Math.sin(u*3.14)];
 for(let i=0;i<10;i++){const u0=Math.max(0,s-.55)+i*(Math.min(1,s+.02)-Math.max(0,s-.55))/10,u1=u0+(Math.min(1,s+.02)-Math.max(0,s-.55))/10;if(u1>s+.03)break;const a=P(u0),b=P(u1),al=Math.min(1,(u1-(s-.55))*1.8)*.75*(1-Math.max(0,s-.8)*3);face([a,b,[b[0]*.7,b[1]*.7-.18,b[2]-.35],[a[0]*.7,a[1]*.7-.18,a[2]-.35]],col,{glow:true,a:Math.max(0,al),bias:-.6})}}
function swordTris(i){""")
rep("if(punch<=0){push();move(ax,-.42+bob,1);","swTrail();if(punch<=0){push();move(ax,-.42+bob,1);")
# punhos nas telas de espadas
rep("if(p==='swown'){el('h1','Minhas espadas');","if(p==='swown'){el('h1','Minhas espadas');card('✊ Punhos','Sem espada: soco esticado de longe',RC[0],S.sw===-1?'Em uso':'Usar',S.sw===-1,()=>{S.sw=-1;save();menu('swown')});")
# o ataque agora usa a animação de captura; o tempo de golpe fica maior
rep("swing:swingT/.3,walk:walk&&!cine&&!preview?1:0,phase:z*2.4,","swing:swingT/.3,run:1,castp:castT>0?Math.min(.49,(.9-castT)*.6):undefined,walk:walk&&!cine&&!preview?1:0,phase:z*2.4,")
# inimigos: animação de morte e golpe
rep("move(0,.15*k,0);rx(-1.5*k);alpha=Math.max(0,1-(e.gone-.5)*2)}","alpha=Math.max(0,1-(e.gone-.8)*1.6)}")
rep("dead:e.gone!==undefined,lean:e.flash>0?-.3:0,","dead:e.gone!==undefined,gone:e.gone,flashHit:0,lean:0,")
# ---------------- dinossauros ----------------
DJ="""
const DNJ={trex:String.raw`"""+DT+"""`,lobo:String.raw`"""+DR+"""`},DNC={};
function dinoGet(k){if(!DNC[k]){const j=JSON.parse(DNJ[k]),bin=atob(j.p),u=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)u[i]=bin.charCodeAt(i);const P=new Int16Array(u.buffer),an={};let off=0;for(const n in j.anims){an[n]={nf:j.anims[n],off};off+=j.anims[n]*j.nv*3}DNC[k]={j,P,an}}return DNC[k]}
function dinoDraw(k,col,anim,t,loop){const d=dinoGet(k),A=d.an[anim]||d.an.idle,nv=d.j.nv,f=loop?(((t%1)+1)%1)*A.nf:Math.min(A.nf-1,Math.max(0,t)*(A.nf-1)),i=Math.floor(f),i2=loop?(i+1)%A.nf:Math.min(A.nf-1,i+1),u=f-i,V=[];
 for(let v=0;v<nv;v++){const a=A.off+(i*nv+v)*3,b=A.off+(i2*nv+v)*3;V.push([(d.P[a]+(d.P[b]-d.P[a])*u)/1000,(d.P[a+1]+(d.P[b+1]-d.P[a+1])*u)/1000,(d.P[a+2]+(d.P[b+2]-d.P[a+2])*u)/1000])}
 const M_=k==='trex'?[col,'#181818',mix(col,'#ffffff',.3),'#a8454e',mix(col,'#ffffff',.55)]:[col,'#181818',mix(col,'#ffffff',.38)];
 for(const f_ of d.j.faces)face([V[f_[0]],V[f_[1]],V[f_[2]]],M_[f_[3]]||col)}
"""
rep("const BST={",DJ+"const BST={")
rep(" push();move(X,Y,Z);rx(RX);ry(RY);rz(RZ);if(SC!==1)scale(SC);beast0(kind,col,{...a,roar:a.roar||hit>.3||st==='breath'&&hit>.1});pop();",
 " if(kind==='trex'||kind==='lobo'){push();const sc_=kind==='trex'?1.35:1.5;scale(sc_);if(sw>0)dinoDraw(kind,col,'attack',k,false);else if(w>0)dinoDraw(kind,col,kind==='lobo'?'run':'walk',T*(kind==='lobo'?1.3:.8)+ph*.1,true);else dinoDraw(kind,col,'idle',T*.5,true);pop()}else{push();move(X,Y,Z);rx(RX);ry(RY);rz(RZ);if(SC!==1)scale(SC);beast0(kind,col,{...a,roar:a.roar||hit>.3||st==='breath'&&hit>.1});pop()}")
rep('"n": "Lobo"','"n": "Raptor"')
open('new12.html','w').write(s)
print(len(s))
