// ===== D: controles, dia/noite, barcos, acessórios, demonstração =====
let AMB=1,GT=0,god=false,mkE=null;
const sunV=()=>{const p=(GT/1200)%1;return Math.max(0,Math.min(1,.55+.7*Math.cos(p*6.2832)))};
const clockTxt=()=>{const p=(GT/1200)%1,hh=(12+p*24)%24,H=Math.floor(hh),Mi=Math.floor((hh-H)*60);return(sunV()<.25?'🌙 ':'☀ ')+String(H).padStart(2,'0')+':'+String(Mi).padStart(2,'0')};
function nightFx(w,h){{const c=document.getElementById('ctl'),m=document.getElementById('menu');if(c)c.style.visibility=(m&&m.style.display==='flex')?'hidden':'visible'}const s=sunV();AMB=.4+.6*s;if(s>.97)return;const a=1-s;g.fillStyle='rgba(12,22,70,'+(.42*a).toFixed(3)+')';g.fillRect(0,0,w,h);if(s<.55){g.fillStyle='#fff';g.globalAlpha=Math.min(1,(.55-s)*2.4);for(let i=0;i<38;i++){const x=(i*97.3)%w,y=(i*53.7)%(h*.38);g.fillRect(x,y,i%5?1.5:2.5,i%5?1.5:2.5)}g.fillStyle='#f4f1d8';g.beginPath();g.arc(w*.2,h*.12,16,0,7);g.fill();g.globalAlpha=1}}
const vib=ms=>{try{if(S.opt.vib&&navigator.vibrate)navigator.vibrate(ms)}catch(e){}};
function applyOpt(){document.body.classList.toggle('lefty',!!S.opt.lefty);document.documentElement.style.setProperty('--u',S.opt.u||1)}
const ctlOn=()=>!paused&&!sail_&&cut<=0&&!(isl&&isl.dlg)&&!document.getElementById('dlg');
const joyLeft=ev=>S.opt.lefty?ev.clientX>innerWidth*.5:ev.clientX<innerWidth*.5;
// barcos
const RB=[['Jangada Remendada','Bote de Pesca','Canoa Grande'],['Escuna Ligeira','Barca do Mercador','Veleiro Simples'],['Caravela Azul','Galera do Norte','Fragata Velha'],['Galeão Escarlate','Fragata Real','Nau Corsária'],['Dragão dos Mares','Fortaleza Veloz','Nau Fantasma'],['Leviatã Dourado','Rei das Ondas','Navio das Estrelas']];
const BPAL=[{sail:'#e8dcc0',gold:'#b98a3a',red:'#8a5a2b',wood:'#7a5a3a'},{sail:'#f3e6c4',gold:'#f2b632',red:'#c8283a',wood:'#7a4a24'},{sail:'#cfe6ff',gold:'#4da3ff',red:'#1f3b8f',wood:'#4a6a8a'},{sail:'#ffd6d6',gold:'#ff6a6a',red:'#8b1e1e',wood:'#6b2a2a'},{sail:'#d6ffe0',gold:'#2f9e5b',red:'#1f6b3a',wood:'#3d5a40'},{sail:'#e6d6ff',gold:'#9b6bff',red:'#4a2f8a',wood:'#3b2a5a'},{sail:'#1f1f26',gold:'#c8c8d0',red:'#b3122b',wood:'#2f2118'},{sail:'#fff0b0',gold:'#ffb02e',red:'#d9521f',wood:'#8a5a14'},{sail:'#a9ffd9',gold:'#59e0b0',red:'#2a8f7a',wood:'#1f4a44'},{sail:'#ffffff',gold:'#ffd23f',red:'#4fc3ff',wood:'#2a5a8a'}];
const rar=()=>{let r=Math.random()*100,k=0;while(k<5&&(r-=W[k])>=0)k++;return k};
function boatRoll(){const r=rar(),nm=rnd1(RB[r]);return{id:Date.now()+Math.random(),n:nm,r,hp:+(1+r*.2+Math.random()*.1).toFixed(2),atk:+(1+r*.14+Math.random()*.08).toFixed(2),coin:+(1+r*.18+Math.random()*.1).toFixed(2),pal:BPAL[Math.min(BPAL.length-1,r*2+(Math.random()*2|0))],p:Math.round([300,900,2800,9000,28000,90000][r]*(.8+Math.random()*.4))}}
const BOAT=()=>(S.boats||[])[S.boat]||null;
const boatTxt=b=>'Vida ×'+b.hp+' · Dano ×'+b.atk+' · Moedas ×'+b.coin;
// acessórios
const APR=[60,200,650,2000,6500,22000];
const ACC=[
 {id:'d1',n:'Turbante do Viajante',s:'chapeu',r:0,b:'deserto',v:4},{id:'d2',n:'Túnica do Deserto',s:'roupa',r:0,b:'deserto',v:{roupa:'#d9a05b',detalhe:'#8a5a2b',estilo:'casaco'}},
 {id:'s1',n:'Bandana da Selva',s:'chapeu',r:0,b:'selva',v:2},{id:'s2',n:'Colete de Caçador',s:'roupa',r:0,b:'selva',v:{roupa:'#2f7a3f',detalhe:'#8a5a2b',estilo:'colete'}},
 {id:'n1',n:'Gorro Branco',s:'chapeu',r:0,b:'neve',v:4},{id:'n2',n:'Casaco de Pele',s:'roupa',r:0,b:'neve',v:{roupa:'#e8eef8',detalhe:'#6b7d94',estilo:'casaco'}},
 {id:'v1',n:'Elmo de Ferro',s:'chapeu',r:0,b:'vulcao',v:6},{id:'v2',n:'Armadura Vulcânica',s:'roupa',r:0,b:'vulcao',v:{roupa:'#3b3f48',detalhe:'#ff7a1a',estilo:'armadura'}},
 {id:'p1',n:'Tricórnio do Campo',s:'chapeu',r:0,b:'pradaria',v:1},{id:'p2',n:'Colete do Fazendeiro',s:'roupa',r:0,b:'pradaria',v:{roupa:'#2f6bd8',detalhe:'#e8d3a8',estilo:'colete'}},
 {id:'x1',n:'Capa Vermelha',s:'capa',r:1,v:'#c0392b'},{id:'x2',n:'Capa Negra',s:'capa',r:2,v:'#1b1b22'},{id:'x3',n:'Capa Real',s:'capa',r:3,v:'#8b1e3f'},{id:'x4',n:'Capa Estelar',s:'capa',r:4,v:'#2f4b8f'},{id:'x5',n:'Manto Dourado',s:'capa',r:5,v:'#ffd23f'},
 {id:'x6',n:'Tapa-olho',s:'rosto',r:1,v:{tapa:true}},{id:'x7',n:'Barba de Marujo',s:'rosto',r:1,v:{barba:true}},{id:'x8',n:'Ombreiras de Ferro',s:'ombro',r:2,v:{ombreiras:true}},
 {id:'x9',n:'Chifres de Viking',s:'chapeu',r:2,v:3},{id:'xa',n:'Chapéu de Capitão',s:'chapeu',r:3,v:5},{id:'xb',n:'Casaco do Capitão',s:'roupa',r:3,v:{roupa:'#8b1e3f',detalhe:'#ffd23f',estilo:'casaco'}},{id:'xc',n:'Armadura do Almirante',s:'roupa',r:4,v:{roupa:'#8d96a6',detalhe:'#ffd23f',estilo:'armadura'}}];
