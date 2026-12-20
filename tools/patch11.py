s=open('new10.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b,1)
rep("function superFx(f,t,tg0){","function superFx(f,t,tg0,mul){mul=mul||1;")
i=s.index("function superFx(f,t,tg0,mul){");j=s.index(" alpha=fade;",i);s=s[:j]+" alpha=fade*mul;"+s[j+len(" alpha=fade;"):]
rep("cdP=3;power(f.p,1.2)};","cdP=3;power(f.p,1.2);castT=.9;third=Math.max(third,1.6);fx.push({k:'pw',f,t:1.3,tg:E.filter(e=>!e.dead&&e.z-z<16&&e.z>z-2).map(e=>e.z).sort((a,b)=>a-b).slice(0,2)})};")
rep("if(p.k==='pw')","if(p.k==='pw')") if False else None
rep("for(const p of fx){if(p.k==='p')ball(p.x,p.y,p.z,.09,.09,.09,p.c,{glow:true},5,3);if(p.k==='b')","for(const p of fx){if(p.k==='pw'){superFx(p.f,1.3-p.t,p.tg,.6);alpha=1}if(p.k==='p')ball(p.x,p.y,p.z,.09,.09,.09,p.c,{glow:true},5,3);if(p.k==='b')")
rep("armsUp:(charging&&el>.9)||(isT&&cine),","armsUp:(charging&&el>.9)||(isT&&cine)||(castT>0&&['cura','escudo','chuva'].includes(fruit()?.p)),aim:castT>0&&!['cura','escudo','chuva'].includes(fruit()?.p),")
rep("function power(kind,m){const f=fruit(),","let castT=0,trailT=0;\nfunction trail(dt){const f=fruit();if(!f)return;trailT-=dt;if(trailT>0)return;trailT=.09;const I=isl,mv=I?I.moving:walk;if(!mv)return;const X=I?I.px:px,Z=I?I.pz:z,o=[[0,.6,0],[.8,1.2,.4],[0,2.2,0],[.3,.8,.8],[1,.4,0],[.2,1.6,1.2]][S.eq%6];\n fx.push({k:'p',x:X+(Math.random()-.5)*.5,y:.15,z:Z-.3,vx:(Math.random()-.5)*o[0]*2,vy:o[1],vz:-o[2]*Math.random(),t:.5,c:f.c});if(f.r>=3&&Math.random()<.5)fx.push({k:'p',x:X+Math.cos(T*6)*.7,y:.1+Math.random()*1.5,z:Z+Math.sin(T*6)*.7,vx:0,vy:1.5,vz:0,t:.5,c:'#ffffff'})}\nfunction power(kind,m){const f=fruit(),")
rep("function step(dt){if(paused)return;T+=dt;GT+=dt;S.gt=GT;","function step(dt){if(paused)return;T+=dt;GT+=dt;S.gt=GT;castT-=dt;trail(dt);")
# efeitos extras por raridade no poder
rep("ahead.forEach(e=>{const x={tiro:","if(f.r>=2)ahead.forEach(e=>{e.stun=Math.max(e.stun||0,.8+f.r*.15)});if(f.r>=4)hp=Math.min(maxHp(),hp+maxHp()*.06);\n ahead.forEach(e=>{const x={tiro:")
rep("cdA=.42;swingT=.3;slash(e);return}","cdA=.42;swingT=.3;slash(e);{const f_=fruit();if(f_)burst(e.x,1.3,e.z-.3,f_.c,8+f_.r*3)}return}")
open('new11.html','w').write(s)
