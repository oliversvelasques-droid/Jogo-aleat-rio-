import base64
s=open('new7.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80])
    s=s.replace(a,b,1)
b64=base64.b64encode(open('/home/claude/jr/models/humano.glb','rb').read()).decode()
rep("// personagem: olha para +z\nfunction human(c,a){","""const HUMB='"""+b64+"""';
const HUMG=(()=>{const g=glbParse(HUMB),o={},nz=t=>{const a=[t[1][0]-t[0][0],t[1][1]-t[0][1],t[1][2]-t[0][2]],b=[t[2][0]-t[0][0],t[2][1]-t[0][1],t[2][2]-t[0][2]],n=[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],l=Math.hypot(...n)||1;return[n[0]/l,n[1]/l,n[2]/l]};
 for(const f of glbBake(g)){f.t=f.t.map(p=>[-p[0],p[1],-p[2]]);(o[f.part]=o[f.part]||[]).push(f)}
 for(const k in o){const L=o[k],R=[];for(let i=0;i<L.length;i++){const a=L[i],b=L[i+1];if(b&&b.part===a.part&&b.mat===a.mat&&a.t[0]===undefined===false){const na=nz(a.t),nb=nz(b.t);if(na[0]*nb[0]+na[1]*nb[1]+na[2]*nb[2]>.9995&&Math.hypot(a.t[0][0]-b.t[0][0],a.t[0][1]-b.t[0][1],a.t[0][2]-b.t[0][2])<1e-5&&Math.hypot(a.t[2][0]-b.t[1][0],a.t[2][1]-b.t[1][1],a.t[2][2]-b.t[1][2])<1e-5){R.push({t:[a.t[0],a.t[1],a.t[2],b.t[2]],col:a.col,mat:a.mat,part:a.part});i++;continue}}R.push(a)}o[k]=R}
 return o})();
const HFIX={boot:'#3a2416',buckle:'#ffd23f'};
function HP(n,m){for(const f of HUMG[n])face(f.t,m[f.mat]||HFIX[f.mat]||f.col)}
// personagem: olha para +z
function human(c,a){""")
rep("move(0,-.42,0);tube(.11,.13,.42,pants,{},6);rx(Math.max(0,Math.sin(ph*2+(s>0?0:3.14)))*.8*w);move(0,-.38,0);tube(.09,.11,.38,pants,{},6);ball(0,0,.06,.12,.09,.18,'#3a2416',{},7,4);pop()}",
    "HP('LegUp',{pants});move(0,-.42,0);rx(Math.max(0,Math.sin(ph*2+(s>0?0:3.14)))*.8*w);HP('LegLow',{pants});pop()}")
rep("tube(.24,.32,.56+br,es==='armadura'?'#8d96a6':R,{},10);ball(0,.56+br,0,.34,.13,.22,es==='armadura'?'#a7b0c0':R);tube(.255,.255,.09,D,{},10);ball(0,.05,.26,.06,.05,.02,'#ffd23f',{bias:-.3});",
    "HP('Torso',{cloth:es==='armadura'?'#8d96a6':R,detail:D,pants});")
rep("ball(0,0,0,.11,.11,.11,R,{},7,4);move(0,-.28,0);tube(.085,.105,.28,R,{},7);rx(a.armsUp?-.2:aim?0:-.25);move(0,-.27,0);tube(.065,.082,.27,skin,{},7);ball(0,-.04,0,.085,.085,.085,skin,{},7,4);",
    "HP('ArmUp',{cloth:R,detail:D});move(0,-.28,0);rx(a.armsUp?-.2:aim?0:-.25);HP('ArmLow',{skin});move(0,-.27,0);")
rep("move(0,-.24,0);tube(.1,.085,.3,skin,{bias:-.05},9);if(a.lod!==1){tube(.13,.115,.07,D,{},9)}move(0,.51,0);ball(0,0,0,.24,.26,.23,skin,{},10,7);",
    "move(0,.27,0);HP('Head',{skin,detail:D});")
open('new8.html','w').write(s)
