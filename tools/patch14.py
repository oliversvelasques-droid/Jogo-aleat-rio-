import base64,json
s=open('new13.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b,1)
B=lambda p:base64.b64encode(open(p,'rb').read()).decode()
R='/home/claude/jr/'
SFXF=['boulder','bstop','spikes','spikes2','nova','tornado','water','wind','windstop']
SFXD=','.join("%s:'%s'"%(n,B(R+'tools/sfx/%s.mp3'%n)) for n in SFXF)
CVB=B(R+'models/cove_c.glb');SWT=B(R+'models/swords.glb')
MJ={k:open(R+'models/monst_%s.json'%v).read() for k,v in dict(wolfm='wolf',slime='slime',mimic='mimic').items()}
# ---------------- bloco de código novo ----------------
CVN="Anchor Barrels Buoy Cannon Cannonball_Pile Coconuts Cove_Sign Cove_Tavern Crab Crate_Stack Flag_Pole Fort_Wall Gold_Pile Lantern_Post Message_Bottle Palm_Tree_A Palm_Tree_B Palm_Tree_Bent Parrot_Perch Pier_4m Pirate_Ship Rock_Arch Rope_Coil Rowboat Sea_Rocks Sea_Turtle Seagull Ship_Wheel Shovel Treasure_Chest Watch_Tower".split()
cvn=','.join('%s:%d'%(n,i) for i,n in enumerate(CVN))
SW2=[
('Lâmina de Cristal','#9fd8ff',{'c':.1},'Cristais que cantam quando cortam o vento.'),
('Vela do Farol','#ffd9a0',{'b':1},'Uma chama pequena que nunca se apaga.'),
('Sabre de Engrenagens','#d9c3a0',{'s':.15},'Cada golpe gira as engrenagens do relojoeiro.'),
('Lâmina Elemental','#9fe8ff',{'b':1,'c':.1},'Pedra, fogo e gelo presos no mesmo aço.'),
('Espada de Cogumelo','#e8c8a0',{'v':.05},'Cresceu sozinha numa caverna úmida.'),
('Rapieira Líquida','#8fd6ff',{'spd':.8},'Fina como uma gota, veloz como a maré.'),
('Presa do Polvo','#ff9ccf',{'s':.2},'Tentáculos seguram o inimigo no lugar.'),
('Lâmina Veiada','#b9d6ff',{'v':.06},'Veias de luz correm pelo fio.'),
('Espada Florida','#ffb3d9',{'v':.08},'Um girassol no punho, um espinho na ponta.'),
('Víbora','#9cff7a',{'b':1,'c':.12},'A serpente morde antes de você piscar.'),
('Neon Azul','#3fa9ff',{'c':.2},'Brilha nas noites mais escuras do mar.'),
('Lâmina Trançada','#e8e0c8',{'k':1},'Tecida fio por fio por um velho artesão.'),
('Bengala Oculta','#c3c7cd',{'c':.25},'Parece uma bengala. Não é.'),
('Vassoura da Bruxa','#caa6ff',{'v':.1},'Varre o convés e varre inimigos.'),
('Agulha Paranormal','#b9a6ff',{'s':.25},'Sussurra o nome de quem ela acerta.'),
('Concha Afiada','#ffd2c2',{'k':1},'Guarda o barulho do mar no fio.'),
('Lâmina de Fumaça','#cfd6e0',{'c':.2,'v':.05},'Corta antes de aparecer.'),
('Prisma Geométrico','#6fb7ff',{'c':.3},'Ângulos perfeitos, golpes perfeitos.'),
('Herança do Capitão','#ffe6a0',{'v':.1,'c':.1},'Passou de capitão em capitão por gerações.'),
('Folha de Jade','#7fe08a',{'spd':.7,'c':.15},'Leve como uma folha, corta como a geada.'),
('Lanterna Cortante','#ffd23f',{'b':1,'s':.15},'Ilumina o caminho e queima quem entra nele.'),
('Chifre do Cervo','#e8d3a2',{'k':1,'s':.2},'Duas pontas, dois alvos.'),
('Corrente Sombria','#9aa3b0',{'reach':1,'k':1},'Alcance longo e pancada pesada.'),
('Lâmina de Coral','#ff8f8f',{'v':.12},'A vida do recife escorre pelo fio.'),
('Teia Mortal','#d0d0d8',{'s':.3},'Quem é acertado fica preso.'),
('Espada de Madeira','#c39a5a',{'spd':.7},'Simples, leve e surpreendentemente rápida.'),
('Lâmina Estampada','#dfe6ef',{'c':.2,'k':1},'Padrões antigos que ninguém decifra.'),
('Assimétrica','#ffb870',{'c':.25,'v':.08},'Nada nela faz sentido, tudo nela funciona.'),
('Lâmina da Coroa','#ffd23f',{'c':.2,'v':.12,'k':1},'Forjada para quem manda no convés.'),
('Lâmina da Caveira','#f2f2f2',{'c':.3,'v':.15,'b':1},'O último golpe de muitos piratas.')]
sw2js=json.dumps([[n,c,e,d] for n,c,e,d in SW2],ensure_ascii=False)
NEW="""
// ===== pacotes CC0: Pirate Cove, Swordtember, monstros, efeitos sonoros =====
const CVB='"""+CVB+"""';
const SWT='"""+SWT+"""';
let CVP=null;const CVC={};const CVN={"""+cvn+"""};
function cvTris(n){const i=CVN[n];if(!CVP)CVP=glbParse(CVB);if(!CVC[i]){const L=glbBake({nodes:CVP.nodes,meshes:CVP.meshes,roots:CVP.roots.filter(r=>CVP.nodes[r].name==='c'+i)});const ox=(i%8)*6,oz=Math.floor(i/8)*6;for(const f of L)f.t=f.t.map(p=>[-p[0]+ox,p[1],-p[2]+oz]);CVC[i]=L}return CVC[i]}
function cvD(n,x,y,z,r,s){push();move(x,y,z);if(r)ry(r);if(s&&s!==1)scale(s);for(const f of cvTris(n))face(f.t,f.col);pop()}
let SWP2=null;const SW2C={};
function sw2Tris(i){if(!SWP2)SWP2=glbParse(SWT);if(!SW2C[i]){const L=glbBake({nodes:SWP2.nodes,meshes:SWP2.meshes,roots:SWP2.roots.filter(r=>SWP2.nodes[r].name==='x'+i)});for(const f of L)f.t=f.t.map(p=>[-p[0],p[1],-p[2]]);SW2C[i]=L}return SW2C[i]}
const SW2=JSON.parse(String.raw`"""+sw2js+"""`);
// monstros animados (Code-Built Props)
const MON3={wolfm:1,slime:1,mimic:1},MSC={wolfm:1.5,slime:3.4,mimic:2.2},MST={wolfm:1.8,slime:.7,mimic:.9};
function mon3(e){const k=e.m.k;let an='idle',t=T*.45+e.ph*.05,lp=true;
 if(e.gone!==undefined){an='death';t=Math.min(1,e.gone*1.3);lp=false}
 else if(e.near&&e.cd<.5){an='attack';t=1-e.cd/.5;lp=false}
 else if(e.moving){an='walk';t=(e.sd||0)/(MST[k]*e.size*MSC[k]);lp=true}
 push();scale(MSC[k]);dinoDraw(k,e.m.c,an,t,lp);pop()}
// efeitos sonoros (SquigglyFish, CC0)
const SFXD={"""+SFXD+"""};let AC=null;const SFXB={};
function sfxInit(){try{if(!AC)AC=new(window.AudioContext||window.webkitAudioContext)();if(AC.state==='suspended')AC.resume();for(const n in SFXD)if(SFXB[n]===undefined){SFXB[n]=null;const bin=atob(SFXD[n]),u=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)u[i]=bin.charCodeAt(i);AC.decodeAudioData(u.buffer,x=>{SFXB[n]=x},()=>{})}}catch(e){}}
function sfx(n,v,r){try{if(S.opt.sfx===false||!AC||!SFXB[n])return;const b=AC.createBufferSource(),g=AC.createGain();b.buffer=SFXB[n];b.playbackRate.value=(r||1)*(.96+Math.random()*.08);g.gain.value=(v||1)*(S.opt.sv??.8);b.connect(g);g.connect(AC.destination);b.start()}catch(e){}}
addEventListener('pointerdown',sfxInit);
const SFXP={tiro:['boulder',1,1],explosao:['spikes',1,1],investida:['wind',1,1],chuva:['water',1,1],raio:['tornado',.9,1.2],puxar:['windstop',1,.9],congelar:['nova',1,1],veneno:['water',.8,.7],cura:['nova',.7,1.4],escudo:['bstop',.9,.8]};
function sfxPow(k,m){const a=SFXP[k];if(a)sfx(a[0],a[1],a[2]);if(m>=3){sfx('tornado',.9,.8);sfx('nova',.8,.7)}}
// ilha: decoração e baús
function decoD(o){let x=o.x,z=o.z,y=o.y||0,r_=o.ry||0;
 if(o.anim==='crab'){x+=Math.sin(T*.8+o.x)*.7;r_=1.57}
 else if(o.anim==='turtle'){const a=T*.15+o.z;x+=Math.cos(a)*1.6;z+=Math.sin(a)*1.6;r_=-a-1.57}
 else if(o.anim==='gull'){const a=T*.45+o.x;x=o.x+Math.cos(a)*5;z=o.z+Math.sin(a)*5;y=6.5+Math.sin(T*1.3+o.z)*.6;r_=-a}
 cvD(o.n,x,y,z,r_,o.s)}
function chestD(o){push();move(o.x,0,o.z);ry(o.ry||0);scale(o.s||1);for(const f of cvTris('Treasure_Chest'))face(f.t,f.col);
 if(!o.open)ring(0,.05,0,1.15,.07,'#ffd23f',.45+.25*Math.sin(T*3));else{push();move(.95,0,.3);for(const f of cvTris('Gold_Pile'))face(f.t,f.col);pop()}pop()}
const MIMM={k:'mimic',c:'#d3af87',s:.55,n:'Mímico'};
function openChest(c){c.open=1;if(c.mimic){const e=monAt(MIMM,c.x,c.z,2.4,1.4,1.5);e.near=false;E.push(e);say('Era um Mímico!');sfx('boulder',1,.7);shake=.5;burst(c.x,1,c.z,'#ffd23f',20)}
 else{const g=Math.round(70+S.ship*22);S.coins+=g;S.xp+=8+S.ship;save();say('Baú: +'+g+' moedas!');sfx('water',.7,1.7);burst(c.x,1,c.z,'#ffd23f',26)}}
"""
rep("const HFIX={boot:'#3a2416',buckle:'#ffd23f'};",NEW+"const HFIX={boot:'#3a2416',buckle:'#ffd23f'};")
rep("const FIST={n:'Punhos'","SW2.forEach(([n,col,eff,d],i)=>{const m=Math.round((.9+i*.19)*100)/100;SW.push(Object.assign({n,r:1+Math.floor(i/6),m,p:Math.round(m*m*450/50)*50,st:'reta',col,L:1,w:.1,sc:1,mod:100+i,d},eff))});\nconst FIST={n:'Punhos'")
# monstros: dados + dinoDraw
rep("const DNJ={","const DNJ={wolfm:String.raw`"+MJ['wolfm']+"`,slime:String.raw`"+MJ['slime']+"`,mimic:String.raw`"+MJ['mimic']+"`,")
rep("const M_=k==='trex'?","const M_=MON3[k]?d.j.mats.map(h=>mix(h,col,.3)):k==='trex'?")
# espadas novas
rep("function drawSwordNew(sd){if(sd.fist)return;","function drawSwordNew(sd){if(sd.fist)return;if(sd.mod>=100){push();scale(sd.sc||1);for(const f of sw2Tris(sd.mod-100))face(f.t,f.col);pop();return}")
# props do convés
i0=s.index("function propsD(){");i1=s.index("\nlet NAVE=null;")
s=s[:i0]+"function propsD(){COV.forEach((c,i)=>{const x=c.x,zz=c.z;if(c.m)cvD('Fort_Wall',x,0,zz,0,.9);else if(i%3===1)cvD('Barrels',x,0,zz,i*.7,1.1);else cvD('Crate_Stack',x,0,zz,i%2?.3:-.25,1.15)})}"+s[i1:]
# sons
rep("function power(kind,m){const f=fruit(),","function power(kind,m){sfxPow(kind,m);const f=fruit(),")
rep("sp=0;px=0;third=3.6;","sp=0;sfx('wind',.9,.6);px=0;third=3.6;")
rep("cut=3.2;px=0;tr=18;trCd=35;third=0;","cut=3.2;px=0;tr=18;trCd=35;third=0;sfx('tornado',1,.7);")
rep("function slash(e){const sd=SWD(),mult=sd.m;","function slash(e){sfx('bstop',.35,1.8+Math.random()*.5);const sd=SWD(),mult=sd.m;")
rep("shake=.3;vib(25)}}","shake=.3;vib(25);sfx('boulder',.45,1.6)}}")
rep("if(e.cast<=0){shake=.8;flash=.35;","if(e.cast<=0){sfx('spikes2',.9,.9);shake=.8;flash=.35;")
# opções
rep("el('b','Tamanho dos botões');","el('button','Efeitos sonoros: '+(S.opt.sfx===false?'desligados':'ligados'),()=>{S.opt.sfx=S.opt.sfx===false;save();menu('opt')});el('b','Volume dos efeitos: '+Math.round((S.opt.sv??.8)*100)+'%');{const r=document.createElement('input');r.type='range';r.min=0;r.max=100;r.value=Math.round((S.opt.sv??.8)*100);r.oninput=()=>{S.opt.sv=r.value/100;r.previousSibling.textContent='Volume dos efeitos: '+r.value+'%'};r.onchange=()=>{save();sfx('boulder',1,1.2)};m.append(r)}el('b','Tamanho dos botões');")
# ---- ilhas
rep("{k:'lobo',c:'#3f6b3a',s:.6,n:'Lobo da Selva'},{k:'komodo',c:'#2f7a3f',s:.6,n:'Salamandra Gigante'}","{k:'wolfm',c:'#7aa05f',s:.8,n:'Lobo da Selva'},{k:'komodo',c:'#2f7a3f',s:.6,n:'Salamandra Gigante'},{k:'slime',c:'#6fd06a',s:.55,n:'Gosma da Selva'}")
rep("{k:'lobo',c:'#dfe9f5',s:.65,n:'Lobo Branco'},{k:'touro',c:'#9fb7d9',s:.55,n:'Bisão Gelado'}","{k:'wolfm',c:'#ffffff',s:.85,n:'Lobo Branco'},{k:'touro',c:'#9fb7d9',s:.55,n:'Bisão Gelado'},{k:'slime',c:'#a8dcff',s:.55,n:'Gosma Gélida'}")
rep("{k:'lobo',c:'#8a8f98',s:.6,n:'Lobo Cinzento'},{k:'touro',c:'#7a5a3a',s:.5,n:'Javali Bravo'}","{k:'wolfm',c:'#a3a7af',s:.8,n:'Lobo Cinzento'},{k:'touro',c:'#7a5a3a',s:.5,n:'Javali Bravo'},{k:'slime',c:'#8fe07a',s:.55,n:'Gosma do Campo'}")
rep("{k:'caranguejo',c:'#d98a4a',s:.55,n:'Caranguejo-de-areia'}]","{k:'caranguejo',c:'#d98a4a',s:.55,n:'Caranguejo-de-areia'},{k:'slime',c:'#e8c47c',s:.55,n:'Gosma da Areia'}]")
rep("{k:'touro',c:'#5a2a2a',s:.55,n:'Touro Infernal'}]","{k:'touro',c:'#5a2a2a',s:.55,n:'Touro Infernal'},{k:'slime',c:'#ff7a3a',s:.55,n:'Gosma de Magma'}]")
rep("objs.push({k:'casa',x:Math.cos(a)*d,z:6+Math.sin(a)*d*.8,r:2.6,ry:-a+1.57,s:1+r()*.2})","objs.push({k:i===2?'taverna':'casa',x:Math.cos(a)*d,z:6+Math.sin(a)*d*.8,r:i===2?3:2.6,ry:-a+1.57,s:1+r()*.2})")
rep(" return{b,name,seed,objs,npcs,mon,px:0,pz:-IR+6,"," {const D=(n,x,zz,ry_,s_,rad,y_)=>objs.push({k:'deco',n,x,z:zz,ry:ry_||0,s:s_||1,r:rad||0,y:y_||0});\n  D('Barrels',-4.2,-IR+3.6,.3,1,.8);D('Crate_Stack',-6,-IR+2.5,-.4,1,.9);D('Rope_Coil',-2,-IR+2,.5,1);D('Anchor',5.4,-IR+2.4,.6,1.1,.5);D('Cannonball_Pile',6.4,-IR+3.8,0,1.4,.4);\n  D('Lantern_Post',-2.6,-IR+5.6,0,1,.3);D('Lantern_Post',3.4,-IR+7,0,1,.3);D('Rowboat',-11,-IR+5.5,.5,1.3,1.2);D('Cove_Sign',-1.6,-IR+8.6,.2,1,.4);D('Buoy',7,-IR-1.5,0,1,0,-.2);D('Flag_Pole',.3,2.2,0,1,.3);D('Parrot_Perch',-7,12.5,0,1,.3);\n  objs.push({k:'deco',n:'Watch_Tower',x:-15,z:-IR+10,ry:.5,s:1.3,r:1.6,y:0});\n  for(let i=0;i<3;i++){const a=r()*6.283,d=IR-3;objs.push({k:'deco',n:'Crab',x:Math.cos(a)*d,z:Math.sin(a)*d,ry:r()*6,s:1.7,r:0,y:0,anim:'crab'})}\n  for(let i=0;i<2;i++){const a=r()*6.283,d=IR-3.5;objs.push({k:'deco',n:'Sea_Turtle',x:Math.cos(a)*d,z:Math.sin(a)*d,ry:0,s:1.8,r:0,y:0,anim:'turtle'})}\n  for(let i=0;i<4;i++){const a=r()*6.283,d=r()*18;objs.push({k:'deco',n:'Seagull',x:Math.cos(a)*d,z:Math.sin(a)*d,ry:0,s:1.6,r:0,y:0,anim:'gull'})}\n  for(let i=0;i<5;i++){const a=i/5*6.283+r();objs.push({k:'deco',n:'Sea_Rocks',x:Math.cos(a)*(IR+2.2),z:Math.sin(a)*(IR+2.2),ry:r()*6,s:2.2,r:0,y:-.2})}\n  {const a=r()*6.283;objs.push({k:'deco',n:'Rock_Arch',x:Math.cos(a)*(IR-5),z:Math.sin(a)*(IR-5),ry:a+1.57,s:2.4,r:0,y:0})}\n  for(let i=0;i<2;i++){let x,zz,t=0;do{const a=r()*6.283,d=15+r()*(IR-20);x=Math.cos(a)*d;zz=Math.sin(a)*d;t++}while((Math.hypot(x,zz-6)<13||zz<-IR+10)&&t<30);const ry_=r()*6;objs.push({k:'bau',x,z:zz,r:.8,s:1.1,ry:ry_,open:0,mimic:r()<.3});D('Shovel',x+1.5,zz-.8,r()*6,1.3,0)}\n  if(b==='deserto'||b==='pradaria'||b==='selva')for(let i=0;i<6;i++){const a=r()*6.283,d=15+r()*8,x=Math.cos(a)*d,zz=6+Math.sin(a)*d*.8;if(Math.hypot(x,zz+IR)<8)continue;objs.push({k:'deco',n:['Palm_Tree_A','Palm_Tree_B','Palm_Tree_Bent'][i%3],x,z:zz,ry:r()*6,s:.85,r:.6,y:0});if(i%2)D('Coconuts',x+1.2,zz+.6,r()*6,1.5,0)}}\n return{b,name,seed,objs,npcs,mon,px:0,pz:-IR+6,")
# desenho na ilha
rep("if(o.k==='casa')houseD(o,B,I.b);else if(d<40)treeD(o,B)","if(o.k==='casa')houseD(o,B,I.b);else if(o.k==='taverna')cvD('Cove_Tavern',o.x,0,o.z,o.ry,o.s);else if(o.k==='deco'){if(d<(o.anim==='gull'?60:38))decoD(o)}else if(o.k==='bau'){if(d<38)chestD(o)}else if(d<40)treeD(o,B)")
rep("box(0,-.15,-IR-.4,1.5,.1,3.2,'#a9783c');","cvD('Pier_4m',0,-.5,-IR-.6,1.5708,1.1);cvD('Pirate_Ship',Math.sin(T*.02)*80,-.6+Math.sin(T*.8)*.15,IR+75,3.14+Math.sin(T*.02)*.3,3.2);")
rep("if(o.k==='palma'){const bend=","if(o.k==='palma'){cvD(['Palm_Tree_A','Palm_Tree_B','Palm_Tree_Bent'][Math.floor((o.ry||0)*7)%3],0,0,0,0,.8);pop();return;const bend=")
rep("if(e.gone!==undefined){const k=Math.min(1,e.gone*2.5);rx(-1.3*k);","if(e.gone!==undefined){const k=Math.min(1,e.gone*2.5);if(!MON3[e.m.k])rx(-1.3*k);")
rep("else beast(e.m.k,e.m.c,{walk:e.moving?1:0,phase:e.ph,roar:e.near,","else if(MON3[e.m.k])mon3(e);else beast(e.m.k,e.m.c,{walk:e.moving?1:0,phase:e.ph,roar:e.near,")
rep("const s=e.m.zomb?2.3:3.1;e.x+=dx/d*s*dt;e.z+=dz/d*s*dt;e.moving=true}","const s=e.m.zomb?2.3:e.m.k==='slime'?1.9:e.m.k==='mimic'?2.6:3.1;e.x+=dx/d*s*dt;e.z+=dz/d*s*dt;e.moving=true;e.sd=(e.sd||0)+s*dt}")
rep("e.cd-=dt;e.near=true;if(e.cd<=0){e.cd=1.4;damage(e.d)}}else e.near=false}","e.cd-=dt;e.near=true;if(e.cd<=.25&&!e.hd){e.hd=1;damage(e.d)}if(e.cd<=0){e.cd=1.4;e.hd=0}}else e.near=false}")
rep("e.z+=ez/ed*1.2*dt;e.yaw=Math.atan2(ex,ez);e.moving=true;e.ph+=dt*3}","e.z+=ez/ed*1.2*dt;e.yaw=Math.atan2(ex,ez);e.moving=true;e.sd=(e.sd||0)+1.2*dt;e.ph+=dt*3}")
# baús: interação + dica
rep("[0];if(!n)return;\n n.talk=1;","[0];const ch=isl.objs.filter(o=>o.k==='bau'&&!o.open&&Math.hypot(o.x-isl.px,o.z-isl.pz)<2.8).sort((a,b)=>Math.hypot(a.x-isl.px,a.z-isl.pz)-Math.hypot(b.x-isl.px,b.z-isl.pz))[0];if(ch&&(!n||Math.hypot(ch.x-isl.px,ch.z-isl.pz)<Math.hypot(n.x-isl.px,n.z-isl.pz))){openChest(ch);return}if(!n)return;\n n.talk=1;")
rep("const near=I.npcs.find(n=>Math.hypot(n.x-I.px,n.z-I.pz)<3);$('bp').textContent=near?'Falar: '+near.n:'Interagir';$('bp').disabled=!near;","const near=I.npcs.find(n=>Math.hypot(n.x-I.px,n.z-I.pz)<3),chn=I.objs.find(o=>o.k==='bau'&&!o.open&&Math.hypot(o.x-I.px,o.z-I.pz)<2.8);$('bp').textContent=near?'Falar: '+near.n:chn?'Abrir baú':'Interagir';$('bp').disabled=!(near||chn);")
open('new14.html','w').write(s);print('ok',len(s))
