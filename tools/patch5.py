s=open('new4.html',encoding='utf8').read()
def rep(a,b):
    global s
    assert s.count(a)>=1,a[:70];s=s.replace(a,b,1)
isl=open('island.js',encoding='utf8').read()
rep("function newShip(){",isl+"\nfunction newShip(){")
# step / draw / hud / botões
rep(" if(sail_){sail_.t-=dt;"," if(isl){islStep(dt);return}\n if(sail_){sail_.t-=dt;")
rep(" if(sail_){sailScreen(w,h);return}"," if(isl){islDraw(w,h);return}\n if(sail_){sailScreen(w,h);return}")
rep("$('ba').onpointerdown=()=>{if(busy()||cdA>0)return;","$('ba').onpointerdown=()=>{if(isl){islAttack();return}if(busy()||cdA>0)return;")
rep("$('bp').onpointerdown=()=>{const f=fruit();","$('bp').onpointerdown=()=>{if(isl){islInteract();return}const f=fruit();")
rep("$('bs').onpointerdown=()=>{","$('bs').onpointerdown=()=>{if(isl)return;")
rep("$('bt').onpointerdown=()=>{","$('bt').onpointerdown=()=>{if(isl)return;")
rep("$('bw').onclick=()=>{walk=!walk}","$('bw').onclick=()=>{if(isl){islJump();return}walk=!walk}")
rep("draw();hud();requestAnimationFrame(loop)","draw();hud();if(isl)islHud();requestAnimationFrame(loop)")
rep("else if(!E.length){eship=null;S.ship++;save();walk=false;shots=[];sail_={t:3.6,ship:S.ship}}}","else if(!E.length){eship=null;S.ship++;save();walk=false;shots=[];if((S.ship-1)%10===0)askIsland();else sail_={t:3.6,ship:S.ship}}}")
# menu: demo teleporte e menu quando em ilha
rep("el('button','Inimigos ('+FOES.length+')',()=>menu('foes'));","el('button','Inimigos ('+FOES.length+')',()=>menu('foes'));if(demo)BIOK.forEach(k=>el('button','Demo: ir para ilha '+BIO[k].n,()=>enterIsland(k)));if(isl)el('button','Voltar ao navio (sair da ilha)',leaveIsland);")
open('new5.html','w',encoding='utf8').write(s);print(len(s))
