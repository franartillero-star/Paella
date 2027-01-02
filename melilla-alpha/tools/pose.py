"""Animacion pose a pose para lucha: cada pose se define con objetivos de manos y pies (cinematica inversa) sobre el esqueleto comun.
Unidades: altura de cadera = 1. x = izquierda del luchador, y = arriba, z = hacia el rival."""
import numpy as np
from anim import OFF,PAR,BI,NB,BONES,tfk,align,fingers,nz,Rm,FQ
from scipy.spatial.transform import Rotation as Ro
ANK=1+OFF[BI['thighL']][1]+OFF[BI['shinL']][1]+OFF[BI['footL']][1]
X=np.array([1.,0,0]);v=lambda *a:np.array(a,float)
LEN={k:np.linalg.norm(OFF[BI[k]]) for k in('foreL','handL','shinL','footL')}
def yxz(e): return Ro.from_euler('YXZ',e,degrees=True).as_matrix()
BASE=dict(hip=v(0,.90,0),hr=v(-38,4,0),sp=v(-6,12,0),hd=v(-26,2,0),lh=v(.03,1.40,.50),rh=v(-.14,1.36,.26),lf=v(.10,0,.36),rf=v(-.14,0,-.34),lfr=v(-8,0,0),rfr=v(-52,0,0),le=v(.7,-1,-.1),re=v(-.8,-1,-.2),lk=v(.15,.2,1),rk=v(-.55,.1,1),tw=v(0,0,0),lw=v(0,0,0),rw=v(0,0,0),spin=v(0,0,0),f='fist')
def P(b=None,**k):
    p=dict(b or BASE)
    for a,x in k.items():
        if a.startswith('d_'):p[a[2:]]=p[a[2:]]+np.array(x,float)
        elif isinstance(x,str):p[a]=x
        else:p[a]=np.array(x,float)
    return p
def mix(a,b,t): return {k:(a[k]*(1-t)+b[k]*t if not isinstance(b[k],str) else(b[k] if t>.35 else a[k])) for k in b}
def ik(S,T,a,b,pole):
    d=T-S;n=np.linalg.norm(d);dr=d/max(n,1e-6);n=np.clip(n,abs(a-b)+.02,(a+b)*.998);pp=pole-dr*(pole@dr);pp=nz(pp if np.linalg.norm(pp)>1e-4 else np.array([0,0,1.])-dr*dr[2]);c=np.clip((a*a+n*n-b*b)/(2*a*n),-1,1);J=S+dr*a*c+pp*a*np.sqrt(1-c*c);return J,S+dr*n,np.cross(pp,dr)
def solve(p):
    """pose -> (rotaciones locales, posicion de cadera)"""
    G=np.tile(np.eye(3),(NB,1,1));O=np.zeros((NB,3));done=set();W=yxz(p['spin'])
    H=W@yxz(p['hr']);G[0]=H;O[0]=p['hip'];s=p['sp'];g1=H@yxz(s*.5);G[BI['spine']]=g1;G[BI['chest']]=g1@yxz(s*.5);hd=W@yxz(p['hd']);G[BI['head']]=hd
    G[BI['neck']]=(Ro.from_matrix(G[BI['chest']])*Ro.from_rotvec((Ro.from_matrix(G[BI['chest']]).inv()*Ro.from_matrix(hd)).as_rotvec()*.5)).as_matrix()
    pos=lambda b:O[PAR[b]]+G[PAR[b]]@OFF[b]
    for b in('spine','chest','neck','head'):O[BI[b]]=pos(BI[b])
    for q,sg in(('L',1.),('R',-1.)):
        l=q.lower();T=p['hip']*[1,0,1]+W@(p[l+'h']-[0,p['hip'][1],0])+[0,p['hip'][1],0];ci=BI['cla'+q];G[ci]=G[BI['chest']];O[ci]=pos(ci);ai=BI['arm'+q];S=O[ci]+G[ci]@OFF[ai];d=nz(T-S);c=nz(S-O[ci]);ax=np.cross(c,d);G[ci]=Ro.from_rotvec(ax*.24).as_matrix()@G[ci];O[ai]=S=pos(ai)
        J,E,bx=ik(S,T,LEN['foreL'],LEN['handL'],W@p[l+'e']);ra=OFF[BI['fore'+q]];rf=OFF[BI['hand'+q]];rx=nz(np.cross(ra,rf));G[ai]=align(ra,rx,J-S,bx);G[BI['fore'+q]]=align(rf,rx,E-J,bx);G[BI['hand'+q]]=G[BI['fore'+q]]@yxz(p[l+'w'])
        T=p['hip']*[1,0,1]+W@(p[l+'f']+[0,ANK-p['hip'][1],0])+[0,p['hip'][1],0];ti=BI['thigh'+q];O[ti]=S=pos(ti);J,E,bx=ik(S,T,LEN['shinL'],LEN['footL'],W@p[l+'k']);G[ti]=align(OFF[BI['shin'+q]],X,J-S,bx);G[BI['shin'+q]]=align(OFF[BI['foot'+q]],X,E-J,bx);G[BI['foot'+q]]=W@yxz(p[l+'fr'])
    core={'hips','spine','chest','neck','head'}|{a+q for a in('cla','arm','fore','hand','thigh','shin','foot') for q in'LR'};L=np.tile(np.eye(3),(NB,1,1))
    for i,(b,_) in enumerate(BONES):
        if b in core:L[i]=G[i] if PAR[i]<0 else G[PAR[i]].T@G[i]
    f=p['f'].split('/')
    for q,k in(('L',f[0]),('R',f[-1])):
        for b,r in FQ(k,q).items():L[BI[b]]=r
    return L,p['hip'].copy()
def quats(L): return Ro.from_matrix(L).as_quat()
