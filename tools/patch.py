import re,json
exec(open('data.py').read())
h=open('cur.html',encoding='utf8').read().split('\n')
src='\n'.join(h)
# FR
m=re.search(r'const FR=(\[.*?\]);',src); FR=json.loads(m.group(1))
assert len(FR)==54 and all(f['n'] in D for f in FR)
for f in FR:
    sn,pat,shp,d=D[f['n']];f['sn']=sn;f['pat']=pat;f['shp']=shp;f['sd']=d
    if f['n'] in F:f['f']=F[f['n']]
src=src.replace(m.group(0),'const FR='+json.dumps(FR,ensure_ascii=False)+';')
L=src.split('\n')
# helpers lines 154-160 (1-based) -> idx 153..159
helpers='\n'.join(L[153:160])
assert L[153].startswith(' const leg=') and L[159].strip()=='pop()};'
src=src.replace('function beast(kind,col,a){a=a||{};','function beastOld(kind,col,a){a=a||{};',1)
b=open('beasts.js').read().replace('__HELPERS__',helpers)
src=src.replace('function mix(a,b,t)',b+'\nfunction mix(a,b,t)',1)
src=src.replace('function effect(kind,col,t,targets)',open('supers.js').read()+open('swords.js').read()+'\nfunction effect(kind,col,t,targets)',1)
# call
src=src.replace("if(sc.kind&&sc.fx>=0)effect(sc.fxKind,fc,sc.fx,sc.targets);","if(sc.kind&&sc.fx>=0&&f)superFx(f,sc.fx,sc.targets);")
src=src.replace("const a=isS?'SUPER '+PN[f.s].toUpperCase():","const a=isS?f.sn.toUpperCase():")
src=src.replace("const desc=f=>RN[f.r]+' · '+PN[f.p]+' · Super: '+PN[f.s]+(f.f?' · Transforma':'');","const desc=f=>RN[f.r]+' · Poder: '+PN[f.p]+' · Super «'+f.sn+'»: '+f.sd+' ('+PN[f.s]+')'+(f.f?' · Transforma':'');")
# state
src=src.replace("ch:{nome:'Marujo'","sw:0,swords:[0],ch:{nome:'Marujo'",1)
# arms: left punches, right sword
src=src.replace("if(s>0&&a.noArm)continue;","if(s<0&&a.noArm)continue;",1)
src=src.replace("if(s>0&&wp){move(0,-.05,0);weapon(wp,a)}","if(s>0&&wp){move(0,-.05,0);weapon(wp,a)}\n  if(s>0&&a.sword){move(0,-.06,0);rx(1.9);drawSword(a.sword)}",1)
src=src.replace("human(c,{walk:walk&&!cine&&!preview?1:0,phase:z*2.4,noArm:punch>0,","human(c,{sword:SWD(),swing:swingT/.3,walk:walk&&!cine&&!preview?1:0,phase:z*2.4,noArm:punch>0,",1)
src=src.replace("base=out?[.37,1.42,z]:[cam.p[0]+.4,cam.p[1]-.5,z+.8]","base=out?[-.37,1.42,z]:[cam.p[0]-.4,cam.p[1]-.5,z+.8]",1)
# first person: right hand holds sword
src=src.replace("ball(-.085,0,.04,.025,.05,.03,S.ch.pele,{},6,3);pop()}","ball(-.085,0,.04,.025,.05,.03,S.ch.pele,{},6,3);push();move(0,.02,.04);rx(.55+k*1.6);drawSword(SWD());pop();pop()}",1)
# attack
old=re.search(r"\$\('ba'\)\.onpointerdown=\(\)=>\{.*?\};\n",src).group(0)
new="""$('ba').onpointerdown=()=>{if(busy()||cdA>0)return;const e=E.filter(e=>!e.dead&&e.z-z<9&&e.z>z-1).sort((a,b)=>a.z-b.z)[0];
 if(e&&e.z-z<3.2){cdA=.42;swingT=.3;slash(e);return}
 cdA=.5;punch=.45;punchTo=e?[e.x,1.3*e.size,e.z-.2]:[0,1.4,z+8];punchHit=e||null};
"""
src=src.replace(old,new,1)
# preview
src=src.replace("preview=paused&&page==='ch'","preview=paused&&PV.includes(page)",1)
src=src.replace("m.style.background=p==='ch'?","m.style.background=PV.includes(p)?",1).replace("m.style.paddingTop=p==='ch'?","m.style.paddingTop=PV.includes(p)?",1)
# menu buttons + pages
src=src.replace("el('button','Loja de frutas',()=>menu('shop'));","el('button','Loja de frutas',()=>menu('shop'));el('button','Loja de espadas',()=>menu('swshop'));el('button','Minhas espadas',()=>menu('swown'));",1)
pages="""
 if(p==='swshop'){el('h1','Loja de espadas · 🪙 '+S.coins);SW.forEach((s,i)=>{const has=S.swords.includes(i);if(has&&i===0)return;card('⚔ '+s.n,RN[s.r]+' · dano ×'+s.m+fxText(s)+' — '+s.d,RC[s.r],has?(S.sw===i?'Em uso':'Equipar'):s.p+' 🪙',has?S.sw===i:S.coins<s.p,()=>{if(has){S.sw=i}else{S.coins-=s.p;S.swords.push(i);S.sw=i}save();menu('swshop')})})}
 if(p==='swown'){el('h1','Minhas espadas');[...S.swords].sort((a,b)=>SW[b].r-SW[a].r).forEach(i=>{const s=SW[i];card('⚔ '+s.n,RN[s.r]+' · dano ×'+s.m+fxText(s)+' — '+s.d,RC[s.r],S.sw===i?'Em uso':'Equipar',S.sw===i,()=>{S.sw=i;save();menu('swown')})})}
 if(p==='all'){"""
src=src.replace("\n if(p==='all'){",pages,1)
if "if(demo)" in src: pass
# demo gives all swords
src=src.replace("S.own=FR.map((f,i)=>i);menu('own')","S.own=FR.map((f,i)=>i);S.swords=SW.map((s,i)=>i);menu('own')",1)
open('new.html','w',encoding='utf8').write(src)
print(len(src))
