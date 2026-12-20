// ===== ilhas: biomas, vilas, monstros, andar/pular/interagir =====
let isl=null,jv=[0,0],jid=null,jbase=null,cdrag=null;
const mulb=a=>()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const BIO={
 deserto:{n:'Deserto',gd:['#e8c47c','#dfb768','#efd08f'],edge:'#f6e2a8',sky:['#3d9ae0','#ffe6b0'],sea:'#2aa6c9',pal:['#d9a05b','#c0392b','#e8d3a2','#8a5a2b'],roof:'#c9803a',wall:'#e8cf9a',
  pre:['Ka','Za','Sa','Ra','Ha','Ta','Mi'],suf:['hara','ssar','dune','mirah','kesh','zul'],
  mon:[{k:'komodo',c:'#c9a24b',s:.6,n:'Lagarto da Areia'},{k:'caranguejo',c:'#d98a4a',s:.55,n:'Caranguejo-de-areia'}],
  obj:['cacto','cacto','palma','rocha','rocha'],say:['O sol aqui castiga, viajante. Beba água.','Dizem que há um tesouro enterrado sob as dunas.','Cuidado com os lagartos ao anoitecer.']},
 selva:{n:'Selva',gd:['#3f9a4a','#368a42','#4aa857'],edge:'#c9d58a',sky:['#2f9ad6','#bfeede'],sea:'#1fa6a0',pal:['#2f7a3f','#e0a21b','#8a5a2b','#c0392b'],roof:'#6b8f3a',wall:'#8a5a2b',
  pre:['Tu','Mo','Ya','Pa','Ku','Be','Lo'],suf:['mara','kuru','pana','tuli','boro','vena'],
  mon:[{k:'lobo',c:'#3f6b3a',s:.6,n:'Lobo da Selva'},{k:'komodo',c:'#2f7a3f',s:.6,n:'Salamandra Gigante'}],
  obj:['selva','selva','selva','palma','rocha'],say:['A selva engole quem não conhece as trilhas.','Ouvi rugidos vindos do meio das árvores.','Nossa vila é segura, mas a mata não.']},
 neve:{n:'Neve',gd:['#eef6ff','#e1eefa','#f7fbff'],edge:'#bcd9f0',sky:['#5e9fd8','#e9f3ff'],sea:'#3c88b8',pal:['#4da3ff','#c0392b','#e8eef8','#6b7d94'],roof:'#e8eef8',wall:'#b9c9db',
  pre:['Is','Fro','Nor','Sil','Ber','Hel','Aur'],suf:['heim','vik','gard','fjord','nes','holm'],
  mon:[{k:'lobo',c:'#dfe9f5',s:.65,n:'Lobo Branco'},{k:'touro',c:'#9fb7d9',s:.55,n:'Bisão Gelado'}],
  obj:['pinheiro','pinheiro','pinheiro','rocha'],say:['Entre perto do fogo, está um frio de rachar.','Os lobos brancos descem quando a neve engrossa.','Ninguém vence o inverno sozinho.']},
 vulcao:{n:'Vulcão',gd:['#4a3434','#3d2a2a','#563b3b'],edge:'#2a1a1a',sky:['#2a1030','#d4603a'],sea:'#6b2a2a',pal:['#ff7a1a','#222831','#8a2f1a','#ffd23f'],roof:'#3b3f48',wall:'#6b4a4a',
  pre:['Ig','Ur','Za','Ba','Kra','Mor','Dra'],suf:['gorn','zak','tharr','magma','kol','dur'],
  mon:[{k:'trex',c:'#8a2f1a',s:.4,n:'Raptor de Magma'},{k:'touro',c:'#5a2a2a',s:.55,n:'Touro Infernal'}],
  obj:['lava','rocha','rocha','espinho'],say:['O vulcão ronca desde ontem. Isso não é bom.','A lava traz riquezas, e também a morte.','Só os fortes ficam aqui.']},
 pradaria:{n:'Pradaria',gd:['#6cc04a','#62b543','#78cd55'],edge:'#e8d9a0',sky:['#3b8fd9','#d6f1ff'],sea:'#1f8fc0',pal:['#c0392b','#2f6bd8','#e0a21b','#8a5a2b'],roof:'#a63a3a',wall:'#e8d3a8',
  pre:['Al','Bri','Cam','Fen','Wil','Dor','Ver'],suf:['wood','dale','mere','brook','field','ton'],
  mon:[{k:'lobo',c:'#8a8f98',s:.6,n:'Lobo Cinzento'},{k:'touro',c:'#7a5a3a',s:.5,n:'Javali Bravo'}],
  obj:['carvalho','carvalho','carvalho','rocha'],say:['Boa colheita este ano, graças ao céu.','Os lobos andam rondando o bosque.','Se for à floresta, leve uma espada afiada.']}};
