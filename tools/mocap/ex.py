import json,struct,numpy as np,base64
f=open('/tmp/rm/ual/Universal Animation Library[Standard]/Unreal-Godot/UAL1_Standard.glb','rb').read()
jl=struct.unpack('<I',f[12:16])[0];J=json.loads(f[20:20+jl]);bo=20+jl+8
N=J['nodes'];name={n['name']:i for i,n in enumerate(N)}
par={}
for i,n in enumerate(N):
    for c in n.get('children',[]):par[c]=i
def acc(i):
    A=J['accessors'][i];bv=J['bufferViews'][A['bufferView']];o=bo+bv.get('byteOffset',0)+A.get('byteOffset',0);c={'SCALAR':1,'VEC3':3,'VEC4':4}[A['type']]
    return np.frombuffer(f,dtype='<f4',count=A['count']*c,offset=o).reshape(A['count'],c)
def qm(q):
    x,y,z,w=q;return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def local(i,ov):
    n=N[i];t=np.array(ov.get((i,'t'),n.get('translation',[0,0,0])),float);q=ov.get((i,'r'),n.get('rotation',[0,0,0,1]));s=np.array(ov.get((i,'s'),n.get('scale',[1,1,1])),float)
    L=np.eye(4);L[:3,:3]=qm(q)@np.diag(s);L[:3,3]=t;return L
cache={}
def world(i,ov):
    if i in cache:return cache[i]
    L=local(i,ov);W=world(par[i],ov)@L if i in par else L;cache[i]=W;return W
def sample(a,t):
    ov={}
    for ch in a['channels']:
        s=a['samplers'][ch['sampler']];ts=acc(s['input'])[:,0];vs=acc(s['output']);p=ch['target']['path'];nd=ch['target']['node']
        k=np.searchsorted(ts,t,side='right')-1;k=max(0,min(k,len(ts)-1));k2=min(k+1,len(ts)-1)
        u=0 if k2==k else (t-ts[k])/(ts[k2]-ts[k]);u=min(max(u,0),1)
        a0,a1=vs[k],vs[k2]
        if p=='rotation':
            if np.dot(a0,a1)<0:a1=-a1
            v=a0*(1-u)+a1*u;v/=np.linalg.norm(v)
        else:v=a0*(1-u)+a1*u
        ov[(nd,{'translation':'t','rotation':'r','scale':'s'}[p])]=v
    return ov
def P(nm):
    return world(name[nm],CUR)[:3,3]*np.array([-1,1,1])   # espelha x
def nrm(v):
    l=np.linalg.norm(v);return v/l if l>1e-9 else np.array([0,1,0.])
def frame(a,t):
    global CUR,cache
    CUR=sample(a,t);cache={}
    pel=P('pelvis');s3=P('spine_03');nk=P('neck_01');hd=P('Head')
    H=np.array([pel[0],.82+(pel[1]-.9167),pel[2]])
    u=nrm(nk-pel);NB=H+u*.62
    lat=nrm(P('upperarm_r')-P('upperarm_l'));lat=nrm(lat-np.dot(lat,u)*u)
    shR=NB+lat*.15-u*.04;shL=NB-lat*.15-u*.04
    def arm(s,x):
        up,lo,hn=P('upperarm_'+x),P('lowerarm_'+x),P('hand_'+x)
        e=s+nrm(lo-up)*.28;w=e+nrm(hn-lo)*.27;return e,w
    eR,wR=arm(shR,'r');eL,wL=arm(shL,'l')
    hl=nrm(P('thigh_r')-P('thigh_l'));hipR=H+hl*.1;hipL=H-hl*.1
    def leg(h,x):
        th,ca,fo=P('thigh_'+x),P('calf_'+x),P('foot_'+x);k=h+nrm(ca-th)*.42;an=k+nrm(fo-ca)*.38;return k,an
    kR,aR=leg(hipR,'r');kL,aL=leg(hipL,'l')
    tR=nrm(P('ball_r')-P('foot_r'));tL=nrm(P('ball_l')-P('foot_l'))
    hu=nrm(hd-s3)
    def hand(x):
        h=P('hand_'+x);al=nrm(P('middle_01_'+x)-h);si=nrm(P('index_01_'+x)-P('pinky_01_'+x));return al,si
    hR_,hsR_=hand('r');hL_,hsL_=hand('l')
    V=[H,NB,NB+hu*.5,shR,eR,wR,shL,eL,wL,hipR,kR,aR,hipL,kL,aL,tR,tL,lat,u,hu,hR_,hand('r')[1],hand('l')[0],hand('l')[1]]
    # índices 11/14 (tornozelos) ficam; mãos usam 20..23
    V[20],V[21]=hand('r');V[22],V[23]=hand('l')
    return np.array(V)
WANT={'idle':'Idle_Loop','walk':'Walk_Loop','run':'Jog_Fwd_Loop','sprint':'Sprint_Loop','swidle':'Sword_Idle','swatk':'Sword_Attack','punch1':'Punch_Jab','punch2':'Punch_Cross','cast':'Spell_Simple_Shoot','castidle':'Spell_Simple_Idle_Loop','hit':'Hit_Chest','death':'Death01','roll':'Roll','jump':'Jump_Loop','jstart':'Jump_Start','jland':'Jump_Land','aim':'Pistol_Aim_Neutral','shoot':'Pistol_Shoot','interact':'Interact','talk':'Idle_Talking_Loop'}
out={};allv=[];meta={}
for k,an in WANT.items():
    a=[x for x in J['animations'] if x['name']==an][0]
    dur=max(acc(s['input'])[-1,0] for s in a['samplers'])
    n=max(2,int(round(dur*30))+1);fr=[frame(a,min(dur,i/30)) for i in range(n)]
    meta[k]=[n,round(float(dur),3)];allv.append(np.array(fr))
D=np.concatenate(allv).reshape(-1)
q=np.round(D*1000).astype(np.int16)
json.dump({'a':meta,'nv':24,'d':base64.b64encode(q.tobytes()).decode()},open('mocap.json','w'))
print(meta,len(q)*2)
import os;print(os.path.getsize('mocap.json'))
