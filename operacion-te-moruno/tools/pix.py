"""Acabado de comic entintado: color plano, sombra dura, negros, contraluz calido y linea de tinta con grosor."""
import numpy as np,json,cv2
from scipy.spatial import cKDTree
SS=3
def load(p):
    m=json.load(open(p+'.json'));w,h=m['w'],m['h'];n=len(m['f']);return m,np.memmap(p+'.bin',np.uint8,'r').reshape(n,2,h,w,4)
def lab(c): c=np.asarray(c,np.float32);g=c@np.array([.3,.59,.11],np.float32);return np.stack([g*1.1,(c[...,0]-g)*1.3,(c[...,2]-g)*1.1],-1)
def grade(c,sat=1.28): g=(c@np.array([.3,.59,.11],np.float32))[...,None];c=np.clip(g+(c-g)*sat,0,1);return np.clip(c**.86*1.10,0,1)
def palette(a,k=26,seed=0):
    rng=np.random.default_rng(seed);px=[]
    for i in range(0,len(a),max(1,len(a)//14)):
        c=cv2.medianBlur(np.ascontiguousarray(a[i,0,:,:,:3]),7);m=a[i,0,:,:,3]>200;q=c[m];px.append(q[rng.integers(len(q),size=5000)])
    px=np.concatenate(px).astype(np.float32)/255;X=lab(px);C=X[:1];d=((X-C[0])**2).sum(1)
    for i in range(k-1): C=np.r_[C,X[[d.argmax()]]] if i%2 else np.r_[C,X[[rng.choice(len(X),p=d/d.sum())]]];d=np.minimum(d,((X-C[-1])**2).sum(1))
    for _ in range(12): q=cKDTree(C).query(X)[1];n=np.bincount(q,minlength=k);P=np.stack([np.bincount(q,px[:,j],k)/np.maximum(n,1) for j in range(3)],1);C=lab(P)
    P=P[n>0].astype(np.float32);return P,cKDTree(lab(P))
E3=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3));el=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
KEY=np.array([.50,.62,.60],np.float32);KEY/=np.linalg.norm(KEY)
def shade(col,nor,PT,ink=1.):
    P,T=PT;al=(col[...,3]>127).astype(np.uint8);H,W=al.shape;ys,xs=np.where(al)
    if len(ys)==0: return np.zeros((int(H/SS),int(W/SS),4),np.uint8)
    pad=18;y0,y1,x0,x1=max(ys.min()-pad,0),min(ys.max()+pad,H),max(xs.min()-pad,0),min(xs.max()+pad,W);al=al[y0:y1,x0:x1];C=np.ascontiguousarray(col[y0:y1,x0:x1,:3]);N=np.ascontiguousarray(nor[y0:y1,x0:x1,:3]).astype(np.float32)/255;M=al>0
    fl=cv2.medianBlur(C,5);idx=np.full(al.shape,-1,np.int16);idx[M]=T.query(lab(fl[M].astype(np.float32)/255))[1];u8=(idx+1).astype(np.uint8);u8=cv2.medianBlur(u8,5);u8=np.where(M&(u8==0),idx+1,u8);base=np.zeros(C.shape,np.float32);base[M]=grade(P)[u8[M]-1]
    a=al.astype(np.float32);bl=lambda x,s:cv2.GaussianBlur(x*a,(0,0),s)/np.maximum(cv2.GaussianBlur(a,(0,0),s),1e-3)
    nx,ny=bl(N[...,0]*2-1,2.2),bl(N[...,1]*2-1,2.2);nz=np.sqrt(np.clip(1-nx*nx-ny*ny,0,1));l=nx*KEY[0]+ny*KEY[1]+nz*KEY[2];z=N[...,2]*4
    # sombra arrojada aproximada: algo mas cercano a la camara hacia la luz
    sh=np.zeros(al.shape,bool)
    for q in(10,20,32): s=np.roll(np.roll(np.where(M,z,9),-int(q*.75),1),int(q*.85),0);sh|=(z-s>.06+q*.002)&(z-s<.6)
    sh=cv2.morphologyEx(sh.astype(np.uint8),cv2.MORPH_OPEN,el(3))>0
    lit=(l>.34)&~sh;deep=(l<-.02)|(sh&(l<.24));hi=(l>.90)&~sh;rim=(nx<-.60)&(nz<.72)&(l<.34)
    g=(base@np.array([.3,.59,.11],np.float32))[...,None];sat=np.clip(g+(base-g)*1.18,0,1)
    c=np.where(lit[...,None],base*np.array([1.05,1.0,.93],np.float32),sat*np.array([.55,.44,.55],np.float32));c=np.where(deep[...,None],sat*np.array([.24,.17,.29],np.float32)+np.array([.01,.0,.025],np.float32),c)
    c=np.where(hi[...,None],np.clip(base*1.16+.07,0,1),c);c=np.where(rim[...,None],np.clip(base*np.array([.80,.88,1.08],np.float32)+np.array([.05,.06,.11],np.float32),0,1),c)
    # tinta: saltos de profundidad, pliegues y cambios de material
    zz=np.where(M,z,9.).astype(np.float32);dz=zz-cv2.erode(zz,el(2));e1=M&(dz>.055)
    nn=np.dstack([cv2.GaussianBlur(N[...,0],(0,0),1.6),cv2.GaussianBlur(N[...,1],(0,0),1.6)]);gx=np.abs(cv2.Sobel(nn,cv2.CV_32F,1,0)).sum(2)+np.abs(cv2.Sobel(nn,cv2.CV_32F,0,1)).sum(2);e2=M&(gx>1.4)&(l>-.15)
    L=lab(base);dc=np.zeros(al.shape,np.float32)
    for s,ax in((2,0),(2,1)): dc=np.maximum(dc,np.abs(L-np.roll(L,s,ax)).sum(2))
    e3=M&(dc>.34)&(cv2.erode(al,el(2))>0)
    line=cv2.dilate(e1.astype(np.uint8),el(1))|cv2.dilate(e2.astype(np.uint8),E3)|e3.astype(np.uint8)
    n_,lb,st,_=cv2.connectedComponentsWithStats(line,8);keep=st[:,4]>26;keep[0]=False;line=keep[lb]
    c=np.where((line&M)[...,None],c*.10+np.array([.02,.01,.03],np.float32),c)
    # contorno exterior mas grueso en la zona en sombra
    r=int(round(4*ink));o1=cv2.dilate(al,el(r));o2=np.roll(np.roll(cv2.dilate(al,el(r)),-2,1),2,0);out=((o1|o2)>0);c=np.where((out&~M)[...,None],np.array([.035,.02,.05],np.float32),c);A=out.astype(np.float32)
    F=np.zeros((H,W,4),np.float32);F[y0:y1,x0:x1,:3]=c*A[...,None];F[y0:y1,x0:x1,3]=A
    S=cv2.resize(F,(int(W/SS),int(H/SS)),interpolation=cv2.INTER_AREA);S[...,:3]/=np.maximum(S[...,3:],1e-4);return (np.clip(S,0,1)*255+.5).astype(np.uint8)