const BIOK=Object.keys(BIO);
function islName(b,r){const B=BIO[b];return'Ilha '+B.pre[Math.floor(r()*B.pre.length)]+B.suf[Math.floor(r()*B.suf.length)]}
const IR=34;
function genIsland(b,seed){const r=mulb(seed),B=BIO[b],objs=[],npcs=[],mon=[];
 const name=islName(b,r);
 // casas da vila
 const nh=5;for(let i=0;i<nh;i++){const a=i/nh*6.283+.4,d=9+r()*1.5;objs.push({k:'casa',x:Math.cos(a)*d,z:6+Math.sin(a)*d*.8,r:2.6,ry:-a+1.57,s:1+r()*.2})}
 // natureza
 for(let i=0;i<70;i++){const a=r()*6.283,d=15+r()*(IR-17),x=Math.cos(a)*d,zz=Math.sin(a)*d;if(Math.hypot(x,zz-6)<14)continue;if(zz<-IR+6&&Math.abs(x)<8)continue;const k=B.obj[Math.floor(r()*B.obj.length)];objs.push({k,x,z:zz,r:k==='rocha'||k==='lava'?1.1:.7,s:.8+r()*.7,ry:r()*6})}
 for(let i=0;i<14;i++){const a=r()*6.283,d=3+r()*10;objs.push({k:'flor',x:Math.cos(a)*d,z:6+Math.sin(a)*d,r:0,s:1,ry:0,c:B.pal[Math.floor(r()*B.pal.length)]})}
 // npcs
 const oc=()=>{const o=outfit(1);o.roupa=B.pal[Math.floor(r()*B.pal.length)];o.chapeu=b==='deserto'?4:b==='neve'?3:rnd1([0,2,4]);return o};
 npcs.push({n:'Aldeão',x:-2.5,z:5,yaw:.5,look:oc(),t:'v'},{n:'Curandeira',x:3,z:7.5,yaw:-.6,look:oc(),t:'c'},{n:'Marujo do Cais',x:2.5,z:-IR+4.2,yaw:3.1,look:oc(),t:'m'});
 // monstros
 const ns=S.ship,nm=7;for(let i=0;i<nm;i++){const a=r()*6.283,d=17+r()*(IR-21),M=B.mon[i%B.mon.length],x=Math.cos(a)*d,zz=Math.sin(a)*d;if(Math.hypot(x,zz-6)<14)continue;const h=(30+ns*8)*(1+r()*.3);mon.push({flash:0,x,z:zz,hx:x,hz:zz,y:0,h,max:h,d:2+ns*.55,b:false,size:M.s*1.5,cd:1,stun:0,dot:0,m:M,yaw:r()*6,wan:r()*6,ph:0})}
 return{b,name,seed,objs,npcs,mon,px:0,pz:-IR+6,py:0,vy:0,yaw:0,cy:0,ph:0,dlg:null,moving:false,B}}
