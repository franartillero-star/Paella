"""7.0: cuanto cielo ve cada rincon de la ciudad, y donde estan los rotulos y los escaparates.
   uso: cielo7.py cielo | vidrios | todo
   mapa/r_c.dat (vale para las dos Melillas) : u32 nx,ny ; por trozo de 32 casillas (u32 lugar, u32 largo) ; webp gris de 64x192: cielo a ras de suelo, cielo del tejado, alto de alrededor (octavos)
   mapa/r_v.dat : zlib de json {r:[[x,z,y,rumbo,ancho,rotulo,solo_otra]...], e:[[x,z,rumbo,ancho,y0,y1,solo_otra]...]} en centesimas de casilla"""
import sys,io,struct,zlib,json,numpy as np,zstandard
from scipy import ndimage as nd
from numba import njit,prange
from PIL import Image
GM='../game/mapa/';CH=32
def alto(k):
    b=open(GM+k+'_h.dat','rb').read();w,h,_=struct.unpack('<III',b[:12]);return np.frombuffer(zlib.decompress(b[12:]),np.uint8).reshape(h,w)
@njit(parallel=True,cache=True)
def ve(H,B,NA,R): # parte del cielo que se ve desde la altura B de cada punto (coseno)
    h,w=H.shape;O=np.zeros((h,w),np.float32);ca=np.cos(np.arange(NA)*2*np.pi/NA);sa=np.sin(np.arange(NA)*2*np.pi/NA)
    for y in prange(h):
        for x in range(w):
            s=0.
            for a in range(NA):
                t=0.;d=.75
                while d<R:
                    i=int(x+ca[a]*d+.5);j=int(y+sa[a]*d+.5)
                    if i<0 or j<0 or i>=w or j>=h:break
                    q=(H[j,i]-B[y,x])/(d*.5)
                    if q>t:t=q
                    d+=.5+d*.14
                s+=1./(1.+t*t)
            O[y,x]=s/NA
    return O
def ext(A,m): # rellena lo que no vale con lo mas cercano
    i=nd.distance_transform_edt(~m,return_distances=False,return_indices=True);return A[i[0],i[1]]
def cielo(k):
    a=alto(k).astype(np.float32)/8.;H=np.repeat(np.repeat(a,2,0),2,1);suelo=H<.6
    g=ve(H,np.zeros_like(H),16,34.);t=ve(H,H,12,26.)
    g=ext(g,suelo);t=ext(t,~suelo);g=nd.gaussian_filter(g,.7);t=nd.gaussian_filter(t,.6)
    al=nd.maximum_filter(nd.gaussian_filter(H,2.),5)
    O=np.stack([np.clip(g,0,1)*255,np.clip(t,0,1)*255,np.clip(al*8,0,255)],-1);O=O.astype(np.uint8)
    h,w=O.shape[:2];T=CH*2;nx,ny=-(-w//T),-(-h//T);P=np.zeros((ny*T,nx*T,3),np.uint8);P[...,0]=P[...,1]=255;P[:h,:w]=O
    ix=[];bl=b'';o=8+nx*ny*8
    for y in range(ny):
        for x in range(nx):
            z=P[y*T:y*T+T,x*T:x*T+T]
            if z[...,:2].min()>=248 and z[...,2].max()<4:ix+=[0,0];continue
            f=io.BytesIO();Image.fromarray(np.concatenate([z[...,j] for j in range(3)],0)).convert('RGB').save(f,'WEBP',quality=72,method=6);z=f.getvalue();ix+=[o+len(bl),len(z)];bl+=z
    open(GM+k+'_c.dat','wb').write(struct.pack('<II',nx,ny)+struct.pack('<%dI'%len(ix),*ix)+bl);print(k,'cielo KB',len(bl)//1024,'medio calle %.2f'%g[suelo].mean());return g
def quads(): # todos los huecos de la ciudad: (V 4x3, N, luz, an, uv 4x2)
    b=open(GM+'r_m.dat','rb').read();nx,ny=struct.unpack('<II',b[:8]);ix=np.frombuffer(b,'<u4',nx*ny*3,8).reshape(-1,3);D=zstandard.ZstdDecompressor()
    for o,l,n in ix:
        if not l:continue
        r=D.decompress(b[o:o+l],max_output_size=int(n));p=0
        m=struct.unpack_from('<I',r,p)[0];p+=4+m*4*56
        if p>=len(r):continue
        m=struct.unpack_from('<I',r,p)[0];p+=4;nv=m*4
        V=np.frombuffer(r,'<f4',nv*3,p).reshape(-1,4,3);p+=nv*12;N=np.frombuffer(r,'<f4',nv*3,p).reshape(-1,4,3);p+=nv*12;C=np.frombuffer(r,'<f4',nv*4,p).reshape(-1,4,4);p+=nv*32;U=np.frombuffer(r,'<f4',nv*2,p).reshape(-1,4,2)
        yield V,N,C,U
def vidrios():
    J=json.load(open('../game/gfx3/huecos.json'));nc,nf=J['nc'],J['nf'];inv={v[1]*nc+v[0]:k for k,v in J['c'].items()};R=[];E=[]
    for V,N,C,U in quads():
        u=U.mean(1);ce=(u[:,1]*nf).astype(int)*nc+(u[:,0]*nc).astype(int);an=(C[:,0,3]//256)%2
        for i in np.nonzero(np.isin(ce,[k for k,v in inv.items() if v[:2]=='rs' or v[:5]=='t_esc']))[0]:
            k=inv[ce[i]];v=V[i];c=v.mean(0);n=N[i,0];g=np.degrees(np.arctan2(n[0],n[2]));w=np.hypot(np.ptp(v[:,0]),np.ptp(v[:,2]))
            if k[:2]=='rs':R.append([int(c[0]*100),int(c[2]*100),int(c[1]*100),int(round(g)),int(w*100),int(k[2:])*5+min(4,int((u[i,1]*nf%1)*5)),int(an[i])])
            else:E.append([int(c[0]*100),int(c[2]*100),int(round(g)),int(w*100),int(v[:,1].min()*100),int(v[:,1].max()*100),int(an[i])])
    import huecos3
    co=[]
    for q in huecos3.ROT:
        _,a,b=q.split(':');a,b=[np.array([int(c[j:j+2],16) for j in(0,2,4)])/255. for c in(a,b)];s=lambda c:c.max()-c.min();c=a if s(a)*a.max()>s(b)*b.max()*.8 else b
        c=c/c.max();y=c.min();c=(c-y*.85)/(1-y*.85);co.append([round(float(z),2) for z in c]) # mas viva: es neon
    z=zlib.compress(json.dumps(dict(r=R,e=E,c=co),separators=(',',':')).encode(),9);open(GM+'r_v.dat','wb').write(struct.pack('<I',len(json.dumps(dict(r=R,e=E,c=co),separators=(',',':'))))+z);print('rotulos',len(R),'escaparates',len(E),'KB',len(z)//1024,'primera casilla rs',[k for k,v in inv.items() if v[:2]=='rs'],nc,nf)
if __name__=='__main__':
    q=sys.argv[1]
    if q in('cielo','todo'):g=cielo('r');import PIL.Image as I;I.fromarray((g[1400:2000,1300:2000]*255).astype(np.uint8)).save('/tmp/claude-0/s/191856514490/scratchpad/cie.png')
    if q in('vidrios','todo'):vidrios()