const SLN={chapeu:'Chapéu',capa:'Capa',rosto:'Rosto',ombro:'Ombros',roupa:'Roupa'};
function LOOK(){const c=Object.assign({},S.ch);for(const s in S.wear||{}){const a=ACC.find(x=>x.id===S.wear[s]);if(!a)continue;if(s==='chapeu')c.chapeu=a.v;else if(s==='capa')c.capa=a.v;else Object.assign(c,a.v)}return c}
function accStock(b){const st=ACC.filter(a=>a.b===b);const pool=ACC.filter(a=>!a.b);for(let i=0;i<2;i++){const r=rar();let c=pool.filter(a=>a.r===Math.max(1,r)&&!st.includes(a));if(!c.length)c=pool.filter(a=>!st.includes(a));if(c.length)st.push(rnd1(c))}return st}
const GOLEM={};
// zumbis da noite
const ZB={deserto:['Múmia',{pele:'#e8dcc0',roupa:'#e8dcc0',detalhe:'#cdbf9a',estilo:'listras'}],selva:['Zumbi da Selva',{pele:'#6fa05a',roupa:'#4a5a3a',detalhe:'#2a3a22',estilo:'liso'}],neve:['Zumbi Gelado',{pele:'#9ec8e8',roupa:'#5a6a8a',detalhe:'#dfe9f5',estilo:'liso'}],vulcao:['Esqueleto Ardente',{pele:'#eae6d8',roupa:'#2a2020',detalhe:'#ff7a1a',estilo:'liso'}],pradaria:['Zumbi',{pele:'#7fae6a',roupa:'#5b4a3a',detalhe:'#3b2a22',estilo:'casaco'}]};
function monAt(M,x,zz,hm,dm,sz){const h=(30+S.ship*8)*(hm||1)*(1+Math.random()*.2);return{flash:0,x,z:zz,hx:x,hz:zz,y:0,h,max:h,d:(2+S.ship*.55)*(dm||1),b:false,size:M.s*(sz||1.5),cd:1,stun:0,dot:0,m:M,yaw:0,wan:Math.random()*6,ph:0}}
function zombM(b){const z=ZB[b],look=Object.assign(outfit(1),z[1],{chapeu:0,cabelo:'#1b1b1b',olho:'#ffdd55',capa:null,ombreiras:false,barba:false,tapa:false});return{k:'zumbi',n:z[0],c:'#7fae6a',s:.68,look,zomb:true}}
function nightStep(dt){const I=isl;if(!I)return;const s=sunV();I.nt=(I.nt||0)+dt;
 if(s<.22){if(I.nt>2.5&&E.filter(e=>e.m.zomb&&!e.dead).length<8){I.nt=0;const a=Math.random()*6.283,d=14+Math.random()*10;const e=monAt(zombM(I.b),I.px+Math.cos(a)*d,I.pz+Math.sin(a)*d,.8,.9,1);const rr=Math.hypot(e.x,e.z);if(rr>IR-2){e.x*=(IR-2)/rr;e.z*=(IR-2)/rr}e.hx=e.x;e.hz=e.z;E.push(e);if(!I.warned){I.warned=1;say('A noite caiu... mortos-vivos surgem na ilha!')}}}
 else if(s>.4){for(const e of E)if(e.m.zomb&&!e.dead){e.dead=true;e.gone=0;ghosts.push(e)}I.warned=0}}