function enterIsland(b,seed){seed=seed||(Math.random()*1e9|0);isl=genIsland(b,seed);E=isl.mon;ghosts=[];fx=[];shots=[];sail_=null;cut=0;sc={kind:'',fx:-1};tr=0;walk=false;third=0;paused=false;eship=null;$('menu').style.display='none';page=undefined;hp=Math.max(hp,maxHp()*.8);say('Você chegou à '+isl.name+' · '+BIO[b].n)}
function leaveIsland(){isl=null;E=[];ghosts=[];save();sail_={t:3.6,ship:S.ship};closeDlg()}
function closeDlg(){const d=$('dlg');if(d)d.remove();if(isl)isl.dlg=null}
function showDlg(title,text,btns){closeDlg();const d=document.createElement('div');d.id='dlg';d.style.cssText='position:fixed;left:10px;right:10px;bottom:90px;background:#081a33ee;border:2px solid #ffd23f;border-radius:14px;padding:12px;z-index:5';d.innerHTML='<b style="color:#ffd23f">'+title+'</b><div style="margin:6px 0 10px">'+text+'</div>';const r=document.createElement('div');r.className='row';for(const[t,f]of btns){const b=document.createElement('button');b.textContent=t;b.onclick=()=>{closeDlg();if(f)f()};r.append(b)}d.append(r);document.body.append(d);if(isl)isl.dlg=true}
function askIsland(){const b=BIOK[Math.random()*BIOK.length|0],seed=Math.random()*1e9|0,nm=islName(b,mulb(seed));paused=true;
 const d=document.createElement('div');d.id='dlg';d.style.cssText='position:fixed;left:10px;right:10px;top:22%;background:#081a33f2;border:2px solid #ffd23f;border-radius:14px;padding:14px;z-index:5;text-align:center';
 d.innerHTML='<b style="color:#ffd23f;font-size:18px">Terra à vista!</b><div style="margin:8px 0 12px">Existe uma ilha perto de você: <b>'+nm+'</b> ('+BIO[b].n+').<br>Quer atracar o barco e explorar a ilha?</div>';
 const r=document.createElement('div');r.className='row';r.style.justifyContent='center';
 for(const[t,f]of[['Atracar',()=>{d.remove();enterIsland(b,seed)}],['Seguir viagem',()=>{d.remove();paused=false;sail_={t:3.6,ship:S.ship}}]]){const x=document.createElement('button');x.textContent=t;x.onclick=f;r.append(x)}d.append(r);document.body.append(d)}
function islInteract(){if(!isl||isl.dlg)return;const n=isl.npcs.filter(n=>Math.hypot(n.x-isl.px,n.z-isl.pz)<3).sort((a,b)=>Math.hypot(a.x-isl.px,a.z-isl.pz)-Math.hypot(b.x-isl.px,b.z-isl.pz))[0];if(!n)return;
 n.talk=1;if(n.t==='v')showDlg(n.n,rnd1(isl.B.say),[['Ok']]);
 else if(n.t==='c')showDlg(n.n,'Posso curar suas feridas, sem custo.',[['Curar',()=>{hp=maxHp();burst(isl.px,1.5,isl.pz,'#6fe36f',20);say('Vida restaurada!')}],['Sair']]);
 else showDlg(n.n,'Pronto para zarpar? O navio espera.',[['Zarpar',leaveIsland],['Ficar']])}
