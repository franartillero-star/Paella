"""Version 2: levanta las dos ciudades a partir de la planta real de Melilla. uso: ciudad.py [r|a] [x0 y0 x1 y1 salida.png]  (con recorte solo pinta un trozo)"""
import sys,os,json,struct,zlib;A=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,A)
from edificios import *
import numba as nb
from skimage.morphology import skeletonize
from mundo import regiones,altera,dentro,REG,MAR,ORI,ARE,ROC,TIE,HIE,CAR,ACE,EDI,RIO,MUE,BOS,MUR,SEN,PIS,MAT,JAR,EST,ADO,VAC,ESC,SOM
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
if __name__=='__main__':
    al=int((sys.argv[1:] or ['r'])[0]=='a');s=Ciudad(al)
    if len(sys.argv)>3:
        x0,y0,x1,y1=map(int,sys.argv[2:6]);T=tex(al);s.g,_=suelo(s,T,x0,y0,x1,y1);s.o=np.zeros_like(s.g);s.pinta_casas(y0,y1,x0,x1);a=s.g.copy();w=a[...,3]==128;a[w,:3]=np.where((a[w,:1]>150),(200,240,240),np.where(a[w,:1]>80,(80,170,196),np.where(a[w,:1]>40,(48,130,176),(28,92,148))));a[a[...,3]==64,:3]=(24,10,44);pega(a,s.o,0,0);a[...,3]=255;Image.fromarray(a[...,:3]).save(sys.argv[6])
