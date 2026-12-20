// ===== batalha: navio do jogador, navio inimigo, abordagem, IA e falas =====
const ZE=()=>len+23.5,PLX=1.8,PY=.65;
let eship=null,COV=[],CAN=[],intro=null,uni=null,side='navy',orderT=8;
const navB=()=>{let b=26,d=99;for(const v of[16,20,24,26]){const e=Math.abs(v-len);if(e<d){d=e;b=v}}return b};
const STL=['Fácil','Normal','Difícil','Perigoso','Mortal'];
const BK={navy:['Em nome da Marinha!','Rendam-se, piratas!','Protejam o convés!','Sem piedade!'],pir:['Esse barco é nosso!','Passa o ouro!','Ao ataque, rapazes!','Hoje tem saque!']};
const UN=[
 {n:'Corvo Negro',side:'pir',pal:{sail:'#26262e',gold:'#9aa0aa',red:'#b3122b',wood:'#2f2118'},f:f=>f.w==='sabre'||f.w==='pistola'||f.w==='adaga',cap:'Barba de Corvo'},
 {n:'Galeão Real',side:'navy',pal:{sail:'#f6f9ff',gold:'#4da3ff',red:'#1f3b8f',wood:'#6b7d94'},f:f=>true,cap:'Comodoro Aurora'},
 {n:'Nau dos Arqueiros',side:'navy',pal:{sail:'#dff5e6',gold:'#2f9e5b',red:'#1f6b3a',wood:'#4d6b52'},f:f=>f.w==='arco'||f.w==='mosquete'||f.w==='pistola',cap:'Capitã Falcão'},
 {n:'Barco Fantasma',side:'pir',pal:{sail:'#a9ffd9',gold:'#59e0b0',red:'#2a8f7a',wood:'#2b4a44'},f:f=>true,cap:'Capitão Névoa'},
 {n:'Dragão Dourado',side:'pir',pal:{sail:'#ffd23f',gold:'#ff7a1a',red:'#8b1e1e',wood:'#6b3a14'},f:f=>f.w==='machado'||f.w==='martelo'||f.w==='escudo'||f.w==='bomba',cap:'Imperatriz Brasa'},
 {n:'Fortaleza Flutuante',side:'navy',pal:{sail:'#c3cbd8',gold:'#8d96a6',red:'#3b3f48',wood:'#3d4552'},f:f=>f.w==='canhao'||f.w==='lanca'||f.w==='escudo'||f.w==='mosquete',cap:'Almirante Ferro'}];