function islAttack(){if(!isl||isl.dlg||cdA>0)return;cdA=.42;swingT=.3;const e=E.filter(e=>!e.dead&&Math.hypot(e.x-isl.px,e.z-isl.pz)<3.6).sort((a,b)=>Math.hypot(a.x-isl.px,a.z-isl.pz)-Math.hypot(b.x-isl.px,b.z-isl.pz))[0];if(e){isl.yaw=Math.atan2(e.x-isl.px,e.z-isl.pz);slash(e)}}
function islJump(){if(isl&&!isl.dlg&&isl.py<=.01)isl.vy=7.2}
function islStep(dt){const I=isl;cdA-=dt;swingT=Math.max(0,swingT-dt);flash-=dt*3;shake=Math.max(0,shake-dt*1.6);ghosts.forEach(e=>e.gone+=dt);ghosts=ghosts.filter(e=>e.gone<1);E.forEach(e=>e.flash-=dt);if(msgT>0)msgT-=dt;
 if(I.dlg)return;
 // movimento relativo à câmera
 const jl=Math.hypot(jv[0],jv[1]),sp=jl>.12?5.2*Math.min(1,jl):0;I.moving=sp>0;
 if(sp>0){const f=[Math.sin(I.cy),Math.cos(I.cy)],rr=[Math.cos(I.cy),-Math.sin(I.cy)],dx=(f[0]*jv[1]+rr[0]*jv[0])/jl,dz=(f[1]*jv[1]+rr[1]*jv[0])/jl;let nx=I.px+dx*sp*dt,nz=I.pz+dz*sp*dt;
  for(const o of I.objs){if(!o.r)continue;const d=Math.hypot(nx-o.x,nz-o.z),m=o.r+.4;if(d<m){nx=o.x+(nx-o.x)/d*m;nz=o.z+(nz-o.z)/d*m}}
  for(const n of I.npcs){const d=Math.hypot(nx-n.x,nz-n.z);if(d<.9){nx=n.x+(nx-n.x)/d*.9;nz=n.z+(nz-n.z)/d*.9}}
  const rr2=Math.hypot(nx,nz);if(rr2>IR-1.2){nx*=(IR-1.2)/rr2;nz*=(IR-1.2)/rr2}
  I.px=nx;I.pz=nz;let ty=Math.atan2(dx,dz),dy=ty-I.yaw;while(dy>Math.PI)dy-=6.283;while(dy<-Math.PI)dy+=6.283;I.yaw+=dy*Math.min(1,dt*14);I.ph+=sp*dt*1.15}
 I.vy-=18*dt;I.py=Math.max(0,I.py+I.vy*dt);if(I.py===0&&I.vy<0)I.vy=0;
 // monstros
 for(const e of E){if(e.dead)continue;if(e.dot>0){e.dot-=dt;e.h-=atk()*.5*dt;if(e.h<=0)hurt(e,1)}if(e.stun>0){e.stun-=dt;continue}
  const dx=I.px-e.x,dz=I.pz-e.z,d=Math.hypot(dx,dz);e.moving=false;
  if(d<12&&I.py<4){if(d>1.8+e.size*.5){const s=3.1;e.x+=dx/d*s*dt;e.z+=dz/d*s*dt;e.moving=true}e.yaw=Math.atan2(dx,dz);e.ph+=dt*6;if(d<2.2+e.size*.5){e.cd-=dt;e.near=true;if(e.cd<=0){e.cd=1.4;damage(e.d)}}else e.near=false}
  else{e.wan+=dt*.4;const tx=e.hx+Math.sin(e.wan)*3,tz=e.hz+Math.cos(e.wan*1.3)*3,ex=tx-e.x,ez=tz-e.z,ed=Math.hypot(ex,ez);if(ed>.4){e.x+=ex/ed*1.2*dt;e.z+=ez/ed*1.2*dt;e.yaw=Math.atan2(ex,ez);e.moving=true;e.ph+=dt*3}e.near=false}}
 E=I.mon=E.filter(e=>!e.dead);
 if(hp<=0){hp=maxHp();I.px=0;I.pz=-IR+6;say('Você desmaiou e acordou no cais.')}
 // reaparecimento lento
 I.resp=(I.resp||0)+dt;if(I.resp>25&&E.length<5){I.resp=0;const a=Math.random()*6.283,d=18+Math.random()*10,M=I.B.mon[Math.random()*I.B.mon.length|0],h=(30+S.ship*8);E.push({flash:0,x:Math.cos(a)*d,z:Math.sin(a)*d,hx:Math.cos(a)*d,hz:Math.sin(a)*d,y:0,h,max:h,d:2+S.ship*.55,b:false,size:M.s*1.5,cd:1,stun:0,dot:0,m:M,yaw:0,wan:0,ph:0})}}
