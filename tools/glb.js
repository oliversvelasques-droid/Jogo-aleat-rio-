// carregador de modelos .glb (glTF binário) para o motor 3D do jogo
const GLB={};
function glbParse(b64){const bin=atob(b64),u=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)u[i]=bin.charCodeAt(i);const dv=new DataView(u.buffer),jl=dv.getUint32(12,true),J=JSON.parse(new TextDecoder().decode(u.subarray(20,20+jl))),bo=20+jl+8;
 const acc=i=>{const a=J.accessors[i],bv=J.bufferViews[a.bufferView],o=bo+(bv.byteOffset||0)+(a.byteOffset||0),n=a.count,c={SCALAR:1,VEC2:2,VEC3:3,VEC4:4}[a.type];
  if(a.componentType===5126){const r=new Float32Array(n*c);for(let i=0;i<n*c;i++)r[i]=dv.getFloat32(o+i*4,true);return r}
  const r=new Uint32Array(n*c);for(let i=0;i<n*c;i++)r[i]=a.componentType===5125?dv.getUint32(o+i*4,true):dv.getUint16(o+i*2,true);return r};
 const hex=m=>{const f=(J.materials[m].pbrMetallicRoughness||{}).baseColorFactor||[.8,.8,.8];return'#'+f.slice(0,3).map(v=>Math.round(Math.pow(Math.max(0,v),1/2.2)*255).toString(16).padStart(2,'0')).join('')};
 const meshes=J.meshes.map(m=>m.primitives.map(p=>({pos:acc(p.attributes.POSITION),idx:p.indices!==undefined?acc(p.indices):null,col:hex(p.material),mat:J.materials[p.material].name})));
 const nodes=J.nodes.map(n=>({name:n.name||'',mesh:n.mesh,ch:n.children||[],t:n.translation||[0,0,0],q:n.rotation||[0,0,0,1],s:n.scale||[1,1,1]}));
 const child=new Set();nodes.forEach(n=>n.ch.forEach(c=>child.add(c)));return{nodes,meshes,roots:nodes.map((n,i)=>i).filter(i=>!child.has(i))}}
// matriz 4x4 (coluna) de translação, rotação (quaternion) e escala
function glbMat(n){const[x,y,z,w]=n.q,[sx,sy,sz]=n.s;return[(1-2*(y*y+z*z))*sx,2*(x*y+z*w)*sx,2*(x*z-y*w)*sx,0,2*(x*y-z*w)*sy,(1-2*(x*x+z*z))*sy,2*(y*z+x*w)*sy,0,2*(x*z+y*w)*sz,2*(y*z-x*w)*sz,(1-2*(x*x+y*y))*sz,0,n.t[0],n.t[1],n.t[2],1]}
function m4(a,b){const o=new Array(16);for(let c=0;c<4;c++)for(let r=0;r<4;r++)o[c*4+r]=a[r]*b[c*4]+a[4+r]*b[c*4+1]+a[8+r]*b[c*4+2]+a[12+r]*b[c*4+3];return o}
// extra: {nome:[rx,ry,rz]} gira o nó em torno da sua origem
function glbBake(g,extra){const out=[];const rot=e=>{const[a,b,c]=e,ca=Math.cos(a),sa=Math.sin(a),cb=Math.cos(b),sb=Math.sin(b),cc=Math.cos(c),sc=Math.sin(c);const X=[1,0,0,0,0,ca,sa,0,0,-sa,ca,0,0,0,0,1],Y=[cb,0,-sb,0,0,1,0,0,sb,0,cb,0,0,0,0,1],Z=[cc,sc,0,0,-sc,cc,0,0,0,0,1,0,0,0,0,1];return m4(m4(Y,X),Z)};
 const walk=(i,P,name0)=>{const n=g.nodes[i];let L=glbMat(n);const ex=extra&&extra[n.name];if(ex)L=m4(L,rot(ex));const W=m4(P,L);
  if(n.mesh!==undefined)for(const p of g.meshes[n.mesh]){const v=p.pos,ix=p.idx,T=ix?ix.length:v.length/3;for(let k=0;k<T;k+=3){const t=[];for(let j=0;j<3;j++){const a=(ix?ix[k+j]:k+j)*3,x=v[a],y=v[a+1],z=v[a+2];t.push([W[0]*x+W[4]*y+W[8]*z+W[12],W[1]*x+W[5]*y+W[9]*z+W[13],W[2]*x+W[6]*y+W[10]*z+W[14]])}out.push({t,col:p.col,mat:p.mat,part:n.name})}}
  n.ch.forEach(c=>walk(c,W))};
 g.roots.forEach(r=>walk(r,[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1]));return out}
// modelo estático em fatias ao longo de z (só desenha o que está perto da câmera)
function glbSlices(g,flip){const tr=glbBake(g),S=3,sl={};for(const f of tr){if(flip)f.t=f.t.map(p=>[-p[0],p[1],-p[2]]);const k=Math.floor((f.t[0][2]+f.t[1][2]+f.t[2][2])/3/S);(sl[k]=sl[k]||[]).push(f)}return{sl,S}}
function glbDrawSlices(m,ov,far){for(const k in m.sl){const q=(+k+.5)*m.S;if(behind(q,far||60))continue;for(const f of m.sl[k])face(f.t,ov&&ov[f.mat]||f.col)}}
