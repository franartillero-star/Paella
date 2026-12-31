"""Version 2: levanta las dos ciudades a partir de la planta real de Melilla. uso: ciudad.py [r|a] [x0 y0 x1 y1 salida.png]  (con recorte solo pinta un trozo)"""
import sys,os,json,struct,zlib;A=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,A)
from edificios import *
import numba as nb
from skimage.morphology import skeletonize
from terreno import regiones,altera,dentro,REG,MAR,ORI,ARE,ROC,TIE,HIE,CAR,ACE,EDI,RIO,MUE,BOS,MUR,SEN,PIS,MAT,JAR,EST,ADO,VAC,ESC,SOM
GEO=os.environ.get('GEO',A+'/geo');OUT=A+'/../game/mapa/';AGUA=(MAR,ORI,RIO,SOM)
def hsh(x,y,k=0):return(((x*73856093)^(y*19349663)^(k*83492791))&0x7fffffff)%1000003/1000003.
@nb.njit(cache=True)
def rects(E,F,C,H,W,smin,smax_w,smax_h):
    """parte la mancha construida en rectangulos. E=1 construido, F=1 se puede rellenar, resto prohibido. Devuelve id por casilla y lista"""
    o=np.zeros((H,W),np.int32);L=[];
    for y in range(H):
        for x in range(W):
            if E[y,x]==0 or o[y,x]!=0:continue
            bs=-1e9;B=(0,0,0,0)
            for h in range(3,smax_h+1):
                for w in range(3,smax_w+1):
                    for dx in range(0,min(w,4)):
                        for dy in range(0,min(h,3)):
                            x0=x-dx;y0=y-dy
                            if x0<4 or y0<5 or x0+w>=W-4 or y0+h>=H-4:continue
                            e=0;f=0;c=0;mal=False
                            for j in range(y0,y0+h):
                                for i in range(x0,x0+w):
                                    if o[j,i]!=0:mal=True;break
                                    if E[j,i]:e+=1
                                    elif F[j,i]:f+=1
                                    elif F[j,i]==0 and E[j,i]==0 and C[j,i] and c<3:c+=1
                                    else:mal=True;break
                                if mal:break
                            if mal or f+c>e*.5:continue
                            v=0
                            for i in range(x0,x0+w):
                                if o[y0+h,i]==0 and E[y0+h,i]==0:v+=1
                            s=e-1.05*f-2.6*c+3.5*v/w+(1.5 if w>=h else 0.)+(1. if w>=4 else 0)-(.5 if h>4 else 0)
                            if s>bs:bs=s;B=(x0,y0,w,h)
            if bs>=smin:
                x0,y0,w,h=B;L.append((x0,y0,w,h));o[y0:y0+h,x0:x0+w]=len(L)
    return o,L
