"""Retarget de captura de movimiento CMU -> esqueleto comun, recorte, ritmo de lucha, dedos y desplazamiento de raiz."""
import numpy as np, json, sys, functools
from scipy.spatial.transform import Rotation as Ro, Slerp
from scipy.ndimage import gaussian_filter1d as g1
import bvh
from chargen import BONES,BI,NB,C,jc,HEADJ,cJ
FPS=30
SRC={'hips':'Hips','spine':'Spine','chest':'Spine1','neck':'Neck1','head':'Head','claL':'LeftShoulder','armL':'LeftArm','foreL':'LeftForeArm','handL':'LeftHand','claR':'RightShoulder','armR':'RightArm','foreR':'RightForeArm','handR':'RightHand','thighL':'LeftUpLeg','shinL':'LeftLeg','footL':'LeftFoot','toeL':'LeftToeBase','thighR':'RightUpLeg','shinR':'RightLeg','footR':'RightFoot','toeR':'RightToeBase'}
nz=lambda v:v/np.linalg.norm(v)
def frame(d,s): d=nz(d);s=nz(s-d*(s@d));return np.stack([d,s,np.cross(d,s)],1)
def align(td,ts,sd,ss): return frame(sd,ss)@frame(td,ts).T   # rota reposo destino -> reposo origen
A={}
for s,sg in(('L',1.),('R',-1.)):
    a=cJ['fore'+s]-cJ['arm'+s];f=cJ['hand'+s]-cJ['fore'+s];ax=np.cross(a,f);X=np.array([sg,0,0]);Z=np.array([0,0,1.]);sx=np.cross(X,Z)
    A['arm'+s]=align(a,ax,X,sx);A['fore'+s]=align(f,ax,X,sx);A['cla'+s]=np.eye(3)
    A['hand'+s]=align(cJ['mid1'+s]-cJ['hand'+s],cJ['idx1'+s]-cJ['pin1'+s],X,Z)
    A['thigh'+s]=A['shin'+s]=None
    A['foot'+s]=A['toe'+s]=np.eye(3)
FC={}  # ejes de cierre de dedos
for s in 'LR':
    f=nz(cJ['mid1'+s]-cJ['hand'+s]);t=nz(cJ['idx1'+s]-cJ['pin1'+s]);n=np.cross(f,t) if s=='L' else np.cross(t,f);th=cJ['thumb2'+s]-cJ['hand'+s]
    if th@n<0:n=-n
    FC[s]=(nz(np.cross(f,n)),n,f,t)
def fingers(p,s):
    """angulos (base,punta) por dedo"""
    P=dict(relax=(18,25),fist=(78,105),open=(2,4),grip=(55,75),claw=(12,55),horns=None,point=None)
    q={}
    ax,n,f,t=FC[s]
    for i,k in enumerate(['idx','mid','ring','pin']):
        a=P[p] if P[p] else ((3,4) if (k in('idx','pin') if p=='horns' else k=='idx') else (80,108));sp={'open':(1.5-i)*7,'claw':(1.5-i)*8}.get(p,0)
        r=Ro.from_rotvec(ax*np.radians(a[0]))*Ro.from_rotvec(n*np.radians(sp)*(1 if s=='L' else -1));q[k+'1'+s]=r;q[k+'2'+s]=Ro.from_rotvec(ax*np.radians(a[1]))
    td=nz(cJ['thumb2'+s]-cJ['thumb1'+s]);ta=nz(np.cross(td,nz(n*.8+-t*.6)));k={'fist':(38,45),'horns':(45,50),'point':(38,45),'grip':(30,30),'relax':(10,12),'open':(-12,0),'claw':(0,25)}[p];q['thumb1'+s]=Ro.from_rotvec(ta*np.radians(k[0]));q['thumb2'+s]=Ro.from_rotvec(ta*np.radians(k[1]));return q
@functools.lru_cache(None)
def take(c):
    s,t=c.split('_');import os
    b=bvh.load(os.environ.get('CMU','/opt/w/src/cmu')+f'/data/{int(s):03d}/{c}.bvh');n,G,P,dt=bvh.fk(b);off=b[2];I=n.index;leg=sum(abs(np.linalg.norm(off[I(x)])) for x in('LeftLeg','LeftFoot'));return n,G,P,dt,off,leg
