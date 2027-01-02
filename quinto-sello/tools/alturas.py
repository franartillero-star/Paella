#!/usr/bin/env python3
"""alturas.py: lo que mide de alto cada casilla de la ciudad (r_h.dat y a_h.dat), sacado de la propia malla.
Lo usa la camara para saber desde donde te taparia una casa. Un byte por casilla: octavos de casilla de alto."""
import sys,struct,zlib,numpy as np,zstandard,os
from multiprocessing import Pool
G=sys.argv[1] if len(sys.argv)>1 else os.path.dirname(os.path.abspath(__file__))+'/../game/mapa/';d=open(G+'r_m.dat','rb').read();nx,ny=struct.unpack('<2I',d[:8]);ix=np.frombuffer(d,np.int32,nx*ny*3,8).reshape(ny,nx,3);W,H=nx*32,ny*32
def fila(j):
    z=zstandard.ZstdDecompressor();R=[]
    for i in range(nx):
        o,l,r=map(int,ix[j,i])
        if l==0:continue
        b=z.decompress(d[o:o+l],max_output_size=r);n=struct.unpack('<I',b[:4])[0];P=np.frombuffer(b,np.float32,n*12,4).reshape(n,4,3);N=np.frombuffer(b,np.float32,n*12,4+n*48).reshape(n,4,3)[:,0,1];C=np.frombuffer(b,np.float32,n*16,4+n*96).reshape(n,4,4)[:,0,3]
        s=(N>.3)&(P[:,:,1].max(1)>2.6);P=P[s];otra=(np.floor(C[s]/256)%2)>.5
        for q,t in zip(P,otra):
            x0,z0=np.floor(q[:,[0,2]].min(0)).astype(int);x1,z1=np.ceil(q[:,[0,2]].max(0)).astype(int);x0=max(0,x0);z0=max(0,z0);x1=min(W,x1);z1=min(H,z1)
            if x1<=x0 or z1<=z0:continue
            xs,zs=np.meshgrid(np.arange(x0,x1)+.5,np.arange(z0,z1)+.5);e=np.array([(q[(k+1)%4,0]-q[k,0])*(zs-q[k,2])-(q[(k+1)%4,2]-q[k,2])*(xs-q[k,0]) for k in range(4)]);M=(e>=-1e-3).all(0)|(e<=1e-3).all(0)
            if M.any():R.append((z0,x0,M,float(q[:,1].max()),bool(t)))
    return R
if __name__=='__main__':
    A=np.zeros((H,W),np.float32);B=A.copy()
    with Pool(4) as p:
        for R in p.imap_unordered(fila,range(ny)):
            for z0,x0,M,y,t in R:
                for Z in((A,) if t else(A,B)):T=Z[z0:z0+M.shape[0],x0:x0+M.shape[1]];T[M]=np.maximum(T[M],y)
    for k,Z in(('r',A),('a',B)):
        z=zlib.compress(np.clip(np.ceil(Z*8),0,255).astype(np.uint8).tobytes(),9);open(G+k+'_h.dat','wb').write(struct.pack('<III',W,H,len(z))+z);print(k,W,H,len(z)//1024,'KB',(Z>1).sum(),'casillas con techo, la mas alta',Z.max())
