import re,base64
s=open('new.html',encoding='utf8').read()
glb=open('glb.js',encoding='utf8').read()
V=(16,20,24,26)
data='const NAV={'+','.join(f'{v}:"'+base64.b64encode(open(f'/home/claude/jr/models/navio_{v}.glb','rb').read()).decode()+'"' for v in V)+'};\nconst NAVM={};\n'
nav='''function navio(){let b=26,d=99;for(const v of[16,20,24,26]){const e=Math.abs(v-len);if(e<d){d=e;b=v}}if(!NAVM[b])NAVM[b]=glbSlices(glbParse(NAV[b]),true);return[NAVM[b],b]}
'''
i=s.index('function scenery(){')
j=s.index('// tela de navegação')
old=s[i:j]
sea=old[:old.index(' // casco')]
new=sea+''' const[nm,nb]=navio(),k=(len+23)/(nb+23),ov=boss?{sail:'#8d3aa8',gold:'#c0394f',red:'#2a0f36'}:null;
 push();move(0,0,-10);mul([1,0,0,0,1,0,0,0,k,0,0,0]);move(0,0,10);glbDrawSlices(nm,ov,80);pop()}
'''
s=s[:i]+glb+data+nav+new+s[j:]
open('new2.html','w',encoding='utf8').write(s);print(len(s))