function treeD(o,B){const s=o.s;push();move(o.x,0,o.z);ry(o.ry||0);scale(s);
 if(o.k==='palma'){const bend=Math.sin(o.x)*.5;segment([0,0,0],[bend,2.6,0],.18,.12,'#8a5a2b',{},5);segment([bend,2.6,0],[bend*1.4,4,0],.12,.08,'#8a5a2b',{},5);for(let i=0;i<7;i++){const a=i/7*6.283;face([[bend*1.4,4,0],[bend*1.4+Math.cos(a)*1.9,3.5,Math.sin(a)*1.9],[bend*1.4+Math.cos(a+.3)*.8,4.1,Math.sin(a+.3)*.8]],'#2fa04a');face([[bend*1.4,4,0],[bend*1.4+Math.cos(a-.3)*.8,4.1,Math.sin(a-.3)*.8],[bend*1.4+Math.cos(a)*1.9,3.5,Math.sin(a)*1.9]],'#3dbd5a')}}
 else if(o.k==='cacto'){tube(.28,.3,2.2,'#3b8f4a',{},7);ball(0,2.2,0,.28,.28,.28,'#3b8f4a',{},7,4);for(const s_ of[-1,1]){segment([s_*.25,1.1,0],[s_*.75,1.1,0],.14,.14,'#3b8f4a',{},6);segment([s_*.75,1.1,0],[s_*.75,1.9,0],.14,.12,'#3b8f4a',{},6)}}
 else if(o.k==='pinheiro'){tube(.18,.22,.8,'#5b3b22',{},6);for(let i=0;i<4;i++){push();move(0,.7+i*.8,0);tube(1.5-i*.3,.1,1.1,i%2?'#2f6b4a':'#3a8058',{},8);move(0,.55,0);tube(.9-i*.2,.05,.5,'#f4fbff',{},8);pop()}}
 else if(o.k==='carvalho'){tube(.25,.35,1.7,'#6b4a2b',{},7);ball(0,2.4,0,1.5,1.1,1.5,'#3e9c3a',{},9,6);ball(.8,2.9,.3,1,.8,1,'#55b848',{},8,5);ball(-.7,2.8,-.4,1,.8,1,'#348a30',{},8,5)}
 else if(o.k==='selva'){tube(.3,.4,3.4,'#5b3b22',{},7);ball(0,4,0,2,1.2,2,'#1f7a35',{},9,6);ball(1.1,3.4,.5,1.2,.8,1.2,'#2f9a45',{},8,5);ball(-1,3.6,-.6,1.2,.8,1.2,'#27883c',{},8,5);for(let i=0;i<4;i++)segment([Math.cos(i*1.6)*1.4,3.4,Math.sin(i*1.6)*1.4],[Math.cos(i*1.6)*1.5,1.6,Math.sin(i*1.6)*1.5],.03,.03,'#2f9a45',{},3)}
 else if(o.k==='rocha'){ball(0,.45,0,.9,.6,.8,'#8a8f98',{},7,4);ball(.6,.3,.3,.5,.35,.5,'#a0a5ae',{},6,3)}
 else if(o.k==='lava'){ball(0,.3,0,.9,.4,.9,'#2a1a1a',{},7,3);ring(0,.04,0,1.4,.5,'#ff7a1a',.9);for(let i=0;i<3;i++){const u=(T*.7+i*.33)%1;ball(Math.sin(i*2)*.4,.4+u*1.4,Math.cos(i*2)*.4,.1,.1,.1,'#ffb02e',{glow:true},4,3)}}
 else if(o.k==='espinho'){for(let i=0;i<4;i++){push();move(Math.cos(i*1.6)*.4,0,Math.sin(i*1.6)*.4);rz(Math.cos(i)*.3);tube(.18,0,1.4+i*.3,'#1b1b22',{},5);pop()}}
 else if(o.k==='flor'){segment([0,0,0],[0,.4,0],.02,.02,'#2f9a45',{},3);ball(0,.45,0,.1,.06,.1,o.c,{},6,3)}
 pop()}
function houseD(o,B,b){push();move(o.x,0,o.z);ry(o.ry);scale(o.s);
 if(b==='selva'){for(const[x,z]of[[-1.5,-1.5],[1.5,-1.5],[-1.5,1.5],[1.5,1.5]])tube(.14,.14,1,'#5b3b22',{},5);box(0,1,0,3.4,.15,3.4,'#8a5a2b');box(0,1.15,0,3,1.5,3,B.wall);push();move(0,2.65,0);tube(2.6,.1,1.4,B.roof,{},4);pop()}
 else if(b==='neve'){ball(0,0,0,2.1,1.7,2.1,'#f4fbff',{},10,6);box(0,0,1.9,.8,1.1,.4,'#3a2a1a');ball(0,1.2,0,.4,.2,.4,'#c9d9ea')}
 else if(b==='deserto'){box(0,0,0,3.4,2.1,3.4,B.wall);box(0,2.1,0,3.7,.2,3.7,B.roof);box(0,0,1.7,.9,1.3,.1,'#3a2a1a');box(.9,1.1,1.7,.5,.5,.06,'#3a2a1a');ball(0,2.35,0,.9,.35,.9,'#e8d3a2',{},8,4)}
 else if(b==='vulcao'){box(0,0,0,3.4,2,3.4,B.wall);push();move(0,2,0);tube(2.7,.4,1.4,B.roof,{},6);pop();box(0,0,1.7,.9,1.3,.1,'#ff7a1a',{glow:true})}
 else{box(0,0,0,3.4,2,3.4,B.wall);push();move(0,2,0);tube(2.8,.1,1.6,B.roof,{},4);pop();box(0,0,1.7,.9,1.3,.1,'#5b3b22');box(-.9,1.1,1.7,.5,.5,.06,'#9fd8ff');box(.9,1.1,1.7,.5,.5,.06,'#9fd8ff')}
 pop()}
