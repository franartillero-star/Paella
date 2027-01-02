"""Generador procedural de personajes: malla humana + ropa + pelo + accesorios + texturas PBR + esqueleto comun."""
import numpy as np, io, sys, os, json
from PIL import Image
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
import mh
from rast import raster,noise
from glb import GLB
# ---------------------------------------------------------------- esqueleto comun
BONES=[('hips',None),('spine','hips'),('chest','spine'),('neck','chest'),('head','neck'),('jaw','head'),('eyeL','head'),('eyeR','head')]
for s in 'LR':
    BONES+=[('cla'+s,'chest'),('arm'+s,'cla'+s),('fore'+s,'arm'+s),('hand'+s,'fore'+s)]
    for f in ['thumb','idx','mid','ring','pin']: BONES+=[(f+'1'+s,'hand'+s),(f+'2'+s,f+'1'+s)]
    BONES+=[('thigh'+s,'hips'),('shin'+s,'thigh'+s),('foot'+s,'shin'+s),('toe'+s,'foot'+s)]
BONES+=[('hat1','head'),('hat2','hat1')]
for k in ['hairL','hairR','hairB']: BONES+=[(k+'1','head'),(k+'2',k+'1')]
for k in 'FBLR': BONES+=[('skirt'+k+'1','hips'),('skirt'+k+'2','skirt'+k+'1')]
BI={b:i for i,(b,_) in enumerate(BONES)};NB=len(BONES)
def _map(n):
    s=n[-1] if n[-2:] in('.L','.R') else ''
    m=n[:-2] if s else n
    if m in('root','pelvis','spine05'):return 'hips'
    if m in('spine04','spine03'):return 'spine'
    if m in('spine02','spine01','breast'):return 'chest'
    if m.startswith('neck'):return 'neck'
    if m in('jaw','special04','oris02','oris01','oris06','oris07') and not(m=='oris06' and s==''): return 'jaw'
    if m.startswith('tongue'):return 'jaw'
    if m=='eye':return 'eye'+s
    if m in('clavicle','shoulder01'):return 'cla'+s
    if m.startswith('upperarm'):return 'arm'+s
    if m.startswith('lowerarm'):return 'fore'+s
    if m=='wrist' or m.startswith('metacarpal'):return 'hand'+s
    if m.startswith('finger'):
        k=['thumb','idx','mid','ring','pin'][int(m[6])-1];j=int(m[8]); return f"{k}{(1 if j<=2 else 2) if k=='thumb' else (1 if j==1 else 2)}{s}"
    if m.startswith('upperleg'):return 'thigh'+s
    if m.startswith('lowerleg'):return 'shin'+s
    if m=='foot':return 'foot'+s
    if m.startswith('toe'):return 'toe'+s
    return 'head'
HEADJ={'hips':'root','spine':'spine04','chest':'spine02','neck':'neck01','head':'head','jaw':'jaw'}
for s in 'LR':
    e='.'+s
    HEADJ.update({'eye'+s:'eye'+e,'cla'+s:'clavicle'+e,'arm'+s:'upperarm01'+e,'fore'+s:'lowerarm01'+e,'hand'+s:'wrist'+e,'thumb1'+s:'finger1-1'+e,'thumb2'+s:'finger1-3'+e,'thigh'+s:'upperleg01'+e,'shin'+s:'lowerleg01'+e,'foot'+s:'foot'+e,'toe'+s:'toe3-1'+e})
    for i,f in enumerate(['idx','mid','ring','pin']): HEADJ[f+'1'+s]=f'finger{i+2}-1'+e;HEADJ[f+'2'+s]=f'finger{i+2}-2'+e
B=mh.base();C=B['V'].copy();NV=len(C);BF=B['F'][B['G']==0];BFT=B['FT'][B['G']==0]
def _w():
    W=np.zeros((NV,NB))
    for n,l in mh.weights().items():
        a=np.array(l,float).reshape(-1,2);np.add.at(W[:,BI[_map(n)]],a[:,0].astype(int),a[:,1])
    s=W.sum(1);W[s>0]/=s[s>0][:,None];W[s==0,BI['head']]=1;return W
W0=_w()
def wsum(*n): return sum(W0[:,BI[x]] for x in n)
def jc(V,k,end='head'): return V[mh.skel()['joints'][f'{HEADJ[k]}____{end}']].mean(0)
ARM=wsum(*[b+s for s in 'LR' for b in ['arm','fore','hand']]);HAND=wsum(*[b for b,_ in BONES if any(b.startswith(x) for x in('hand','thumb','idx','mid','ring','pin'))]);LEG=wsum(*[b+s for s in 'LR' for b in('thigh','shin','foot','toe')])
FOOT=wsum('footL','footR','toeL','toeR')
cJ={k:jc(C,k) for k in HEADJ}
def armt(P):
    """coordenada a lo largo del brazo 0 hombro,1 codo,2 muneca"""
    A=np.abs(P[...,0:1]);Q=np.concatenate([A,P[...,1:]],-1);a,b,c=cJ['armL'],cJ['foreL'],cJ['handL']
    t1=((Q-a)@(b-a))/((b-a)@(b-a));t2=((Q-b)@(c-b))/((c-b)@(c-b));return np.where(t2>0,1+t2,np.minimum(t1,1))
ARM=np.clip(ARM+HAND-wsum('handL','handR'),0,1)
AT=armt(C)
# mascaras canonicas
def tmask(*ts):
    m=np.zeros(NV)
    for t in ts:
        i,d=mh.target(t);n=np.linalg.norm(d,axis=1);m[i]=np.maximum(m[i],n/n.max())
    return m
EX='expression/units/caucasian/'
M_LIP=np.clip(tmask('mouth/mouth-upperlip-volume-incr','mouth/mouth-lowerlip-volume-incr')*1.7,0,1)
M_CHK=tmask('cheek/l-cheek-volume-incr','cheek/r-cheek-volume-incr');M_NOSE=tmask('nose/nose-point-width-incr');M_EAR=tmask('ears/l-ear-scale-incr','ears/r-ear-scale-incr')
def smooth_step(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def beardmask(P,w=0.0):
    x=np.abs(P[...,0]);y=P[...,1];z=P[...,2]
    top=np.interp(x,[0,.12,.26,.36,.55,.70,.80],[6.93,6.90,6.80,6.72,6.80,7.0,7.25])+w
    m=smooth_step(-.05,.07,top-y)*smooth_step(6.0,6.22,y+ (z<.9)*0.0)
    m*=smooth_step(.12,.42,z)*(1-smooth_step(.78,.9,x)*(y<7)) ; m*=1-(x<.05)*(y>6.86)*.3
    return np.clip(m,0,1)
def normals(V,F):
    n=np.cross(V[F[:,2]]-V[F[:,0]],V[F[:,3]]-V[F[:,1]]) if F.shape[1]==4 else np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])
    N=np.zeros_like(V)
    for k in range(F.shape[1]): np.add.at(N,F[:,k],n)
    return N/np.maximum(np.linalg.norm(N,axis=1),1e-12)[:,None]
def hexc(c):
    if isinstance(c,str): c=c.lstrip('#');return np.array([int(c[i:i+2],16) for i in(0,2,4)])/255.
    return np.array(c,float)
def lap(V,F,it,lam=.5,pin=None):
    ij=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]);ij=np.concatenate([ij,ij[:,::-1]]);V=V.copy();c=np.zeros(len(V));np.add.at(c,ij[:,0],1)
    u=c>0
    if pin is not None: u&=~pin
    for _ in range(it):
        S=np.zeros_like(V);np.add.at(S,ij[:,0],V[ij[:,1]]);V[u]+=lam*(S[u]/c[u][:,None]-V[u])
    return V
AOK=0.
class Part:
    def __init__(s,V,F,UV,FT,W,atlas,paint,canon=None,morph=None,kind='body',N=None):
        s.V,s.F,s.UV,s.FT,s.W,s.atlas,s.paint,s.kind=V,F,UV,FT,W,atlas,paint,kind;s.C=canon if canon is not None else V*10;s.morph=morph;s.N=N if N is not None else normals(V,F)
# --- atlas
def uvH(uv):  # isla de cabeza/orejas/boca -> atlas H (v hacia abajo)
    u=uv.copy();v=1-uv[:,1];x=uv[:,0];o=np.zeros_like(uv);
    ear=(x<.17);mo=(~ear)&(v>.85)
    he=~(ear|mo);o[he]=np.c_[(x[he]-.638)*1.45,(v[he]-.145)*1.45]
    o[ear]=np.c_[.53+(x[ear]-.008)*1.45,.004+(v[ear]-.545)*1.35-.0];o[mo]=np.c_[.80+(x[mo]-.755),.004+(v[mo]-.862)];return o