class Ciudad:
    def __init__(s,al):
        s.al=al;z=np.load(GEO+'/terreno.npz');s.J=json.load(open(GEO+'/nombres.json'));ids=z['ids'];s.cal=z['cal'];t=z['ter'].copy();s.H,s.W=H,W=t.shape;s.reg=regiones(H,W);y,x=np.mgrid[:H,:W]
        t[dentro(x,y,[(-1,-1),(470,-1),(262,36),(108,80),(56,143),(-1,180)])&~np.isin(t,(MAR,ORI))]=BOS;s.monte=dentro(x,y,[(-1,-1),(470,-1),(262,34),(107,78),(55,141),(-1,178)])
        V=(s.reg==1)&(x>303);t[V&np.isin(t,(ACE,CAR,TIE,SEN))]=ADO
        for(x0,x1,y0,y1,c)in((318,330,592,600,ADO),(326,332,586,600,ADO),(300,322,585,589,ADO),(322,328,585,588,ADO)):t[y0:y1,x0:x1]=c;ids[y0:y1,x0:x1]=0
        s.mon=[];s.hitos(t,ids)
        if al:t=altera(t,ids,s.reg)
        s.bi={i:b for i,b in enumerate(s.J['edif'])};s.ids=ids;s.casas(t)
        s.t=t;s.props=[];s.luces=[];s.puerta={n:(x+w//2,y+1) for x,y,w,h,n in s.mon}
    # nombre, columna izq., fila base, ancho y fondo solidos en casillas
    def hitos(s,t,ids):
        L=[(359,594,3,2,'faro'),(276,600,11,5,'ayto'),(249,541,5,4,'templo'),(179,619,9,6,'toros'),(221,578,3,2,'kiosco'),(264,595,4,2,'fuente'),(320,588,4,2,'santiago'),(324,601,4,2,'marina'),(330,593,2,2,'d1'),(214,580,2,2,'d2'),(342,585,2,2,'d3'),(313,527,2,2,'d5'),(285,64,2,2,'s1'),(162,97,2,2,'s2'),(232,586,3,2,'carrillo1'),(192,735,3,2,'carrillo2'),(186,463,3,2,'carrillo3'),(128,850,3,2,'carrillo4'),(306,592,3,2,'carrillo5'),(150,262,3,2,'carrillo6')]
        if s.al:L+=[(284,668,9,4,'d4'),(134,848,2,2,'d6'),(246,547,2,2,'d7'),(264,601,2,2,'d8')]
        for x,y,w,h,n in L:
            B=ADO if s.reg[y,x]==1 else(ARE if n=='d4' else ACE if n not in('s1','s2','d5') else TIE);q=(slice(y-h-1,y+3),slice(x-2,x+w+2));t[q]=np.where(np.isin(t[q],(EDI,MUR,MAR,ORI,RIO,BOS,ROC,TIE,JAR,HIE)),B,t[q]);ids[q]=0;s.mon.append((x,y,w,h,n))
    # ---------------------------------------------------------------- edificios
    def estilo(s,x,y,w,h):
        q=np.bincount(s.ids[y:y+h,x:x+w].ravel()).argmax();b=s.bi.get(int(q));n=(b or {}).get('n') or '';g=s.reg[y+h-1,x+w//2];r=hsh(x,y,7)
        if any(k in n for k in('Baluarte','Fuerte','Torre','Puerta','Falsa')):return 'S'
        return {1:'V',2:'M',3:'M',4:'I',6:'R' if r<.72 else('P' if r<.9 else 'V'),5:'M' if r<.45 else 'P',10:'P' if r<.45 else('M' if r<.62 else 'R')}.get(int(g),'R' if r<.62 else('P' if r<.84 else 'V'))
    def casas(s,t):
        H,W=s.H,s.W;ed=t==EDI;mu=t==MUR;fi=np.isin(t,(ACE,TIE,ADO,JAR,HIE,SEN,MAT));ca=(t==CAR)&(nd.uniform_filter((t==CAR).astype(float),5)<.75)
        for x,y,w,h,n in s.mon:fi[y-h-2:y+4,x-3:x+w+3]=False
        o,L=rects(ed.astype(np.uint8),fi.astype(np.uint8),ca.astype(np.uint8),H,W,5.5,11,5);o2,L2=rects(mu.astype(np.uint8),(fi&(o==0)).astype(np.uint8),(ca&False).astype(np.uint8),H,W,4.,12,3);s.ed=[]
        sob=(ed|mu)&(o==0)&(o2==0);v=t.copy();v[ed|mu]=255
        i=nd.distance_transform_edt(v==255,return_distances=False,return_indices=True);r=v[tuple(i)];r=np.where(np.isin(r,(*AGUA,VAC,ROC,CAR)),np.where(s.reg==1,ADO,ACE),r) # lo que sobra pasa a ser patio, acera o jardin
        t[ed|mu]=r[ed|mu];s.oc=np.zeros((H,W),np.int32)
        for LL,mur in((L,0),(L2,1)):
            for x,y,w,h in LL:
                if mur and (s.oc[y:y+h,x:x+w]>0).any():continue
                s.ed.append([x,y,w,h,'S' if mur else s.estilo(x,y,w,h)]);s.oc[y:y+h,x:x+w]=len(s.ed);t[y:y+h,x:x+w]=EDI
        for k,e in enumerate(s.ed): # cuanto puede asomar por el norte sin tapar la calle
            x,y,w,h,st=e;g=0
            while g<5 and (s.oc[y-1-g,x:x+w]==0).all():g+=1
            e.append({0:10,1:6,2:15,3:24}.get(g,32 if st in 'MP' else 22) if st!='S' else min(8,4+g*2))
        print('edificios',len(s.ed),'sobras',int(sob.sum()))
    def pinta_casas(s,y0,y1,x0,x1):
        """dibuja los edificios que tocan la franja (en casillas) sobre s.g (suelo) y s.o (alto)"""
        for k,(x,y,w,h,st,sb) in enumerate(s.ed):
            if y+h<y0 or y-3>y1 or x+w<x0 or x>x1:continue
            im,f=edificio(w,h,sb,st,int(hsh(x,y,5)*1e6),s.al);X,Y=(x-x0)*16,(y-y0)*16;pega(s.g,im[sb:],X,Y);pega(s.o,im[:sb],X,Y-sb)
def pega(d,o,x,y):
    H,W=d.shape[:2];h,w=o.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0:return
    q=o[y0-y:y1-y,x0-x:x1-x];m=q[...,3]>0;d[y0:y1,x0:x1][m]=q[m]
# ==================================================================== suelo
def tex(al):
    f=lambda a:otra(a) if al else a;r=lambda c,k=.5,s=1.,n=7:ramp(c,n,k,s,cal=.13,frio=.68)
    q=lambda c,k:ramp(c,7,k,.9,cal=.13,frio=.02)
    T={HIE:t_hierba(r('6fae48',.42),3,R('f8f4f0 f8d048 e86890 f8f4f0')),JAR:t_hierba(r('62a848',.42),4,R('f8f4f0 e86890 b878e0 f8d048')),MAT:t_hierba(r('a8a858',.45,.9),6),BOS:t_hierba(r('4a8a44',.45),8),TIE:t_tierra(q('cbb088',.30),5),SEN:t_tierra(q('e6cd9c',.26),15,14),ESC:t_tierra(q('b0a08c',.5),25,90),
       ARE:t_arena(q('f2e2b4',.24),7),CAR:t_asfalto(r('7a7886',.40),9),ACE:t_losa(r('d8cab4',.34,.7),11),ADO:t_adoquin(r('c0a88c',.62,.7),13),ROC:t_roca(r('a88c6c',.85,.8),15),MUE:t_losa(r('b4b0ac',.40,.6),17),PIS:t_asfalto(r('b8583c',.35),19),EST:t_adoquin(r('d0bc98',.5,.7),23)}
    T={k:f(v) for k,v in T.items()};T['paseo']=f(t_paseo(r('ecdcc4',.4),r('c87c5c',.4),2));T['plaza']=f(plaza());return T
def plaza(): # solado de plaza: rombos crema y almagra
    P,Q,K=ramp('e8dcc4',7,.35,.7),ramp('c06c50',7,.4,.9),ramp('5c6c74',7,.4,.7);y,x=np.mgrid[:128,:128];a=(x+y)%32;b=(x-y)%32;im=np.where(((a<16)^(b<16))[...,None],P[4],P[3]);d=(np.abs((x%32)-16)+np.abs((y%32)-16));im=np.where((d<6)[...,None],Q[4],im);im=np.where((d==6)[...,None],Q[2],im);e=(x%32<1)|(y%32<1);im=np.where((d>14)[...,None]&(d<16)[...,None],K[4],im);g=(x%8==7)|(y%8==7);return np.where(g[...,None],(im*.93).astype(np.uint8),im).astype(np.uint8)
NAT=(ARE,TIE,SEN,MAT,HIE,JAR,BOS,ESC);DUR=(CAR,ACE,ADO,MUE,PIS,EST,EDI)
def suelo(s,T,x0,y0,x1,y1):
    """pinta el terreno de las casillas [x0,x1)x[y0,y1) con bordes suaves. Devuelve rgba (alfa 128 = agua, 64 = vacio)"""
    M=4;H,W=s.H,s.W;yy=np.clip(np.arange(y0-M,y1+M),0,H-1);xx=np.clip(np.arange(x0-M,x1+M),0,W-1);t=s.t[np.ix_(yy,xx)].copy();rg=s.reg[np.ix_(yy,xx)];h,w=t.shape;al=s.al
    t0=t.copy();t[t==EDI]=ACE;t[(t0==EDI)&(rg==1)]=ADO
    Y,X=np.mgrid[:h*16,:w*16];PX=X+(x0-M)*16;PY=Y+(y0-M)*16;wob=np.tile(ruido(256,5,99,2),(h*16//256+2,w*16//256+2));wob=np.roll(wob,(-((y0-M)*16)%256,-((x0-M)*16)%256),(0,1))[:h*16,:w*16]-.5
    wob2=np.tile(ruido(512,30,98,3),(h*16//512+2,w*16//512+2));wob2=np.roll(wob2,(-((y0-M)*16)%512,-((x0-M)*16)%512),(0,1))[:h*16,:w*16]
    ks=[int(k) for k in np.unique(t)];best=np.full((h*16,w*16),-9.,np.float32);cl=np.zeros((h*16,w*16),np.uint8)
    for i,k in enumerate(ks):
        m=np.kron((t==k).astype(np.float32),np.ones((16,16),np.float32));f=nd.gaussian_filter(m,6. if k in NAT or k in AGUA else 9.,truncate=2.5)
        if k in NAT:f=f+wob*.42*(f>.02)*(f<.98)*(1 if i%2 else -.8)
        if k in(ROC,VAC):f=f+wob*.3*(f>.02)*(f<.98)
        if k==CAR:f=f*1.04
        q=f>best;best[q]=f[q];cl[q]=k
    # matas de hierba seca entre la tierra, y tierra pisada en los prados
    big=nd.uniform_filter(np.kron((t==TIE).astype(np.float32),np.ones((16,16),np.float32)),33)>.97
    cl[(cl==TIE)&big&(wob2>.60)]=MAT;cl[(cl==MAT)&(wob2<.30)&(nd.uniform_filter((cl==MAT).astype(np.float32),31)>.98)]=TIE
    im=np.zeros((h*16,w*16,4),np.uint8);im[...,3]=255;iy,ix=PY%128,PX%128
    for k in np.unique(cl):
        if k in AGUA or k==VAC:continue
        m=cl==k;tx=T.get(int(k),T[ACE]);im[m,:3]=tx[iy[m],ix[m]]
    rgp=np.kron(rg,np.ones((16,16),np.uint8));ac=cl==ACE
    m=ac&(rgp==5)&(nd.maximum_filter(np.kron((t==ARE).astype(np.uint8),np.ones((16,16),np.uint8)),(1,113))>0);im[m,:3]=T['paseo'][iy[m],ix[m]]
    am=nd.uniform_filter(np.kron((t==ACE).astype(np.float32),np.ones((16,16),np.float32)),97)>.62;m=ac&am&np.isin(rgp,(2,3,5));im[m,:3]=T['plaza'][iy[m],ix[m]]
    D=lambda m:nd.distance_transform_cdt(m,'chessboard');E4=nd.generate_binary_structure(2,1)
    def dil(m,n=1):return nd.binary_dilation(m,E4,iterations=n)
    C=lambda a:tuple(otra(np.array([[a]],np.uint8))[0,0]) if al else a
    def oscurece(m,k):im[m,:3]=(im[m,:3]*k).astype(np.uint8)
    car=cl==CAR;dur=np.isin(cl,(ACE,ADO,MUE,PIS,EST));nat=np.isin(cl,NAT);agua=np.isin(cl,AGUA)
    # bordillo
    if car.any():
        no=~car&~agua;b1=no&dil(car);b2=no&dil(car,3)&~b1;im[b2,:3]=C((226,220,208));im[no&dil(car,4)&~dil(car,3),:3]=(im[no&dil(car,4)&~dil(car,3),:3]*.82).astype(np.uint8);im[b1,:3]=C((150,142,146));g=car&dil(no);oscurece(g,.62);oscurece(car&dil(no,3)&~g,.86)
        j=b2&(((PX+PY)%14)==0);oscurece(j,.8)
        # eje discontinuo
        sk=skeletonize(car);dt=nd.distance_transform_edt(car);cr=nd.convolve(sk.astype(np.uint8),np.ones((3,3),np.uint8))>3;ax=sk&(dt>17)&(dt<44)&~nd.binary_dilation(cr&sk,np.ones((3,3)),iterations=20)
        ox=nd.uniform_filter(np.abs(np.where(sk,nd.sobel(nd.gaussian_filter(dt,2),1),0)),9);oy=nd.uniform_filter(np.abs(np.where(sk,nd.sobel(nd.gaussian_filter(dt,2),0),0)),9);hz=nd.uniform_filter(sk.astype(np.float32),(1,25))>nd.uniform_filter(sk.astype(np.float32),(25,1))
        u=np.where(hz,PX,PY);m=nd.binary_dilation(ax&((u//12)%2==0),np.ones((2,2)));im[m,:3]=C((232,228,220));oscurece(m&(wob>.2),.84)
        # pasos de cebra: calles rectas de 2 a 5 casillas
        ct=t==CAR
        for y in range(2,h-2):
            for x in range(2,w-2):
                gxx,gyy=x+x0-M,y+y0-M
                if not ct[y,x]:continue
                for ej in(0,1):
                    if (gxx if ej==0 else gyy)%17!=5+(gyy if ej==0 else gxx)%3*0:continue
                    # ej 0: calle horizontal, el paso la cruza en vertical
                    if ej==0:
                        if ct[y-1,x]:continue
                        n=0
                        while y+n<h and ct[y+n,x]:n+=1
                        ok=2<=n<=5 and y+n<h and x+4<w and x>=3 and ct[y:y+n,x-3:x+5].all() and not ct[y-1,x-2:x+4].any() and not ct[y+n,x-2:x+4].any()
                        if ok:
                            for q in range(2,n*16-2,8):im[y*16+q:y*16+q+4,x*16:x*16+22,:3]=C((236,232,226))
                    else:
                        if ct[y,x-1]:continue
                        n=0
                        while x+n<w and ct[y,x+n]:n+=1
                        ok=2<=n<=5 and x+n<w and y+4<h and y>=3 and ct[y-3:y+5,x:x+n].all() and not ct[y-2:y+4,x-1].any() and not ct[y-2:y+4,x+n].any()
                        if ok:
                            for q in range(2,n*16-2,8):im[y*16:y*16+22,x*16+q:x*16+q+4,:3]=C((236,232,226))
                if hsh(gxx,gyy,21)<.012 and ct[y-1:y+2,x-1:x+2].all(): # alcantarilla
                    yy_,xx_=np.mgrid[-5:6,-5:6];q=yy_**2+xx_**2<=26;im[y*16+3:y*16+14,x*16+3:x*16+14,:3][q]=C((74,70,84));q2=q&((xx_+yy_)%3==0);im[y*16+3:y*16+14,x*16+3:x*16+14,:3][q2]=C((104,100,114));e=q&~nd.binary_erosion(q);im[y*16+3:y*16+14,x*16+3:x*16+14,:3][e]=C((50,46,62))
    # cesped y jardines: canto oscuro abajo y briznas arriba
    for k in(HIE,JAR,BOS,MAT):
        m=cl==k
        if not m.any():continue
        otro=~m;b=m&dil(otro);oscurece(b,.80);ab=m&~np.roll(m,-1,0);oscurece(ab,.72);fu=otro&np.roll(m,1,0)&nat;oscurece(fu,.78);fu2=otro&np.roll(m,2,0)&nat;oscurece(fu2,.88)
        tu=otro&nat&np.roll(m,-1,0)&((PX*7+PY*3)%5<2);im[tu,:3]=np.roll(im,-1,0)[tu,:3]
        if k==JAR: # seto bajo alrededor de los parterres
            m2=m&dil(dur|(cl==SEN),4);im[m2,:3]=im[m2,:3]//2+np.array(C((44,110,52)),np.uint8)//2;m3=m2&((PX+PY*2)%5==0);im[m3,:3]=C((104,176,84))
    # agua
    if agua.any():
        pr=np.where(np.isin(cl,(MAR,)),0,np.where(cl==RIO,2,1));tierra=~agua&(cl!=VAC);dw=nd.distance_transform_edt(~tierra);base=np.full(cl.shape,20,np.int32);base[pr>0]=60;base[(pr==0)&(dw<30)]=60
        base[agua&(dw<13)&(nd.distance_transform_edt(~(nat&agua==0)&~nat)<13)]=100;q=np.zeros((*cl.shape,4),np.uint8);q[...,0]=base;q[...,3]=128
        sn=nd.binary_dilation(nat,E4,iterations=3);e=agua&sn;q[e,0]=200;q[agua&~sn&(dw<2),0]=200;im[agua]=q[agua]
        mo=cl==ARE;hm=mo&(nd.distance_transform_edt(~agua)<7+wob*8);oscurece(hm,.86) # arena mojada
        # canto de muelle o de roca sobre el agua
        du=np.isin(cl,(*DUR,ROC))
        for k in range(1,10):
            m=agua&np.roll(du,k,0);
            if k==1:cu=np.zeros_like(agua)
            m&=~cu;cu|=m;c=(214,204,190) if k==1 else(132,120,122) if k<8 else(84,72,92);im[m,:3]=C(c);im[m,3]=255
            if 1<k<9:j=m&(((PX+(k//4)*5)%11)==0);im[j,:3]=C((104,92,102))
        m=agua&np.roll(cu,1,0)&~cu&(im[...,3]==128);im[m,0]=200
    v=cl==VAC
    if v.any():
        im[v]=(0,0,0,64)
        for k in range(1,15):
            m=v&np.roll(~v,k,0)&(im[...,3]==64);g=max(.12,.62-k*.045);src=np.roll(im,k,0);im[m,:3]=(src[m,:3]*g).astype(np.uint8);im[m,3]=255
        b=~v&dil(v)&(im[...,3]==255);im[b,:3]=np.clip(im[b,:3]*1.25+14,0,255).astype(np.uint8)
    r=cl==ROC
    if r.any():
        b=r&~np.roll(r,1,0);im[b,:3]=np.clip(im[b,:3]*1.3+10,0,255).astype(np.uint8);m=~r&~agua&np.roll(r,1,0);oscurece(m,.6);m=~r&~agua&np.roll(r,2,0);oscurece(m,.75)
    return im[M*16:-M*16,M*16:-M*16],cl[M*16:-M*16,M*16:-M*16]
# ==================================================================== mobiliario, colisiones y guardado
import pickle
COCHES=['coche%d'%i for i in range(7)]+['furgo0','furgo1'];CH=512
def hueco(s,x,y,w=1,h=1,m=1): # sitio para una huella w x h con la base en (x,y)
    if x-m<4 or y-h-m<4 or x+w+m>s.W-4 or y+m>s.H-5:return False
    return not s.solid[y-h+1-m:y+1+m,x-m:x+w+m].any() and not s.occ[y-h+1:y+1,x:x+w].any()
def pieza(s,n,x,y,w=1,h=1,sol=True,dx=0,dy=0,orden=0,marg=1):
    """n en la huella w x h con esquina inferior izquierda (x,y)"""
    X=x*16+w*8+dx;Y=(y+1)*16-h*8+dy;s.props.append((n,X,Y,(y+1)*16-3+orden-Y))
    if sol:s.solid[y-h+1:y+1,x:x+w]=True
    s.occ[max(0,y-h+1-marg):y+1+marg,max(0,x-marg):x+w+marg]=True
def amuebla(s):
    H,W,al,t,rg=s.H,s.W,s.al,s.t,s.reg;s.solid=(s.oc>0)|np.isin(t,(MAR,VAC,ROC));s.occ=np.zeros((H,W),bool)
    for x,y,w,h,n in s.mon:
        k='carrillo' if n.startswith('carrillo') else n;pieza(s,k,x,y,w,h,orden=-15 if n[0] in 'ds' and n[1:].isdigit() else 0,marg=2)
        if n in('santiago','marina'):s.solid[y-h+1:y+1,x+1:x+3]=False
        if n[0] in 'ds' and n[1:].isdigit():s.solid[y,x:x+w]=False
    s.puerta={n:(x+w//2,y+1) for x,y,w,h,n in s.mon}
    # paradas de la COA antes que nada, para que siempre tengan sitio
    if not al:
        for k,(x,y) in enumerate(((262,612),(288,640),(180,640),(208,560),(192,745),(120,858),(188,470),(290,470),(246,330),(140,268),(112,585),(316,596))):
            q=[(abs(i)+abs(j)+(3 if t[y+j,x+i]==CAR else 0),x+i,y+j) for i in range(-9,10) for j in range(-9,10) if hueco(s,x+i,y+j,3,1,1) and not s.solid[y+j-2:y+j+4,x+i-2:x+i+5].any()]
            if q:_,a,b=min(q);pieza(s,'parada',a,b,3,1);s.occ[b-1:b+4,a-2:a+5]=True;s.puerta[f'coa{k}']=(a+1,b+1);(pieza(s,'farola1',a-1,b,marg=0),s.luces.append(((a-1)*16+8,b*16-34,2))) if hueco(s,a-1,b,1,1,0) else 0
            else:print('sin parada',x,y)
    F=lambda n,x,y,**k:(pieza(s,n,x,y,**k),s.luces.append((x*16+8,y*16-(34 if n!='farola2' else 28),2)))
    fx,fy=266,594
    PARQ=REG.index('parque');PAL=('palmera','palmera2','palmeron')
    # jardin de la plaza: anillo de parterres con palmeras y bancos
    for a in range(16):
        for R_,n in((7.2,'palmera' if a%2 else 'flores'),(5.2,'seto' if a%4 in(1,2) else None)):
            if n is None:continue
            x=int(round(fx+np.cos(a*np.pi/8+.2)*R_*1.1));y=int(round(fy+np.sin(a*np.pi/8+.2)*R_*.95))
            if hueco(s,x,y,1,1,0):pieza(s,n,x,y,marg=0)
    for x,y in((262,599),(269,599),(258,594),(274,594)):
        if hueco(s,x,y,1,1,1):F('farola3',x,y)
    for a,b in s.J['arboles']:
        x,y=int(a),int(b)
        if 0<=x<W and 0<=y<H and hueco(s,x,y):h=hsh(x,y,2);pieza(s,PAL[int(h*3)] if rg[y,x] in(2,5) else ('platano','jacaranda','ficus','naranjo')[int(h*4)] if rg[y,x] in(3,6,10) else('platano','pino')[int(h*2)],x,y)
    cal=lambda y,x:t[y,x]==CAR
    # coches aparcados: junto al bordillo, en calles anchas
    for y in range(5,H-6):
        for x in range(5,W-8):
            if t[y,x]!=CAR or rg[y,x]==1:continue
            a=hsh(x,y,31)
            for ej in(0,1):
                if ej==0 and (x%5 or not(t[y,x:x+4]==CAR).all()) or ej==1 and(y%5 or not(t[y-3:y+1,x]==CAR).all()):continue
                if ej==0:
                    arr=not cal(y-1,x) and not cal(y-1,x+2);aba=not cal(y+1,x) and not cal(y+1,x+2)
                    if not(arr or aba):continue
                    d=1 if arr else -1;n=0
                    while n<8 and t[y+d*n,x+1]==CAR:n+=1
                    if n<4 or a>.46 or not hueco(s,x,y,3,1,0) or s.solid[y-2:y+3,x:x+3].any():continue
                    c=COCHES[int(a*977)%9];pieza(s,c+'l',x,y,3,1,dy=-1 if arr else 2,marg=1)
                else:
                    izq=not cal(y,x-1) and not cal(y-2,x-1);der=not cal(y,x+1) and not cal(y-2,x+1)
                    if not(izq or der):continue
                    d=1 if izq else -1;n=0
                    while n<8 and t[y-1,x+d*n]==CAR:n+=1
                    if n<4 or a>.46 or not hueco(s,x,y,1,3,0) or s.solid[y-3:y+2,x-1:x+2].any():continue
                    c=COCHES[int(a*977)%9];pieza(s,c+('f' if izq else 't'),x,y,1,3,dx=2 if izq else -2,marg=1)
    # aceras: arbolado, farolas y mobiliario con ritmo
    for y in range(5,H-6):
        for x in range(5,W-6):
            c=t[y,x];g=rg[y,x]
            if s.solid[y,x] or s.occ[y,x] or g==0:continue
            h=hsh(x,y,1)
            if c in(ACE,ADO,PIS,EST):
                hz=cal(y+1,x) or cal(y-1,x);vt=cal(y,x+1) or cal(y,x-1)
                if (hz or vt) and hueco(s,x,y):
                    k=(x if hz else y)%12;arb={2:'naranjo',3:'jacaranda',5:'palmera',6:'platano',10:'platano',4:None,1:None}.get(int(g),'naranjo' if h<.6 else 'platano')
                    if k==0 and arb and h<.86:pieza(s,arb,x,y);continue
                    if k==6:F('farolav' if g in(4,6,10,8,11) else 'farola2' if g in(2,3,5) else 'farola1',x,y);continue
                    if k==3 and h<.5:pieza(s,('papelera','bolardo','senal','macetero','moto','patinete_p')[int(h*12)],x,y);continue
                    if k==9 and h<.4:pieza(s,('banco','macetero','flores','contenedor_b')[int(h*10)],x,y,2 if h>=.3 else 1,1);continue
                if c==ADO and g==1:
                    if h<.022 and hueco(s,x,y):F('farola1',x,y)
                    elif h<.05 and s.oc[y-1,x]>0 and hueco(s,x,y,1,1,0):pieza(s,('macetero','flores','cajas')[int(h*999)%3],x,y,marg=0)
                    elif h>.993 and hueco(s,x,y,2,1):pieza(s,'canon_p',x,y,2,1)
                elif c in(ACE,ADO) and g in(2,3,5) and h<.03 and hueco(s,x,y,2,2,1) and (s.oc[y-3:y-1,x:x+2]>0).any() and not(t[y-1:y+3,x-1:x+3]==CAR).any():pieza(s,'terraza%d'%int(h*100),x,y,2,1)
                elif c in(ACE,EST,ADO) and g==7 and h<.045 and hueco(s,x,y,2,1,1):pieza(s,'puesto%d'%(int(h*999)%4),x,y,2,1)
                elif c==ACE and h<.006 and g in(2,3,5,6,10) and hueco(s,x,y,2,2,1):pieza(s,'quiosco_p',x,y,2,2)
                elif h>.985 and hueco(s,x,y,2,1):pieza(s,('banco','fuente_p' if g in(2,3) else 'banco','flores')[int(h*3000)%3],x,y,2,1)
                elif c==ACE and h<.012 and hueco(s,x,y):F('farola1' if g!=2 else 'farola3',x,y)
            elif c==SEN and hueco(s,x,y):
                if h<.03:pieza(s,'banco',x,y,2,1)
                elif h<.05:F('farola2' if g==PARQ else 'farola1',x,y)
                elif h>.996 and g==PARQ and hueco(s,x,y,2,1):pieza(s,'estatua',x,y,2,1)
            elif c in(HIE,JAR):
                if (x*2+y*3)%7==0 and h<.62 and hueco(s,x,y):
                    q=hsh(x,y,3)
                    if g==PARQ:n=('ficus','jacaranda','palmeron','platano','cipres','naranjo','palmera','adelfa')[int(q*8)]
                    else:n=('platano','palmera','pino','adelfa','naranjo','arbusto')[int(q*6)]
                    pieza(s,n,x,y)
                elif h<.02 and hueco(s,x,y,1,1,0):pieza(s,('arbusto','flores','buganvilla','adelfa')[int(h*200)],x,y,marg=0)
            elif c==MAT and h<.042 and hueco(s,x,y):pieza(s,('pino2','chumbera_p','pita','arbusto','roca0')[int(h*119)],x,y)
            elif c==TIE and h<.026 and hueco(s,x,y):pieza(s,('chumbera_p','pita','pino2','roca0','palmera2')[int(h*192)],x,y)
            elif c==ESC and h<.05 and hueco(s,x,y):pieza(s,('roca0','cajas','valla')[int(h*60)],x,y)
            elif c==BOS and not s.monte[y,x] and (x+(y//2%2)*2)%4==0 and y%2==0 and h<.8 and hueco(s,x,y,1,1,0):pieza(s,('pino','pino2','pino')[int(h*3.7)],x,y,marg=0)
            elif c==MUE and hueco(s,x,y,1,1,0):
                orilla=np.isin(t[y-1:y+2,x-1:x+2],AGUA).any()
                if orilla and (x+y)%4==0:pieza(s,'bolardo',x,y,marg=0)
                elif h<.012 and hueco(s,x,y,4,2):pieza(s,'contm%d'%(int(h*1e4)%2),x,y,4,2)
                elif h<.0145 and hueco(s,x,y,3,2):pieza(s,'grua',x,y,3,2)
                elif h<.03 and hueco(s,x,y):pieza(s,'cajas',x,y)
            elif c==ARE and not al and g in(5,9):
                if x%4==0 and y%3==0 and h<.34 and hueco(s,x,y,2,1,0):pieza(s,'sombrilla%d'%int(h*11.7),x,y,1,1,marg=1)
                elif h<.018 and hueco(s,x,y,2,1,0):pieza(s,'hamaca',x,y,2,1)
                elif h>.9985 and hueco(s,x,y,2,1):pieza(s,'socorrista',x,y,2,1)
                elif h>.99 and np.isin(t[y,x-3:x+4],AGUA).any() and hueco(s,x,y,2,1):pieza(s,'barca%d'%(int(h*1e4)%3),x,y,2,1)
            elif c==ARE and h<.012 and hueco(s,x,y):pieza(s,('roca0','roca1','pita')[int(h*249)%3],x,y,marg=1)
    # barcos amarrados
    for y in range(6,H-6):
        for x in range(6,W-10):
            if t[y,x] in(ORI,MAR) and rg[y,x] in(4,1,5,9) and hsh(x,y,41)<.010 and np.isin(t[y-5:y+1,x-1:x+6],(ORI,MAR)).all() and not s.occ[y-3:y+2,x-2:x+7].any() and np.isin(t[y-9:y+8,x-7:x+9],(MUE,ADO,ACE)).any():
                h=hsh(x,y,42);n=('velero','pesquero','barca0','barca1','barca2','velero')[int(h*6)];w=5 if n=='pesquero' else 2;pieza(s,n,x,y,w,1,marg=3)
    # limites: arbolado cerrado y vallas de obra
    s.fondo=[]
    for y in range(2,H-2):
        for x in range(1,W-2):
            if s.monte[y,x] and t[y,x]==BOS:
                s.solid[y,x]=True
                if (x+y%2)%2==0:s.fondo.append((('pino','pino2','pino')[int(hsh(x,y,5)*3)],x*16+8,y*16+12))
    s.solid[:3]=s.solid[-3:]=True;s.solid[:,:3]=s.solid[:,-3:]=True
    for x in range(3,W-3,2):
        if not s.solid[H-4,x]:pieza(s,'valla',x,H-4,2,1)
    for y in range(3,H-3,2):
        if not s.solid[y,3]:pieza(s,'valla',3,y,1,1)
    agua=np.isin(t,(ORI,RIO,SOM));col=np.zeros((H,W),np.uint8);col[agua]=2;col[s.solid]=1;col[t==MAR]=np.where(s.oc[t==MAR]>0,1,3);col[t==VAC]=4
    lab,n=nd.label(col==0);c0=lab[606,266];big=lab==c0;s.col=col
    print('libres',int((col==0).sum()),'unidas',int(big.sum()),'piezas',len(s.props),'sueltos',[k for k,(x,y) in s.puerta.items() if lab[y,x]!=c0])
def alturas(s): # R edificios, G piezas, a 4 px
    H,W=s.H*4,s.W*4;A_=np.zeros((H,W),np.uint8);B_=np.zeros((H,W),np.uint8);SO=pickle.load(open('/tmp/sombras.pkl','rb'))
    for x,y,w,h,st,sb in s.ed:A_[y*4:(y+h)*4,x*4:(x+w)*4]=s.alt.get((x,y),30)
    yy,xx=np.mgrid[-14:15,-14:15]
    for n,X,Y,_ in [*s.props,*((a,b,c,0) for a,b,c in s.fondo)]:
        for x,z,h,r in SO[n]:
            cx,cy=(X+x)/4,(Y+z*.8)/4;ix,iy=int(round(cx)),int(round(cy))
            if not(14<=ix<W-15 and 14<=iy<H-15):continue
            m=(xx+ix-cx)**2+(yy+iy-cy)**2<=(r/4+.2)**2;q=B_[iy-14:iy+15,ix-14:ix+15];q[m]=np.maximum(q[m],min(255,max(1,int(h+r*.6))))
    return A_,B_
_S=None
def _trozo(a):
    cx,cy=a;s=_S;N=CH//16;x0,y0=cx*N,cy*N;m=2;X0,Y0,X1,Y1=x0-m,y0-m,x0+N+m,y0+N+m;g,_=suelo(s,s.T,X0,Y0,X1,Y1);s.g=g;s.o=np.zeros_like(g)
    # sombra de contacto al pie de los edificios
    oc=(s.oc>0)[np.ix_(np.clip(np.arange(Y0-4,Y1+4),0,s.H-1),np.clip(np.arange(X0-4,X1+4),0,s.W-1))];ao=nd.gaussian_filter(np.kron(oc.astype(np.float32),np.ones((16,16),np.float32)),5.)[64:-64,64:-64];k=1-.42*np.clip(ao*1.7,0,1);q=g[...,3]==255;g[q,:3]=(g[q,:3]*k[q][:,None]+np.array([10,4,24])*(1-k[q][:,None])).astype(np.uint8)
    s.pinta_casas(Y0,Y1,X0,X1)
    for n,X,Y in s.fondo:
        if X0*16-60<X<X1*16+60 and Y0*16-10<Y<Y1*16+100:im,ox,oy=s.pr[n];pega(s.g,np.where(im[...,3:]==250,255,im).astype(np.uint8),X-ox-X0*16,Y-oy-Y0*16)
    c=slice(m*16,-m*16);import io
    def web(im):
        b=io.BytesIO();Image.fromarray(im).save(b,'WEBP',lossless=True,exact=True,quality=90,method=4);return b.getvalue()
    o=s.o[c,c];gg=s.g[c,c].copy();return cx,cy,web(gg),(web(o) if o[...,3].any() else b'')
def guarda(s):
    global _S;from multiprocessing import Pool;import time;t0=time.time();k='a' if s.al else 'r';s.T=tex(s.al);amuebla(s)
    P=json.load(open(OUT+'../gfx/props.json'));at=np.array(Image.open(OUT+('../gfx/props_a.png' if s.al else '../gfx/props.png')));s.pr={n:(at[y:y+h,x:x+w],ox,oy) for n,(x,y,w,h,ox,oy,_) in P.items()}
    s.alt={(x,y):int(edificio(w,h,sb,st,int(hsh(x,y,5)*1e6),s.al)[1]) for x,y,w,h,st,sb in s.ed};A_,B_=alturas(s);print('alturas',time.time()-t0)
    # ventanas encendidas: un resplandor al pie de algunas fachadas
    for x,y,w,h,st,sb in s.ed:
        if hsh(x,y,9)<(.62 if st in 'MPV' else .4) and st!='S':s.luces.append(((x+int(hsh(x,y,8)*w))*16+8,(y+h)*16-6,1))
    _S=s;nx,ny=-(-s.W*16//CH),-(-s.H*16//CH)
    with Pool(int(os.environ.get('NP','2'))) as p:R_=p.map(_trozo,[(x,y) for y in range(ny) for x in range(nx)],4)
    D={(a,b):(c,d) for a,b,c,d in R_};ix=[];bl=b'';q=8+nx*ny*16
    for y in range(ny):
        for x in range(nx):
            c,d=D[x,y];ix+=[q+len(bl),len(c)];bl+=c;ix+=[q+len(bl) if d else 0,len(d)];bl+=d
    open(OUT+k+'_t.dat','wb').write(struct.pack('<II',nx,ny)+struct.pack('<%dI'%len(ix),*ix)+bl);print('trozos',len(bl)//1024,'KB',time.time()-t0)
    z=lambda a:zlib.compress(a.tobytes(),9);N=sorted(P);I={n:i for i,n in enumerate(N)};pp=np.array([(I[n],X,Y,o) for n,X,Y,o in s.props],'<i2')
    B=[z(np.stack([A_,B_],-1)),z(pp),z(s.col),z(s.t.astype(np.uint8)),z(s.reg.astype(np.uint8)),z(s.cal.astype('<u2'))];open(f'{OUT}{k}.dat','wb').write(struct.pack('<IIIIIIII',s.W,s.H,*map(len,B))+b''.join(B))
    json.dump(dict(w=s.W,h=s.H,np=len(pp),piezas=N,sitios={a:[int(c) for c in b] for a,b in s.puerta.items()},luces=[[int(a),int(b),int(c)] for a,b,c in s.luces],calles=s.J['calles'] if not s.al else []),open(f'{OUT}{k}.json','w'),ensure_ascii=False,separators=(',',':'))
    print(k,'listo',time.time()-t0)
if __name__=='__main__':
    al=int((sys.argv[1:] or ['r'])[0]=='a');s=Ciudad(al)
    if len(sys.argv)>3:
        x0,y0,x1,y1=map(int,sys.argv[2:6]);T=tex(al);s.g,_=suelo(s,T,x0,y0,x1,y1);s.o=np.zeros_like(s.g);s.pinta_casas(y0,y1,x0,x1);a=s.g.copy();w=a[...,3]==128;a[w,:3]=np.where((a[w,:1]>150),(200,240,240),np.where(a[w,:1]>80,(80,170,196),np.where(a[w,:1]>40,(48,130,176),(28,92,148))));a[a[...,3]==64,:3]=(24,10,44);pega(a,s.o,0,0);a[...,3]=255;Image.fromarray(a[...,:3]).save(sys.argv[6])
    else:guarda(s)
