import re
s=open('new3.html',encoding='utf8').read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)>=1,a[:60]
    s=s.replace(a,b,cnt)
ai=open('ship_ai.js',encoding='utf8').read()
# remove old newShip
i=s.index('function newShip(){');e_=' hp=Math.max(hp,maxHp()*.7)}\n';j=s.index(e_,i)+len(e_)
s=s[:i]+ai+s[j:]
# glb skip param
rep("function glbSlices(g,flip){const tr=glbBake(g),S=3,sl={};for(const f of tr){","function glbSlices(g,flip,skip){const tr=glbBake(g),S=3,sl={};for(const f of tr){if(skip&&skip.has(f.part))continue;")
# hurt
rep("function hurt(e,d){if(e.dead)return;e.h-=d;","function hurt(e,d){if(e.dead)return;if(e.hid)d*=.35;e.h-=d;")
rep("if(e.h<=0){e.dead=true;","if(e.h<=0){if(e.cv)e.cv.u=null;if(e.cn)e.cn.u=null;e.dead=true;")
# step: enemy loop
m=re.search(r" for\(const e of E\)\{if\(e\.dead\)continue;if\(e\.dot>0\).*?\n  const d=e\.z-z;.*?\n",s);assert m
s=s.replace(m.group(0)," aiStep(dt);\n",1)
rep("if(cut>0){cut-=dt;const el=sc.dur-cut;E.forEach(e=>e.moving=false);","aiStep(0);if(cut>0){cut-=dt;const el=sc.dur-cut;E.forEach(e=>e.moving=false);if(sc.kind==='i')introStep(el);")
rep("if(cut<=0){sc={kind:'',fx:-1}}","if(cut<=0){if(eship){eship.x=0;eship.plank=1}sc={kind:'',fx:-1}}")
rep("else if(z>=len&&!E.length){","else if(!E.length){eship=null;")
# draw
rep("else if(out)lookAt([1.6,4.3,z-7.8],[0,1.4,z+3]);","else if(cine&&sc.kind==='i'){introCam(el)}else if(out)lookAt([1.6,4.3,z-7.8],[0,1.4,z+3]);")
rep("if(behind(e.z,40))continue;shadow(e.x,e.z,.55*s);push();move(e.x,0,e.z);ry(3.1416);scale(s);","if(behind(e.z,75))continue;shadow(e.x,e.z,.55*s);push();move(e.x,e.y||0,e.z);ry(e.yaw??3.1416);scale(s);")
rep("const bar=Math.min(1,el*5)*h*.1;$('msg').textContent='';g.fillStyle='#000';g.fillRect(0,0,w,bar);g.fillRect(0,h-bar,w,bar);","const bar=Math.min(1,el*5)*h*.1;$('msg').textContent='';g.fillStyle='#000';g.fillRect(0,0,w,bar);g.fillRect(0,h-bar,w,bar);if(sc.kind==='i')introBanner(w,h,el);")
rep("const show=isS?el>.25&&el<1.8:el>1.9;","const show=isS?el>.25&&el<1.8:(isT&&el>1.9);")
# balões de fala (depois das placas de vida)
rep(" if(cine){\n  if((isS&&el<1.7)"," if(!cine)for(const e of E){if(!e.say||e.say.t<=0||e.dead)continue;const v=screen([e.x,e.size*3.1,e.z],w,h);if(!v)continue;g.font='800 12px system-ui';g.textAlign='center';const tw=g.measureText(e.say.s).width+14,bx=Math.max(tw/2+4,Math.min(w-tw/2-4,v[0])),by=v[1]-22;g.globalAlpha=Math.min(1,e.say.t*3);g.fillStyle='#fff';g.strokeStyle='#000';g.lineWidth=2;g.beginPath();g.roundRect(bx-tw/2,by-12,tw,22,8);g.fill();g.stroke();g.fillStyle='#111';g.fillText(e.say.s,bx,by+3);g.globalAlpha=1}\n if(cine){\n  if((isS&&el<1.7)")
# scenery
a=s.index(" const[nm,nb]=navio(),k=");b=s.index("// tela de navegação")
new=''' const[nm,nb]=navio(),k=(len+23)/(nb+23);
 push();move(0,0,-10);mul([1,0,0,0,1,0,0,0,k,0,0,0]);move(0,0,10);glbDrawSlices(nm,null,80);pop();
 if(eship&&!sail_){const pal=uni?uni.pal:side==='boss'?{sail:'#8d3aa8',gold:'#c0394f',red:'#2a0f36',wood:'#3b1648'}:side==='navy'?{sail:'#f2f6ff',gold:'#4da3ff',red:'#1f3b8f',wood:'#566579'}:{sail:'#2a2a33',gold:'#aab0ba',red:'#c8283a',wood:'#4b3020'};
  if(!NAVE)NAVE=glbSlices(glbParse(NAV[20]),true,SKIPE);push();move(eship.x,0,ZE());ry(Math.PI/2);move(0,0,-11.5);glbDrawAll(NAVE,pal);pop();
  if(eship.plank>0){const z0=ZE()-4.3,z1=len+8,zz=z0+(z1-z0)*eship.plank,zc=(z0+zz)/2,zl=Math.abs(zz-z0);box(PLX,PY-.1,zc,1.5,.1,zl,'#a9783c');for(const sx of[-.72,.72])segment([PLX+sx,PY+.25,z0],[PLX+sx,PY+.25,zz],.03,.03,'#d9a520',{},4)}}}
let NAVE=null;const SKIPE=new Set(['Pilar','Barra','Tabua','Faixa','Corda','Aro','Moldura','Janela','Carreta','Barril','Caixote','Tampa','Boca','Lanterna','Raio','Verga']);
function glbDrawAll(m,ov){for(const k in m.sl)for(const f of m.sl[k])face(f.t,ov&&ov[f.mat]||f.col)}
'''
s=s[:a]+new+s[b:]
open('new4.html','w',encoding='utf8').write(s);print(len(s))