R_EYE=(.53,.15,.10);R_HAIR=(.53,.27,.17,.35);R_BRD=(.71,.27,.11,.35);R_HAT=(.53,.64,.23,.35);R_TRIM=(.77,.64,.22,.16);R_SCARF=(.77,.81,.22,.18);R_SW=(.835,.27,.16,.36)
class Char:
    def __init__(s,spec):
        s.sp=spec;s.parts=[];s.sw=[];s.paints={};s.build_body()
    # ---- cuerpo
    def build_body(s):
        sp=s.sp;V=C.copy();a=sp.get('age',.3);m=sp.get('muscle',.6);w=sp.get('weight',.5);h=sp.get('height',.5);gd=sp.get('gender','male')
        def tri(x,n): return {n[0]:max(0,1-2*x),n[1]:1-abs(2*x-1),n[2]:max(0,2*x-1)}
        for ak,aw in (('young',1-a),('old',a)):
            mh.apply(V,f'macrodetails/caucasian-{gd}-{ak}',aw)
            for mk,mw in tri(m,('min','average','max')).items():
                for wk,ww in tri(w,('min','average','max')).items():
                    q=aw*mw*ww
                    if q<1e-4: continue
                    mh.apply(V,f'macrodetails/universal-{gd}-{ak}-{mk}muscle-{wk}weight',q)
                    if abs(h-.5)>1e-3: mh.apply(V,f"macrodetails/height/{gd}-{ak}-{mk}muscle-{wk}weight-{'max' if h>.5 else 'min'}height",q*abs(h-.5)*2)
        for k,v in sp.get('face',{}).items():
            for t in ([k.replace('*','l'),k.replace('*','r')] if '*' in k else [k]): mh.apply(V,t,v)
        for k,v in sp.get('expr',{}).items():
            for t in ([k.replace('*','left'),k.replace('*','right')] if '*' in k else [k]): mh.apply(V,EX+t,v)
        # estilizado heroico: cabeza y manos algo mayores
        hs=sp.get('head',1.13);n=V[mh.skel()['joints']['neck03____head']].mean(0);t=smooth_step(5.75,6.6,C[:,1])*(np.abs(C[:,0])<1.6);hd=t[:,None]*(hs-1);V+=(V-n)*hd
        hh=sp.get('hands',1.12)
        for sg,sd in((1,'L'),(-1,'R')):
            k=smooth_step(1.85,2.1,AT)*(C[:,0]*sg>2.5)*(C[:,1]>-2);V+=(V-jc(V,'hand'+sd))*(k*(hh-1))[:,None]
        if 'sculpt' in sp: V=sp['sculpt'](V,C)
        
        if 'tall' in sp: q=V[BF].reshape(-1,3)[:,1];sp['scale']=sp['tall']/((q.max()-q.min())*.1)
        V*=.1*sp.get('scale',1.0);V[:,1]-=V[BF].reshape(-1,3)[:,1].min()-.018
        s.V=V;s.J={k:jc(V,k) for k in HEADJ}
        s.N=normals(V,B['F'][B['G']==0]);
        # morphs faciales
        U=lambda *ts:sum((s._t(t)*x for t,x in ts),np.zeros((NV,3)))
        s.morphs=dict(blink=U(('eye-left-closure',1),('eye-right-closure',1)),smile=U(('mouth-corner-puller',.9),('mouth-retraction',.35),('mouth-part-later',.4)),
            open=U(('mouth-open',.9)),angry=U(('eyebrows-left-down',1),('eyebrows-right-down',1),('nose-compression',.7),('eye-left-slit',.4),('eye-right-slit',.4)),
            surprise=U(('eyebrows-left-up',1),('eyebrows-right-up',1),('eye-left-opened-up',.8),('eye-right-opened-up',.8)),effort=U(('mouth-retraction',.9),('mouth-part-later',.9),('mouth-depression-retraction',.4),('eye-left-slit',.7),('eye-right-slit',.7),('eyebrows-left-down',.6),('eyebrows-right-down',.6)))
        s.dyn();s.table()
    def _t(s,t):
        D=np.zeros((NV,3));i,d=mh.target(EX+t);D[i]=d*.1*s.sp.get('head',1.13)*s.sp.get('scale',1);return D
    def dyn(s):
        J=s.J;h=J['head'];k=(J['head']-J['neck'])[1]/.12
        J['hat1']=h+[0,.17*k,-.02];J['hat2']=h+[.10*k,.24*k,-.06]
        for n,x,z in(('hairL',.085,-.01),('hairR',-.085,-.01),('hairB',0,-.09)): J[n+'1']=h+np.array([x*k,.02*k,z*k]);J[n+'2']=J[n+'1']+np.array([x*.3,-.13*k,z*.3])
        hp=J['hips']
        for n,x,z in(('F',0,.14),('B',0,-.13),('L',.17,0),('R',-.17,0)): J[f'skirt{n}1']=hp+[x,-.05,z+.03];J[f'skirt{n}2']=J[f'skirt{n}1']+[x*.15,-.42,z*.15]
    def table(s,extra=None):
        """radio exterior del cuerpo por (angulo,altura) para colisionar pelo, bufandas, correas"""
        pts=s.V[np.unique(BF)];pts=pts[(ARM[np.unique(BF)]<.35)]
        if extra is not None: pts=np.concatenate([pts,extra])
        ax=s.J['neck'][2];th=np.arctan2(pts[:,0],pts[:,2]-ax);r=np.hypot(pts[:,0],pts[:,2]-ax);T=np.zeros((180,64))
        i=((th+np.pi)/(2*np.pi)*64).astype(int)%64;y=np.clip((pts[:,1]/2.4*180).astype(int),0,179);np.maximum.at(T,(y,i),r)
        for _ in range(3): T=np.maximum(T,.97*np.maximum(np.roll(T,1,1),np.roll(T,-1,1)));T[1:-1]=np.maximum(T[1:-1],.96*np.maximum(T[2:],T[:-2]))
        s.T=gaussian_filter(T,(1.0,1.2),mode=('nearest','wrap'));s.axz=ax
    def rad(s,th,y):
        a=(np.asarray(th)+np.pi)/(2*np.pi)*64-.5;b=np.clip(np.asarray(y)/2.4*180-.5,0,178.9);a0=np.floor(a).astype(int);b0=np.floor(b).astype(int);fa=a-a0;fb=b-b0;T=s.T
        return (T[b0,a0%64]*(1-fa)+T[b0,(a0+1)%64]*fa)*(1-fb)+(T[b0+1,a0%64]*(1-fa)+T[b0+1,(a0+1)%64]*fa)*fb
    def pt(s,th,y,off=0): r=s.rad(th,y)+off;return np.stack([np.sin(th)*r,np.broadcast_to(y,np.shape(r)),s.axz+np.cos(th)*r],-1)
    # ---- piezas de piel
    def skin(s,keep):
        """keep: mascara de vertices visibles"""
        hf=C[BF].mean(1);UV=B['VT'];ish=np.zeros(len(BF),bool);u=UV[BFT].mean(1)
        ish=((u[:,0]>.638)&(u[:,1]>.17))|((u[:,0]<.17)&(u[:,1]>.5)&(u[:,1]<.65))|((u[:,0]>.75)&(u[:,1]<.15))
        foot=(u[:,1]<.18)&(u[:,0]<.37)
        k=keep[BF].any(1)
        uh=uvH(UV);ub=np.c_[UV[:,0],1-UV[:,1]]
        if s.sp.get('hat',False): ish2=ish&~(C[BF][:,:,1].min(1)>s.sp.get('hatcut',7.98))
        else: ish2=ish
        s.add(Part(s.V,BF[ish2],uh,BFT[ish2],W0,'H','skin',C,s.morphs,'face',s.N))
        sel=(~ish)&k&(~foot if s.sp.get('shoes') else True)
        if sel.any(): s.add(Part(s.V,BF[sel],ub,BFT[sel],W0,'B','skin',C,None,'body',s.N))
    def add(s,p): s.parts.append(p);return p
    def eyes(s):
        for sd,sg in(('L',1),('R',-1)):
            f=B['F'][B['G']==B['names'].index(f"helper-{sd.lower()}-eye")];q=s.V[np.unique(f)];c=(q.min(0)+q.max(0))/2;r=(q[:,0].max()-q[:,0].min())/2*1.01
            nu,nv=20,12;th=np.linspace(0,np.pi*.72,nv);ph=np.linspace(0,2*np.pi,nu,endpoint=False);V=[];U=[]
            for t in th:
                for p in ph:
                    rr=r*(1+.055*np.exp(-(t/.42)**2));V.append(c+rr*np.array([np.sin(t)*np.cos(p),np.sin(t)*np.sin(p),np.cos(t)]));k=t/(np.pi*.72)*.48;U.append([R_EYE[0]+R_EYE[2]*(.5+k*np.cos(p)),R_EYE[1]+R_EYE[2]*(.5-k*np.sin(p))])
            F=[[i*nu+j,(i+1)*nu+j,(i+1)*nu+(j+1)%nu,i*nu+(j+1)%nu] for i in range(nv-1) for j in range(nu)];F=np.array(F);V=np.array(V);w=np.zeros((len(V),NB));w[:,BI['eye'+sd]]=1
            s.add(Part(V,F,np.array(U),F,w,'H','eye',kind='face',N=(V-c)/np.linalg.norm(V-c,axis=1)[:,None]))
        cell=s.swatch(s.sp.get('teeth','f3ecdc'),.3);tg=s.swatch('a8474a',.45)
        for n,cc in(('helper-upper-teeth',cell),('helper-lower-teeth',cell),('helper-tongue',tg)):
            f=B['F'][B['G']==B['names'].index(n)];U=np.tile(cc,(NV,1));s.add(Part(s.V,f,U,f,W0,'H','sw',C,s.morphs,'face'))
        ls=s.swatch('17100c',.7)
        for n in('l-eyelashes-1','r-eyelashes-1','l-eyelashes-2','r-eyelashes-2'):
            f=B['F'][B['G']==B['names'].index('helper-'+n)];s.add(Part(s.V,f,np.tile(ls,(NV,1)),f,W0,'H','sw',C,s.morphs,'face'))
    def swatch(s,col,rough=.6,metal=0.,pat=None):
        k=(str(col),rough,metal,pat)
        if k not in s.sw: s.sw.append(k)
        i=s.sw.index(k);return np.array([R_SW[0]+R_SW[2]*((i%4)+.5)/4,R_SW[1]+R_SW[3]*((i//4)+.5)/9])
    # ---- prendas (envolventes del cuerpo)
    def shell(s,mask,off,smooth=4,paint='top',cuts=(),hem=.012,noise_amp=.004,seed=0,post=None):
        F=BF;k=mask[F].all(1);f=F[k];ft=BFT[k];V=s.V.copy();u=np.unique(f)
        for fn in cuts: fn(V,f)
        e=np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,3]],f[:,[3,0]]]);es=np.sort(e,1);_,inv,cnt=np.unique(es[:,0]*100000+es[:,1],return_inverse=True,return_counts=True);bd=e[cnt[inv]==1];pin=np.zeros(NV,bool)
        V=lap(V,f,smooth,.5,pin);N=normals(V,f);o=off(C) if callable(off) else np.full(NV,off);o=o*s.sp.get('scale',1)
        nz=(noise(C*np.array([1,1.6,1]),1.3,seed,3)-.5)*2*noise_amp;V=V+N*(o+nz)[:,None]
        V[u]=lap(V,f,1,.4)[u]
        if post is not None: V=post(V,f)
        s.lastV=V[u];s.lastArm=ARM[u];N=normals(V,f)
        # dobladillo con grosor
        if hem>0 and len(bd):
            b=np.unique(bd);mp=-np.ones(NV,int);mp[b]=np.arange(len(b))+NV;V2=V[b]-N[b]*(o[b]*.9+.002)[:,None];VV=np.concatenate([V,V2]);WW=np.concatenate([W0,W0[b]]);CC=np.concatenate([C,C[b]])
            q=np.c_[bd[:,1],bd[:,0],mp[bd[:,0]],mp[bd[:,1]]]
            # uv de cada vertice de borde
            uvi=np.zeros(NV,int);uvi[f.reshape(-1)]=ft.reshape(-1);qt=np.c_[uvi[bd[:,1]],uvi[bd[:,0]],uvi[bd[:,0]],uvi[bd[:,1]]]
            NN=np.concatenate([N,-N[b]*.2+N[b]]);NN/=np.maximum(np.linalg.norm(NN,axis=1),1e-9)[:,None]
            f=np.concatenate([f,q]);ft=np.concatenate([ft,qt]);V,W,CN,N=VV,WW,CC,NN
        else: W,CN=W0,C
        UV=np.c_[B['VT'][:,0],1-B['VT'][:,1]]
        return s.add(Part(V,f,UV,ft,W,'B',paint,CN,None,'body',N))
    # ---- primitivas
    def tube(s,P,R,rect,bones,paint,atlas='H',ns=8,closed=False,flat=1.,up=None,cap=True,rep=1,kind='acc',noise_amp=0,morph=False):
        """barrido de seccion eliptica por la curva P. R radio(s). bones: matriz (n,NB) de pesos"""
        P=np.asarray(P,float);n=len(P);R=np.broadcast_to(np.asarray(R,float),(n,));T=np.roll(P,-1,0)-np.roll(P,1,0) if closed else np.gradient(P,axis=0);T/=np.maximum(np.linalg.norm(T,axis=1),1e-9)[:,None]
        up=np.array([0,1.,0]) if up is None else np.asarray(up,float);up=np.broadcast_to(up,(n,3));A=np.cross(up,T);A/=np.maximum(np.linalg.norm(A,axis=1),1e-6)[:,None];Bn=np.cross(T,A)
        m=n+1 if closed else n;ph=np.arange(ns+1)/ns*2*np.pi;V=[];U=[];W=[];N=[]
        for i in range(m):
            j=i%n;c=np.cos(ph)[:,None]*A[j]*flat+np.sin(ph)[:,None]*Bn[j];nn=np.cos(ph)[:,None]*A[j]/flat+np.sin(ph)[:,None]*Bn[j]
            V.append(P[j]+c*R[j]);N.append(nn);t=i/(m-1)*rep;t=t-np.floor(t) if rep>1 and i<m-1 else (min(t,1) if rep<=1 else 1.)
            U.append(np.c_[rect[0]+rect[2]*(ph/(2*np.pi)*.96+.02),np.full(ns+1,rect[1]+rect[3]*(.02+.96*t))]);W.append(np.tile(bones[j],(ns+1,1)))
        V=np.concatenate(V);U=np.concatenate(U);W=np.concatenate(W);N=np.concatenate(N);N/=np.maximum(np.linalg.norm(N,axis=1),1e-9)[:,None]
        if noise_amp:
            d=(noise(V,60,3,2)-.5)*2*noise_amp;V=V+N*d[:,None]
        k=ns+1;F=[[i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j] for i in range(m-1) for j in range(ns)]
        if cap and not closed:
            for i,sg in((0,-1),(m-1,1)):
                c=len(V);V=np.concatenate([V,[P[i]+T[i]*sg*R[i]*.35]]);N=np.concatenate([N,[T[i]*sg]]);U=np.concatenate([U,[U[i*k+ns//2]]]);W=np.concatenate([W,[bones[i]]])
                for j in range(ns): F.append([i*k+j,c,c,i*k+j+1] if sg<0 else [i*k+j,i*k+j+1,c,c])
        F=np.array(F);return s.add(Part(V,F,U,F,W,atlas,paint,kind=kind,N=N))
    def bw(s,n,**k):
        w=np.zeros((n,NB))
        for b,v in k.items(): w[:,BI[b]]=v
        return w/np.maximum(w.sum(1),1e-9)[:,None]
    def ball(s,c,r,rect,bone,paint,atlas='H',nu=14,nv=9,amp=0,sq=(1,1,1),kind='acc',tilt=None):
        V=[];U=[]
        for i in range(nv+1):
            t=i/nv*np.pi
            for j in range(nu+1): p=j/nu*2*np.pi;V.append([np.sin(t)*np.cos(p),np.cos(t),np.sin(t)*np.sin(p)]);U.append([rect[0]+rect[2]*(.02+.96*j/nu),rect[1]+rect[3]*(.02+.96*i/nv)])
        N=np.array(V);V=N*np.array(sq)*r
        if amp: V*=(1+amp*(noise(N*3+c[0]*50,1.7,5,2)-.5)*2)[:,None]
        if tilt is not None: V=V@tilt.T;N=N@tilt.T
        k=nu+1;F=np.array([[i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j] for i in range(nv) for j in range(nu)]);w=s.bw(len(V),**({bone:1} if isinstance(bone,str) else bone))
        return s.add(Part(V+c,F,np.array(U),F,w,atlas,paint,kind=kind,N=N))
    def locks(s,guides,widths,rect,Ws,paint='hair',ns=4,flat=.45,kind='acc',outn=None,morph=None,taper=(.75,1,.12),seed=0):
        """mechones: guides (n,k,3)"""
        rng=np.random.default_rng(seed);G=np.asarray(guides);n,k,_=G.shape;T=np.gradient(G,axis=1);T/=np.maximum(np.linalg.norm(T,axis=2),1e-9)[...,None]
        O=outn if outn is not None else G-np.array([0,0,s.axz])*1.0;O=O.copy()
        if outn is None:O[...,1]=0
        O-= (O*T).sum(-1,keepdims=True)*T;O/=np.maximum(np.linalg.norm(O,axis=2),1e-6)[...,None];S=np.cross(T,O)
        t=np.linspace(0,1,k);prof=np.interp(t,[0,.35,1],taper);ph=np.arange(ns)/ns*2*np.pi;w=np.asarray(widths)[:,None]*prof
        V=G[:,:,None]+(S[:,:,None]*np.cos(ph)[None,None,:,None]+O[:,:,None]*np.sin(ph)[None,None,:,None]*flat)*w[:,:,None,None]
        N=S[:,:,None]*np.cos(ph)[None,None,:,None]*.55+O[:,:,None]*(np.sin(ph)[None,None,:,None]*.7+.55)
        N/=np.linalg.norm(N,axis=-1,keepdims=True);u0=rng.random(n)*.75
        U=np.zeros((n,k,ns+1,2));U[...,0]=rect[0]+rect[2]*(u0[:,None,None]+.22*np.abs(np.linspace(-1,1,ns+1))[None,None])+.0;U[...,1]=rect[1]+rect[3]*(.02+.96*t[None,:,None])
        V=np.concatenate([V,V[:,:,:1]],2);N=np.concatenate([N,N[:,:,:1]],2);q=ns+1
        b=(np.arange(n)[:,None,None]*k+np.arange(k-1)[None,:,None])*q+np.arange(ns)[None,None,:];F=np.stack([b,b+1,b+q+1,b+q],-1).reshape(-1,4)
        Wv=np.repeat(np.asarray(Ws)[:,:,None],q,2).reshape(-1,NB);V=V.reshape(-1,3)
        p=Part(V,F,U.reshape(-1,2),F,Wv,'H',paint,kind=kind,N=N.reshape(-1,3))
        if morph is not None: p.morph={m:np.repeat(np.repeat(D[morph],k,0),q,0) for m,D in s.morphs.items()}
        return s.add(p)
    # ---- pelo largo
    def longhair(s,length=.30,wave=.012,freq=3.,vol=.02,n=120,front=.95,width=.016,top=.10,seed=1,rows=3,frizz=.004,curl=0,part=0):
        rng=np.random.default_rng(seed);h=s.J['head'];K=12;sc=s.sp.get('head',1.13)/1.13*s.sp.get('scale',1);G=[];Wd=[];Ws=[]
        for i in range(n):
            th=(rng.random()*2-1)*np.pi;
            if abs(th)<front: th=np.sign(th or 1)*(front+rng.random()*.5)
            row=rng.random()**.8;y0=h[1]+(top-.09*row)*sc;L=length*(.75+.4*rng.random())*sc*(1.0+.15*(abs(th)<1.6));ph0=rng.random()*6.28;fr=freq*(.8+.4*rng.random());pts=[];r_prev=None;tt=th
            for j in range(K):
                t=j/(K-1);y=y0-L*t;w=wave*(t**.6)*np.sin(fr*t*6.28+ph0);tt=th+(w+curl*np.sin(fr*t*6.28+ph0+1.5)*t)/.12+ (0 if abs(th)>1.6 else np.sign(th)*.12*np.sin(t*3.1))
                r=s.rad(tt,y)+.006+vol*(np.sin(min(1,t*1.4)*1.7)*.8+.2)*(1-.35*row)*(.7+.6*rng.random()*.5)+wave*.8*np.cos(fr*t*6.28+ph0)*t
                r=max(r,.045); r_max=(r_prev+.028*sc) if r_prev is not None else r;r=min(r,r_max);r_prev=r
                pts.append([np.sin(tt)*r,y,s.axz+np.cos(tt)*r])
            pts=np.array(pts);
            # sube si choca con hombros
            G.append(pts);Wd.append(width*sc*(.7+.6*rng.random()))
            w=np.zeros((K,NB));t=np.linspace(0,1,K);a=np.sin(th);b=np.cos(th);kk='hairB' if (b<-.5) else ('hairL' if a>0 else 'hairR');f1=smooth_step(.1,.5,t);f2=smooth_step(.5,1,t);w[:,BI['head']]=1-f1;w[:,BI[kk+'1']]=f1*(1-f2);w[:,BI[kk+'2']]=f1*f2;Ws.append(w)
        G=np.array(G);G+=(np.random.default_rng(seed+5).normal(size=G.shape)*frizz*np.linspace(0,1,K)[None,:,None])
        s.locks(G,Wd,R_HAIR,Ws,seed=seed,flat=.5)
        nt,ny=44,10;tt=np.linspace(front+.08,2*np.pi-front-.08,nt);V=[];U=[];W=[]
        for a in range(ny):
            q=a/(ny-1);y=h[1]+(top-length*.93*q)*sc;r=s.rad(tt,y)+.004+vol*.62*np.sin(min(1,q*1.5)*1.7)+wave*.35*np.sin(tt*9+q*7)+.004*np.sin(tt*23+q*5)
            if a: r=np.minimum(r,rp+.024*sc)
            rp=r;yy=y+.018*np.sin(tt*11)*(q>.9);V.append(np.stack([np.sin(tt)*r,np.broadcast_to(yy,r.shape),s.axz+np.cos(tt)*r],-1));U.append(np.stack([R_HAIR[0]+R_HAIR[2]*(.04+.92*np.abs(((tt*1.1)%2)-1)),np.full(nt,R_HAIR[1]+R_HAIR[3]*(.02+.8*q))],-1))
            w=np.zeros((nt,NB));f1=smooth_step(.1,.5,q);f2=smooth_step(.5,1,q)
            for j,x in enumerate(tt): k='hairB' if np.cos(x)<-.5 else('hairL' if np.sin(x)>0 else 'hairR');w[j,BI[k+'1']]=f1*(1-f2);w[j,BI[k+'2']]=f1*f2
            w[:,BI['head']]=1-f1;W.append(w)
        V=np.concatenate(V);F=np.array([[a*nt+b,(a+1)*nt+b,(a+1)*nt+b+1,a*nt+b+1] for a in range(ny-1) for b in range(nt-1)]);N=normals(V,F)
        if ((V-np.array([0,0,s.axz]))*N)[:,[0,2]].sum()<0:F=F[:,::-1];N=-N
        F2=np.concatenate([F,F[:,::-1]+len(V)]);s.add(Part(np.concatenate([V,V-N*.004]),F2,np.concatenate([U,U]).reshape(-1,2) if 0 else np.tile(np.concatenate(U),(2,1)),F2,np.tile(np.concatenate(W),(2,1)),'H','hair',kind='acc',N=np.concatenate([N,-N])))
    def scalp(s,lo=7.0,off=.006,hair_line=7.85,paint='haircap',noise_amp=.003,extra=None):
        """casquete de pelo corto"""
        y=C[:,1];z=C[:,2];x=np.abs(C[:,0]);hl=np.interp(z,[-1.2,-.3,.2,.55,.9,1.3],[lo-.45,lo-.1,lo+.55,lo+.75,hair_line-.12,hair_line]);m=(y>hl)&(M_EAR<.02)&(y>5)
        o=(lambda P:off(P)*np.ones(len(P))) if callable(off) else (lambda P:np.full(len(P),off))
        F=BF;k=m[F].all(1);f=F[k];V=lap(s.V,f,2);N=normals(V,f);oo=o(C)*smooth_step(0,.25,y-hl)+.0015;V=V+N*(oo+(noise(C,6,9,2)-.5)*2*noise_amp*smooth_step(0,.3,y-hl))[:,None]
        N=normals(V,f);UV=np.zeros((NV,2));th=np.arctan2(C[:,0],C[:,2]-.1);UV[:,0]=R_HAIR[0]+R_HAIR[2]*(.05+.9*np.abs(((th/np.pi*3)%2)-1));UV[:,1]=R_HAIR[1]+R_HAIR[3]*np.clip(.03+.9*(8.6-y)/2,.02,.98)
        s.add(Part(V,f,UV,f,W0,'H','hair',C,None,'acc',N))
    def tufts(s,mask,n,L,width,dirv=(0,-1,.25),rect=R_BRD,K=3,seed=3,paint='beard',nmix=.6,jit=.35,ns=3,lenfn=None,morph=True,curl=0,kind='face'):
        """mechones cortos sobre la piel (barba, cejas, pelaje)"""
        rng=np.random.default_rng(seed);f=BF;a=mask[f].mean(1);ar=np.linalg.norm(np.cross(s.V[f[:,2]]-s.V[f[:,0]],s.V[f[:,3]]-s.V[f[:,1]]),axis=1);p=a*ar;p/=p.sum();idx=rng.choice(len(f),n,p=p)
        b=rng.random((n,2));q=f[idx];P=(s.V[q[:,0]]*(1-b[:,:1])+s.V[q[:,1]]*b[:,:1])*(1-b[:,1:])+(s.V[q[:,3]]*(1-b[:,:1])+s.V[q[:,2]]*b[:,:1])*b[:,1:];N=s.N[q].mean(1);N/=np.linalg.norm(N,axis=1)[:,None]
        D=np.asarray(dirv(P,N) if callable(dirv) else np.tile(dirv,(n,1)),float);D=D/np.maximum(np.linalg.norm(D,axis=1),1e-9)[:,None]+N*nmix+rng.normal(size=(n,3))*jit*.5;D/=np.linalg.norm(D,axis=1)[:,None]
        l=L*(.7+.6*rng.random(n));
        if lenfn is not None: l=l*lenfn(C[q].mean(1))
        t=np.linspace(0,1,K);G=P[:,None]+D[:,None]*(l[:,None]*t[None])[...,None];g=np.array([0,-1,0]);G=G+g*(l[:,None]*(t[None]**2)*.35)[...,None]-N[:,None]*.002
        if curl: G+=np.cross(D,N)[:,None]*(np.sin(t*5)[None,:,None]*curl*l[:,None,None])
        vi=q[:,0];Ws=np.repeat(W0[q].mean(1)[:,None],K,1)
        s.locks(G,width*(.7+.6*rng.random(n)),rect,Ws,paint,ns=ns,flat=.5,kind=kind,outn=np.repeat(N[:,None],K,1),morph=vi if morph else None,taper=(1,.85,.08),seed=seed)
    def brows(s,thick=1.,n=16,arch=0,L=.013):
        for sg in(1,-1):
            t=np.linspace(0,1,n);cx=.13+.42*t;cy=7.545+.085*np.sin(t*np.pi*.75)-.05*t**2+arch*(t-.4)*.1;tr=cKDTree(C[:13380][:, :2]);fr=np.where((C[:13380,2]>.8)&(np.abs(C[:13380,1]-7.5)<.5))[0];tr=cKDTree(C[fr][:,:2]);d,i=tr.query(np.c_[cx*sg,cy],k=4);w=1/(d+1e-3);w/=w.sum(1)[:,None];vi=fr[i];P=(s.V[vi]*w[...,None]).sum(1);N=(s.N[vi]*w[...,None]).sum(1)
            G=[];W=[];O=[];Vi=[]
            for r in range(2):
                D=np.stack([sg*(.55+.7*t),.75-1.1*t+r*-.35,0*t],-1);D-=(D*N).sum(1)[:,None]*N;D/=np.linalg.norm(D,axis=1)[:,None];l=L*(1-.35*t)*s.sp.get('head',1.13)*s.sp.get('scale',1);p=P+np.array([0,(.5-r)*.005*thick,0])
                G.append(np.stack([p+N*.0005,p+D*(l*.5)[:,None]+N*.0025,p+D*l[:,None]+N*.001],1));W.append(np.repeat(W0[vi[:,0]][:,None],3,1));O.append(np.repeat(N[:,None],3,1));Vi.append(vi[:,0])
            s.locks(np.concatenate(G),np.full(2*n,.0036*thick),R_BRD,np.concatenate(W),'beard',ns=4,flat=.5,kind='face',outn=np.concatenate(O),morph=np.concatenate(Vi),taper=(.8,1,.2),seed=7+sg)
    # ---- gorro navideno
    def santahat(s,side=1,y0=.09,h=.25,tilt=.0,brim=.031,gap=.013,pom=.044,paint='hat'):
        sc=s.sp.get('head',1.13)/1.13*s.sp.get('scale',1);hd=s.J['head'];n=28;th=np.linspace(-np.pi,np.pi,n,endpoint=False);yb=hd[1]+(y0+.012*np.cos(th)+tilt*np.sin(th))*sc
        base=s.pt(th,yb,0)
        # anillo minimo: elipse envolvente
        rr=np.hypot(base[:,0],base[:,2]-s.axz);rr=np.maximum(rr,gaussian_filter(rr,2,mode='wrap'))+gap*sc;ring=np.stack([np.sin(th)*rr,yb,s.axz+np.cos(th)*rr],-1)
        s.tube(ring,brim*sc,R_TRIM,s.bw(n,head=1),'trim',ns=9,closed=True,rep=1,noise_amp=.0045*sc)
        c0=ring.mean(0);K=12;V=[];U=[];W=[];Nn=[];ts=np.linspace(0,1,K)
        for t in ts:
            # eje curvo: sube y cae al lado
            ax=c0+np.array([side*(.02*t+.17*t**2.6),(h*.62)*np.sin(min(t*1.9,np.pi*.98)*.86)*1.0-.10*t**4,-.05*t-.05*t**2])*sc
            k=(1-t)**.75*(1-.05*np.sin(t*6))+.055*(1 if t<1 else .6);tl=smooth_step(.45,1,t)*1.5*side
            for j in range(n+1):
                q=(ring[j%n]-c0)*k;q=np.array([q[0]*np.cos(tl)+q[1]*np.sin(tl)*1,-q[0]*np.sin(tl)*.9+q[1]*np.cos(tl),q[2]]);wr=1+.05*np.sin(j/n*6.28*5+t*9)*np.sin(t*np.pi)
                V.append(ax+q*wr);U.append([R_HAT[0]+R_HAT[2]*(.02+.96*j/n),R_HAT[1]+R_HAT[3]*(.98-.96*t)]);w=np.zeros(NB);a=smooth_step(.3,.55,t);b=smooth_step(.6,.95,t);w[BI['head']]=1-a;w[BI['hat1']]=a*(1-b);w[BI['hat2']]=a*b;W.append(w)
        V=np.array(V);k=n+1;F=np.array([[i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j] for i in range(K-1) for j in range(n)]);N=normals(V,F);
        for i in range(K): m=(N[i*k]+N[i*k+n]);m/=np.linalg.norm(m);N[i*k]=N[i*k+n]=m
        s.J['hat1']=V[5*k:6*k].mean(0);s.J['hat2']=V[8*k:9*k].mean(0);s.add(Part(V,F,np.array(U),F,np.array(W),'H',paint,kind='acc',N=N))
        tip=V[-k:].mean(0);s.ball(tip+np.array([side*.012,-.02,0])*sc,pom*sc,R_TRIM,'hat2','trim',amp=.12,nu=14,nv=10)
    def scarf(s,loops=2,r=.03,ends=2,end_len=.30,side=1,y=.02,fr=.0):
        nk=s.J['neck'];n=26
        for l in range(loops):
            th=np.linspace(-np.pi,np.pi,n,endpoint=False);yy=nk[1]+(y-.045+.026*l-.028*np.cos(th+.4*l))-.0;P=s.pt(th,yy,r*.35+.006);rr=np.hypot(P[:,0],P[:,2]-s.axz);cap=.105+.012*(1-l);rr=np.clip(rr,None,cap*s.sp.get('scale',1)*1.25);P=np.stack([np.sin(th)*rr,yy,s.axz+np.cos(th)*rr],-1)
            s.tube(P,r*(1+.12*np.sin(th*3+l)),R_SCARF,s.bw(n,neck=.55,chest=.45),'scarf',ns=9,closed=True,rep=3,noise_amp=.003)
        for e in range(ends):
            K=9;t=np.linspace(0,1,K);th=side*(.30+.16*e)+.05*np.sin(t*4+e);yy=nk[1]-.045-end_len*t*(1-.18*e);P=s.pt(th,yy,.016+.012*(1-e))
            s.tube(P,np.interp(t,[0,.15,1],[.022,.036,.04]),R_SCARF,s.bw(K,chest=1),'scarf',ns=8,flat=1,up=np.stack([np.sin(th),0*t,np.cos(th)],-1)*0+np.array([0,0,1.]),rep=1) if False else s.strip(P,.038,.012,R_SCARF,s.bw(K,chest=1),'scarf')
    def strip(s,P,w,th,rect,bones,paint,atlas='H',rep=1,kind='acc'):
        """cinta con grosor apoyada en el cuerpo"""
        P=np.asarray(P);n=len(P);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];O=P-np.array([0,0,s.axz]);O[:,1]=0;O-=(O*T).sum(1)[:,None]*T;O/=np.linalg.norm(O,axis=1)[:,None];S=np.cross(T,O);w=np.broadcast_to(w,(n,))
        cs=np.array([[-1,-.5],[-1,.3],[-.8,.55],[0,.75],[.8,.55],[1,.3],[1,-.5]]);V=[];U=[];N=[];W=[]
        for i in range(n):
            for a,b in cs:
                V.append(P[i]+S[i]*a*w[i]+O[i]*b*th);t=i/(n-1)*rep;t=t%1 if i<n-1 else 1;U.append([rect[0]+rect[2]*(.5+.47*a),rect[1]+rect[3]*(.02+.96*t)]);q=S[i]*(a if abs(a)>.9 else a*.3)+O[i]*(1 if abs(a)<.95 else .3);N.append(q/np.linalg.norm(q));W.append(bones[i])
        k=len(cs);F=[[i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j] for i in range(n-1) for j in range(k-1)];F+= [[0,j,j+1,j+1] for j in range(1,k-1)]+[[(n-1)*k,(n-1)*k+j+1,(n-1)*k+j,(n-1)*k+j] for j in range(1,k-1)];F=np.array(F);F=F[:,::-1]
        # orientar
        V=np.array(V);N=np.array(N);fn=np.cross(V[F[0,1]]-V[F[0,0]],V[F[0,2]]-V[F[0,0]])
        if fn@N[F[0]].sum(0)<0: F=F[:,::-1]
        return s.add(Part(V,F,np.array(U),F,np.array(W),atlas,paint,kind=kind,N=N))
    def capshell(s,mask,off,rect,paint,smooth=6,open_y=None,atlas='H',hem=True,flare=None):
        f=BF[mask[BF].all(1)];V=lap(s.V,f,smooth);N=normals(V,f);V=V+N*(off(C) if callable(off) else np.full(NV,off))[:,None]*s.sp.get('scale',1)
        V=lap(V,f,2,.4)
        if flare is not None: V=flare(V)
        N=normals(V,f);th=np.arctan2(C[:,0],C[:,2]-.1);U=np.c_[rect[0]+rect[2]*(.04+.92*np.abs(th)/np.pi),rect[1]+rect[3]*np.clip(.03+.94*(8.8-C[:,1])/3.2,.02,.98)]
        F2=np.concatenate([f,f[:,::-1]+NV]);s.add(Part(np.concatenate([V,V-N*.006]),F2,np.tile(U,(2,1)),F2,np.tile(W0,(2,1)),atlas,paint,np.tile(C,(2,1)),None,'acc' if atlas=='H' else 'body',np.concatenate([N,-N])));return V
    def horn(s,p0,dirs,L,r,rect,bone='head',paint='horn',ns=9,K=12):
        """cuerno por integracion de direcciones (lista de vectores a lo largo)"""
        k=s.sp.get('head',1.13)*s.sp.get('scale',1);D=np.array(dirs,float);t=np.linspace(0,1,K);d=np.stack([np.interp(t,np.linspace(0,1,len(D)),D[:,i]) for i in range(3)],1);d/=np.linalg.norm(d,axis=1)[:,None];P=np.asarray(p0)+np.concatenate([[[0,0,0]],np.cumsum(d[:-1]*L*k/(K-1),0)]);s.tube(P,r*k*(1-t)**.8+.0012,rect,s.bw(K,**{bone:1}),paint,ns=ns,up=np.array([0.3,.2,1.]));return P
    def headpt(s,x,y,z=None,front=True):
        """punto de la superficie de la cabeza cercano a coordenadas canonicas (dm)"""
        q=np.where((C[:13380,1]>6)&(np.abs(C[:13380,0])<1.2))[0];i=q[np.argmin(((C[q]-np.array([x,y,z if z is not None else 0]))*np.array([1,1,1 if z is not None else 0]))**2@np.ones(3)-(C[q,2]*.001 if front else 0))];return s.V[i].copy(),s.N[i].copy()
    def skirt(s,y0,y1,rect,paint,off=.045,flare=.10,folds=9,amp=.018,front_open=0,ny=9,nt=48,atlas='B'):
        V=[];U=[];W=[];hp=s.J['hips'];kn=(s.J['shinL'][1])
        for a in range(ny):
            q=a/(ny-1);y=y0+(y1-y0)*q;th=np.linspace(-np.pi+front_open,np.pi-front_open,nt+1)+np.pi;hw=.5*(s.rad(np.pi/2,hp[1])+s.rad(-np.pi/2,hp[1]));hd=.5*(s.rad(0,hp[1])+s.rad(np.pi,hp[1]))
            base=s.rad(th,max(y,hp[1]-.02)) if y>hp[1]-.02 else 1/np.sqrt((np.sin(th)/hw)**2+(np.cos(th)/hd)**2);r=np.maximum(base,.0)+off+flare*q**1.2+amp*q*np.sin(th*folds+2*q);V.append(np.stack([np.sin(th)*r,np.full(nt+1,y)+.01*np.sin(th*5)*(a==ny-1),s.axz+np.cos(th)*r*1.0],1));U.append(np.stack([rect[0]+rect[2]*(.02+.96*np.linspace(0,1,nt+1)),np.full(nt+1,rect[1]+rect[3]*(.02+.96*q))],1))
            w=np.zeros((nt+1,NB));hh=smooth_step(0,.25,q);lo=smooth_step(.45,.85,q);sx,cz=np.sin(th),np.cos(th);k={'F':np.clip(cz,0,1)**2,'B':np.clip(-cz,0,1)**2,'L':np.clip(sx,0,1)**2,'R':np.clip(-sx,0,1)**2};w[:,BI['hips']]=1-hh
            for n,v in k.items(): w[:,BI[f'skirt{n}1']]=v*hh*(1-lo);w[:,BI[f'skirt{n}2']]=v*hh*lo
            W.append(w)
        V=np.concatenate(V);U=np.concatenate(U);W=np.concatenate(W);k=nt+1;F=np.array([[a*k+b,(a+1)*k+b,(a+1)*k+b+1,a*k+b+1] for a in range(ny-1) for b in range(nt)]);N=normals(V,F)
        if (N*(V-np.array([0,0,s.axz])))[:,[0,2]].sum()<0:F=F[:,::-1];N=-N
        if not front_open:
            for a in range(ny): m=N[a*k]+N[a*k+nt];m/=np.linalg.norm(m);N[a*k]=N[a*k+nt]=m
        F2=np.concatenate([F,F[:,::-1]+len(V)]);return s.add(Part(np.concatenate([V,V-N*.005]),F2,np.tile(U,(2,1)),F2,np.tile(W,(2,1)),atlas,paint,None,None,'body' if atlas=='B' else 'acc',np.concatenate([N,-N])))
    def chain(s,rx=.11,drop=.12,n=26,r=.008,col=('d9a520',.25,1.),y=.0):
        nk=s.J['neck'];th=np.linspace(-np.pi,np.pi,n,endpoint=False);yy=nk[1]+y-drop*(np.cos(th)*.5+.5)**1.5+.02;P=s.pt(th,yy,.012);c=s.swatch(*col);s.tube(P,r*(1+.35*np.cos(np.arange(n)*np.pi)),(c[0]-.006,c[1]-.006,.012,.012),s.bw(n,chest=1),'sw',ns=6,closed=True)
    # ---- gafas
    def glasses(s,shape='round',size=.024,lens=('0b0c10',.06,.0),frame=('1a1512',.3,0.),thick=.0018,wide=1.,drop=0.,clear=False,sp=0.,fwd=0.0,persol=False):
        k=s.sp.get('head',1.13)*s.sp.get('scale',1);size=size*k;thick*=k;fc=s.swatch(*frame);J=s.J;eL,eR=J['eyeL'],J['eyeR'];cy=(eL[1]+eR[1])/2-drop*k
        ev=s.V[np.where((np.abs(np.abs(C[:,0])-.31)<.22)&(np.abs(C[:,1]-7.3)<.2)&(np.arange(NV)<13380))[0]];z=ev[:,2].max()+.006*k+fwd;rect=lambda c:(c[0]-.006,c[1]-.006,.012,.012);w1=lambda n:s.bw(n,head=1)
        half=[]
        for sg,e in((1,eL),(-1,eR)):
            cx=e[0]+sg*(.002+sp)*k;n=26;t=np.linspace(0,2*np.pi,n,endpoint=False)
            if shape=='round':x,y=np.cos(t),np.sin(t)*.95
            elif shape=='square': p=4.;x=np.sign(np.cos(t))*np.abs(np.cos(t))**(2/p)*1.12;y=np.sign(np.sin(t))*np.abs(np.sin(t))**(2/p)*.80;x=x*(1+.05*y)
            elif shape=='pilot': x=np.cos(t)*1.12;y=np.sin(t)*.95-.12*np.cos(t)*0;y=np.where(y>0,y*.8,y);x=x*(1+.12*y)
            elif shape=='sport': x=np.cos(t)*1.3;y=np.sin(t)*.55+.12*np.cos(t)*sg*0
            else: x,y=np.cos(t),np.sin(t)*.82
            X=cx+x*size*wide;Y=cy+y*size;Z=z-((X-0)/.075)**2*.012-.0*Y;P=np.stack([X,Y,Z],-1);s.tube(P,thick,rect(fc),w1(n),'sw',ns=6,closed=True,up=np.array([0,0,1.]))
            c=P.mean(0)+[0,0,.0012]
            if not clear:
                lc=s.swatch(lens[0],lens[1],lens[2],'lens');V=np.concatenate([[c+[0,0,.0025]],P*.55+c*.45+[0,0,.0018],P]);F=[[0,1+j,1+(j+1)%n,1+(j+1)%n] for j in range(n)]+[[1+j,1+n+j,1+n+(j+1)%n,1+(j+1)%n] for j in range(n)];F=np.array(F);dxy=(V-c)/size;U=lc+np.c_[dxy[:,0]*.012,-dxy[:,1]*.012];N=np.c_[dxy[:,0]*.35,dxy[:,1]*.35,np.ones(len(V))];N/=np.linalg.norm(N,axis=1)[:,None]
                s.add(Part(V,F,U,F,w1(len(V)),'H','sw',kind='acc',N=N))
            io=P[np.argmin(P[:,0]*sg)];ou=P[np.argmax(P[:,0]*sg+P[:,1]*.4)];half.append(io)
            er=s.V[np.where((M_EAR>.25)&(C[:,0]*sg>0))[0]];ez=er[np.argmax(er[:,1])];A=np.array([ou,ou+[sg*.006*k,0,-.008*k],[sg*(abs(ez[0])*.98+.002),ez[1]*.35+ou[1]*.65,ez[2]*.6+ou[2]*.4],[ez[0]*1.0,ez[1]-.004,ez[2]-.005],[ez[0]*.97,ez[1]-.03*k,ez[2]-.02*k]]);s.tube(A,thick*(1.5 if shape=='square' else 1),rect(fc),w1(5),'sw',ns=5)
        a,b=half;m=(a+b)/2+[0,.003*k,.004*k];s.tube(np.array([a,m,b]),thick*1.1,rect(fc),w1(3),'sw',ns=6)
    # ---- calzado
    def shoes(s,kind='boot',h=.10,col=None,sole=.022):
        for sd,sg in(('L',1),('R',-1)):
            v=s.V[np.where((FOOT>.5)&(C[:,0]*sg>0)&(np.arange(NV)<13380))[0]];an=s.J['foot'+sd];toe=s.J['toe'+sd];d=toe-an;d[1]=0;d/=np.linalg.norm(d);sdv=np.cross([0,1,0],d);rel=v-an;a=rel@d;b=rel@sdv;y=v[:,1];a0,a1=a.min()-.012,a.max()+.018;L=a1-a0;n=15;ns=16;V=[];U=[];W=[];r0=(.665 if sg>0 else .835,.45,.16,.16)
            rows=[]
            for i in range(n):
                t=i/(n-1);x=a0+L*(1-np.cos(t*np.pi))/2;m=np.abs(a-x)<.022;bb=b[m] if m.any() else np.zeros(1);c=(bb.max()+bb.min())/2;hw=(bb.max()-bb.min())/2+.008;top=(y[m].max() if m.any() else .05)+.010;tn=(x-a0)/L
                hw=max(hw,.02)*np.interp(t,[0,.06,.15,.85,.95,1],[.35,.75,1,1,.78,.35]);hw=min(hw,.062*s.sp.get('scale',1)*1.1);top=min(top,np.interp(tn,[0,.35,.5,.75,1],[h+.02,h+.02,.105,.07,.05])*s.sp.get('scale',1)) if tn>.42 else max(h,.075)
                rows.append((x,c,hw,top))
            rows=np.array(rows);from scipy.ndimage import gaussian_filter1d as g1;rows[1:-1,1]=g1(rows[:,1],1.2)[1:-1];rows[:,2]=g1(rows[:,2],.7);rows[:,3]=g1(rows[:,3],.8)
            for i,(x,c,hw,top) in enumerate(rows):
                for j in range(ns+1):
                    p=j/ns*2*np.pi;cx,sy=np.sin(p),-np.cos(p)
                    if sy<0: yy=sole*(1+max(sy,-1)*1.0) if sy>-.72 else .0;xx=np.sign(cx)*abs(cx)**.45*(hw+.006)
                    else: yy=sole+(top-sole)*sy**.75;xx=np.sign(cx)*abs(cx)**.75*hw*(1-.12*sy)
                    q=an+d*x+sdv*(c+xx);q[1]=yy+(.012 if i==n-1 else .004 if i==n-2 else 0)*(yy<sole);V.append(q);U.append([r0[0]+r0[2]*(.02+.96*i/(n-1)),r0[1]+r0[3]*(.02+.96*j/ns)]);w=np.zeros(NB);tt=smooth_step(-.02,.03,(q-toe)@d);w[BI['toe'+sd]]=tt;w[BI['foot'+sd]]=1-tt;W.append(w)
            k=ns+1;F=[[i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j] for i in range(n-1) for j in range(ns)]
            V=np.array(V);F=np.array(F)
            for e in(0,n-1):
                c=len(V);V=np.concatenate([V,[V[e*k:e*k+ns].mean(0)]]);U.append(list(np.array(U[e*k+ns//2])));W.append(W[e*k]);F=np.concatenate([F,[[c,e*k+j+1,e*k+j,e*k+j] if e==0 else [c,e*k+j,e*k+j+1,e*k+j+1] for j in range(ns)]])
            N=normals(V,F);cc=V.mean(0)
            if ((V-cc)*N).sum()<0: F=F[:,::-1];N=-N
            for i in range(n): m=N[i*k]+N[i*k+ns];m/=max(np.linalg.norm(m),1e-9);N[i*k]=N[i*k+ns]=m
            CN=np.c_[np.repeat(np.linspace(0,1,n),k),np.tile(np.arange(k)/ns,n),V[:n*k,1]];CN=np.concatenate([CN,CN[:2]]);s.add(Part(V,F,np.array(U),F,np.array(W),'B','shoe',CN,None,'body',N))
            # cana de la bota
            if h>.085:
                K=6;ya=np.linspace(.065,h+.06,K);kn=s.J['shin'+sd];tt=((ya-an[1])/(kn[1]-an[1]));P=an[None]+(kn-an)[None]*tt[:,None];P[:,2]-=.004
                s.tube(P,np.linspace(.056,.066,K)*s.sp.get('scale',1),(r0[0],r0[1]+r0[3]*.35,r0[2],r0[3]*.3),s.bw(K,**{'shin'+sd:1.}),'shoe_shaft','B',ns=14,up=np.array([0,0,1.]),cap=True,kind='body')
    # ================================================================= horneado de texturas y exportacion
    def finish(s,out,S=2048,SB=None):
        SB=SB or S;P={}
        # AO por rayos en todos los vertices
        import trimesh
        from trimesh.ray.ray_pyembree import RayMeshIntersector
        tv=[];tf=[];o=0
        for p in s.parts:
            u,inv=np.unique(p.F,return_inverse=True);p.u=u;f=inv.reshape(p.F.shape)+o;tv.append(p.V[u]);tf+=[f[:,:3],f[:,[0,2,3]]];o+=len(u)
        tv=np.concatenate(tv);tf=np.concatenate(tf);tf=tf[(tf[:,0]!=tf[:,1])&(tf[:,1]!=tf[:,2])&(tf[:,0]!=tf[:,2])];RI=RayMeshIntersector(trimesh.Trimesh(tv,tf,process=False));rng=np.random.default_rng(0);nr=28
        d=rng.normal(size=(nr,3));d/=np.linalg.norm(d,axis=1)[:,None]
        for p in s.parts:
            v=p.V[p.u];n=p.N[p.u];D=n[:,None]+d[None]*.98;D/=np.maximum(np.linalg.norm(D,axis=2),1e-6)[...,None];O=np.repeat((v+n*.0035)[:,None],nr,1)
            h=RI.intersects_first(O.reshape(-1,3),D.reshape(-1,3)).reshape(-1,nr);hit=h>=0
            # distancia aproximada
            tc=tv[tf].mean(1);dist=np.where(hit,np.linalg.norm(tc[np.maximum(h,0)]-O,axis=2),9);ao=1-np.clip(1-dist/.22,0,1).mean(1);A=np.ones(len(p.V));A[p.u]=ao;p.ao=A
        g=GLB();nodes={}
        for b,pa in BONES:
            t=s.J[b]-(s.J[pa] if pa else 0);nodes[b]=g.node(name=b,translation=[float(x) for x in t],children=[])
        for b,pa in BONES:
            if pa: g.j['nodes'][nodes[pa]]['children'].append(nodes[b])
        for n in g.j['nodes']:
            if not n['children']: n.pop('children')
        ib=np.zeros((NB,16));
        for i,(b,_) in enumerate(BONES): m=np.eye(4);m[:3,3]=-s.J[b];ib[i]=m.T.reshape(-1)
        sk=len(g.j['skins']);g.j['skins'].append(dict(joints=[nodes[b] for b,_ in BONES],inverseBindMatrices=g.acc(ib,'MAT4'),skeleton=nodes['hips']))
        mats={};from io import BytesIO
        for at,sz in(('H',S),('B',SB)):
            ps=[p for p in s.parts if p.atlas==at]
            if not ps: continue
            Q=[];off=0;T=[]
            for pi,p in enumerate(ps):
                for tr in((0,1,2),(0,2,3)): T.append((p.UV[p.FT[:,tr]],np.full(len(p.F),pi),p.F[:,tr]))
            uv=np.concatenate([t[0] for t in T]);pid=np.concatenate([t[1] for t in T]);vi=np.concatenate([t[2] for t in T]);tid,bc=raster(uv,sz,12 if sz>1024 else 8);rgb=np.full((sz,sz,3),.5,np.float32);hgt=np.zeros((sz,sz),np.float32);rg=np.full((sz,sz),.8,np.float32);mt=np.zeros((sz,sz),np.float32);ao=np.ones((sz,sz),np.float32);mpt=np.full((sz,sz),1e-3,np.float32);em=np.zeros((sz,sz,3),np.float32)
            ok=tid>=0;pidm=np.where(ok,pid[np.maximum(tid,0)],-1)
            for pi,p in enumerate(ps):
                m=pidm==pi
                if not m.any(): continue
                t=tid[m];b=bc[m].astype(np.float64);v=vi[t];I=lambda A:np.einsum('ij,ij...->i...',b,A[v]);UVt=np.einsum('ij,ijk->ik',b,uv[t]);a3=np.linalg.norm(np.cross(p.V[v[:,1]]-p.V[v[:,0]],p.V[v[:,2]]-p.V[v[:,0]]),axis=1);e=uv[t];a2=np.abs(np.cross(np.c_[e[:,1]-e[:,0],0*e[:,0,0]],np.c_[e[:,2]-e[:,0],0*e[:,0,0]])[:,2])
                mp=np.sqrt(np.maximum(a3,1e-12)/np.maximum(a2,1e-12))/sz;ctx=dict(C=I(p.C),P=I(p.V),N=I(p.N),uv=UVt,s=s,mp=mp,I=I,p=p,idx=v,b=b)
                r=s.sp['paint'][p.paint](ctx) if p.paint in s.sp.get('paint',{}) else PAINT[p.paint](ctx);A=np.ones(m.sum(),np.float32) if p.paint=='sw' else I(p.ao);rgb[m]=r[0];hgt[m]=r[1];rg[m]=r[2];mt[m]=r[3];ao[m]=A;em[m]=r[4] if len(r)>4 else 0;mpt[m]=mp
            hx=np.where(ok&np.roll(ok,-1,1)&np.roll(ok,1,1),(np.roll(hgt,-1,1)-np.roll(hgt,1,1))/2,0)/mpt;hy=np.where(ok&np.roll(ok,-1,0)&np.roll(ok,1,0),(np.roll(hgt,-1,0)-np.roll(hgt,1,0))/2,0)/mpt
            e=(pidm!=np.roll(pidm,1,1))|(pidm!=np.roll(pidm,-1,1))|(pidm!=np.roll(pidm,1,0))|(pidm!=np.roll(pidm,-1,0));hx[e]=0;hy[e]=0;hx=np.clip(hx,-1.5,1.5);hy=np.clip(hy,-1.5,1.5);nm=np.stack([-hx,hy,np.ones_like(hx)],-1);nm/=np.linalg.norm(nm,axis=-1,keepdims=True)
            aoc=np.clip(ao,0,1)[...,None];rgb=np.clip(rgb,0,1)*(1-(1-aoc)*AOK)
            def png(a,q=None):
                im=Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)); 
                if q: im=im.resize((im.width//q,im.height//q),Image.LANCZOS)
                f=BytesIO();im.save(f,'PNG',compress_level=4);return f.getvalue()
            q=2;ti=g.image(png(rgb));tn=g.image(png(nm*.5+.5,q if sz>1024 else None));tr=g.image(png(np.stack([ao,rg,mt],-1),q))
            mats[at]=g.material(name=f"{s.sp['name']}_{at}",pbrMetallicRoughness=dict(baseColorTexture=dict(index=ti),metallicRoughnessTexture=dict(index=tr),metallicFactor=1.,roughnessFactor=1.),normalTexture=dict(index=tn,scale=1.),occlusionTexture=dict(index=tr,strength=1.),doubleSided=False,**(dict(emissiveTexture=dict(index=g.image(png(em,2))),emissiveFactor=[1,1,1]) if em.max()>0 else {}))
        stats={}
        for kind in('face','acc','body'):
            prims=[]
            for at in 'HB':
                ps=[p for p in s.parts if p.kind==kind and p.atlas==at]
                if not ps: continue
                X={k:[] for k in('v','n','u','j','w','t')};mo={k:[] for k in s.morphs};o=0
                for p in ps:
                    key=p.F.astype(np.int64)*1000003+p.FT;uk,ix,inv=np.unique(key.reshape(-1),return_index=True,return_inverse=True);fv=p.F.reshape(-1)[ix];ft=p.FT.reshape(-1)[ix];f=inv.reshape(p.F.shape);t=np.concatenate([f[:,:3],f[:,[0,2,3]]]);t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]
                    w=p.W[fv];jj=np.argsort(-w,1)[:,:4];ww=np.take_along_axis(w,jj,1);ww[ww<.01]=0;ww/=ww.sum(1)[:,None];X['v'].append(p.V[fv]);X['n'].append(p.N[fv]);X['u'].append(p.UV[ft]);X['j'].append(jj);X['w'].append(ww);X['t'].append(t+o);o+=len(fv)
                    for k in mo: mo[k].append(p.morph[k][fv] if p.morph else np.zeros((len(fv),3)))
                X={k:np.concatenate(v) for k,v in X.items()};stats[kind+at]=len(X['t']);prims.append(g.prim(X['v'],X['n'],X['u'],X['t'],mats[at],X['j'],X['w'],[np.concatenate(v) for v in mo.values()] if kind=='face' else None))
            if prims:
                me=dict(name=kind,primitives=prims)
                if kind=='face': me['weights']=[0.]*len(s.morphs);me['extras']=dict(targetNames=list(s.morphs))
                g.j['meshes'].append(me);n=g.node(name=kind,mesh=len(g.j['meshes'])-1,skin=sk);g.j['scenes'][0]['nodes'].append(n)
        g.j['scenes'][0]['nodes'].append(nodes['hips']);g.save(out);return stats
from paint import PAINT
