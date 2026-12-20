s=open('final.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:70]
    s=s.replace(a,b,n)
# --- cobertura real no convés ---
rep("COV.push({x:sg*3.4,z:Wz(q),u:null})","COV.push({x:sg*2.5,z:Wz(q),u:null})")
rep("COV.push({x:3.0,z:Wz(nb*.38),u:null,m:1},{x:-3.0,z:Wz(nb*.8),u:null,m:1});",
    "COV.push({x:2.2,z:Wz(nb*.38),u:null,m:1},{x:-2.2,z:Wz(nb*.8),u:null,m:1},{x:-1.7,z:Wz(nb*.58),u:null,m:1},{x:1.7,z:Wz(nb*.22),u:null},{x:1.5,z:Wz(nb*.68),u:null});")
rep("glbDrawSlices(nm,BOAT()?BOAT().pal:null,80);pop();","glbDrawSlices(nm,BOAT()?BOAT().pal:null,80);pop();propsD();")
rep("let NAVE=null;","""function propsD(){COV.forEach((c,i)=>{const x=c.x,zz=c.z,t=c.m?'w':['c','b','c'][i%3];
 if(t==='w'){box(x,0,zz,2.6,1.25,.3,'#8a5a2b');box(x,1.25,zz,2.72,.12,.4,'#d9a520');for(let k=-1;k<=1;k++)box(x+k*.85,0,zz-.17,.1,1.25,.05,'#5b3a1a');box(x,.55,zz-.17,2.5,.08,.05,'#5b3a1a')}
 else if(t==='c'){box(x-.45,0,zz,1.0,.9,1.0,'#b98a4a');box(x-.45,.9,zz,1.02,.06,1.02,'#6b4421');box(x+.55,0,zz+.1,.8,.7,.8,'#a9783c');box(x+.1,.9,zz,.7,.6,.7,'#c39a5a');box(x+.1,1.5,zz,.72,.05,.72,'#6b4421')}
 else for(const dx of[-.55,.55]){push();move(x+dx,0,zz+(dx>0?.15:-.1));tube(.42,.42,.95,'#7a4a24',{},8);move(0,.18,0);tube(.45,.45,.07,'#2b2b2b',{},8);move(0,.5,0);tube(.45,.45,.07,'#2b2b2b',{},8);pop()}})}
let NAVE=null;""")
# colisão do herói com a cobertura
rep("Math.hypot(e.x-nx,e.z-nz)<1.1)){px=nx;z=nz}","Math.hypot(e.x-nx,e.z-nz)<1.1)&&!COV.some(c=>Math.abs(nx-c.x)<(c.m?1.5:1.05)&&Math.abs(nz-c.z)<.7)){px=nx;z=nz}else if(!E.some(e=>!e.dead&&e.stage==='fight'&&Math.hypot(e.x-px,e.z-nz)<1.1)&&!COV.some(c=>Math.abs(px-c.x)<(c.m?1.5:1.05)&&Math.abs(nz-c.z)<.7))z=nz")
# --- balanceamento ---
rep("(25+s*11)*k*(uni?1.15:1),(3+s*.9)*(1+foe.i*.012)*(uni?1.1:1)","(48+s*19)*k*(uni?1.2:1),(6+s*1.5)*(1+foe.i*.015)*(uni?1.15:1)")
rep("n=3+(Math.random()*2|0)+Math.min(3,Math.floor(s/8))","n=4+(Math.random()*3|0)+Math.min(4,Math.floor(s/6))")
rep("E.push(mk(250+s*s*2.5,6+s*1.2,true,foe,0,'melee'))","E.push(mk(520+s*s*4,10+s*2,true,foe,0,'melee'))")
rep("hp=Math.max(hp,maxHp()*.7)}","hp=Math.max(hp,maxHp()*.5)}")
rep("e.cd=1.3;damage(e.d)","e.cd=1.0;damage(e.d)")
rep("e.cd=2.4+Math.random()*1.2;","e.cd=1.7+Math.random()*.9;")
rep("e.cd=2.3;shots.push","e.cd=1.7;shots.push")
rep("atk=()=>(BOAT()?.atk||1)*(9+S.lv*2)","atk=()=>(BOAT()?.atk||1)*(8+S.lv*1.7)")
# --- super: carga passiva + ao apanhar, e % no botão ---
rep("function step(dt){if(paused)return;T+=dt;GT+=dt;S.gt=GT;","function step(dt){if(paused)return;T+=dt;GT+=dt;S.gt=GT;if(!isl&&cut<=0&&E.some(e=>!e.dead&&e.stage==='fight'))sp=Math.min(100,sp+3.2*dt);")
rep("function damage(d){if(god)return;","function damage(d){if(god)return;sp=Math.min(100,sp+d*.5);")
rep("$('bs').disabled=!f||sp<100;","$('bs').disabled=!f||sp<100;$('bs').textContent=f&&sp<100?'Super '+Math.floor(sp)+'%':'Super';")
open('new7.html','w').write(s)
