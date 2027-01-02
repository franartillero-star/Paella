"""Escenas de volumenes -> pixel art con rampas, contorno y lineas interiores."""
import ctypes,os,numpy as np,subprocess
from pintor import *
_A=os.path.dirname(os.path.abspath(__file__));_SO=os.environ.get('MINI','/tmp/mini_qs.so')
if not os.path.exists(_SO) or os.path.getmtime(_SO)<os.path.getmtime(_A+'/mini.c'):subprocess.run(['gcc','-O3','-march=native','-ffast-math','-shared','-fPIC','-o',_SO,_A+'/mini.c','-lm'],check=True)
_L=ctypes.CDLL(_SO)
V=lambda *a:np.array(a,float)
def rx(a):c,s=np.cos(a),np.sin(a);return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def ry(a):c,s=np.cos(a),np.sin(a);return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rz(a):c,s=np.cos(a),np.sin(a);return np.array([[c,-s,0],[s,c,0],[0,0,1]])
I3=np.eye(3)
def des(a,dy,dx): # desplaza sin dar la vuelta por el borde
    o=np.zeros_like(a);H,W=a.shape[:2];o[max(0,dy):H+min(0,dy),max(0,dx):W+min(0,dx)]=a[max(0,-dy):H-max(0,dy),max(0,-dx):W-max(0,dx)];return o
class Esc:
    """x derecha, y arriba, z hacia quien mira (de frente). Los materiales son nombres; grupos se funden entre si con suavidad k"""
    def __init__(s):s.L=[];s.M=[];s.T=[(I3,V(0,0,0))];s.g=0;s.an=[];s.HT=[]
    def mat(s,m):
        if m not in s.M:s.M.append(m)
        return s.M.index(m)+1
    def grupo(s):s.g+=1;return s.g
    def pon(s,R=I3,t=(0,0,0)):A,b=s.T[-1];s.T.append((A@R,A@np.array(t,float)+b))
    def fin(s):s.T.pop()
    def w(s,p):A,b=s.T[-1];return A@np.array(p,float)+b
    def _a(s,t,m,k,c=(0,0,0),R=None,p=(0,0,0,0),a=(0,0,0),b=(0,0,0)):
        A,_=s.T[-1];s.HT.append(A if R is None else A@np.asarray(R));es=1. if R is None else max(1.,np.sqrt((np.asarray(R)**2).sum(0)).max());R=A if R is None else A@R;p=(*p,0,0,0,0)[:4];s.L.append([t,s.mat(m) if m else 0,s.g,k,*s.w(c),*R.T.ravel(),*p,*(s.w(a) if t==1 else (0,0,0)),*(s.w(b) if t==1 else (1./es,0,0))])
    def esf(s,c,r,m,k=0,R=None):s._a(0,m,k,c,R,r if hasattr(r,'__len__') else(r,r,r))
    def cap(s,a,b,r1,r2,m,k=0):s._a(1,m,k,p=(r1,r2),a=a,b=b)
    def caja(s,c,h,m,r=.5,k=0,R=None):s._a(2,m,k,c,R,(*h,r))
    def cil(s,c,r1,r2,h,m,k=0,R=None,red=0):s._a(3,m,k,c,R,(r1,r2,h,red)) # r1 abajo r2 arriba, h media altura
    def toro(s,c,R1,r,m,k=0,R=None):s._a(4,m,k,c,R,(R1,r))
    def ancla(s,n,p):s.an.append((n,s.w(p)))
LZ=V(-.50,.72,.48);LZ/=np.linalg.norm(LZ)
def gira(e,yaw):
    """copia girada alrededor del eje vertical"""
    q=np.array(e.L,np.float32);R=ry(yaw).astype(np.float32)
    q[:,4:7]=q[:,4:7]@R.T;m=q[:,7:16].reshape(-1,3,3);q[:,7:16]=(m@R.T).reshape(-1,9);c=q[:,0]==1;q[c,20:23]=q[c,20:23]@R.T;q[c,23:26]=q[c,23:26]@R.T;return q
