import numpy as np
from numba import njit,prange
from scipy.ndimage import distance_transform_edt
@njit(cache=True)
def _r(uv,S,H,tid,bc):
    for t in range(uv.shape[0]):
        ax,ay=uv[t,0];bx,by=uv[t,1];cx,cy=uv[t,2]
        d=(by-cy)*(ax-cx)+(cx-bx)*(ay-cy)
        if abs(d)<1e-12: continue
        x0=max(0,int(min(ax,bx,cx)-1));x1=min(S-1,int(max(ax,bx,cx)+1));y0=max(0,int(min(ay,by,cy)-1));y1=min(H-1,int(max(ay,by,cy)+1))
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                px=x+.5;py=y+.5
                a=((by-cy)*(px-cx)+(cx-bx)*(py-cy))/d;b=((cy-ay)*(px-cx)+(ax-cx)*(py-cy))/d;c=1-a-b
                if a>=-1e-3 and b>=-1e-3 and c>=-1e-3:
                    tid[y,x]=t;bc[y,x,0]=a;bc[y,x,1]=b;bc[y,x,2]=c
def raster(uvtri,S,margin=10):
    """uvtri (T,3,2) en 0..1 con v hacia abajo -> ids de triangulo y baricentricas, con margen"""
    tid=np.full((S,S),-1,np.int32);bc=np.zeros((S,S,3),np.float32)
    _r(uvtri.astype(np.float64)*S,S,S,tid,bc)
    if margin:
        d,(iy,ix)=distance_transform_edt(tid<0,return_indices=True)
        m=(tid<0)&(d<=margin); tid2=tid.copy();tid2[m]=tid[iy[m],ix[m]];bc[m]=bc[iy[m],ix[m]];tid=tid2
    return tid,bc
@njit(cache=True)
def _h(x,y,z,s):
    n=(x*374761393+y*668265263+z*2147483647+s*1274126177)&0xffffffff
    n=((n^(n>>13))*1274126177)&0xffffffff
    return ((n^(n>>16))&0xffff)/65535.0
@njit(cache=True,parallel=True)
def _n(P,s,out):
    for i in prange(P.shape[0]):
        fx=np.floor(P[i,0]);fy=np.floor(P[i,1]);fz=np.floor(P[i,2]);x=P[i,0]-fx;y=P[i,1]-fy;z=P[i,2]-fz
        x=x*x*(3-2*x);y=y*y*(3-2*y);z=z*z*(3-2*z);X=int(fx);Y=int(fy);Z=int(fz);v=0.0
        for a in range(2):
            for b in range(2):
                for c in range(2):
                    v+=_h(X+a,Y+b,Z+c,s)*(x if a else 1-x)*(y if b else 1-y)*(z if c else 1-z)
        out[i]=v
def noise(P,f=1.0,s=0,oct=1,gain=.5):
    P=np.asarray(P,np.float64);sh=P.shape[:-1];Q=P.reshape(-1,3);r=np.zeros(len(Q));a=1;t=0;o=np.zeros(len(Q))
    ff=np.asarray(f)*1.0
    for k in range(oct):
        _n(Q*ff*(2.03**k),s+k*17,o);r+=a*o;t+=a;a*=gain
    return (r/t).reshape(sh)
