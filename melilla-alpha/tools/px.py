"""Captura -> pixel art de recreativa: color plano por material, 4 tonos duros, linea interior del color de la zona y contorno oscuro."""
import numpy as np,json,cv2
from scipy.spatial import cKDTree
SS=4;INK=1;T=5  # tonos: 0 linea, 1 oscuro, 2 sombra, 3 base, 4 luz
W3=np.array([.3,.59,.11],np.float32)
def load(p):
    m=json.load(open(p+'.json'));w,h=m['w'],m['h'];return m,np.memmap(p+'.bin',np.uint8,'r').reshape(len(m['f']),2,h,w,4)
def lab(c): c=np.asarray(c,np.float32);g=c@W3;return np.stack([g*1.0,(c[...,0]-g)*1.6,(c[...,2]-g)*1.5],-1)
def palette(a,k=26,seed=0,tol=.004):
    """colores planos mas frecuentes (los materiales) sin mezclas de borde"""
    c={}
    for i in range(0,len(a),max(1,len(a)//16)):
        m=a[i,0,:,:,3]>200;q=(a[i,0][m][:,:3]>>2).astype(int);u,n=np.unique(q[:,0]*4096+q[:,1]*64+q[:,2],return_counts=True)
        for x,y in zip(u,n):c[x]=c.get(x,0)+y
    it=sorted(c.items(),key=lambda t:-t[1]);P=[];L=[]
    for x,n in it:
        p=(np.array([x//4096,x//64%64,x%64])*4+2)/255.;l=lab(p)
        if all(((l-q)**2).sum()>tol for q in L):P.append(p);L.append(l)
        if len(P)==k:break
    return np.array(P,np.float32),cKDTree(np.array(L))
def ramp(P):
    g=(P@W3)[:,None];B=np.clip(g+(P-g)*1.10,0,1);S=np.clip(g+(P-g)*1.35,0,1);out=np.zeros((256,4),np.uint8);out[INK]=(20,8,20,255);wh=np.clip((g-.80)/.15,0,1);dkk=np.clip((.22-g)/.15,0,1)
    t=[S*np.array([.26,.15,.22])+np.array([.03,.008,.04]),(S*np.array([.46,.32,.42])+np.array([.02,.0,.05]))*(1-wh)+np.array([.44,.42,.62])*wh,(S*np.array([.76,.60,.62])+np.array([.01,.0,.03]))*(1-wh)+np.array([.70,.70,.86])*wh,B,np.clip(B*np.array([1.12,1.10,1.0])+np.array([.10,.09,.05])+dkk*np.array([.08,.09,.14]),0,1)]
    for i in range(len(P)):
        for j in range(T):out[2+i*T+j]=(*np.clip(t[j][i]*255+.5,0,255).astype(np.uint8),255)
    return out
el=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
KEY=np.array([.34,.80,.50],np.float32);KEY/=np.linalg.norm(KEY)
def blk(a): H,W=a.shape[:2];return a[:H//SS*SS,:W//SS*SS].reshape(H//SS,SS,W//SS,SS).transpose(0,2,1,3).reshape(H//SS,W//SS,SS*SS)
def shade(col,nor,PT):
    P,Tr=PT;full=col.shape[0]//SS,col.shape[1]//SS;al=(col[...,3]>127).astype(np.uint8);ys,xs=np.where(al);out=np.zeros(full,np.uint8)
    if len(ys)==0:return out
    H,W=al.shape;y0=max(ys.min()-24,0)//SS*SS;x0=max(xs.min()-24,0)//SS*SS;y1=min((ys.max()+28)//SS*SS,H);x1=min((xs.max()+28)//SS*SS,W);al=al[y0:y1,x0:x1];C=np.ascontiguousarray(col[y0:y1,x0:x1,:3]);N=np.ascontiguousarray(nor[y0:y1,x0:x1,:3]).astype(np.float32)/255;M=al>0
    idx=np.zeros(al.shape,np.uint8);idx[M]=Tr.query(lab(C[M].astype(np.float32)/255))[1]+1
    a=al.astype(np.float32);bl=lambda x,s:cv2.GaussianBlur(x*a,(0,0),s)/np.maximum(cv2.GaussianBlur(a,(0,0),s),1e-3);nx,ny=bl(N[...,0]*2-1,3.2),bl(N[...,1]*2-1,3.2);nz=np.sqrt(np.clip(1-nx*nx-ny*ny,0,1));l=nx*KEY[0]+ny*KEY[1]+nz*KEY[2];z=N[...,2]*4;zs=np.where(M,z,9.).astype(np.float32)
    # sombra arrojada por brazos, pelo y ropa
    sh=np.zeros(al.shape,bool)
    for q in(10,20,32):s=np.roll(np.roll(zs,-int(q*.45),1),int(q*.95),0);sh|=(z-s>.05+q*.0016)&(z-s<.7)
    sh=cv2.morphologyEx(sh.astype(np.uint8),cv2.MORPH_OPEN,el(4))>0;l=l-.44*sh;tone=np.where(l>.93,4,np.where(l>.50,3,np.where(l>.10,2,1))).astype(np.uint8)
    e1=M&(zs-cv2.erode(zs,el(3))>.050);nn=np.dstack([cv2.GaussianBlur(N[...,0],(0,0),2.),cv2.GaussianBlur(N[...,1],(0,0),2.)]);gx=np.abs(cv2.Sobel(nn,cv2.CV_32F,1,0)).sum(2)+np.abs(cv2.Sobel(nn,cv2.CV_32F,0,1)).sum(2);e2=M&(gx>1.05)
    cov=blk(M).sum(2);op=cov>=8;B=blk(idx);k=len(P)+1;cnt=np.stack([(B==i).sum(2) for i in range(k)],2);cnt[...,0]=0;ib=cnt.argmax(2)
    tb=np.round(np.where(blk(M),blk(tone),0).sum(2)/np.maximum(cov,1)).astype(np.uint8);tb=np.where(op,cv2.medianBlur(np.where(op,tb,3).astype(np.uint8),3),0)
    li=(blk(e1).sum(2)>=6);l2=(blk(e2).sum(2)>=9);tb=np.where(l2&(tb>1),tb-1,tb);tb=np.where(li,0,tb);tb=np.clip(tb,0,4)
    o=np.where(op,2+(ib-1)*T+tb,0).astype(np.uint8);ou=cv2.dilate(op.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_CROSS,(3,3)))>0;o=np.where(ou&~op,INK,o);out[y0//SS:y1//SS,x0//SS:x1//SS]=o;return out