REF=dict(hip=cJ['hips'][1]+8.17,)
RJ={b:(cJ[b] if b in cJ else cJ['head'])*1.0 for b,_ in BONES}
PAR=[BI[p] if p else -1 for _,p in BONES]
OFF=np.array([RJ[b]-(RJ[p] if p else np.array([0,-8.17,0])) for b,p in BONES])/REF['hip'];OFF[0]=[0,1,0]
def tfk(L,hp):
    n=len(L);G=np.zeros((n,NB,3,3));P=np.zeros((n,NB,3))
    for i in range(NB):
        if PAR[i]<0:G[:,i]=L[:,i];P[:,i]=hp
        else:G[:,i]=G[:,PAR[i]]@L[:,i];P[:,i]=P[:,PAR[i]]+np.einsum('nij,j->ni',G[:,PAR[i]],OFF[i])
    return G,P
def local(c,fr):
    """rotaciones locales destino para frames (float) de la toma c"""
    n,G,P,dt,off,leg=take(c);I=n.index;fr=np.clip(fr,0,len(P)-1.001);i0=np.round(fr).astype(int);Gt=np.tile(np.eye(3),(len(fr),NB,1,1))
    for b,(bn,pa) in enumerate(BONES):
        if bn in SRC:
            R=G[i0,I(SRC[bn])];a=A.get(bn)
            if a is None and bn[:-1] not in('thigh','shin'): a=np.eye(3)
            if a is None:
                s=bn[-1];ch={'thigh':('LeftLeg','shin'),'shin':('LeftFoot','foot')}[bn[:-1]];sd=off[I(ch[0].replace('Left','Left' if s=='L' else 'Right'))];td=cJ[ch[1]+s]-cJ[bn];a=align(td,np.array([1.,0,0]),sd,np.array([1.,0,0]))
            Gt[:,b]=R@a
        elif pa: Gt[:,b]=Gt[:,BI[pa]]
    L=np.zeros_like(Gt)
    for b in range(NB): L[:,b]=Gt[:,b] if PAR[b]<0 else np.swapaxes(Gt[:,PAR[b]],1,2)@Gt[:,b]
    hp=P[i0,0]/leg*np.linalg.norm(OFF[BI['shinL']])*0+P[i0,0]*((np.linalg.norm(OFF[BI['shinL']])+np.linalg.norm(OFF[BI['footL']]))/leg);return L,hp
def Rm(ax,d): return Ro.from_euler(ax,d,degrees=True).as_matrix()
def mirror(L,hp):
    M=np.diag([-1.,1,1]);o=L.copy()
    for i,(b,_) in enumerate(BONES):
        j=BI[b[:-1]+('R' if b[-1]=='L' else 'L')] if b[-1] in 'LR' and b[:-1]+('R' if b[-1]=='L' else 'L') in BI else i;o[:,j]=M@L[:,i]@M
    return o,hp*np.array([-1,1,1])