function bark(e,t){if(e.say&&e.say.t>.4)return;e.say={s:t,t:2.4}}
function goTo(e,tx,tz,sp,dt){const dx=tx-e.x,dz=tz-e.z,d=Math.hypot(dx,dz);if(d<.12)return true;const m=Math.min(d,sp*dt);e.x+=dx/d*m;e.z+=dz/d*m;e.yaw=Math.atan2(dx,dz);e.moving=true;return false}
function newShip(){shots=[];punch=0;punchHit=null;z=2;E=[];fx=[];ghosts=[];sc={t:-9,kind:'',fx:-1};const s=S.ship,boss=s%5===0;len=boss?26:16+Math.random()*10|0;orderT=7;
 uni=!boss&&s%4===3?UN[Math.floor(s/4)%UN.length]:null;
 const nb=navB(),kk=(len+23)/(nb+23),Wz=q=>-10+(q+10)*kk;COV=[];CAN=[];
 for(let q=5,i=0;q<nb;q+=5.5,i++){const sg=i%2?1:-1;CAN.push({x:-sg*3.35,z:Wz(q),u:null});if(i%3<2)COV.push({x:sg*3.4,z:Wz(q),u:null})}
 COV.push({x:3.0,z:Wz(nb*.38),u:null,m:1},{x:-3.0,z:Wz(nb*.8),u:null,m:1});
 const mk=(h,d,b,foe,i,role)=>{const tier=b?4:Math.floor(foe.i/6);return{flash:0,stage:'deck',go:1.3+i*1.15,bx:-10+i*3.3,bz:ZE()+(i%2?1.5:-1.5),x:-80,z:ZE(),y:0,h,max:h,d,c:'#a63a3a',b,cd:1.5,stun:0,dot:0,foe,look:outfit(tier),size:b?1.9:1+tier*.045,role,seed:Math.random()*6.28,yaw:Math.PI,form:0,rush:0,bk:5+Math.random()*8}};
 let T0='Navio '+s,bn=null;
 if(boss){const N=['Capitão Barrica','Madame Coral','Ferrolho','Conde Neblina','Almirante Trovão','Imperador Leviatã'],i=(s/5-1)%6,foe=FOES[[24,55,21,53,29,59][i]];side='boss';bn=N[i];T0='Chefe · '+bn;E.push(mk(250+s*s*2.5,6+s*1.2,true,foe,0,'melee'))}
 else{side=uni?uni.side:(Math.random()<.5?'navy':'pir');if(uni)T0=uni.n+' · '+uni.cap;const navy=side==='navy',max=Math.min(29,3+Math.floor(s*1.2)),min=Math.max(0,max-8),n=3+(Math.random()*2|0)+Math.min(3,Math.floor(s/8));
  for(let i=0;i<n;i++){let foe,t=0;do{foe=FOES[(navy?0:30)+min+(Math.random()*(max-min+1)|0)];t++}while(uni&&!uni.f(foe)&&t<40);const k=1+foe.i*.02;let role=RANGED[foe.w]?'ranged':'melee';if(foe.w==='canhao'||(foe.w==='bomba'&&Math.random()<.5))role='cannon';E.push(mk((25+s*11)*k*(uni?1.15:1),(3+s*.9)*(1+foe.i*.012)*(uni?1.1:1),false,foe,i,role))}
  if(navy&&E.length>2){const L0=E.reduce((a,b)=>b.foe.i>a.foe.i?b:a);L0.role='leader'}}
 const tiers=E.map(e=>e.b?5:Math.floor(e.foe.i/6)),avg=tiers.reduce((a,b)=>a+b,0)/tiers.length,st=Math.max(1,Math.min(5,Math.round(1+avg*.9+E.length*.12+s/30+(boss?1.5:0)+(uni?.6:0)))),cnt={};E.forEach(e=>cnt[e.foe.n]=(cnt[e.foe.n]||0)+1);
 intro={title:T0,stars:st,label:STL[st-1],list:Object.entries(cnt).map(([n,c])=>c+'× '+n).join(' · ')};
 eship={x:-70,plank:0};cut=6.2;sc={kind:'i',dur:6.2,fx:-1,hit:false,targets:[]};
 hp=Math.max(hp,maxHp()*.7)}