function islDraw(w,h){const I=isl,B=I.B;F=Math.min(w,h*.7)*.95;CY=.42;
 const px=I.px,pz=I.pz,cx=px-Math.sin(I.cy)*6.8,cz=pz-Math.cos(I.cy)*6.8;lookAt([cx,3.8+I.py*.5,cz],[px,1.5+I.py*.6,pz]);
 const sky=g.createLinearGradient(0,0,0,h*.75);sky.addColorStop(0,B.sky[0]);sky.addColorStop(1,B.sky[1]);g.fillStyle=sky;g.fillRect(0,0,w,h);
 const hz=screen([cam.p[0]+cam.f[0]*500,0,cam.p[2]+cam.f[2]*500],w,h),hy=hz?hz[1]:h*CY;g.fillStyle=B.sea;g.fillRect(0,hy,w,h-hy);
 g.strokeStyle='#ffffff55';g.lineWidth=2;for(let i=0;i<14;i++){const x=(w-((T*70+i*67)%(w+80)))+30,y=hy+14+(i*31)%Math.max(30,h-hy-20);g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+12,y-5,x+26,y);g.stroke()}
 M=[1,0,0,0,1,0,0,0,1,0,0,0];
 // chão em tiles
 const S4=4,i0=Math.floor((px-34)/S4),j0=Math.floor((pz-34)/S4);
 for(let i=i0;i<i0+18;i++)for(let j=j0;j<j0+18;j++){const x=i*S4,zz=j*S4,cxm=x+2,czm=zz+2,rr=Math.hypot(cxm,czm);if(rr>IR+1.5)continue;if(behind(czm,48)&&Math.hypot(cxm-px,czm-pz)>12)continue;const v=Math.abs(Math.sin(i*12.9+j*78.2)*43758.5)%1,col=rr>IR-2.5?B.edge:B.gd[Math.floor(v*B.gd.length)];face([[x,0,zz],[x+S4,0,zz],[x+S4,0,zz+S4],[x,0,zz+S4]],col,{bias:70})}
 for(let i=0;i<28;i++){const a=i/28*6.283;face([[Math.cos(a)*IR,.02,Math.sin(a)*IR],[Math.cos(a+.23)*IR,.02,Math.sin(a+.23)*IR],[Math.cos(a+.23)*(IR+1.4),.02,Math.sin(a+.23)*(IR+1.4)],[Math.cos(a)*(IR+1.4),.02,Math.sin(a)*(IR+1.4)]],'#ffffff',{a:.55,bias:69})}
 // navio atracado
 if(!NAVM[navB()])NAVM[navB()]=glbSlices(glbParse(NAV[navB()]),true);
 push();move(0,-.5,-IR-6);ry(Math.PI/2);move(0,0,-11.5);glbDrawAll(NAVM[navB()],null);pop();box(0,-.15,-IR-.4,1.5,.1,3.2,'#a9783c');
 // objetos
 for(const o of I.objs){const d=Math.hypot(o.x-px,o.z-pz);if(d>46)continue;if(o.k==='casa')houseD(o,B,I.b);else if(d<40)treeD(o,B)}
 // npcs
 for(const n of I.npcs){const d=Math.hypot(n.x-px,n.z-pz);if(d>45)continue;shadow(n.x,n.z,.5);push();move(n.x,0,n.z);ry(d<5?Math.atan2(px-n.x,pz-n.z):n.yaw);human(n.look,{walk:0,phase:n.x,lod:d>14?1:0});pop()}
 // monstros
 for(const e of E.concat(ghosts)){const d=Math.hypot(e.x-px,e.z-pz);if(d>44)continue;shadow(e.x,e.z,e.size*.9);push();move(e.x,0,e.z);ry(e.yaw||0);scale(e.size);if(e.gone!==undefined){const k=Math.min(1,e.gone*2.5);rx(-1.3*k);alpha=Math.max(0,1-(e.gone-.5)*2)}tint=e.flash>0?'#ffffff':e.stun>0?'#8fe6ff':e.dot>0?'#8fd14f':null;beast(e.m.k,e.m.c,{walk:e.moving?1:0,phase:e.ph,roar:e.near,swing:e.near&&e.cd<.3?e.cd/.3:0});tint=null;alpha=1;pop()}
 // jogador
 shadow(px,pz,tr>0?1.2:.55);push();move(px,I.py,pz);ry(I.yaw);const f=fruit();if(tr>0&&f&&f.f)beast(f.f,f.c,{walk:I.moving?1:0,phase:I.ph*1.2});else human(S.ch,{walk:I.moving?1:0,phase:I.ph,sword:SWD(),swing:swingT/.3,lean:swingT>0?.12:0});pop();
 for(const p of fx)if(p.k==='p')ball(p.x,p.y,p.z,.09,.09,.09,p.c,{glow:true},5,3);
 flush(w,h);
 // overlay
 for(const p of fx)if(p.k==='n'){const v=screen([p.x,p.y+(1-p.t),p.z],w,h);if(v){g.fillStyle=p.t>.5?'#ffe86b':'#fff';g.strokeStyle='#000';g.lineWidth=4;g.font=`900 ${p.big?30:19}px system-ui`;g.textAlign='center';g.strokeText(p.s,v[0],v[1]);g.fillText(p.s,v[0],v[1])}}
 for(const e of E){const v=screen([e.x,e.size*2.6,e.z],w,h);if(v&&Math.hypot(e.x-px,e.z-pz)<20){const bw=Math.max(30,200/v[2]);g.fillStyle='#000a';g.fillRect(v[0]-bw/2,v[1]-6,bw,7);g.fillStyle='#ff5159';g.fillRect(v[0]-bw/2+1,v[1]-5,(bw-2)*Math.max(0,e.h/e.max),5);g.fillStyle='#fff';g.strokeStyle='#000';g.lineWidth=3;g.font='800 11px system-ui';g.textAlign='center';g.strokeText(e.m.n,v[0],v[1]-10);g.fillText(e.m.n,v[0],v[1]-10)}}
 for(const n of I.npcs){const v=screen([n.x,2.6,n.z],w,h);if(v&&Math.hypot(n.x-px,n.z-pz)<18){g.fillStyle='#ffd23f';g.strokeStyle='#000';g.lineWidth=3;g.font='800 12px system-ui';g.textAlign='center';g.strokeText(n.n,v[0],v[1]);g.fillText(n.n,v[0],v[1])}}
 // joystick
 if(jid!==null&&jbase){g.globalAlpha=.4;g.fillStyle='#fff';g.beginPath();g.arc(jbase[0],jbase[1],46,0,7);g.fill();g.fillStyle='#24497a';g.beginPath();g.arc(jbase[0]+jv[0]*40,jbase[1]-jv[1]*40,22,0,7);g.fill();g.globalAlpha=1}
 else{g.globalAlpha=.55;g.fillStyle='#fff';g.font='700 13px system-ui';g.textAlign='left';g.fillText('Arraste à esquerda: andar · à direita: girar câmera',10,h*.2);g.globalAlpha=1}
 if(flash>0){g.globalAlpha=Math.min(1,flash);g.fillStyle='#fff';g.fillRect(0,0,w,h);g.globalAlpha=1}}