def build(name,c,seg,fist='relax',loop=False,face=None,mir=False,root='extract',ground=True,smooth=0,fistR=None,post=None,yref=0,lean=0,hipy=0,keepy=False,rmax=None,speed=1.0,facefr=None,aim=None,nomove=False):
    """seg: lista de (frame_origen, tiempo_salida_s)"""
    F=np.array([s[0] for s in seg],float);T=np.array([s[1] for s in seg],float)/speed;n=int(round(T[-1]*FPS))+1;t=np.arange(n)/FPS
    # interpolacion monotona del tiempo
    from scipy.interpolate import PchipInterpolator
    fr=PchipInterpolator(T,F)(t) if len(seg)>2 else np.interp(t,T,F);L,hp=local(c,fr)
    if smooth:
        q=np.stack([Ro.from_matrix(L[:,b]).as_quat() for b in range(NB)],1);
        for i in range(1,n): s=np.sign((q[i]*q[i-1]).sum(-1,keepdims=True));q[i]*=np.where(s==0,1,s)
        q=g1(q,smooth,axis=0,mode='nearest');q/=np.linalg.norm(q,axis=-1,keepdims=True);L=np.stack([Ro.from_quat(q[:,b]).as_matrix() for b in range(NB)],1);hp=g1(hp,smooth,axis=0,mode='nearest')
    if mir: L,hp=mirror(L,hp)
    # orientar hacia +Z
    if face is None:
        k=np.arange(n) if loop else np.array([0]);
        if facefr is not None:k=np.array([int(facefr*(n-1))])
        f=L[k,0][:,:,2].mean(0);yaw=np.degrees(np.arctan2(f[0],f[2]))
        if loop and not nomove and root!='none' and np.linalg.norm(hp[-1,[0,2]]-hp[0,[0,2]])>.8: d=hp[-1]-hp[0];yaw=np.degrees(np.arctan2(d[0],d[2]))
    else: yaw=face
    if aim:
        L0,h0=local(c,np.array([float(aim[1])]));G0,P0=tfk(L0,h0);d=P0[0,BI[aim[0]]]-P0[0,0];yaw=np.degrees(np.arctan2(d[0]*(-1 if mir else 1),d[2]))+(aim[2] if len(aim)>2 else 0)
    R=Rm('y',-yaw);L[:,0]=R@L[:,0];hp=hp@R.T
    if lean: L[:,BI['spine']]=L[:,BI['spine']]@Rm('x',lean)
    for s in 'LR':
        p=(fistR if (s=='R' and fistR) else fist);p=[(0,p)] if isinstance(p,str) else p
        for i in range(n):
            u=i/max(1,n-1);cur=[x for x in p if x[0]<=u][-1][1]
            for b,r in FQ(cur,s).items(): L[i,BI[b]]=r
    if post: L,hp=post(L,hp,t)
    if loop:  # funde final con principio
        m=max(3,int(n*.18));q=[Ro.from_matrix(L[:,b]).as_quat() for b in range(NB)];lin=np.linspace(0,1,n)[:,None];drift=hp[-1]-hp[0];hp=hp-lin*np.array([0,drift[1],0])
        for b in range(NB):
            d=(Ro.from_matrix(L[-1,b]).inv()*Ro.from_matrix(L[0,b])).as_rotvec()
            w=np.zeros(n);w[-m:]=(lambda x:x*x*(3-2*x))(np.linspace(0,1,m));L[:,b]=(Ro.from_matrix(L[:,b])*Ro.from_rotvec(w[:,None]*d)).as_matrix()
    # raiz
    xz=hp[:,[0,2]]-hp[0,[0,2]]
    if loop: path=np.linspace(0,1,n)[:,None]*xz[-1]
    elif root=='extract': path=g1(xz,2.0,axis=0,mode='nearest');path-=path[0]
    else: path=np.zeros_like(xz)
    res=xz-path;
    if loop: res-=res.mean(0)
    hp=hp.copy();hp[:,[0,2]]=np.clip(res,-.25,.25)
    if root=='none' : path=xz*0
    # contacto con el suelo
    G,P=tfk(L,hp);fy=np.minimum.reduce([P[:,BI[b],1]-h for b,h in(('footL',.078),('footR',.078),('toeL',.018),('toeR',.018))]);body=np.minimum.reduce([P[:,BI[b],1]-h for b,h in(('hips',.10),('chest',.11),('head',.09),('handL',.03),('handR',.03),('foreL',.04),('foreR',.04),('shinL',.05),('shinR',.05))]);fy=np.minimum(fy,body)
    if ground=='full': hp[:,1]-=g1(fy,1.0,mode='nearest')
    elif ground=='start': hp[:,1]-=np.median(fy[:3])
    elif ground: hp[:,1]-=np.minimum(g1(fy,1.5,mode='nearest'),fy) if ground=='min' else np.median(np.sort(fy)[:max(1,n//3)])
    hp[:,1]+=hipy
    return dict(name=name,n=n,L=L,hp=hp,path=path,loop=loop)
def cycle(c,f0,lo,hi):
    La,_=local(c,np.arange(f0,f0+hi+1).astype(float));q=np.stack([Ro.from_matrix(La[:,b]).as_quat() for b in range(1,24)],1);d=1-np.abs((q*q[:1]).sum(-1));v=d.sum(1);k=lo+int(np.argmin(v[lo:hi]));return f0+k
@functools.lru_cache(None)
def FQ(p,s): return {b:r.as_matrix() for b,r in fingers(p,s).items()}
def reverse(c,name): return dict(name=name,n=c['n'],L=c['L'][::-1].copy(),hp=c['hp'][::-1].copy(),path=c['path'][::-1]-c['path'][-1],loop=False)
def export(clips,out):
    J={}
    for c in clips:
        n=c['n'];tr={}
        for i,(b,_) in enumerate(BONES):
            q=Ro.from_matrix(c['L'][:,i]).as_quat()
            for k in range(1,n):
                if q[k]@q[k-1]<0:q[k]*=-1
            if np.abs(q-q[0]).max()<2e-3: q=q[:1]
            if len(q)==1 and abs(q[0][3])>.99999: continue
            tr[b]=np.round(q,4).reshape(-1).tolist()
        J[c['name']]=dict(n=n,loop=bool(c['loop']),hips=np.round(c['hp'],4).reshape(-1).tolist(),path=np.round(c['path'],4).reshape(-1).tolist(),tr=tr)
    json.dump(dict(fps=FPS,bones=[b for b,_ in BONES],clips=J),open(out,'w'),separators=(',',':'))
