s=open('new9.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b,1)
rep("function beast(kind,col,a){a=a||{};","""// ---- animações de ataque e de andar das transformações ----
const BST={lobo:'bite',caranguejo:'pinch',komodo:'whip',corvo:'dive',touro:'charge',spino:'chomp',golem:'smash',fenix:'spin',dragao:'breath',trex:'chomp2',tita:'stomp',leviata:'wave',primordial:'erupt',hidra:'multi'};
const FXC={lobo:'#e8f4ff',caranguejo:'#ff9d7a',komodo:'#cfe88a',corvo:'#b9a6ff',touro:'#ffd9a0',spino:'#9fe8ff',golem:'#d9c3a0',fenix:'#ffb02e',dragao:'#ff7a3a',trex:'#ffe3a0',tita:'#ffd9a0',leviata:'#6fd6ff',primordial:'#ff5d2f',hidra:'#9cff7a'};
function crescent(col,hit,r,y,sx,roll){if(hit<.05)return;push();move(0,y,r*.7);rz(roll||0);for(let i=0;i<7;i++){const a0=-1.2+i*.34,a1=a0+.34;face([[Math.sin(a0)*r*sx,Math.cos(a0)*r*.55,0],[Math.sin(a1)*r*sx,Math.cos(a1)*r*.55,0],[Math.sin(a1)*r*sx*.88,Math.cos(a1)*r*.55-.22,.1],[Math.sin(a0)*r*sx*.88,Math.cos(a0)*r*.55-.22,.1]],col,{glow:true,a:Math.min(1,hit*1.3),bias:-.6})}pop()}
function shockR(col,k,r0,r1,th){const r=r0+(r1-r0)*k;ring(0,.12,0,r,th,col,Math.max(0,1-k)*.9)}
function beast(kind,col,a){a=a||{};const st=BST[kind],sw=a.swing||0,k=sw>0?1-sw:0,fxc=FXC[kind]||'#fff',w=a.walk||0,ph=a.phase||0;
 const back=sw>0?(k<.4?Math.sin(k/.4*1.5708):Math.max(0,1-(k-.4)/.2)):0,hit=sw>0&&k>.38&&k<.78?Math.sin((k-.38)/.4*3.1416):0;
 let X=0,Y=0,Z=0,RX=0,RY=0,RZ=0,SC=1;
 // andar com estilo próprio
 if(w>0){const b=Math.sin(ph*4);if(st==='bite'){RX=b*.09;Y=Math.abs(b)*.12}else if(st==='dive'||st==='spin'){Y=.5+Math.sin(T*7)*.18;RX=.12}else if(st==='charge'){RX=b*.05;Y=Math.abs(b)*.08}else if(st==='smash'||st==='stomp'){Y=Math.abs(Math.sin(ph*2))*.1;RZ=Math.sin(ph*2)*.04}else if(st==='wave'){RZ=Math.sin(T*3)*.12;Y=.3+Math.sin(T*2)*.1}else if(st==='whip'||st==='pinch'){RY=Math.sin(ph*4)*.12}else if(st==='multi'){RY=Math.sin(ph*3)*.08;Y=Math.abs(b)*.06}else Y=Math.abs(b)*.06}
 else if(st==='dive'||st==='spin'||st==='wave')Y=.4+Math.sin(T*3)*.1;
 if(st==='bite'){Z=-.3*back+.9*hit;RX=-.22*back+.42*hit}
 else if(st==='pinch'){Z=-.2*back+.7*hit;RY=Math.sin(k*18)*.2*hit;RZ=Math.sin(k*12)*.1*hit}
 else if(st==='whip'){RY=-.9*back+1.7*hit*Math.sign(Math.sin(k*3.14)||1);Z=.4*hit}
 else if(st==='dive'){Y+=1.4*back-.2*hit;Z=1.8*hit;RX=-.2*back+.7*hit}
 else if(st==='charge'){Z=-.9*back+2.6*hit;RX=.12*hit;Y+=.1*hit}
 else if(st==='chomp'){RX=-.35*back+.55*hit;Z=.9*hit;Y+=.2*back}
 else if(st==='smash'){Y+=.7*back;RX=-.45*back+.6*hit;Z=.6*hit}
 else if(st==='spin'){RY=sw>0?k*12.56:0;Y+=sw>0?Math.sin(k*3.14)*.8:0}
 else if(st==='breath'){RX=-.4*back+.1*hit;Z=-.2*back}
 else if(st==='chomp2'){RX=-.5*back+.8*hit;Z=1.3*hit;Y+=.3*back}
 else if(st==='stomp'){Y+=1.1*back;RX=-.2*back+.25*hit;Z=.3*hit}
 else if(st==='wave'){RZ+=Math.sin(k*9)*.35*(back+hit);Z=1.2*hit}
 else if(st==='erupt'){SC=1+.28*back-.06*hit;Y+=.3*hit}
 else if(st==='multi'){Z=.8*Math.abs(Math.sin(k*9.4))*(sw>0?1:0);RY=Math.sin(k*9.4)*.35*(sw>0?1:0)}
 push();move(X,Y,Z);rx(RX);ry(RY);rz(RZ);if(SC!==1)scale(SC);beast0(kind,col,{...a,roar:a.roar||hit>.3||st==='breath'&&hit>.1});pop();
 // efeitos do golpe (no referencial do corpo, sem a pose)
 if(sw>0&&hit>0){push();
  if(st==='bite'||st==='chomp'||st==='chomp2'||st==='pinch'||st==='whip'||st==='multi'){crescent(fxc,hit,st==='chomp2'?3.4:st==='chomp'?3:2,1.1,st==='pinch'?1.3:1,st==='whip'?1.2:0);if(st==='pinch')crescent(fxc,hit,2,1.1,-1.3,0)}
  if(st==='dive'||st==='charge'){for(let i=0;i<9;i++)ball((i%3-1)*.7,.1+(i%2)*.15,-.5-i*.35+Z*.4,.28,.14,.3,fxc,{glow:true,a:.5*hit},5,3)}
  if(st==='smash'||st==='stomp'||st==='leviata'||st==='wave'||st==='erupt'){shockR(fxc,k,1,st==='stomp'?7:5,.35);if(k>.5)shockR(fxc,k-.15,1,st==='stomp'?5:3.5,.2)}
  if(st==='breath'){for(let i=0;i<22;i++){const t=(i/22+T*2.4)%1,spread=t*1.6;ball(Math.sin(i*2.4)*spread,1.4+Math.cos(i*1.9)*spread*.5,1.8+t*6,.3+t*.6,.3+t*.6,.3+t*.6,i%3?'#ff7a3a':'#ffd23f',{glow:true,a:.8*hit},5,3)}}
  if(st==='spin'){shockR(fxc,k,1.2,4.2,.3);for(let i=0;i<10;i++){const q=i/10*6.28+k*9;ball(Math.cos(q)*2.4,1.3+Math.sin(q*2)*.4,Math.sin(q)*2.4,.2,.2,.2,'#ffe27a',{glow:true,a:.85},5,3)}}
  if(st==='erupt'){shockR('#ff5d2f',k,1,6,.4);for(let i=0;i<14;i++){const u=(k*2+i*.13)%1;ball(Math.sin(i*2.3)*2.2*u,.4+u*4,Math.cos(i*1.7)*2.2*u,.2,.2,.2,'#ffb02e',{glow:true,a:.9},5,3)}}
  pop()}
}
function beast0(kind,col,a){a=a||{};""")
rep("beast(f.f,f.c,{walk:I.moving?1:0,phase:I.ph*1.2})","beast(f.f,f.c,{walk:I.moving?1:0,phase:I.ph*1.2,swing:swingT/.3})")
open('new10.html','w').write(s)