// demonstração
function demoDo(k){const I=isl;
 if(k==='inim'){if(I){for(let i=0;i<3;i++){const a=Math.random()*6.283;const e=monAt(rnd1(I.B.mon),I.px+Math.cos(a)*9,I.pz+Math.sin(a)*9);E.push(e)}}else if(mkE){for(let i=0;i<3;i++){const foe=FOES[(Math.random()<.5?0:30)+Math.min(29,6+S.ship+(Math.random()*8|0))],t=Math.floor(foe.i/6);const e=mkE((25+S.ship*11)*(1+foe.i*.02),(3+S.ship*.9),false,foe,i,RANGED[foe.w]?'ranged':'melee');e.stage='fight';e.x=(i-1)*2.2;e.z=z+7+i;e.y=0;e.go=0;E.push(e)}}}
 else if(k==='giga'){if(I){const e=monAt(rnd1(I.B.mon),I.px+8,I.pz+8,7,2.2,3.4);e.m=Object.assign({},e.m,{n:'GIGANTE '+e.m.n});E.push(e)}}
 else if(k==='chefe'||k==='unico'){if(I)leaveIsland();isl=null;sail_=null;let s=S.ship;if(k==='chefe')s=Math.ceil((s+1)/5)*5;else{do{s++}while(s%4!==3||s%5===0)}S.ship=s;newShip();hp=maxHp()}
 else if(k==='dia')GT=0;else if(k==='noite')GT=600;
 else if(k==='god'){god=!god;say(god?'Invencível ligado':'Invencível desligado')}
 else if(k==='nivel'){S.lv+=10;hp=maxHp()}else if(k==='moedas'){S.coins+=100000}
 else if(k==='tudo'){S.accOwn=ACC.map(a=>a.id);S.boats=(S.boats||[]);for(let r=0;r<6;r++){let b=boatRoll();while(b.r!==r)b=boatRoll();S.boats.push(b)}}
 save()}
