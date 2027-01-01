"""Version 3: la ciudad y las mazmorras en volumen.
  mapa/<id>_s.dat  suelo a 4 puntos por casilla: R clase (0 mar 1 orilla 2 rio 3 - 4 abismo 5 nada, 8+capa), G hierba alta (<128) o pintura (128 blanca 129 amarilla 130 paso) o distancia a tierra en el agua
  mapa/<id>_m.dat  trozos de 32x32 casillas: superficie 0 muros (textura plana segun la cara, capa en A) y 1 huecos (con recorte)
uso: mundo3.py r|a|mz|todo"""
import sys,os,json,struct,zlib,numpy as np
from scipy import ndimage as nd
from texturas3 import SUELOS,MUROS,hx
from pintor import ruido
A=os.path.dirname(os.path.abspath(__file__));GM=A+'/../game/mapa/';HU=json.load(open(A+'/../game/gfx3/huecos.json'));MI={n:i for i,(n,_) in enumerate(MUROS)};SU=list(SUELOS);CH=32
def hsh(x,y,k=0):return(((int(x)*73856093)^(int(y)*19349663)^(int(k)*83492791))&0x7fffffff)%1000003/1000003.
def T(c,f=1.):c=hx(c) if isinstance(c,str) else c;return tuple(int(max(0,min(255,v*f))) for v in c)
# ------------------------------------------------------------- acumulador de caras
class Trozo:
    def __init__(s):s.q=[[],[]]
