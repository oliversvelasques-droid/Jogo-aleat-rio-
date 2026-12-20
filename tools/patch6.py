import re
s=open('new5.html',encoding='utf8').read()
def rep(a,b,all_=False):
    global s
    assert s.count(a)>=1,'FALTA: '+a[:80]
    s=s.replace(a,b) if all_ else s.replace(a,b,1)
# --- CSS / HTML ---
rep("maximum-scale=1,user-scalable=no","maximum-scale=1,user-scalable=no,viewport-fit=cover")
rep("body{margin:0;background:#000;color:#fff;font:15px system-ui,sans-serif;overflow:hidden}","body{margin:0;background:#000;color:#fff;font:15px system-ui,sans-serif;overflow:hidden;overscroll-behavior:none;touch-action:none;-webkit-touch-callout:none;-webkit-tap-highlight-color:transparent}:root{--u:1}")
rep("#hud{position:fixed;left:8px;right:8px;top:8px;","#hud{position:fixed;left:calc(8px + env(safe-area-inset-left));right:66px;top:calc(8px + env(safe-area-inset-top));")
rep("#ctl{position:fixed;left:6px;right:6px;bottom:8px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:6px}#ctl button{min-height:58px;background:#24497add}","""#ctl{position:fixed;inset:0;pointer-events:none;z-index:2}
#ctl button{position:absolute;pointer-events:auto;border-radius:50%;padding:0;width:calc(66px*var(--u));height:calc(66px*var(--u));font-size:calc(12px*var(--u));line-height:1.05;background:#24497acc;border:2px solid #ffffff66;box-shadow:0 3px 9px #000a;touch-action:none}
#ctl button:active{transform:scale(.9);background:#3b6fb5}
#ba{right:calc(16px + env(safe-area-inset-right));bottom:calc(22px + env(safe-area-inset-bottom));width:calc(100px*var(--u))!important;height:calc(100px*var(--u))!important;font-size:calc(17px*var(--u))!important;background:#b8323add!important}
#bw{right:calc(130px*var(--u) + 16px);bottom:calc(24px + env(safe-area-inset-bottom))}
#bp{right:calc(112px*var(--u) + 10px);bottom:calc(110px*var(--u) + 26px + env(safe-area-inset-bottom))}
#bs{right:calc(20px + env(safe-area-inset-right));bottom:calc(128px*var(--u) + 28px + env(safe-area-inset-bottom))}
#bt{right:calc(100px*var(--u) + 10px);bottom:calc(200px*var(--u) + 34px + env(safe-area-inset-bottom))}
#bm{top:calc(8px + env(safe-area-inset-top));right:calc(8px + env(safe-area-inset-right));width:48px!important;height:48px!important;font-size:22px!important}
body.lefty #ba{right:auto;left:calc(16px + env(safe-area-inset-left))}body.lefty #bw{right:auto;left:calc(130px*var(--u) + 16px)}body.lefty #bp{right:auto;left:calc(112px*var(--u) + 10px)}body.lefty #bs{right:auto;left:calc(20px + env(safe-area-inset-left))}body.lefty #bt{right:auto;left:calc(100px*var(--u) + 10px)}
#dlg{z-index:6}""")
rep('<button id="bm">Menu</button>','<button id="bm">☰</button>')
# --- extra.js ---
ex=open('extra.js',encoding='utf8').read()
rep("function newShip(){",ex+"\nfunction newShip(){")
rep("const fresh=()=>({coins:200,","const fresh=()=>({opt:{vib:true,lefty:false,u:1},boats:[],boat:-1,accOwn:[],wear:{},gt:0,coins:200,")
rep("newShip();hp=maxHp();menu();requestAnimationFrame(loop);","GT=S.gt||0;S.opt=Object.assign({vib:true,lefty:false,u:1},S.opt);applyOpt();newShip();hp=maxHp();menu();requestAnimationFrame(loop);")
rep("function step(dt){if(paused)return;T+=dt;","function step(dt){if(paused)return;T+=dt;GT+=dt;S.gt=GT;")
rep("const k=o.glow?1:.55+.55*Math.max(0,o.center?dot(n,LIGHT):Math.abs(dot(n,LIGHT)))","const k=o.glow?1:(.55+.55*Math.max(0,o.center?dot(n,LIGHT):Math.abs(dot(n,LIGHT))))*AMB")
rep("draw();hud();if(isl)islHud();requestAnimationFrame(loop)","AMB=.4+.6*sunV();draw();hud();if(isl)islHud();requestAnimationFrame(loop)")
fl="if(flash>0){g.globalAlpha=Math.min(1,flash);g.fillStyle='#fff';g.fillRect(0,0,w,h);g.globalAlpha=1}}"
i=s.index('function draw(){');j=s.index(fl,i)
s=s[:j]+"joyDraw(w,h);nightFx(w,h);"+s[j:]
rep(fl,"nightFx(w,h);"+fl)  # island (primeira ocorrência, antes de draw)
rep("g.fillStyle='#0009';g.fillRect(w*.15,h*.9,w*.7,12);","nightFx(w,h);g.fillStyle='#0009';g.fillRect(w*.15,h*.9,w*.7,12);")
rep("+' · 🪙 '+S.coins+(f?' · '+f.n:' · sem fruta')","+' · 🪙 '+S.coins+(f?' · '+f.n:' · sem fruta')+' · '+clockTxt()")
rep("function hud(){","function hud(){$('bw').style.display=isl?'':'none';")
rep("'+I.name;$('bw')","'+I.name+' · '+clockTxt();$('bw')")
# --- movimento em batalha ---
rep("let z=0,hp=100,","let px=0,z=0,hp=100,")
rep("function aiStep(dt){const px=0;","function aiStep(dt){")
rep("punchHit=null;z=2;E=[]","punchHit=null;px=0;z=2;E=[]")
rep("let T0='Navio '+s,bn=null;","mkE=mk;let T0='Navio '+s,bn=null;")
rep("const near=E.find(e=>!e.dead&&e.z-z<2&&e.z>z-1);if(walk&&!near)z=Math.min(len,z+4*dt);","{const jl=Math.hypot(jv[0],jv[1]);if(jl>.1&&!isl){const sp_=4.4*Math.min(1,jl);let nx=Math.max(-3.4,Math.min(3.4,px+jv[0]/jl*sp_*dt)),nz=Math.max(0,Math.min(len+5,z+jv[1]/jl*sp_*dt));if(!E.some(e=>!e.dead&&e.stage==='fight'&&Math.hypot(e.x-nx,e.z-nz)<1.1)){px=nx;z=nz}walk=true}else walk=false}")
rep("lookAt([0,1.85+bob,z],[0,1.45+bob,z+5])","lookAt([px,1.85+bob,z],[px,1.45+bob,z+5])")
rep("lookAt([1.6,4.3,z-7.8],[0,1.4,z+3])","lookAt([px+1.6,4.3,z-7.8],[px,1.4,z+3])")
rep("shadow(0,z,showB?1.3:.55);push();move(0,rise,z);","shadow(px,z,showB?1.3:.55);push();move(px,rise,z);")
rep("base=out?[-.37,1.42,z]","base=out?[px-.37,1.42,z]")
rep("x=p.x*(1-k)","x=p.x+(px-p.x)*k",True)
rep("if(e&&e.z-z<3.2){","if(e&&Math.hypot(e.x-px,e.z-z)<3.2){")
rep("const c=S.ch,showB","const c=LOOK(),showB")
rep("S.ch.roupa","LOOK().roupa",True)
rep("human(S.ch,{walk:I.moving","human(LOOK(),{walk:I.moving")
rep("function damage(d){if(shield<=0){hp-=d*(tr>0?.4:1);shake=.3}}","function damage(d){if(god)return;if(shield<=0){hp-=d*(tr>0?.4:1);shake=.3;vib(25)}}")
rep("maxHp=()=>100+S.lv*12","maxHp=()=>Math.round((100+S.lv*12)*(BOAT()?.hp||1))")
rep("atk=()=>(9+S.lv*2)*","atk=()=>(BOAT()?.atk||1)*(9+S.lv*2)*")
rep("S.coins+=(25+S.ship*6)*n","S.coins+=(25+S.ship*6)*n*(BOAT()?.coin||1)")
rep("glbDrawSlices(nm,null,80)","glbDrawSlices(nm,BOAT()?BOAT().pal:null,80)")
rep("glbDrawAll(NAVM[navB()],null)","glbDrawAll(NAVM[navB()],BOAT()?BOAT().pal:null)")
rep("sp=0;third=3.6;","sp=0;px=0;third=3.6;");rep("cut=3.2;tr=18;","cut=3.2;px=0;tr=18;")
rep("$('ba').onpointerdown=()=>{if(isl){islAttack();return}","$('ba').onpointerdown=()=>{vib(10);if(isl){islAttack();return}")
# --- joystick geral ---
rep("if(!isl||isl.dlg)return;if(ev.clientX<innerWidth*.5&&jid===null){","if(!ctlOn())return;if(joyLeft(ev)&&jid===null){")
rep("else if(cdrag===null){","else if(isl&&cdrag===null){")
rep("const endp=ev=>","function joyDraw(w,h){if(isl)return;if(jid!==null&&jbase){g.globalAlpha=.4;g.fillStyle='#fff';g.beginPath();g.arc(jbase[0],jbase[1],46,0,7);g.fill();g.fillStyle='#24497a';g.beginPath();g.arc(jbase[0]+jv[0]*40,jbase[1]-jv[1]*40,22,0,7);g.fill();g.globalAlpha=1}}\nconst endp=ev=>")
# --- ilha: zumbis, npcs de loja, paleta ---
rep("function islStep(dt){const I=isl;","function islStep(dt){const I=isl;nightStep(dt);")
rep("if(d<12&&I.py<4){if(d>1.8+e.size*.5){const s=3.1;","if(d<(e.m.zomb?18:12)&&I.py<4){if(d>1.8+e.size*.5){const s=e.m.zomb?2.3:3.1;")
rep("beast(e.m.k,e.m.c,{walk:e.moving?1:0,phase:e.ph,roar:e.near,swing:e.near&&e.cd<.3?e.cd/.3:0});","if(e.m.k==='zumbi')human(e.m.look,{walk:e.moving?1:0,phase:e.ph,aim:true,angry:true});else beast(e.m.k,e.m.c,{walk:e.moving?1:0,phase:e.ph,roar:e.near,swing:e.near&&e.cd<.3?e.cd/.3:0});")
rep("{n:'Marujo do Cais',x:2.5,z:-IR+4.2,yaw:3.1,look:oc(),t:'m'}","{n:'Marujo do Cais',x:2.5,z:-IR+4.2,yaw:3.1,look:oc(),t:'m'},{n:'Mestre Naval',x:-5,z:9,yaw:.9,look:oc(),t:'b'},{n:'Alfaiate',x:6,z:3.5,yaw:-1,look:oc(),t:'a'}")
rep("else showDlg(n.n,'Pronto para zarpar?","else if(n.t==='b')showDlg(n.n,'Barcos novos, com bônus de vida, dano e moedas. Quer ver o estaleiro?',[['Ver barcos',()=>menu('bshop')],['Sair']]);else if(n.t==='a')showDlg(n.n,'Roupas e acessórios no estilo desta ilha. Quer dar uma olhada?',[['Ver loja',()=>menu('ashop')],['Sair']]);else showDlg(n.n,'Pronto para zarpar?")
# --- menus ---
rep("const PV=['ch','swshop','swown']","const PV=['ch','swshop','swown','vest']")
rep("el('button','Minhas espadas',()=>menu('swown'));","el('button','Minhas espadas',()=>menu('swown'));el('button','Vestiário',()=>menu('vest'));el('button','Meus barcos',()=>menu('bown'));el('button','Controles',()=>menu('opt'));if(demo)el('button','Poderes da demonstração',()=>menu('demo'));")
pages=open('menus.js',encoding='utf8').read()
rep(" if(p==='swshop'){",pages+" if(p==='swshop'){")
open('new6.html','w',encoding='utf8').write(s);print(len(s))