function introStep(el){if(!eship)return;const a=Math.min(1,Math.max(0,(el-.4)/2.8));eship.x=-70*Math.pow(1-a,2.2);eship.plank=Math.min(1,Math.max(0,(el-3.4)/1.2))}
function introCam(el){const L=(a,b,k)=>a+(b-a)*k,e=k=>k*k*(3-2*k);if(el<3.4){const k=e(el/3.4);lookAt([L(11,9,k),L(8.5,6.5,k),L(-6,len*.25,k)],[L(-3,0,k),2.6,len+14])}else{const k=e(Math.min(1,(el-3.4)/2.8));lookAt([L(9,0,k),L(6.5,1.85,k),L(len*.25,z,k)],[0,L(2.6,1.45,k),L(len+14,z+5,k)])}}
function introBanner(w,h,el){if(el<2.4)return;const k=Math.min(1,(el-2.4)*3),fade=Math.min(1,(sc.dur-el)*2.5);g.save();g.globalAlpha=k*fade;const y0=h*.16;g.fillStyle='#000c';g.fillRect(0,y0,w,h*.2);g.fillStyle='#ffd23f';g.fillRect(0,y0,w,3);g.fillRect(0,y0+h*.2-3,w,3);
 g.textAlign='center';g.lineWidth=5;g.strokeStyle='#000';g.fillStyle='#fff';let fs=24;g.font='900 24px system-ui';while(g.measureText(intro.title).width>w-24&&fs>13){fs--;g.font='900 '+fs+'px system-ui'}g.strokeText(intro.title,w/2,y0+34);g.fillText(intro.title,w/2,y0+34);
 g.font='800 17px system-ui';const star='★'.repeat(intro.stars)+'☆'.repeat(5-intro.stars),t2='Perigo: '+star+'  '+intro.label;g.fillStyle=['#8fe58f','#cfe58f','#ffd23f','#ff9d3b','#ff4d4d'][intro.stars-1];g.strokeText(t2,w/2,y0+62);g.fillText(t2,w/2,y0+62);
 g.font='700 13px system-ui';g.fillStyle='#e6eef8';g.lineWidth=3;const wds=('Inimigos: '+intro.list).split(' '),lines=[''];for(const x of wds){if(g.measureText(lines[lines.length-1]+' '+x).width>w-30)lines.push('');lines[lines.length-1]+=(lines[lines.length-1]?' ':'')+x}
 lines.slice(0,3).forEach((l,i)=>{g.strokeText(l,w/2,y0+86+i*17);g.fillText(l,w/2,y0+86+i*17)});g.restore()}