class Obra:
    def __init__(s):s.t={};s.otra=0;s.ori=None;s.an=(0.,)*5 # an: solar de la casa (centro, medio largo, medio ancho), para que se agache si estorba
    def tz(s,x,z):k=(int(x)//CH,int(z)//CH) if s.ori is None else s.ori;return s.t.setdefault(k,Trozo())
    def sol_(s,m,n): # solar que le toca a una cara: el del edificio o, si va por partes, el de la parte mas cercana
        if isinstance(s.an,tuple):return s.an
        from shapely.geometry import Point
        p=Point(m[0]-n[0]*.3,m[2]-n[2]*.3);return min(s.an,key=lambda a:a[0].distance(p))[1]
    def _corta(s,P,n,w): # por donde hay que partir una cara larga: cada 14 casillas y donde cambia la parte del edificio
        C=[0.,1.]
        if s.ori is None and w>20.:k=int(w//14)+1;C+=[i/k for i in range(1,k)]
        if not isinstance(s.an,tuple) and w>1.3:
            import shapely
            k=int(w/.5)+2;u=(np.arange(k)+.5)/k;a,b=(P[0]+P[3])/2,(P[1]+P[2])/2;q=a+(b-a)*u[:,None]-n*.3;g=shapely.points(q[:,0],q[:,2]);D=np.array([shapely.distance(x[0],g) for x in s.an]).argmin(0);C+=[i/k for i in range(1,k) if D[i]!=D[i-1]]
        return sorted(set(C))
    def cara(s,P,c,m,dos=0,som=1): # cuatro puntos en orden (a b c d), color y textura
        P=np.array(P,np.float32);n=np.cross(P[1]-P[0],P[3]-P[0]);l=np.linalg.norm(n)
        if l<1e-6:n=np.cross(P[2]-P[1],P[3]-P[1]);l=np.linalg.norm(n)
        if l<1e-7:return
        if s.ori is None or not isinstance(s.an,tuple):
            w=max(np.hypot(*(P[1]-P[0])[[0,2]]),np.hypot(*(P[2]-P[3])[[0,2]]))
            if w>1.3 and not (P[2]==P[3]).all():
                C=s._corta(P,n/l,w)
                if len(C)>2:
                    f=lambda a,b,u:a+(b-a)*u
                    for u,v in zip(C,C[1:]):s._una([f(P[0],P[1],u),f(P[0],P[1],v),f(P[3],P[2],v),f(P[3],P[2],u)],c,m,dos)
                    return
        s._una(P,c,m,dos)
    def _una(s,P,c,m,dos):
        P=np.array(P,np.float32);n=np.cross(P[1]-P[0],P[3]-P[0]);l=np.linalg.norm(n)
        if l<1e-6:n=np.cross(P[2]-P[1],P[3]-P[1]);l=np.linalg.norm(n)
        if l<1e-7:return
        n=n/l;t=s.tz(*P.mean(0)[[0,2]]);a=(*c,MI[m] if isinstance(m,str) else m);A_=s.sol_(P.mean(0),n);t.q[0].append((P,n,a,A_))
        if dos:t.q[0].append((P[::-1],-n,a,A_))
    def caja(s,x0,y0,z0,x1,y1,z1,c,m='liso',arr=None,sin='',ca=None,ma=None): # caras: N S E O A(rriba) B(ajo)
        ca=ca or c;ma=ma or m
        if 'A' not in sin:s.cara([(x0,y1,z1),(x1,y1,z1),(x1,y1,z0),(x0,y1,z0)],ca,ma)
        if 'S' not in sin:s.cara([(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],c,m)
        if 'E' not in sin:s.cara([(x1,y0,z1),(x1,y0,z0),(x1,y1,z0),(x1,y1,z1)],c,m)
        if 'N' not in sin:s.cara([(x1,y0,z0),(x0,y0,z0),(x0,y1,z0),(x1,y1,z0)],c,m)
        if 'O' not in sin:s.cara([(x0,y0,z0),(x0,y0,z1),(x0,y1,z1),(x0,y1,z0)],c,m)
    def hueco(s,nom,P,luz=0,c=(255,255,255),rec=(0,0,1,1)): # P: abajo izq, abajo der, arriba der, arriba izq
        i,j=HU['c'][nom];nc,nf=HU['nc'],HU['nf'];u0,v0,u1,v1=rec;P=np.array(P,np.float32);n=np.cross(P[1]-P[0],P[3]-P[0]);n/=np.linalg.norm(n)+1e-9;e=.02;U=lambda u,v:((i+e+(1-2*e)*u)/nc,(j+.005+.99*(1-v))/nf)
        s.tz(*P.mean(0)[[0,2]]).q[1].append((P,n,(*c,int(luz)),[U(u0,v0),U(u1,v0),U(u1,v1),U(u0,v1)],s.sol_(P.mean(0),n)))
    def guarda(s,ruta,nx,ny):
        ix=[];bl=b'';o=8+nx*ny*12;tot=0
        for y in range(ny):
            for x in range(nx):
                t=s.t.get((x,y));r=b''
                if t:
                    for k in(0,1):
                        Q=t.q[k];n=len(Q);r+=struct.pack('<I',n)
                        if not n:continue
                        V=np.concatenate([q[0] for q in Q]).astype('<f4');V=np.round(V*64)/64 if k==0 else np.round(V*256)/256;N=np.repeat(np.array([q[1] for q in Q],'<f4'),4,0);N=np.round(N*127)/127;C=np.repeat(np.array([q[2] for q in Q],np.uint8),4,0);I=(np.arange(n)[:,None]*4+np.array([0,2,1,0,3,2])).astype('<i4');r+=V.astype('<f4').tobytes()+N.astype('<f4').tobytes()+C.astype('<f4').tobytes()+(np.array([q[3] for q in Q],'<f4').tobytes() if k else b'')+I.tobytes();tot+=n
                z=zlib.compress(r,9) if r else b'';ix+=[o+len(bl),len(z),len(r)];bl+=z
        open(ruta,'wb').write(struct.pack('<II',nx,ny)+struct.pack('<%dI'%len(ix),*ix)+bl);print(os.path.basename(ruta),'caras',tot,'KB',len(bl)//1024,'trozos',len(s.t))
# ------------------------------------------------------------- edificios
PA=dict(V=['e4dac4','d8c8a8','dcd0bc','ccb48c','d4b090','b8c0b8'],M=['d0a478','bc8068','a4ac88','88a0a8','d0b888','b894a0','c89c84','9cacA0'.lower()],R=['d0c4a8','c09c74','ac7458','98a498','c4a860','b8a48c','a88c94','8c9ca4'],P=['bcb09c','a87c64','c8bca4','9ca0a0','b49c7c'],I=['a8a094','8c9498','b09c84','947c70'],S=['b89c74'])
def fach(o,ori,x0,z0,lar,x1,z1): # marco de una fachada: (u, alto, fuera) -> mundo. ori 0 sur, 1 este
    return(lambda u,y,f=0.:(x0+u,y,z1+f)) if ori==0 else(lambda u,y,f=0.:(x1+f,y,z1-u))
def pon(o,F,nom,u,y,f=.03,w=1.5,h=2.5,luz=0,c=(255,255,255),rec=(0,0,1,1)):o.hueco(nom,[F(u-w/2,y,f),F(u+w/2,y,f),F(u+w/2,y+h,f),F(u-w/2,y+h,f)],luz,c,rec)
def saliente(o,F,u0,u1,y0,y1,f0,f1,c,m='liso',ca=None): # caja pegada a una fachada
    a=F(u0,y0,f0);b=F(u1,y1,f1);x=sorted((a[0],b[0]));z=sorted((a[2],b[2]));o.caja(x[0],y0,z[0],x[1],y1,z[1],c,m,ca=ca)
def balcon(o,F,u,y,w,bar,c):
    saliente(o,F,u-w/2,u+w/2,y-.12,y,0,.62,T(c,.92));B=f'bar{bar}';r=(0,0,1,.4)
    o.hueco(B,[F(u-w/2,y,.60),F(u+w/2,y,.60),F(u+w/2,y+.95,.60),F(u-w/2,y+.95,.60)],0,(255,)*3,r)
    for s_ in(-1,1):
        a,b=(F(u+s_*w/2,y,.02),F(u+s_*w/2,y,.60));a2,b2=F(u+s_*w/2,y+.95,.02),F(u+s_*w/2,y+.95,.60);o.hueco(B,[b,a,a2,b2] if s_>0 else[a,b,b2,a2],0,(255,)*3,(0,0,.42,.4))
def toldo(o,F,u0,u1,y,c,c2):
    n=max(2,int(round((u1-u0)/.3)));w=(u1-u0)/n
    for i in range(n):
        q=c if i%2==0 else c2;a,b=u0+i*w,u0+(i+1)*w;o.cara([F(a,y-.42,.95),F(b,y-.42,.95),F(b,y,.02),F(a,y,.02)],q,'tela',1);o.cara([F(a,y-.58,.95),F(b,y-.58,.95),F(b,y-.42,.95),F(a,y-.42,.95)],q,'tela',1)
def trastos(o,x0,z0,x1,z1,y,st,k): # lo que hay en las azoteas
    W,D=x1-x0,z1-z0;h=lambda i:hsh(x0*7+i,z0*5-i,k+i)
    if W<2.6 or D<2.2:return
    if h(1)<.55 and st!='I': # caseton de la escalera
        w,d=1.5,1.4;X=x0+.3 if h(2)<.5 else x1-w-.3;Z=z0+.25;c=T(('d8ccb4','c8b494','b8a890')[int(h(3)*3)]);o.caja(X,y,Z,X+w,y+1.7,Z+d,c,'revoco',ca=T('a89c8c'),ma='grava');o.caja(X-.1,y+1.7,Z-.1,X+w+.1,y+1.82,Z+d+.1,T('c8bca8'));pon(o,lambda u,v,f=0.:(X+u,v,Z+d+f),'r_pue%d'%int(h(4)*4),w/2,y-.35,.03,1.2,2.0)
    for i in range(int(1+h(5)*3)):
        r=h(10+i);X=x0+.5+h(20+i)*(W-1.4);Z=z0+.6+h(30+i)*(D-1.5)
        if r<.24:c=T(('e0dcd0','5c88a4','c8c4bc')[int(h(40+i)*3)]);o.caja(X,y+.25,Z,X+.9,y+1.1,Z+.8,c,'metal');[o.caja(X+a,y,Z+b,X+a+.1,y+.25,Z+b+.1,T('4c4850')) for a in(.05,.75) for b in(.05,.65)]
        elif r<.55:o.caja(X,y,Z,X+.85,y+.6,Z+.5,T('ccc8c0'),'metal');o.caja(X+.12,y+.1,Z+.5,X+.58,y+.5,Z+.53,T('50505c'))
        elif r<.72:o.caja(X,y,Z,X+.06,y+1.9,Z+.06,T('5c5860'));[o.caja(X-.4+j*.06,y+1.3+j*.22,Z,X+.46-j*.06,y+1.34+j*.22,Z+.04,T('6c6870')) for j in range(3)]
        elif r<.86 and W>3.4: # ropa tendida
            X=min(X,x1-3.2);n='ropa%d'%int(h(50+i)*2);[o.caja(X+a,y,Z,X+a+.07,y+1.25,Z+.07,T('78706c')) for a in(0,2.6)];q=[(X+.1,y-.28,Z+.03),(X+2.55,y-.28,Z+.03),(X+2.55,y+2.3,Z+.03),(X+.1,y+2.3,Z+.03)];o.hueco(n,q);o.hueco(n,[q[1],q[0],q[3],q[2]])
        else:o.caja(X,y+.15,Z,X+1.3,y+.3,Z+.9,T('2c3c5c'),'metal',ca=T('34507c'));o.caja(X+.1,y+.3,Z-.05,X+1.2,y+.65,Z+.2,T('d8d8d4'),'metal')
    if h(7)<.35:
        for i in range(3):X=x0+.35+i*.42;Z=z1-.75;o.caja(X,y,Z,X+.3,y+.28,Z+.3,T('b0583c'));o.caja(X-.05,y+.28,Z-.05,X+.35,y+.62,Z+.35,T(('5c8040','6c9448','4c7038')[i]),'hoja')
def tejado(o,x0,z0,x1,z1,y,c,m='teja',al=None,pa=T('d0c0a0')):
    D=z1-z0;h=al or min(1.5,D*.36);zc=(z0+z1)/2;v=.18;b=h*v/(D/2);o.cara([(x0-v,y-b,z1+v),(x1+v,y-b,z1+v),(x1+v,y+h,zc),(x0-v,y+h,zc)],c,m,1);o.cara([(x1+v,y-b,z0-v),(x0-v,y-b,z0-v),(x0-v,y+h,zc),(x1+v,y+h,zc)],c,m,1)
    o.cara([(x1,y,z1),(x1,y,z0),(x1,y+h,zc),(x1,y+h,zc)],pa,'revoco');o.cara([(x0,y,z0),(x0,y,z1),(x0,y+h,zc),(x0,y+h,zc)],pa,'revoco');o.caja(x0-v,y+h-.06,zc-.09,x1+v,y+h+.07,zc+.09,T(c,.8))
def edificio(o,x,z,w,d,st,g,libre,al=0):
    """g: casillas libres al norte; libre(u,ori): la casilla de delante de la fachada esta despejada"""
    k=int(hsh(x,z,3)*1e6);h=lambda i:hsh(x+i*3,z-i*7,k%997+i);x0,z0,x1,z1=x,z,x+w,z+d;L_=PA[st];c=T(L_[int(h(1)*len(L_))]);m='revoco';BL=T('dcd0b8')
    n=dict(S=1,V=1+(g==0 and h(2)<.4),M=(2 if g==0 or g>=4 else 1)+(g==0 and h(2)<.35),R=1+(g==0 and h(2)<.55)+(g>=5 and h(2)<.3),P=(3 if g==0 and h(2)<.6 else 2 if g==0 or g>=3 else 1),I=1)[st];H1=dict(S=1.9,V=2.5,M=2.7,R=2.5,P=2.55,I=2.9)[st]+h(4)*.25;Hf=2.55;H=H1+(n-1)*Hf
    if al:c=T((int(c[0]*.62+22),int(c[1]*.56+18),int(c[2]*.74+52)));BL=T('a498bc')
    if al and h(90)<.14 and st!='S': # ruina
        for (a,b,q) in((x0,z0,0),(x0,z1-.3,0),(x0,z0,1),(x1-.3,z0,1)):
            for i in range(w if q==0 else d):y=.5+hsh(a+i,b,q+5)*1.9;o.caja(a+(i if q==0 else 0),0,b+(0 if q==0 else i),a+(i+1 if q==0 else .3),y,b+(.3 if q==0 else i+1),T(c,.9),'ladrillo')
        return H
    if st in 'RI' and h(5)<.34 or st=='P' and h(5)<.3:m='ladrillo';c=T(('b4603c','a8543c','c07850','985040')[int(h(6)*4)]);c=T((int(c[0]*.6),int(c[1]*.7+10),int(c[2]+60))) if al else c
    if st=='S':m='sillar'
    o.caja(x0,0,z0,x1,H,z1,c,m,sin='A')
    # zocalo, impostas y cornisa en las dos fachadas que se ven
    zc=T(c,.70) if st not in 'V' else T(('7c98a8','a87850','8c9c80','98887c')[int(h(8)*4)],.62 if al else 1.)
    for ori,lar in((0,w),(1,d)):
        F=fach(o,ori,x0,z0,lar,x1,z1)
        if st!='S':saliente(o,F,0,lar,0,.55 if st!='I' else .3,0,.05,zc,'revoco' if m!='ladrillo' else 'hormi')
        if st in 'MV' or st=='P' and h(9)<.5:
            for i in range(1,n):y=H1+(i-1)*Hf;saliente(o,F,-.05,lar+.05,y-.08,y+.08,0,.10,BL)
        if st!='S':saliente(o,F,-.1,lar+.1,H-.06,H+.12,0,.17 if st=='M' else .11,BL if st in 'MV' else T(c,1.12),ca=T(BL,1.04))
        paso=dict(S=3.,V=1.9,M=1.75,R=1.95,P=1.9,I=2.1)[st];nb=max(1,int(lar/paso));a=lar/nb;pu=int(h(11+ori)*nb);tien=(st in 'PM' and h(13)<.50 or st=='R' and h(13)<.14) and ori==0;ti=int(h(14)*6);hb=h(15);ba=0 if st=='M' else(3 if hb<.4 else 1 if hb<.8 else 2);per=h(16)
        if st=='S':
            for i in range(int(lar*1.25)):u=(i+.5)*lar/max(1,int(lar*1.25));saliente(o,F,u-.24,u+.24,H+.3,H+.68,-.3,.0,T(c,1.06),'sillar') # almenas
            if nb>1:[pon(o,F,'s_saet',(i+.5)*a,-.35,.03) for i in range(nb) if libre((i+.5)*a,ori) and h(20+i)<.6]
            continue
        for f in range(n):
            y=0 if f==0 else H1+(f-1)*Hf
            for i in range(nb):
                u=(i+.5)*a;r=hsh(x*3+i,z*5+f,ori+17);lz=int(40+r*200) if hsh(x+i,z+f,ori+71)<.62 else 0
                if f==0:
                    if not libre(u,ori):continue
                    if st=='I':
                        if i==pu or r<.34:pon(o,F,'gar%d'%int(r*8%3),u,0,w=min(a-.1,2.),luz=0)
                        else:pon(o,F,'i_alta',u,.25,luz=lz)
                    elif tien:pon(o,F,(f't_pue{ti}' if i==pu else f't_esc{(ti+(i>nb//2 and h(18)<.5))%6}'),u,0,w=min(1.72,a),luz=230)
                    elif i==pu and(ori==0 or d>3):pon(o,F,{'V':'v_pue%d'%int(h(21)*3),'M':'m_pue','R':'r_pue%d'%int(h(21)*4),'P':'p_por'}[st],u,0,luz=lz)
                    elif st=='R' and r<.16:pon(o,F,'gar%d'%int(h(22)*3),u,0,w=min(a-.1,1.9))
                    elif r>.95:pon(o,F,('azul','cartel0','cartel1','cartel2')[int(r*999)%4],u,-.25,w=1.35,h=2.3)
                    elif r<.9:pon(o,F,{'V':'v_ven%d'%int(h(23)*4),'M':'m_ven%d'%int(h(23)*2),'R':'r_ven%d'%(3+int(h(23)*2) if h(24)<.7 else int(r*9%3)),'P':'r_ven%d'%int(r*9%5)}[st],u,0 if st!='M' else .05,luz=lz)
                else:
                    if st=='V':pon(o,F,'v_ven%d'%(1+2*int(h(23)*2)),u,y-.1,luz=lz)
                    elif st=='M':
                        if (i+f)%2==0 or h(25)<.4:pon(o,F,'m_bal%d'%int(h(26)*4),u,y+.06,luz=lz);balcon(o,F,u,y+.08,min(1.5,a-.1),0,BL)
                        else:pon(o,F,'m_ven%d'%int(h(23)*2),u,y,luz=lz)
                    elif st=='R':pon(o,F,'r_ven%d'%int((r*7+per*3)%3),u,y-.05,luz=lz)
                    else:
                        if r<.66:pon(o,F,'p_ter%d'%int((r*9+per*3)%3),u,y+.06,luz=lz);balcon(o,F,u,y+.08,min(1.75,a-.06),ba,T(c,1.1))
                        else:pon(o,F,'r_ven%d'%int((r*7)%3),u,y-.05,luz=lz)
                    if r>.86 and st in 'RP':saliente(o,F,u+.55,u+1.0,y+.2,y+.55,0,.3,T('c8c4bc'),'metal')
        if tien and libre(.5,ori) and h(27)<.75:t1,t2=[('b04034','e0d4bc'),('34705c','e4dcc8'),('c89038','e8dcc0'),('3c688c','e4e0d4'),('7c5078','e0d4c8'),('a85838','dccfb4')][ti];toldo(o,F,.1,lar-.1,2.02,T(t1,.7 if al else 1.),T(t2,.7 if al else 1.))
    # cubierta
    if st in 'R' and h(30)<.30 and d<=5:tejado(o,x0,z0,x1,z1,H,T('b4643c') if not al else T('6c4478'),pa=c);return H+1.
    if st=='I' and h(30)<.55:tejado(o,x0,z0,x1,z1,H,T('989ca0') if h(31)<.6 else T('a87458'),'chapa',.7,c);return H+.5
    if st=='V' and h(30)<.25 and d<=5:tejado(o,x0,z0,x1,z1,H,T('bc7048') if not al else T('6c4478'),pa=c);return H+1.
    pr=.45 if st!='S' else .3;gp=.16;pc=T(c,1.06);cp=T(BL,.98) if st!='S' else T(c,1.15);teh=['a8866c','a0968a','b29c82','948f8c','ac8062','9a8c7e'][int(h(33)*5.99)];rf,rm={'M':(teh,'azotea'),'V':('b8ac98','azotea'),'R':(teh,'azotea') if h(32)<.5 else('a8a49c','grava'),'P':('a8a49c','grava'),'I':('9c9890','grava'),'S':('b09870','sillar')}[st];rc=T(rf);rc=T((int(rc[0]*.6+14),int(rc[1]*.55+14),int(rc[2]*.72+46))) if al else rc
    o.cara([(x0,H+.02,z1),(x1,H+.02,z1),(x1,H+.02,z0),(x0,H+.02,z0)],rc,rm);Y=H+pr
    o.caja(x0,H,z1-gp,x1,Y,z1,pc,m,ca=cp,ma='liso');o.caja(x1-gp,H,z0,x1,Y,z1-gp,pc,m,sin='S',ca=cp,ma='liso');o.caja(x0,H,z0,x1-gp,Y,z0+gp,pc,m,ca=cp,ma='liso');o.caja(x0,H,z0+gp,x0+gp,Y,z1-gp,pc,m,sin='NS',ca=cp,ma='liso')
    if st!='S':trastos(o,x0+gp,z0+gp,x1-gp,z1-gp,H+.02,st,k%1000)
    return H
# ------------------------------------------------------------- suelo de la ciudad
def suelo_ciudad(s):
    from mapa import MAR,ORI,ARE,ROC,TIE,HIE,CAR,ACE,EDI,RIO,MUE,BOS,MUR,SEN,PIS,MAT,JAR,EST
    from skimage.morphology import skeletonize
    import terreno as tr;ADO,VAC,ESC,SOM=tr.ADO,tr.VAC,tr.ESC,tr.SOM;Q=4;t=s.t.copy();H,W=t.shape;rg=s.reg;t[t==EDI]=ACE;t[(s.t==EDI)&(rg==1)]=ADO;t[t==MUR]=ACE;k=np.ones((Q,Q),np.uint8);f=lambda a:np.kron(a,k)
    nz=lambda k_,sd,o=3:np.tile(ruido(512,k_,sd,o),(H*Q//512+1,W*Q//512+1))[:H*Q,:W*Q].astype(np.float32)
    wob=nz(5,99,3)-.5;NAT=(ARE,TIE,SEN,MAT,HIE,JAR,BOS,ESC);AG=(MAR,ORI,RIO,SOM);best=np.full((H*Q,W*Q),-9.,np.float32);cl=np.zeros((H*Q,W*Q),np.uint8)
    for i,c in enumerate(np.unique(t)):
        g=nd.gaussian_filter(f((t==c).astype(np.float32)),1.5 if c in NAT or c in AG else 2.2,truncate=2.5)
        if c in NAT:g=g+wob*.55*((g>.02)&(g<.98))*(1 if i%2 else -.8)
        if c in(ROC,VAC):g=g+wob*.4*((g>.02)&(g<.98))
        if c==CAR:g=g*1.04
        q=g>best;best[q]=g[q];cl[q]=c
    LY={ARE:'arena',ROC:'roca',TIE:'tierra',HIE:'hierba',CAR:'asfalto',ACE:'losa',MUE:'hormigon',BOS:'bosque',SEN:'tierra',PIS:'pista',MAT:'seco',JAR:'jardin',EST:'adoquin',ADO:'adoquin',ESC:'escombro'};R_=np.zeros_like(cl);
    for c,n in LY.items():R_[cl==c]=8+SU.index(n)
    R_[cl==MAR]=0;R_[(cl==ORI)|(cl==SOM)]=1;R_[cl==RIO]=2;R_[cl==VAC]=4
    rg4=f(rg);ac=cl==ACE;big=nd.uniform_filter(f((t==ACE).astype(np.float32)),25)>.62;R_[ac&big&np.isin(rg4,(2,3,5))]=8+SU.index('plaza');cerca=nd.maximum_filter(f((t==ARE).astype(np.uint8)),(1,29))>0;R_[ac&(rg4==5)&cerca]=8+SU.index('paseo')
    # manchas: tierra y maleza que se comen el asfalto y las aceras, claros en los prados
    a,b=nz(11,31,4),nz(26,32,3);edif=f((s.oc>0).astype(np.uint8))>0;junto=nd.binary_dilation(edif,np.ones((3,3)),iterations=3)&~edif
    dens=np.where(np.isin(rg4,(2,3,5)),.06,np.where(rg4==1,.05,0.))+(-.12 if s.al else 0);duro=np.isin(cl,(CAR,ACE,ADO,MUE,EST))
    R_[duro&(a>.735+dens-(junto*.13)+(cl==CAR)*.02-(b-.5)*.10)]=8+SU.index('maleza');R_[duro&(a<.215-dens*.8+(b-.5)*.08)&(cl!=ADO)]=8+SU.index('tierra')
    R_[np.isin(cl,(HIE,BOS))&(a>.70)]=8+SU.index('tierra');R_[np.isin(cl,(HIE,))&(a<.25)]=8+SU.index('seco');R_[(cl==TIE)&(b>.50)&(a>.42)]=8+SU.index('seco');R_[(cl==TIE)&(a<.24)]=8+SU.index('maleza');R_[(cl==MAT)&(a<.26)]=8+SU.index('tierra')
    # hierba alta 0..127
    L_=lambda n:R_==8+SU.index(n);v=nz(9,41,3);v2=nz(30,42,3);G=np.zeros(cl.shape,np.float32);G[L_('hierba')]=(np.clip((v2-.40)*3.4,0,1)*.9+.12)[L_('hierba')];G[L_('seco')]=(np.clip((v2-.30)*3,0,1)*.9+.25)[L_('seco')];G[L_('jardin')]=.16;G[L_('bosque')]=(np.clip((v-.45)*3,0,1)*.6+.05)[L_('bosque')];G[L_('maleza')]=(np.clip((v-.42)*4,0,1)*.9)[L_('maleza')];G[L_('tierra')]=(np.clip((v-.66)*5,0,1)*.7)[L_('tierra')];G[L_('escombro')]=(np.clip((v-.62)*5,0,1)*.6)[L_('escombro')];G[L_('arena')]=(np.clip((v2-.72)*6,0,1)*.5)[L_('arena')]
    G=np.clip(G*127,0,127).astype(np.uint8);G[edif]=0
    # pintura de la calzada
    car=cl==CAR;sk=skeletonize(car);dt=nd.distance_transform_edt(car);cr=nd.convolve(sk.astype(np.uint8),np.ones((3,3),np.uint8))>3;ax=sk&(dt>4.3)&(dt<12)&~nd.binary_dilation(cr&sk,np.ones((3,3)),iterations=5);Y,X=np.mgrid[:H*Q,:W*Q];hz=nd.uniform_filter(sk.astype(np.float32),(1,9))>nd.uniform_filter(sk.astype(np.float32),(9,1));u=np.where(hz,X,Y);m=ax&((u//5)%2==0)&(wob<.16);G[m]=128
    am=car&(np.abs(dt-2.)<.5)&(nz(60,77,2)>.62)&np.isin(rg4,(2,3,6,5,4))&~nd.binary_dilation(cr&sk,np.ones((3,3)),iterations=7);G[am]=129
    ct=t==CAR
    for y in range(4,H-6):
        for x in range(4,W-6):
            if not ct[y,x]:continue
            for ej in(0,1):
                if (x if ej==0 else y)%17!=5:continue
                if ej==0:
                    if ct[y-1,x]:continue
                    n=0
                    while y+n<H-1 and ct[y+n,x]:n+=1
                    if 2<=n<=5 and ct[y:y+n,x-3:x+5].all() and not ct[y-1,x-2:x+4].any() and not ct[y+n,x-2:x+4].any():
                        for q in range(1,n*Q-1,4):G[y*Q+q:y*Q+q+2,x*Q:x*Q+6]=130
                else:
                    if ct[y,x-1]:continue
                    n=0
                    while x+n<W-1 and ct[y,x+n]:n+=1
                    if 2<=n<=5 and ct[y-3:y+5,x:x+n].all() and not ct[y-2:y+4,x-1].any() and not ct[y-2:y+4,x+n].any():
                        for q in range(1,n*Q-1,4):G[y*Q:y*Q+6,x*Q+q:x*Q+q+2]=130
    ag=R_<4;d=nd.distance_transform_edt(ag)/Q;G[ag]=np.clip(d[ag]*16,0,255).astype(np.uint8);G[~ag&(G>=128)&(R_!=8+SU.index('asfalto'))]=0
    return R_,G
def guarda_suelo(n,R_,G,capas): # por trozos de 32 casillas
    H,W=R_.shape;N=CH*4;nx,ny=-(-W//N),-(-H//N);A_=np.zeros((ny*N,nx*N,2),np.uint8);A_[...,0]=5;A_[:H,:W,0]=R_;A_[:H,:W,1]=G;ix=[];bl=b''
    for y in range(ny):
        for x in range(nx):z=zlib.compress(A_[y*N:(y+1)*N,x*N:(x+1)*N].tobytes(),9);ix+=[len(bl),len(z)];bl+=z
    j=json.dumps(capas).encode();open(GM+n+'_s.dat','wb').write(struct.pack('<IIII',W,H,len(j),nx)+j+struct.pack('<%dI'%len(ix),*ix)+bl);print(n,'suelo KB',len(bl)//1024)
def ciudad(k):
    import ciudad as cd;s=cd.Ciudad(k=='a');cd.amuebla(s);R_,G=suelo_ciudad(s);guarda_suelo(k,R_,G,SU[:16]);o=Obra();mat={(x,y) for x,y,*_ in s.mon}
    lib=~((s.oc>0)|np.isin(s.t,(0,)))
    Hs=np.zeros((s.H,s.W),np.uint8)
    for x,y,w,h,st,sb in s.ed:
        g=0
        while g<6 and (s.oc[y-1-g,x:x+w]==0).all():g+=1
        L_=lambda u,ori,x=x,y=y,w=w,h=h:lib[y+h,min(x+w-1,int(x+u))] if ori==0 else lib[max(y,min(y+h-1,int(y+h-u))),x+w]
        Hs[y:y+h,x:x+w]=min(255,int(edificio(o,x,y,w,h,st,g,L_,s.al)*16))
    o.guarda(GM+k+'_m.dat',-(-s.W//CH),-(-s.H//CH));return o
# ------------------------------------------------------------- mazmorras e interiores
TM=dict(aljibe=('aljibe','sillar','84a49c','b8ccc0',('d_arco','d_tub')),raices=('raices','roca','8c6c4c','b49468',('d_rai','d_rai')),cueva=('cueva','roca','8c6a58','b89878',()),barco=('barco','madera','a87850','d0a070',('d_ojo','d_est')),fuerte=('fuerte','sillar','b08c78','d4b49c',('d_est','s_saet')),inundada=('inundada','azulejo','74acbc','b0d4d8',('d_ojo','azul')),espejo=('espejo','liso','7c5490','c8a050',('d_esp','d_esp')),sello=('sello','sillar','6c58a0','9c88cc',('d_runa','d_runa')),arena=('albero','madera','b04840','e8dcc0',('cartel0','cartel2')),faro=('faro','revoco','d8ccb8','c05048',('d_ojo','d_ojo')),
 bar=('h_bar','revoco','dcb078','a86c40',('cartel0','d_cua0')),archivo=('tarima','revoco','c4b498','8c5c3c',('d_ven','d_cua1')),yamina=('h_yamina','revoco','dca078','b87038',('d_ven','d_cua0')),mercado=('gres','azulejo','c8d8c8','8ca894',('cartel1','cartel2')),casa_abuela=('h_abuela','revoco','d8a0a8','a06c80',('d_ven','d_cua1')),pena=('tarimaz','madera','7ca4bc','d0dce0',('d_ojo','d_cua0')),hospital=('clinica','revoco','d0dcd8','90bcb0',('d_ven','cartel1')),taller=('tarimos','madera','ac7c50','7c4c34',('d_cua1','d_cua0')),
 cafe=('h_cafe','revoco','dccca8','44586c',('d_ven','d_cua0')),churros=('gres','azulejo','ecd8a4','d07040',('cartel0','cartel2')),ultra=('h_abuela','revoco','ccd0ac','5c7c50',('cartel1','cartel0')),teteria=('h_tet','revoco','c89c68','2c686c',('d_arco','d_cua1')),barbero=('h_barb','revoco','d8d8dc','a04850',('d_ven','cartel2')),discos=('tarimos','madera','8c6ca4','503878',('cartel2','cartel0')),
 libros=('tarima','madera','b08c5c','6c4830',('d_ven','d_cua0')),telas=('h_yamina','revoco','dcbcac','94485c',('d_cua1','d_ven')),portal=('h_portal','revoco','d4ccbc','647464',('d_ven','d_est')),portal_real=('h_bar','azulejo','c4d0d0','b4684c',('d_ven','d_ven')),motos=('gres','revoco','a8acb0','c05c38',('cartel0','cartel1')),chiringo=('tarimaz','madera','8cc0d0','e8ecec',('d_ojo','cartel2')))
from salas import SU2
def mazmorra(k):
    b=open(GM+k+'.dat','rb').read();h=struct.unpack('<8I',b[:32]);p=32;B=[]
    for q in h[2:]:B.append(zlib.decompress(b[p:p+q]) if q else b'');p+=q
    W,H=h[:2];j=json.load(open(GM+k+'.json'));te=np.frombuffer(B[3],np.uint8).reshape(H,W);col=np.frombuffer(B[2],np.uint8).reshape(H,W);o=Obra();capas=[];te_de={}
    for n,s in j['salas'].items():te_de[int(s['x'])//20,int(s['y'])//12]=TM[n if k=='casas' else j['tema']]
    TS=lambda x,y:te_de.get((min(x,W-1)//20,min(y//12,(H-1)//12)),next(iter(te_de.values())));R_=np.full((H,W),5,np.uint8)
    for y in range(H):
        for x in range(W):
            if te[y,x]==8:continue
            l=TS(x,y)[0]
            if te[y,x]==20:l=SU2[next(n for n,s in j['salas'].items() if int(s['x'])==x//20*20 and int(s['y'])==y//12*12)]
            if l not in capas:capas.append(l)
            R_[y,x]={9:2,19:4}.get(te[y,x],8+capas.index(l))
    f=lambda a:np.kron(a,np.ones((4,4),np.uint8));R4=f(R_);ag=R4<4;G=np.zeros_like(R4);d=nd.distance_transform_edt(ag)/4;G[ag]=np.clip(d[ag]*16,0,255).astype(np.uint8);guarda_suelo(k,R4,G,capas)
    mu=te==8;su=~mu
    def hay(x,y,dx,dy):return 0<=x+dx<W and 0<=y+dy<H and su[y+dy,x+dx]
    tipo=np.zeros((H,W),np.uint8) # 1 bajo (tapa lo de detras), 2 alto
    for y in range(H):
        for x in range(W):
            if not mu[y,x] or not any(hay(x,y,a,b) for a in(-1,0,1) for b in(-1,0,1)):continue
            tipo[y,x]=1 if any(hay(x,y,-a,-b) for a in(0,1,2) for b in(0,1,2) if a+b and a+b<4) else 2
    ALT={1:.55,2:2.7};hec=np.zeros((H,W),bool)
    for y in range(H):
        for x in range(W):
            if not tipo[y,x] or hec[y,x]:continue
            t_=TS(x,y);w=1
            while x+w<W and tipo[y,x+w]==tipo[y,x] and not hec[y,x+w] and TS(x+w,y)==t_:w+=1
            q=1
            while y+q<H and w==1 and tipo[y+q,x]==tipo[y,x] and not hec[y+q,x] and TS(x,y+q)==t_:q+=1
            hec[y:y+q,x:x+w]=True;a=ALT[tipo[y,x]];c=T(t_[2]);ca=T(t_[3]);o.caja(x,-.6,y,x+w,a,y+q,c,t_[1],ca=ca,ma='liso' if t_[1]!='roca' else 'roca')
            if tipo[y,x]==2 and t_[1]!='roca': # rodapie y moldura
                for z0,z1,cc,gr in((0,.35,T(c,.62),.05),(a-.3,a-.12,T(ca,.95),.06)):
                    if w>1 or hay(x,y+q-1,0,1):o.caja(x,z0,y+q,x+w,z1,y+q+gr,cc)
                    if hay(x+w-1,y,1,0):o.caja(x+w,z0,y,x+w+gr,z1,y+q,cc)
    # adornos en las paredes altas
    for y in range(H):
        for x in range(W):
            if tipo[y,x]!=2:continue
            D=TS(x,y)[4];r=hsh(x,y,61)
            if not D:continue
            n=D[int(r*97)%len(D)];pa=3 if k=='casas' else 4;L_=[(l[0]//16,l[1]//16) for l in j['luces']]
            if any(abs(x-a)+abs(y-b_)<2 for a,b_ in L_):continue
            if hay(x,y,0,1) and hay(x+1,y,0,1) and x%pa==1 and tipo[y,min(W-1,x+1)]==2 and r<.85:o.hueco(n,[(x+.25,.12,y+1.04),(x+1.75,.12,y+1.04),(x+1.75,2.62,y+1.04),(x+.25,2.62,y+1.04)],120)
            if hay(x,y,1,0) and hay(x,y+1,1,0) and y%pa==1 and tipo[min(H-1,y+1),x]==2 and r<.85:o.hueco(n,[(x+1.04,.12,y+1.75),(x+1.04,.12,y+.25),(x+1.04,2.62,y+.25),(x+1.04,2.62,y+1.75)],120)
    o.guarda(GM+k+'_m.dat',-(-W//CH),-(-H//CH))
if __name__=='__main__':
    q=sys.argv[1] if len(sys.argv)>1 else 'todo'
    if q in('mz','todo'):[mazmorra(k) for k in('d1','d2','d3','d4','d5','d6','d7','d8','s1','s2','s3','s4','des','casas')]
    for k in('r','a'):
        if q in(k,'todo'):ciudad(k)
