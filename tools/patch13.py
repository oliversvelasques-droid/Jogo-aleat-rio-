s=open('new12.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b,1)
# ---- fila de ações atrasadas + passada do herói
rep("let castT=0,trailT=0,combo=0,lastSw=-9;","let castT=0,trailT=0,combo=0,lastSw=-9,LT=[],hs=0,hpx=0,hpz=0;\nfunction later(t,f){LT.push([t,f])}")
rep("function step(dt){if(paused)return;T+=dt;","function step(dt){if(paused)return;T+=dt;if(LT.length){for(const q of LT)q[0]-=dt;const dn=LT.filter(q=>q[0]<=0);LT=LT.filter(q=>q[0]>0);dn.forEach(q=>q[1]())}")
rep(" {const jl=Math.hypot(jv[0],jv[1]);if(jl>.1&&!isl){"," hpx=px;hpz=z;{const jl=Math.hypot(jv[0],jv[1]);if(jl>.1&&!isl){")
rep("else walk=false}\n aiStep(dt);","else walk=false}\n hs+=Math.hypot(px-hpx,z-hpz);\n aiStep(dt);")
# ---- super termina: volta imediatamente para primeira pessoa
rep("if(cut<=0){if(eship){eship.x=0;eship.plank=1}sc={kind:'',fx:-1}}","if(cut<=0){if(eship){eship.x=0;eship.plank=1}if(sc.kind==='s'){third=0;castT=0}sc={kind:'',fx:-1}}")
# poder comum: câmera externa só enquanto dura a pose de lançamento
rep("castT=.9;third=Math.max(third,1.6);","castT=.9;third=Math.max(third,.95);")
# ---- animações por distância andada (sem patinar)
rep(" if(w>0)return[a.run?'run':'walk',T*(a.run?1.15:1.05)+(a.phase||0)*.13,true];",
 " if(w>0){const cl=a.run===2?'sprint':a.run?'run':'walk';if(a.stride!==undefined)return[cl,a.stride/({sprint:3.8,run:3.3,walk:.9}[cl]),true];return[cl,T*(a.run?1.15:1.05)+(a.phase||0)*.13,true]}")
# herói no navio
rep("walk:walk&&!cine&&!preview?1:0,phase:z*2.4,noArm:punch>0,","walk:walk&&!cine&&!preview?1:0,stride:hs,phase:z*2.4,noArm:punch>0,")
# castp no super: pose de lançamento sincronizada com o efeito (power dispara em sc.fx>.45)
rep("castp:castT>0?Math.min(.49,(.9-castT)*.6):undefined,","castp:(isS&&cine&&el>=1.7)?Math.min(.49,(el-1.7)*.75):castT>0?Math.min(.49,(.9-castT)*.6):undefined,")
# herói na ilha: corre pela distância
rep("else human(LOOK(),{walk:I.moving?1:0,phase:I.ph,sword:SWD(),","else human(LOOK(),{walk:I.moving?1:0,run:2,stride:I.ph/1.15,phase:I.ph,sword:SWD(),")
# inimigos do navio
rep("e.foe.w,angry:true,dead:e.gone!==undefined,","e.foe.w,run:(e.vs||0)>2.3?1:0,stride:e.sd||0,angry:true,dead:e.gone!==undefined,")
rep("e.moving=true;return false}\n// ===== ilhas","e.moving=true;e.sd=(e.sd||0)+m;e.vs=sp;return false}\n// ===== ilhas")
# ---- golpe no quadro certo
rep("if(e&&Math.hypot(e.x-px,e.z-z)<3.2+(sd_.reach||0)){slash(e);{const f_=fruit();if(f_)burst(e.x,1.3,e.z-.3,f_.c,8+f_.r*3)}}return}}",
 "if(e&&Math.hypot(e.x-px,e.z-z)<3.2+(sd_.reach||0)){later(.1,()=>{if(e.dead||cut>0||Math.hypot(e.x-px,e.z-z)>4.4+(sd_.reach||0))return;slash(e);{const f_=fruit();if(f_)burst(e.x,1.3,e.z-.3,f_.c,8+f_.r*3)}})}return}}")
rep("if(e){isl.yaw=Math.atan2(e.x-isl.px,e.z-isl.pz);slash(e)}}","if(e){isl.yaw=Math.atan2(e.x-isl.px,e.z-isl.pz);later(.1,()=>{if(!e.dead&&isl)slash(e)})}}")
# inimigo corpo a corpo: dano no momento da lâmina (k≈.23 do golpe)
rep("e.near=dist<2.6;if(e.near){e.cd-=dt;if(e.cd<=0){e.cd=1.0;damage(e.d)}}}","e.near=dist<2.6;if(e.near){e.cd-=dt;if(e.cd<=.27&&!e.hd){e.hd=1;damage(e.d)}if(e.cd<=0){e.cd=1.0;e.hd=0}}}")
open('new13.html','w').write(s)
print('ok',len(s))