function islHud(){const I=isl;$('info').textContent=S.ch.nome+' · Nv '+S.lv+' · 🪙 '+S.coins+' · '+I.name;$('bw').textContent='Pular';$('bw').disabled=false;
 const near=I.npcs.find(n=>Math.hypot(n.x-I.px,n.z-I.pz)<3);$('bp').textContent=near?'Falar: '+near.n:'Interagir';$('bp').disabled=!near;$('bs').disabled=true;$('bt').disabled=true;$('bt').textContent='Transformar'}
// joystick e câmera por toque
const cvEl=document.getElementById('c');
cvEl.addEventListener('pointerdown',ev=>{if(!isl||isl.dlg)return;if(ev.clientX<innerWidth*.5&&jid===null){jid=ev.pointerId;jbase=[ev.clientX,ev.clientY];jv=[0,0]}else if(cdrag===null){cdrag=[ev.pointerId,ev.clientX]}});
cvEl.addEventListener('pointermove',ev=>{if(jid===ev.pointerId){const dx=ev.clientX-jbase[0],dy=jbase[1]-ev.clientY,l=Math.hypot(dx,dy)||1,k=Math.min(1,l/40);jv=[dx/l*k,dy/l*k]}if(cdrag&&cdrag[0]===ev.pointerId&&isl){isl.cy+=(ev.clientX-cdrag[1])*.012;cdrag[1]=ev.clientX}});
const endp=ev=>{if(jid===ev.pointerId){jid=null;jv=[0,0]}if(cdrag&&cdrag[0]===ev.pointerId)cdrag=null};cvEl.addEventListener('pointerup',endp);cvEl.addEventListener('pointercancel',endp);