// IA dos inimigos
function aiStep(dt){const px=0;
 for(const e of E)if(e.stage==='deck'&&eship){e.x=eship.x+e.bx;e.z=e.bz}
 if(cut>0)return;
 const L0=E.find(e=>!e.dead&&e.role==='leader'&&e.stage==='fight');
 if(L0){orderT-=dt;
  if(!L0.ord&&orderT<=0){const fol=E.filter(e=>!e.dead&&e!==L0&&e.foe.m&&e.stage==='fight'&&e.role==='ranged');
   if(fol.length){bark(L0,'Formação!');L0.ord='form';L0.ordT=3.4;fol.forEach((e,i)=>{e.form=i+1;if(e.cv){e.cv.u=null;e.cv=null}})}
   else{bark(L0,'Avançar!');L0.ord='rush';L0.ordT=4;E.forEach(e=>{if(!e.dead&&e.foe.m&&e.role==='melee')e.rush=4})}
   orderT=12+Math.random()*4}
  else if(L0.ord==='form'){L0.ordT-=dt;if(L0.ordT<=0){bark(L0,'Atirar!');for(const e of E)if(e.form)e.volley=.15+.13*e.form;L0.ord='fire';L0.ordT=1.8}}
  else if(L0.ord==='fire'){L0.ordT-=dt;if(L0.ordT<=0){bark(L0,'Recarregar!');for(const e of E)e.form=0;L0.ord=null}}
  else if(L0.ord==='rush'){L0.ordT-=dt;if(L0.ordT<=0)L0.ord=null}}
 else for(const e of E)e.form=0;
 for(const e of E){if(e.dead)continue;
  if(e.dot>0){e.dot-=dt;e.h-=atk()*.5*dt;if(e.h<=0)hurt(e,1)}
  if(e.say)e.say.t-=dt;if(e.stun>0){e.stun-=dt;e.moving=false;continue}e.moving=false;
  if(e.stage==='deck'){e.go-=dt;if(e.go<=0){e.stage='queue';bark(e,e.foe.m?'À abordagem!':'Ao ataque!')}continue}
  if(e.stage==='queue'){const tz=ZE()-4.3;if(Math.hypot(PLX-e.x,tz-e.z)<2.2)e.y+=(PY-e.y)*Math.min(1,dt*6);if(goTo(e,PLX,tz,2.7,dt))e.stage='plank';continue}
  if(e.stage==='plank'){e.y=PY;if(goTo(e,PLX,len+8,2.5,dt)){e.stage='fight';e.cd=1+Math.random()}continue}
  e.y=Math.max(0,e.y-3*dt);e.bk-=dt;if(e.bk<=0){e.bk=9+Math.random()*8;bark(e,rnd1(e.foe.m?BK.navy:BK.pir))}
  const dz=e.z-z,dist=Math.hypot(e.x-px,dz),rg=RANGED[e.foe.w],sp=e.rush>0?2.6:1.5;if(e.rush>0)e.rush-=dt;e.hid=false;e.near=false;
  const weave=Math.max(-3.2,Math.min(3.2,Math.sin(T*1.1+e.seed)*2.6));
  if(e.role==='melee'){if(dist>1.9)goTo(e,weave,z+1.7,sp,dt);e.near=dist<2.6;if(e.near){e.cd-=dt;if(e.cd<=0){e.cd=1.3;damage(e.d)}}}
  else if(e.role==='leader'){if(dz>6.5||dz<4)goTo(e,Math.sin(T*.5)*2,z+5.4,1.7,dt);e.near=false}
  else if(e.role==='cannon'){if(!e.cn){e.cn=CAN.filter(c=>!c.u).sort((a,b)=>Math.abs(a.z-e.z)-Math.abs(b.z-e.z))[0];if(e.cn){e.cn.u=e;bark(e,'Virem o canhão!')}}
   if(e.cn){const c=e.cn;if(goTo(e,c.x*.78,c.z,2.2,dt)||Math.hypot(c.x*.78-e.x,c.z-e.z)<.3){e.cd-=dt;e.near=false;e.yaw=Math.atan2(-e.x,z-e.z);if(e.cd<=0){e.cd=3.6;bark(e,'Fogo!');burst(c.x,.8,c.z+.8,'#ff9d3b',14);shots.push({x:c.x,y:.9,from:c.z,k:0,dur:.55,d:e.d*2.2,w:'canhao'})}}}
   else{if(dist>6)goTo(e,weave,z+5,sp,dt);e.cd-=dt;if(e.cd<=0){e.cd=3;shots.push({x:e.x,y:1.3*e.size,from:e.z,k:0,dur:.6,d:e.d,w:'bomba'})}}}
  else{ // ranged
   if(e.form){const t=L0||e;e.near=true;e.hid=false;goTo(e,t.x,t.z+1.4*e.form,3.2,dt);if(e.volley>0){e.volley-=dt;if(e.volley<=0)shots.push({x:e.x,y:1.35*e.size,from:e.z,k:0,dur:.55,d:e.d*.9,w:e.foe.w})}}
   else{if(!e.cv){const c=COV.filter(c=>!c.u&&c.z+1>z+3).sort((a,b)=>Math.abs(a.z-e.z)-Math.abs(b.z-e.z))[0];if(c){c.u=e;e.cv=c}}
    if(e.cv){const c=e.cv,peek=e.cd<.8,off=peek?(c.x>0?-.8:.8):0;goTo(e,c.x+off,c.z+.95,2.4,dt);e.hid=!peek;e.near=peek;e.cd-=dt;if(e.cd<=0){e.cd=2.4+Math.random()*1.2;shots.push({x:e.x,y:1.35*e.size,from:e.z,k:0,dur:.55,d:e.d*.85,w:e.foe.w})}}
    else{if(dist>Math.min(rg,7)+.5)goTo(e,weave,z+Math.min(rg,7),sp,dt);e.near=dz<rg;e.cd-=dt;if(e.cd<=0&&e.near){e.cd=2.3;shots.push({x:e.x,y:1.35*e.size,from:e.z,k:0,dur:.55,d:e.d*.85,w:e.foe.w})}}}}
  if(!e.moving&&e.stage==='fight')e.yaw=Math.atan2(px-e.x,z-e.z)}}
