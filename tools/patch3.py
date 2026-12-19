import base64
s=open('new2.html',encoding='utf8').read()
# glbBake: filtrar raiz (já suportado via g.roots)
b=base64.b64encode(open('/home/claude/jr/models/espadas.glb','rb').read()).decode()
add='const SWG="'+b+'";let SWP=null;const SWC={};\nfunction swordTris(i){if(!SWP)SWP=glbParse(SWG);if(!SWC[i])SWC[i]=glbBake({nodes:SWP.nodes,meshes:SWP.meshes,roots:SWP.roots.filter(r=>SWP.nodes[r].name==="sw"+i)});return SWC[i]}\n'
s=s.replace("function drawSword(sd){",add+"function drawSword(sd){const si=SW.indexOf(sd);if(si>=0){for(const f of swordTris(si))face(f.t,f.col,{glow:f.mat.startsWith('luz')});return}",1)
open('new3.html','w',encoding='utf8').write(s);print(len(s))