def rinde(e,W,H,ox,oy,yaw=0.,pitch=.45,S=5,lz=LZ):
    q=gira(e,yaw);q=np.pad(q,((0,0),(0,0))).astype(np.float32);assert q.shape[1]==26,q.shape
    w,h=W*S,H*S;m=np.zeros((h,w),np.uint8);l=np.zeros((h,w),np.float32);p=np.zeros((h,w),np.float32);n=np.zeros((h,w,3),np.float32)
    f=lambda a:a.ctypes.data_as(ctypes.c_void_p);z=np.array(lz,np.float32);q=np.ascontiguousarray(q)
    _L.rinde(f(q),len(q),W,H,S,ctypes.c_float(ox),ctypes.c_float(oy),ctypes.c_float(pitch),f(z),f(m),f(l),f(p),f(n));return m,l,p,n
def pantalla(e,yaw,pitch,ox,oy): # anclas -> pixel (x,y,profundidad hacia el ojo)
    R=ry(yaw);cp,sp=np.cos(pitch),np.sin(pitch);o={}
    for n,p in e.an:q=R@p;o[n]=(q[0]+ox,oy-(q[1]*cp-q[2]*sp),q[1]*sp+q[2]*cp)
    return o
def pixela(e,ram,W,H,ox,oy,yaw=0.,pitch=.45,S=5,cont=(26,14,38),dz=2.2,peso=None,ruido=None,gam=1.,sel=.55):
    """ram: material -> rampa (n,3). Devuelve rgba HxWx4 con contorno y mapa de materiales"""
    m,l,p,n=rinde(e,W,H,ox,oy,yaw,pitch,S);K=len(e.M);B=m.reshape(H,S,W,S).transpose(0,2,1,3).reshape(H,W,S*S);Lz=l.reshape(H,S,W,S).transpose(0,2,1,3).reshape(H,W,S*S);Pz=p.reshape(H,S,W,S).transpose(0,2,1,3).reshape(H,W,S*S)
    cov=(B>0).mean(2);cu=np.stack([(B==k+1).sum(2)*(1. if peso is None else peso.get(e.M[k],1.)) for k in range(K)],2);mk=cu.argmax(2);op=cov>=.42
    sel_=B==(mk+1)[...,None];lu=(Lz*sel_).sum(2)/np.maximum(1,sel_.sum(2));pr=np.where(sel_.any(2),(Pz*sel_).sum(2)/np.maximum(1,sel_.sum(2)),1e6);a=np.zeros((H,W,4),np.uint8)
    # lineas interiores: el de detras se oscurece junto a un salto de profundidad
    li=np.zeros((H,W));
    for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):
        q=des(pr,dy,dx);oo=des(op,dy,dx);li=np.maximum(li,((pr-q)>dz)&op&oo)
    lu=lu-li*.34
    if ruido:g=np.random.default_rng(3).random((H,W));g=np.where((np.arange(H)[:,None]+np.arange(W))%2,g,g*.6)-.4;[lu.__setitem__(op&(mk==k),lu[op&(mk==k)]+g[op&(mk==k)]*ruido[e.M[k]]) for k in range(K) if e.M[k] in ruido]
    for k in range(K):
        r=ram.get(e.M[k]);r=ram['piel' if 'piel' in ram else 'pie'] if r is None else r;N=len(r);q=op&(mk==k)
        if not q.any():continue
        v=np.clip((lu[q]**gam-.16)/.98,0,.999);a[q,:3]=r[np.clip((v*N).astype(int),0,N-1)];a[q,3]=255
    if cont is not None: # contorno: tono oscuro del material vecino
        o=a.copy();v=op
        for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):
            q=des(v,dy,dx)&~v&(o[...,3]==0);c=des(a[...,:3],dy,dx)[q].astype(float);o[q,:3]=np.clip(np.array(cont)*sel+c*(1-sel)*.38,0,255);o[q,3]=255
        a=o
    return a,np.where(op,mk+1,0),pr
