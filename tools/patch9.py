import base64,re
A='/tmp/rm/v5/a/'
def b64(p,mime):return 'data:%s;base64,%s'%(mime,base64.b64encode(open(p,'rb').read()).decode())
s=open('new8.html').read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)>=1,(a[:80])
    s=s.replace(a,b,cnt)
# ---------- stickman ----------
i0=s.index("const h_=c.chapeu;");i1=s.index(" pop();pop();pop()}\nfunction weapon")
hats=s[i0:i1].replace("'#20304f'","HC")
stick="""function stick(c,a){a=a||{};const w=a.walk||0,ph=a.phase||0,sw=a.swing||0,br=Math.sin(T*2.2+ph)*.015,blink=(T+ph*.7)%3.3<.13,hero=c.stk==='#15171c';
 const K=c.stk||c.roupa||'#15171c',D=c.detalhe||'#8a5a22',HC=c.hatc||'#1b1b22',lo=a.lod===1,n=lo?5:7,dk=mix(K,'#000000',.5),wp=a.weapon||'';
 push();move(0,Math.abs(Math.sin(ph*2))*.05*w,0);
 for(const s of[-1,1]){push();move(s*.1,.82,0);rx(Math.sin(ph*2+(s>0?3.14:0))*.6*w);
  move(0,-.42,0);tube(.05,.056,.42,K,{},n);ball(0,0,0,.058,.058,.058,K,{},6,3);rx(Math.max(0,Math.sin(ph*2+(s>0?0:3.14)))*.8*w);move(0,-.38,0);tube(.044,.05,.38,K,{},n);ball(0,-.015,.07,.07,.05,.13,dk,{},7,4);pop()}
 push();move(0,.8,0);rx(a.lean||0);
 tube(.07,.085,.62+br,K,{},n);ball(0,.02,0,.095,.07,.08,K,{},7,4);segment([-.15,.58+br,0],[.15,.58+br,0],.048,.048,K,{},n);
 if(hero&&!lo){tube(.105,.105,.06,'#6b4a2a',{},8);box(0,.02,.105,.07,.05,.02,'#ffd23f',{bias:-.3});face([[-.12,.03,.11],[.0,.03,.11],[-.06,-.3,.12]],'#2b2b33',{bias:-.2});face([[.0,.03,.11],[.12,.03,.11],[.07,-.26,.12]],'#2b2b33',{bias:-.2});face([[-.1,.03,-.11],[.1,.03,-.11],[0,-.32,-.12]],'#2b2b33',{bias:-.2})}
 if(c.capa){const f_=Math.sin(T*4+ph)*.08-w*.18;face([[-.2,.6,-.12],[.2,.6,-.12],[.38,-.45,-.4+f_],[-.38,-.45,-.4+f_]],c.capa)}
 for(const s of[-1,1]){if(s<0&&a.noArm)continue;push();move(s*.15,.56+br,0);const atk_=s>0&&sw>0?-2.6+(1-sw)*2.2:null,aim=a.aim&&(wp!=='bomba'||s>0);
  rx(aim?-1.55:atk_??(a.armsUp?-2.7:Math.sin(ph*2+(s>0?0:3.14))*.5*w));rz(s*(.12+(a.armsUp?.25:0))-(aim&&s<0?-.5:0));
  ball(0,0,0,.06,.06,.06,K,{},6,3);move(0,-.28,0);tube(.042,.048,.28,K,{},n);rx(a.armsUp?-.2:aim?0:-.25);move(0,-.27,0);tube(.038,.044,.27,K,{},n);ball(0,-.02,0,.066,.066,.066,K,{},6,4);
  if(s>0&&wp){move(0,-.05,0);weapon(wp,a)}
  if(s>0&&a.sword){move(0,-.06,0);rx(1.9);drawSword(a.sword)}
  if(s<0&&hero&&!wp){push();move(0,-.07,0);tube(.026,.03,.09,'#9aa3b0',{},5);move(0,-.0,0);rx(.1);segment([0,.0,0],[0,-.1,.06],.02,.02,'#cfd6e0',{},4);segment([0,-.1,.06],[0,-.2,.0],.02,.012,'#cfd6e0',{},4);pop()}
  if(s<0&&wp==='escudo'){move(-.1,.08,0);ry(-1.2);ball(0,0,.06,.3,.36,.06,'#8d96a6',{},10,5);ball(0,0,.12,.11,.13,.05,D,{},8,4)}
  if(s<0&&wp==='adaga'){move(0,-.05,0);rx(1.7);tube(.03,.03,.1,'#5b3b22',{},5);move(0,.1,0);tube(.05,0,.32,'#dfe6ef',{},4)}
  pop()}
 push();move(0,.88+br,0);rx(a.nod||0);
 move(0,-.24,0);tube(.04,.045,.3,K,{},6);move(0,.51,0);ball(0,0,0,.24,.26,.23,K,{},lo?7:10,lo?5:7);
 for(const s of[-1,1]){if(c.tapa&&s<0){ball(-.1,.04,.205,.085,.08,.03,'#0d0d10',{bias:-.45},8,4);segment([-.24,.12,.1],[.22,.17,.12],.016,.016,'#8b1e1e',{bias:-.3},3)}else eye(s*.1,.04,.19,.085,'#111111',blink||a.dead,a.glow);
  if(!hero&&a.angry!==false){push();move(s*.1,.15,.2);rz(s*.42);box(0,0,0,.15,.035,.03,dk,{bias:-.35});pop()}}
 if(a.shout){ball(0,-.12,.21,.06,.05,.02,'#111111',{bias:-.3},6,3)}
 """+hats+""" pop();pop();pop()}
"""
rep("// personagem: olha para +z\nfunction human(c,a){","function human(c,a){return stick(c,a)}\n"+stick+"function human_old(c,a){")
rep("const c=Object.assign({},S.ch);for(const s in S.wear","const c=Object.assign({},S.ch,{stk:'#15171c',tapa:true});for(const s in S.wear")
# ---------- facções ----------
rep("look:outfit(tier),size:","look:fk(outfit(tier),b),size:")
rep("function aiStep(dt){","""function fk(l,b){const nv=side==='navy';l.stk=b?'#8b1e3f':nv?'#2f6bd8':'#c0392b';l.detalhe=nv?'#ffd23f':'#d9a520';l.tapa=!nv&&!b&&Math.random()<.2;l.barba=false;l.chapeu=b?1:nv?rnd1([4,5,6]):rnd1([1,2,2,3,7]);l.hatc=nv?'#1f3b8f':'#1b1b22';if(!nv&&!b&&Math.random()<.6)l.capa=null;if(b)l.capa='#2a0f36';return l}
function bossFruit(b,s){const lo=Math.min(4,Math.floor(s/10)),hi=Math.min(5,2+Math.floor(s/8)),cand=FR.map((f,i)=>i).filter(i=>FR[i].r>=lo&&FR[i].r<=hi);if(!cand.length||!(s===5||Math.random()<.65))return'';const f=FR[rnd1(cand)];b.fruit=f;b.fc=3.5;b.cast=0;return' · Fruta '+f.n}
function bossAI(dt){for(const e of E){if(!e.fruit||e.dead||e.stage!=='fight')continue;
 if(e.fruit.f&&!e.beast&&e.h<e.max*.6){e.beast=true;bark(e,'Transformação!');flash=.8;shake=.7;e.d*=1.3;burst(e.x,2,e.z,e.fruit.c,24)}
 if(e.cast>0){e.cast-=dt;if(e.cast<=0){shake=.8;flash=.35;burst(e.tx,.4,e.tz,e.fruit.c,30);if(Math.hypot(px-e.tx,z-e.tz)<2.3)damage(e.d*2.2)}}
 else{e.fc-=dt;if(e.fc<=0){e.cast=1.2;e.fc=5+Math.random()*2.5;e.tx=px;e.tz=z;bark(e,e.fruit.sn+'!')}}}}
function aiStep(dt){bossAI(dt);""")
# fruta no chefe: nome na introdução
rep("E.push(mk(520+s*s*4,10+s*2,true,foe,0,'melee'))}","E.push(mk(520+s*s*4,10+s*2,true,foe,0,'melee'));T0+=bossFruit(E[0],s)}")
# desenho do chefe (anel, telegrafo, forma)
rep(" for(const e of E.concat(ghosts)){const s=e.size;if(behind(e.z,75))continue;shadow(e.x,e.z,.55*s);"," for(const e of E.concat(ghosts)){const s=e.size;if(behind(e.z,75))continue;if(e.fruit&&!e.dead){const r0=1.7+Math.sin(T*3)*.1;ring(e.x,.08,e.z,r0,.1,e.fruit.c,.6);if(e.cast>0){ring(e.tx,.1,e.tz,2.3,.14,e.fruit.c,.9);ring(e.tx,.11,e.tz,2.3*Math.max(.05,1-e.cast/1.2),.2,'#ffffff',.5)}}shadow(e.x,e.z,.55*s);")
rep("  human(e.look,{walk:e.moving?1:0,phase:e.z*3+(e.x||0),swing","  if(e.beast)beast(e.fruit.f,e.fruit.c,{walk:e.moving?1:0,phase:e.z*3,swing:e.cd<.35&&e.near?e.cd/.35:0,roar:e.flash>0});else human(e.look,{walk:e.moving?1:0,phase:e.z*3+(e.x||0),swing")
# ---------- opções de música ----------
rep("GT=S.gt||0;S.opt=Object.assign({vib:true,lefty:false,u:1},S.opt);","GT=S.gt||0;S.opt=Object.assign({vib:true,lefty:false,u:1,mus:true,mv:.6},S.opt);")
s=s.replace("el('button','Controles',()=>menu('opt'))","el('button','Configurações',()=>menu('opt'))");s=s.replace("if(p==='opt'){el('h1','Controles');","if(p==='opt'){el('h1','Configurações');")
rep("el('b','Tamanho dos botões');","el('button','Música: '+(S.opt.mus?'ligada':'desligada'),()=>{S.opt.mus=!S.opt.mus;musApply();save();menu('opt')});el('b','Volume da música: '+Math.round((S.opt.mv??.6)*100)+'%');{const r=document.createElement('input');r.type='range';r.min=0;r.max=100;r.value=Math.round((S.opt.mv??.6)*100);r.oninput=()=>{S.opt.mv=r.value/100;musApply();r.previousSibling.textContent='Volume da música: '+r.value+'%'};r.onchange=()=>save();m.append(r)}el('b','Tamanho dos botões');")
# ---------- CSS / HTML ----------
names=['jogar','personagem','frutas','espadas','minhasesp','vestiario','barcos','controles','minhasfrutas','todas','demo','inimigos','generic']
css="/* skin */\n"+''.join(".pk-%s{background-image:url(%s)!important}"%(n,b64(A+'p_%s.jpg'%n,'image/jpeg')) for n in names)
_c="#ba{background:url(@) center/100% 100% no-repeat!important}#bs{background:url(@) center/100% 100% no-repeat!important}#bt{background:url(@) center/100% 100% no-repeat!important}#bp{background:url(@) center/100% 100% no-repeat!important}#bw{background:url(@) center/100% 100% no-repeat!important}#bm{background:url(@) center/100% 100% no-repeat!important;font-size:0!important}"
for f in ['b_atacar.webp','b_super.webp','b_trans.webp','b_poder.webp','b_poder.webp','b_menu.webp']:_c=_c.replace('@',b64(A+f,'image/webp'),1)
css+=_c
css+="""#ctl button{border:0!important;box-shadow:none!important;background-color:transparent;display:flex;align-items:flex-end;justify-content:center;padding:0 4px calc(12px*var(--u))!important;font-weight:900;color:#fff;text-shadow:0 2px 3px #000,0 0 6px #000,0 0 3px #000;overflow:hidden;filter:drop-shadow(0 3px 5px #000a)}#bw{filter:hue-rotate(95deg) drop-shadow(0 3px 5px #000a)!important}
#ba{padding-bottom:calc(20px*var(--u))!important}#ctl button:active{transform:scale(.92)}#ctl button:disabled{opacity:1;filter:grayscale(.9) brightness(.55) drop-shadow(0 3px 5px #000a)}
#hud{background:linear-gradient(#7b5128ee,#4e3118ee);border:2px solid #d9a520;border-radius:9px;padding:5px 10px 6px;box-shadow:0 3px 8px #000a,inset 0 0 0 1px #3a2410}
#menu{box-shadow:inset 0 0 0 3px #b8892b,inset 0 0 0 6px #3a2a10}
#menu>button{display:block;width:100%;max-width:470px;margin:0 auto;aspect-ratio:454/72;border-radius:0;background:transparent center/100% 100% no-repeat;font-size:17px;font-weight:800;color:#fff;text-shadow:0 2px 3px #000,0 0 5px #000;padding:0 6% 0 6%;white-space:pre-line;line-height:1.1;flex:none}
#menu>button:active{filter:brightness(1.25)}
#menu>button[class*=pk-]:not(.pk-generic){padding-left:23%}
#menu>h1 img{width:100%;max-width:440px;display:block;margin:0 auto;border-radius:10px}
#menu{touch-action:pan-y!important;overscroll-behavior:contain;padding-top:calc(16px + env(safe-area-inset-top))!important;padding-bottom:calc(70px + env(safe-area-inset-bottom))!important;-webkit-overflow-scrolling:touch}#menu *{touch-action:pan-y!important}body.inmenu #ctl{display:none}input[type=range]{width:100%;padding:0;height:34px;background:transparent;accent-color:#ffd23f}
#splash{position:fixed;inset:0;z-index:50;background:#0b2238;display:flex;align-items:center;justify-content:center;transition:opacity .6s}#splash img{width:min(100vw,100vh);max-width:640px;border-radius:11%}#bt{font-size:calc(9px*var(--u))!important}#bp,#bs,#bw{font-size:calc(11px*var(--u))!important}
"""
rep("</style>",css+"</style>")
audio='<audio id="mus" loop preload="auto" src="%s"></audio>'%b64('/tmp/rm/v5/musica.mp3','audio/mpeg')
rep('<div id="menu"></div>',audio+'<div id="menu"></div>')
LOGO=b64(A+'logo.jpg','image/jpeg');SPL=b64(A+'splash.jpg','image/jpeg')
js="""
// ---- visual, música e abertura ----
const LOGOU='"""+LOGO+"""',SPLU='"""+SPL+"""';
const PKM=[[/^(Jogar|Continuar)$/,'jogar'],[/^Personagem/,'personagem'],[/Loja de frutas/,'frutas'],[/Loja de espadas/,'espadas'],[/Minhas espadas/,'minhasesp'],[/Vestiário/,'vestiario'],[/Meus barcos/,'barcos'],[/^Configura/,'controles'],[/Minhas frutas/,'minhasfrutas'],[/Todas as/,'todas'],[/demonstra/i,'demo'],[/^Inimigos/,'inimigos']];
function skinMenu(){const m=document.getElementById('menu');for(const b of m.children){if(b.tagName==='BUTTON'&&!b.dataset.sk){b.dataset.sk=1;const t=b.textContent.trim(),f=PKM.find(x=>x[0].test(t));b.classList.add('pk-'+(f?f[1]:'generic'))}
 if(b.tagName==='H1'&&b.textContent==='levelspiece.io'&&!b.dataset.sk){b.dataset.sk=1;b.innerHTML='<img src="'+LOGOU+'">'}}}
new MutationObserver(skinMenu).observe(document.getElementById('menu'),{childList:true});
new MutationObserver(()=>document.body.classList.toggle('inmenu',document.getElementById('menu').style.display==='flex')).observe(document.getElementById('menu'),{attributes:true,attributeFilter:['style']});
const MUSE=document.getElementById('mus');let musGo=false;
function musApply(){try{MUSE.volume=S.opt.mv??.6;if(S.opt.mus===false)MUSE.pause();else if(musGo&&!document.hidden)MUSE.play().catch(()=>{})}catch(e){}}
addEventListener('pointerdown',()=>{if(!musGo){musGo=true;musApply()}});
document.addEventListener('visibilitychange',()=>{if(document.hidden)MUSE.pause();else musApply()});
{const sp=document.createElement('div');sp.id='splash';sp.innerHTML='<img src="'+SPLU+'">';document.body.append(sp);const gone=()=>{sp.style.opacity=0;setTimeout(()=>sp.remove(),700)};sp.onpointerdown=gone;setTimeout(gone,2600)}
"""
rep("GT=S.gt||0;S.opt=",js+"GT=S.gt||0;S.opt=")
s=s.replace('S.ch.pele',"'#15171c'").replace('LOOK().roupa',"'#15171c'")
open('new9.html','w').write(s)
