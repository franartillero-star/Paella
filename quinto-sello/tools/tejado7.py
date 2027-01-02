"""7.0: por donde se puede andar en los tejados y donde hay escalera para subir. Sale de las mallas ya hechas.
   mapa/r_az.dat : u32 w,h,largo del json ; zlib(w*h bytes: altura del suelo del tejado en octavos, 0 = no se pisa) ; zlib(json [[x,z,rumbo,alto]...] en centesimas)"""
import struct,zlib,json,numpy as np,zstandard,cielo7 as c7
from numba import njit
GM=c7.GM
@njit(cache=True)
def pinta(F,V,Y,H,S,up): # up: suelos con la altura que mas se parezca a la del mapa; si no, lo que estorba
    h,w=F.shape
    for i in range(len(V)):
        x0=int(V[i,:,0].min()*S);x1=int(V[i,:,0].max()*S)+1;z0=int(V[i,:,1].min()*S);z1=int(V[i,:,1].max()*S)+1
        for z in range(max(0,z0),min(h,z1+1)):
            for x in range(max(0,x0),min(w,x1+1)):
                px=(x+.5)/S;pz=(z+.5)/S;a=0;b=0
                for k in range(4):
                    ax,az=V[i,k];bx,bz=V[i,(k+1)%4];c=(bx-ax)*(pz-az)-(bz-az)*(px-ax)
                    if c>1e-6:a+=1
                    elif c<-1e-6:b+=1
                if a and b:continue
                if abs(Y[i]-H[z//S,x//S])<abs(F[z,x]-H[z//S,x//S]):F[z,x]=Y[i]
@njit(cache=True)
def raya(B,P,Y0,Y1,Fl,S): # paredes: marca las casillas que cruza cada una si sobresale del tejado
    h,w=B.shape
    for i in range(len(P)):
        n=int(max(abs(P[i,1,0]-P[i,0,0]),abs(P[i,1,1]-P[i,0,1]))*S*1.5)+1
        for k in range(n+1):
            x=int((P[i,0,0]+(P[i,1,0]-P[i,0,0])*k/n)*S);z=int((P[i,0,1]+(P[i,1,1]-P[i,0,1])*k/n)*S)
            if 0<=x<w and 0<=z<h:
                f=Fl[z,x]
                if f>0 and Y1[i]>f+1.05 and Y0[i]<f+1.4:B[z,x]=1
def main():
    H=c7.alto('r').astype(np.float32)/8.;h,w=H.shape;S=2;F=np.zeros((h*S,w*S),np.float32)-9;b=open(GM+'r_m.dat','rb').read();nx,ny=struct.unpack('<II',b[:8]);ix=np.frombuffer(b,'<u4',nx*ny*3,8).reshape(-1,3);D=zstandard.ZstdDecompressor();W=[]
    for o,l,n in ix:
        if not l:continue
        r=D.decompress(b[o:o+l],max_output_size=int(n));m=struct.unpack_from('<I',r,0)[0]
        if not m:continue
        V=np.frombuffer(r,'<f4',m*12,4).reshape(-1,4,3);N=np.frombuffer(r,'<f4',m*12,4+m*48).reshape(-1,4,3)[:,0]
        u=(N[:,1]>.95)&(V[:,:,1].mean(1)>2.2);a=(np.linalg.norm(np.cross(V[:,1]-V[:,0],V[:,3]-V[:,0]),axis=1)+np.linalg.norm(np.cross(V[:,1]-V[:,2],V[:,3]-V[:,2]),axis=1))*.5
        u&=a>.9;pinta(F,V[u][:,:,[0,2]].astype(np.float64),V[u][:,:,1].mean(1).astype(np.float64),H.astype(np.float64),S,True)
        q=(abs(N[:,1])<.5)&(V[:,:,1].max(1)>3.);v=V[q];W.append((v,))
    F[F<2.2]=0;B=np.zeros_like(F,np.uint8)
    for v, in W:
        y0=v[:,:,1].min(1);y1=v[:,:,1].max(1);i=np.argsort(v[:,:,1],axis=1)[:,:2];P=np.take_along_axis(v,i[:,:,None],1)[:,:,[0,2]];raya(B,P.astype(np.float64),y0.astype(np.float64),y1.astype(np.float64),F.astype(np.float64),S)
    raw=open(GM+'r.dat','rb').read();p=32
    for i in range(3):
        k=struct.unpack_from('<I',raw,8+i*4)[0]
        if i==2:col=np.frombuffer(zlib.decompress(raw[p:p+k]),np.uint8).reshape(struct.unpack('<II',raw[:8])[::-1]);co_=np.ones((h,w),np.uint8);co_[:col.shape[0],:col.shape[1]]=col;col=co_
        p+=k
    G=F.reshape(h,S,w,S).transpose(0,2,1,3).reshape(h,w,-1);Bt=B.reshape(h,S,w,S).transpose(0,2,1,3).reshape(h,w,-1);md=np.median(G,2);ok=(col==1)&((abs(G-md[...,None])<.3).sum(2)>=3)&(md>2.2)&(Bt.sum(2)<2)
    # fuera las islas de menos de 8 casillas
    from scipy import ndimage as nd
    T=np.where(ok,np.clip(md*8+.5,0,255),0).astype(np.uint8);lab,n=nd.label(T>0);s=nd.sum(T>0,lab,np.arange(n+1));T[s[lab]<8]=0
    print('tejado pisable: casillas',int((T>0).sum()),'de',int((col==1).sum()),'islas',n,'altura media %.1f'%(T[T>0].mean()/8))
    # escaleras: en una cara recta, con acera delante, tejado detras y sin escaparate ni puerta
    import plano as pl
    E=json.loads(zlib.decompress(open(GM+'r_v.dat','rb').read()[4:]));oc=set()
    for a in E['e']:oc.add((a[0]//100,a[1]//100))
    for a in E['r']:oc.add((a[0]//100,a[1]//100))
    J=json.load(open(GM+'r.json'));
    Sx=pl.carga(False);L=[];pu=np.zeros((h//10+2,w//10+2),bool);r=np.random.default_rng(8);ci=np.array((np.sin(np.radians(-27)),np.cos(np.radians(-27))))
    for bd in sorted(Sx.ed,key=lambda b:-b['g'].area):
        g=bd['g']
        for pg in(getattr(g,'geoms',None) or [g]):
            c=np.array(pg.exterior.coords);sg=1 if pg.exterior.is_ccw else -1;me=None
            for a,z in zip(c[:-1],c[1:]):
                d=z-a;le=np.hypot(*d)
                if le<1.4:continue
                d/=le;n=np.array((d[1],-d[0]))*sg
                for t in np.arange(.7,le-.6,.8):
                    q=a+d*t;f=q+n*1.0;f2=q+n*1.9;i=q-n*.8;i2=q-n*1.7
                    if not(3<f[0]<w-3 and 3<f[1]<h-3):continue
                    C=lambda v:(int(v[1]),int(v[0]))
                    if col[C(f)]!=0 or col[C(f2)]!=0 or T[C(i)]==0 and T[C(i2)]==0:continue
                    al=max(T[C(i)],T[C(i2)])/8.
                    if al>24 or any((int(q[0])+x,int(q[1])+y) in oc for x in(-1,0,1) for y in(-1,0,1)):continue
                    s=n@ci*2.+r.random()*.3-abs(t/le-.5)*.5-al*.02
                    if me is None or s>me[0]:me=(s,q+n*.02,n,al)
            if me is None or me[0]<-.6:continue
            y,x=int(me[1][1])//10,int(me[1][0])//10
            if pu[max(0,y-1):y+2,max(0,x-1):x+2].any():continue
            pu[y,x]=True;L.append([int(me[1][0]*100),int(me[1][1]*100),int(round(np.degrees(np.arctan2(me[2][0],me[2][1])))),int(me[3]*100)])
    # antenas torcidas: 24, repartidas por toda la ciudad, a unos pasos de una escalera y en su mismo tejado
    lab,_=nd.label(T>0);A=[];ca=[]
    for e in L:
        z,x=int(e[1]/100-np.cos(np.radians(e[2]))*1.6),int(e[0]/100-np.sin(np.radians(e[2]))*1.6);i=lab[z,x]
        if not i:continue
        Z,X=np.nonzero(lab[max(0,z-14):z+15,max(0,x-14):x+15]==i);Z=Z+max(0,z-14);X=X+max(0,x-14);d=np.hypot(Z-z,X-x);ok2=(d>5)&(d<13);b=[(zz,xx) for zz,xx in zip(Z[ok2],X[ok2]) if (T[zz-1:zz+2,xx-1:xx+2]>0).all() and np.ptp(T[zz-1:zz+2,xx-1:xx+2].astype(int))<5]
        if len(b)>=6:k=b[(x*7+z*3)%len(b)];ca.append((k[1]+.5,k[0]+.5,T[k]/8.))
    ca=np.array(ca);pe=np.hypot(ca[:,0]-770,ca[:,1]-800);i=int(np.argmin(pe));S_=[i];d=np.hypot(*(ca[:,:2]-ca[i,:2]).T)
    while len(S_)<24:
        i=int(np.argmax(np.minimum(d,90)*(1.25-np.clip(pe/900,0,1))));S_.append(i);d=np.minimum(d,np.hypot(*(ca[:,:2]-ca[i,:2]).T)) # mas en el centro que en las afueras
    A=[[int(v*100) for v in ca[i]] for i in S_];print('antenas',len(A),'de',len(ca),'candidatas; la primera en',A[0])
    js=json.dumps(dict(e=L,a=A),separators=(',',':')).encode();z=zlib.compress(T.tobytes(),9);open(GM+'r_az.dat','wb').write(struct.pack('<IIII',w,h,len(z),len(js))+z+zlib.compress(js,9));print('escaleras',len(L),'KB',(len(z))//1024)
    from PIL import Image;O=np.stack([T,(col==0)*60,np.zeros_like(T)],-1);[O.__setitem__((e[1]//100,e[0]//100),(255,255,255)) for e in L];Image.fromarray(O[700:900,690:890].astype(np.uint8)).resize((1000,1000),0).save('/tmp/claude-0/s/191856514490/scratchpad/te.png')
main()
