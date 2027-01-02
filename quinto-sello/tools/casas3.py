"""Version 3.1: casas levantadas sobre su solar real, con fachada en cada cara que da a la calle."""
import numpy as np,shapely
from shapely.geometry import Polygon,Point,LineString;from shapely.geometry.polygon import orient
from mundo3 import T,hsh,hx
RN_=['mar','vieja','centro','parque','puerto','paseo','real','rastro','fuertes','acantilados','rio','cabrerizas']
class Marco:
    """ejes de una fachada: u a la derecha de quien la mira, y arriba, f hacia fuera"""
    def __init__(s,o,x,z,n,base=0.):
        l=np.hypot(*n) or 1;s.o=o;s.x=x;s.z=z;s.nx,s.nz=n[0]/l,n[1]/l;s.b=base
    def __call__(s,u,y,f=0.):return(s.x+u*s.nz+f*s.nx,s.b+y,s.z-u*s.nx+f*s.nz)
    def sub(s,u,y=0.,f=0.,g=0.): # otro marco girado g grados respecto de este
        a=np.radians(g);p=s(u,0,f);n=(s.nx*np.cos(a)+s.nz*np.sin(a),s.nz*np.cos(a)-s.nx*np.sin(a));return Marco(s.o,p[0],p[2],n,s.b+y)
    def cara(s,P,c,m='liso',dos=0):s.o.cara([s(*p) for p in P],T(c),m,dos)
    def caja(s,u0,y0,f0,u1,y1,f1,c,m='liso',sin='B',ca=None,ma=None): # S frente, N detras, O izquierda, E derecha, A arriba
        c=T(c);ca=T(ca) if ca is not None else c;ma=ma or m;k=s.o.cara;P=s
        if 'A' not in sin:k([P(u0,y1,f1),P(u1,y1,f1),P(u1,y1,f0),P(u0,y1,f0)],ca,ma)
        if 'S' not in sin:k([P(u0,y0,f1),P(u1,y0,f1),P(u1,y1,f1),P(u0,y1,f1)],c,m)
        if 'E' not in sin:k([P(u1,y0,f1),P(u1,y0,f0),P(u1,y1,f0),P(u1,y1,f1)],c,m)
        if 'N' not in sin:k([P(u1,y0,f0),P(u0,y0,f0),P(u0,y1,f0),P(u1,y1,f0)],c,m)
        if 'O' not in sin:k([P(u0,y0,f0),P(u0,y0,f1),P(u0,y1,f1),P(u0,y1,f0)],c,m)
    def h(s,nom,u,y,w=1.5,h=2.5,f=.03,luz=0,c=(255,255,255),rec=(0,0,1,1)):s.o.hueco(nom,[s(u-w/2,y,f),s(u+w/2,y,f),s(u+w/2,y+h,f),s(u-w/2,y+h,f)],luz,c,rec)
    def cil(s,u,f,r,y0,y1,c,m='liso',n=10,r1=None,ca=None,tapa=1): # cilindro o tronco de cono
        r1=r if r1 is None else r1;A=[(np.sin(2*np.pi*i/n),np.cos(2*np.pi*i/n)) for i in range(n)];c=T(c)
        for i in range(n):a,b=A[i],A[(i+1)%n];s.o.cara([s(u+a[0]*r,y0,f+a[1]*r),s(u+b[0]*r,y0,f+b[1]*r),s(u+b[0]*r1,y1,f+b[1]*r1),s(u+a[0]*r1,y1,f+a[1]*r1)],c,m)
        if tapa and r1>.05:
            q=T(ca) if ca is not None else c
            for i in range(1,n-1,2):s.o.cara([s(u+A[j%n][0]*r1,y1,f+A[j%n][1]*r1) for j in(0,i,i+1,min(i+2,n))],q,m)
    def cupula(s,u,f,r,y,c,h=1.,n=10,k=4,m='liso'):
        for i in range(k):a,b=i/k*np.pi/2,(i+1)/k*np.pi/2;s.cil(u,f,r*np.cos(a),y+r*h*np.sin(a),y+r*h*np.sin(b),c,m,n,r*np.cos(b) if i<k-1 else .03,tapa=0)
# ------------------------------------------------------------- colores: los del centro son limpios y con molduras blancas
PA=dict(M=['f0e0b8','ecd098','e8c088','d89878','e8b4a8','c4d4c0','b8ccd8','f0e8d8','e0a888','d8c8a0','c8d8dc','f0d8b0','cc8468','e4d4bc'],V=['f4ecdc','f0e4cc','ecdcb8','e8d0a0','f4f0e8','dcc8a0','e4d8c8'],R=['f4f0e4','f0dca8','e8c890','c8dce4','d4e0c8','f0d0b8','e4b898','ecE4d0'.lower(),'b8d0d8','e0c8a8','f4e8c8'],P=['ece0c8','dcc8a8','e4d4c0','c88c68','d8c0a0','f0e8dc','c8b8a4','b87858','e0d8d0'],I=['dcd8d0','c8ccd0','d4c8b0','bcc4c8','e4e0d8'],C=['f4f4f0','e8ecf0','f0e8d8','c8dce8','e8d4b4','d8b898','b8a898','f0f0e8'],S=['d0b080','c8a874','d8bc90'])
BL='f6f0e2'
def pal(st,k,al):
    c=hx(PA[st][int(k*len(PA[st]))%len(PA[st])]);return c if not al else(int(c[0]*.58+14),int(c[1]*.50+10),int(c[2]*.70+54))
def solar(g): # centro, medio largo (vector) y medio ancho del rectangulo que la encierra
    R=g.minimum_rotated_rectangle
    if R.geom_type!='Polygon':return(0.,)*5
    c=np.array(R.exterior.coords);a,b=c[1]-c[0],c[2]-c[1];o=(c[0]+c[2])/2
    if np.hypot(*a)<np.hypot(*b):a,b=b,a
    return(float(o[0]),float(o[1]),float(a[0]/2),float(a[1]/2),float(np.hypot(*b)/2))
def partes(g,rui=0.,d=0): # un edificio en L, en C o muy largo se agacha por partes: trozos casi rectangulares, cada uno con su solar
    from shapely.geometry import box
    from shapely import affinity
    R=g.minimum_rotated_rectangle
    if R.geom_type!='Polygon' or R.area<1e-6:return[(g,(*solar(g),rui))]
    q=solar(g);l=2*np.hypot(q[2],q[3])
    if d>5 or g.area<9. or(g.area/R.area>.84 and l<19.):return[(g,(*q,rui))]
    an=np.degrees(np.arctan2(q[3],q[2]));t=affinity.rotate(g,-an,origin=(q[0],q[1]));x0,y0,x1,y1=t.bounds;b=None
    def tr(p):return[a for a in getattr(p,'geoms',[p]) if a.geom_type=='Polygon' and a.area>.05]
    def fa(L):return sum(a.area for a in L)/max(1e-6,sum(a.minimum_rotated_rectangle.area for a in L))
    for e in(0,1):
        a,z=(x0,x1) if e==0 else(y0,y1)
        if z-a<5.:continue
        for f in(.5,.2,.3,.4,.6,.7,.8):
            c=a+(z-a)*f;A=tr(t.intersection(box(x0-1,y0-1,c,y1+1) if e==0 else box(x0-1,y0-1,x1+1,c)));B=tr(t.intersection(box(c,y0-1,x1+1,y1+1) if e==0 else box(x0-1,c,x1+1,y1+1)))
            if not A or not B:continue
            v=fa(A+B)+(.10 if f==.5 else 0)-(.3 if e==1 and l>19. and g.area/R.area>.84 else 0)
            if b is None or v>b[0]:b=(v,A+B)
    if b is None:return[(g,(*q,rui))]
    r=[]
    for p in b[1]:r+=partes(affinity.rotate(p,an,origin=(q[0],q[1])),rui,d+1)
    return r
def pan(g):q=partes(g);return q if len(q)>1 else q[0][1]
def crz(a,b):return a[0]*b[1]-a[1]*b[0]
def aristas(g):
    """caras de un solar: (origen, normal hacia fuera, largo), con las casi rectas unidas"""
    o=[];g=orient(g,1.)
    for R in(g.exterior,*g.interiors):
        P=np.array(R.coords)[:-1];n=len(P)
        if n<3:continue
        K=[i for i in range(n) if abs(crz(P[i]-P[i-1],P[(i+1)%n]-P[i]))>.06*np.hypot(*(P[i]-P[i-1]))*np.hypot(*(P[(i+1)%n]-P[i]))] or list(range(n));P=P[K]
        if len(P)<3:continue
        for i in range(len(P)):
            p,q=P[i],P[(i+1)%len(P)];d=q-p;L=np.hypot(*d)
            if L<.12:continue
            d/=L;o.append((q,(d[1],-d[0]),L))
    return o
def tapas(o,g,y,c,m): # cubierta de un poligono cualquiera
    c=T(c)
    if not isinstance(o.an,tuple): # por partes: cada trozo de cubierta se agacha con la suya
        A=o.an
        for p,an in A:
            o.an=an;q=p.intersection(g)
            for e in getattr(q,'geoms',[q]):
                if e.geom_type=='Polygon' and e.area>.01:tapas(o,e,y,c,m)
        o.an=A;return
    b=g.bounds
    if o.ori is None and max(b[2]-b[0],b[3]-b[1])>15.: # por trozos, para que cada uno se cargue donde toca
        from shapely.geometry import box
        for v in range(int(b[1])//32,int(b[3])//32+1):
            for u in range(int(b[0])//32,int(b[2])//32+1):
                q=g.intersection(box(u*32,v*32,u*32+32,v*32+32))
                for p in getattr(q,'geoms',[q]):
                    if p.geom_type=='Polygon' and p.area>.01:_tapa(o,p,y,c,m)
        return
    _tapa(o,g,y,c,m)
def _tapa(o,g,y,c,m):
    for t in shapely.constrained_delaunay_triangles(g).geoms:
        a,b,d=[(p[0],y,p[1]) for p in t.exterior.coords[:3]]
        if (b[0]-a[0])*(d[2]-a[2])-(b[2]-a[2])*(d[0]-a[0])>0:b,d=d,b
        o.cara([a,b,d,d],c,m)
def niveles(b,z,x,y):
    f=int(b['f'] or 0);r=hsh(x*3,y*3,11)
    if b['k']=='S':return 1
    if f:return max(2 if z in(2,3) else 1,min(6,f+(1 if z==2 and f<4 and b['n'] else 0)))
    return {1:1+(r<.62)+(r<.18),2:3+(r<.6)+(r<.15),3:4+(r<.5),4:2+(r<.4),5:4+(r<.55)+(r<.2),6:2+(r<.30),7:2+(r<.42),8:2+(r<.3),9:1+(r<.4),10:3+(r<.6)+(r<.2),11:1+(r<.65)+(r<.15)}.get(z,2)
def estilo(b,z,x,y):
    if b['k']=='S':return 'S'
    r=hsh(x*5,y*7,13);return {1:'V',2:'M' if r<.86 else 'P',3:'M' if r<.35 else 'P',4:'I' if r<.55 else 'P',5:'P' if r<.85 else 'M',6:'R' if r<.84 else 'P',7:'R' if r<.45 else('M' if r<.7 else 'P'),8:'R' if r<.5 else 'P',9:'R',10:'P' if r<.66 else('M' if r<.8 else 'R'),11:'C' if r<.7 else 'R'}[z]
ALT=dict(S=(5.2,2.6),V=(2.8,2.45),M=(3.15,2.65),R=(2.75,2.5),P=(2.95,2.45),I=(3.4,2.7),C=(2.6,2.45))
def alto(b,z):
    p=b['g'].representative_point();x,y=p.x,p.y;st=estilo(b,z,x,y);n=niveles(b,z,x,y);h1,hf=ALT[st]
    if st=='S':return st,1,5.2+1.6*hsh(x,y,3) if b['g'].area>12 else 4.2
    if st=='I' and b['g'].area>90:n=1;h1=4.6
    return st,n,h1+.35*hsh(x,y,4)+(n-1)*hf
LA_=['m_bal0','m_bal1','m_bal2','m_bal3','m_bal4','m_bal5']
def balcon(F,u,y,w,bar,c,v=.62):
    F.caja(u-w/2,y-.14,0,u+w/2,y,v,c,sin='BN');B=f'bar{bar}';r=(0,0,min(1,w/1.5),.4);o=F.o;z=v-.02
    o.hueco(B,[F(u-w/2,y,z),F(u+w/2,y,z),F(u+w/2,y+.95,z),F(u-w/2,y+.95,z)],0,(255,)*3,r)
    for s_ in(-1,1):a,b,c_,d=F(u+s_*w/2,y,.02),F(u+s_*w/2,y,z),F(u+s_*w/2,y+.95,z),F(u+s_*w/2,y+.95,.02);o.hueco(B,[b,a,d,c_] if s_>0 else[a,b,c_,d],0,(255,)*3,(0,0,.42,.4))
def toldo(F,u0,u1,y,c,c2):
    n=max(2,int(round((u1-u0)/.42)));w=(u1-u0)/n
    for i in range(n):q=c if i%2==0 else c2;a,b=u0+i*w,u0+(i+1)*w;F.cara([(a,y-.45,1.05),(b,y-.45,1.05),(b,y,.02),(a,y,.02)],q,'tela',1);F.cara([(a,y-.62,1.05),(b,y-.62,1.05),(b,y-.45,1.05),(a,y-.45,1.05)],q,'tela',1)
def mirador(F,u,w,y0,y1,hf,c,bl,lz): # cuerpo acristalado que vuela sobre la calle
    v=.62;F.caja(u-w/2,y0-.28,0,u+w/2,y0,v,bl,sin='N');n=max(1,int(round((y1-y0)/hf)))
    for i in range(n):
        y=y0+i*hf;F.caja(u-w/2,y,0,u+w/2,y+hf,v,c,sin='NBA')
        k=max(1,int(round(w/1.5)))
        for j in range(k):F.h('mir',u-w/2+(j+.5)*w/k,y,w/k,hf-.06,v+.02,lz)
        for s_ in(-1,1):G=F.sub(u+s_*w/2,y,v/2,90*s_);G.h('mir',0,0,v,hf-.06,.02,lz,rec=(0,0,.5,1))
    F.caja(u-w/2-.08,y1,0,u+w/2+.08,y1+.16,v+.10,bl,sin='N')
TOL=[('b04034','f0e8d4'),('2c7860','f0ecdc'),('d8a030','f4ecd0'),('3470a0','f0f0e8'),('845484','f0e4d8'),('c05c34','f0e4cc')]
def trastos(o,g,H,ca,hh,c,m,bl,st='M',mg=.75): # lo que hay en las azoteas; en las grandes, mucho mas
    ar=g.area
    gi=g.buffer(-mg,join_style=2)
    if gi.is_empty or gi.area<2.5:return
    e=max(ca,key=lambda a:a[2]);base=e[1];X0,Y0,X1,Y1=gi.bounds;hechos=[]
    def sitio(k,w,d):
        for t in range(9):
            X=X0+hh(60+k*9+t)*(X1-X0);Z=Y0+hh(90+k*7+t*3)*(Y1-Y0);q=Point(X,Z).buffer(max(w,d)*.62,quad_segs=1)
            if gi.contains(q) and not any(q.intersects(r) for r in hechos):hechos.append(q);return Marco(o,X,Z,base,H+.02)
    def d1(t,k):
        if t==0:
            F=sitio(k,1.7,1.6)
            if F:F.caja(-.85,0,-.8,.85,2.1,.8,T(c,1.03),m,ca=bl);F.h('r_pue%d'%int(hh(k)*4),0,-.1,1.2,2.,.82);F.caja(-.95,2.1,-.9,.95,2.22,.9,bl)
        elif t==1:
            F=sitio(k,1.,1.)
            if F:F.cil(0,0,.5,.3,1.3,('4c88b0','e4e0d8','d8d4cc')[int(hh(k)*3)],'metal',8);F.caja(-.4,0,-.4,.4,.3,.4,'807c80')
        elif t==2:
            F=sitio(k,1.,.7)
            if F:F.caja(-.5,0,-.3,.5,.75,.3,'dcd8d0','metal');F.caja(-.36,.14,.3,.2,.62,.33,'585864',sin='N')
        elif t==3:
            F=sitio(k,2.8,.6)
            if F:[F.caja(a-.04,0,-.04,a+.04,1.7,.04,'8c8480') for a in(-1.3,1.3)];F.h('ropa%d'%int(hh(k)*2),0,.15,2.55,2.5,0.);F.sub(0,0,0,180).h('ropa%d'%int(hh(k)*2),0,.15,2.55,2.5,0.)
        elif t==4:
            F=sitio(k,1.5,1.2)
            if F:F.cara([(-.75,.25,.5),(.75,.25,.5),(.75,1.1,-.45),(-.75,1.1,-.45)],'30486c','metal',1);F.cil(0,-.55,.24,.9,1.0,'e8e4dc','metal',6);F.caja(-.7,.95,-.72,.7,1.35,-.42,'e4e0d8','metal')
        elif t==5:
            F=sitio(k,.6,.6)
            if F:F.caja(-.04,0,-.04,.04,2.4,.04,'706c74');[F.caja(-.5+a*.08,1.5+a*.26,-.02,.5-a*.08,1.55+a*.26,.02,'7c7880') for a in range(3)]
        elif t==7: # claraboya
            F=sitio(k,2.4,1.7)
            if F:F.caja(-1.1,0,-.75,1.1,.42,.75,T(c,.95),m,ca=bl);[F.cara([(-1.,.42,s_*.68),(1.,.42,s_*.68),(.8,.95,0),(-.8,.95,0)] if s_>0 else[(1.,.42,-.68),(-1.,.42,-.68),(-.8,.95,0),(.8,.95,0)],'88b4c4','metal',1) for s_ in(1,-1)];F.cara([(1.,.42,.68),(1.,.42,-.68),(.8,.95,0),(.8,.95,0)],'74a0b4','metal');F.cara([(-1.,.42,-.68),(-1.,.42,.68),(-.8,.95,0),(-.8,.95,0)],'74a0b4','metal')
        elif t==8: # sombrajo de canas
            F=sitio(k,2.6,2.)
            if F:[F.caja(a-.05,0,d-.05,a+.05,1.75,d+.05,'8c6c4c') for a in(-1.15,1.15) for d in(-.85,.85)];[F.caja(-1.3+a*.44,1.75,-1.,-1.3+a*.44+.34,1.82,1.,('d8b478','ccA468'.lower())[a%2]) for a in range(6)]
        elif t==9: # chimeneas de ventilacion
            F=sitio(k,1.3,.8)
            if F:F.caja(-.6,0,-.3,.6,.9,.3,T(c,.9),m,ca=bl);[F.cil(a,0,.13,.9,1.35,'a89c94','metal',6) for a in(-.35,0,.35)]
        else:
            F=sitio(k,1.4,.7)
            if F:
                for a in range(3):F.caja(-.66+a*.46,0,-.17,-.32+a*.46,.32,.17,'b8603c');F.cil(-.49+a*.46,0,.24,.3,.8,('6c9c48','5c8840','7cac50')[a],'hoja',6,.14)
    if ar>16:d1(0,1)
    for k in range(min(5,int(ar/11))+(min(46,int((ar-55)/13)) if ar>55 else 0)):
        r=hh(50+k);d1(1+int(r*6)%6 if k<5 else(1,2,7,2,6,1,8,5,2,9,3,4)[int(hh(150+k)*12)%12] if st!='I' else(2,7,2,7,9)[int(r*5)%5],2+k)
def cubierta(o,g,H,ca,hh,rc,rm,c,m,bl): # las azoteas grandes van por patios, con su murete y su tono
    ar=g.area
    if ar<52:tapas(o,g,H+.02,rc,rm);return
    e=max(ca,key=lambda a:a[2]);nn=np.array(e[1]);u=np.array((-nn[1],nn[0]));P=np.array(g.exterior.coords if g.geom_type=='Polygon' else max(g.geoms,key=lambda p:p.area).exterior.coords);t=P@u;v=P@nn;a=float(t.min());f=float(t.max());k=0;q0,q1=float(v.min())-1,float(v.max())+1
    n=max(1,int(round((f-a)/(5.2+2.6*hh(70)))));co=[a-1]+[a+(f-a)*(i+(hh(71+i)-.5)*.3)/n for i in range(1,n)]+[f+1];gi=g.buffer(-.1)
    me=(q0+q1)/2+(hh(69)-.5)*2 if q1-q0>11 else None
    for i in range(n):
        for w0,w1 in(((q0,q1),) if me is None else((q0,me),(me,q1))):
            k+=1;z=Polygon([tuple(u*x+nn*y) for x,y in((co[i],w0),(co[i+1],w0),(co[i+1],w1),(co[i],w1))]).intersection(g)
            for p in getattr(z,'geoms',[z]):
                if p.geom_type=='Polygon' and p.area>.05:tapas(o,p,H+.02,T(rc,.90+.18*hh(80+k)),rm)
    for p0,p1,ej,nr in [(u*co[i]+nn*q0,u*co[i]+nn*q1,nn,-u) for i in range(1,n)]+([(u*(a-1)+nn*me,u*(f+1)+nn*me,u,nn)] if me else []):
        z=LineString([tuple(p0),tuple(p1)]).intersection(gi)
        for l in getattr(z,'geoms',[z]):
            if l.geom_type!='LineString' or l.length<.8:continue
            A,B=map(np.array,(l.coords[0],l.coords[-1]));L=float(np.hypot(*(B-A)));d=(B-A)/L;n_=(-d[1],d[0]);N=max(1,int(L/8)) # a trozos, para que cada uno se cargue donde toca
            for i in range(N):C=A+d*L*(i+.5)/N;F=Marco(o,C[0],C[1],n_);F.caja(-L/N/2,H,-.11,L/N/2,H+.42,.11,T(c,1.04),m,ca=bl)
def azotea(o,g,H,rc,c,bl,mg=1.5): # la de los edificios con nombre
    p=g.representative_point();x,y=p.x,p.y;hh=lambda a:hsh(x*4+a*3,y*4-a*7,a);ca=aristas(g);cubierta(o,g,H,ca,hh,T(rc),'azotea',T(c),'revoco',T(bl));trastos(o,g,H,ca,hh,T(c),'revoco',T(bl),'M',mg)
def casa(o,b,i,S,al=0):
    g=b['g'];p=g.representative_point();x,y=p.x,p.y;z=b['z'];st,n,H=b['st'],b['n_'],b['H'];h1,hf=ALT[st];H1=H-(n-1)*hf;hh=lambda a:hsh(x*4+a*3,y*4-a*7,a)
    pt=partes(g,1. if b.get('ruina') else 0.);o.an=pt[0][1] if len(pt)<2 else pt;c=pal(st,hh(1),al);bl=T(BL) if not al else T('b0a4cc');m='revoco';ido=S.ido;Q=4;Hh,Ww=ido.shape;HB=S.HB;rui=al and b.get('ruina')
    if b.get('c'):c=T(b['c']) if not al else pal(st,hh(1),1)
    if st in 'RC' and hh(5)<.16 or st=='P' and hh(5)<.24:m='ladrillo';c=T(('c0684a','b86044','cc8c60')[int(hh(6)*3)]) if not al else T('6c4468')
    if st=='S':m='sillar' if not b.get('c') else 'revoco'
    if rui:H=1.4+hh(7)*1.2;n=1
    if b.get('fa') and not rui:m='ladrillo' if b['fa'].get('lad') else 'revoco';(c:=T(b['fa']['c']) if not al else c)
    det=z in(1,2,3,4,5) or hh(9)<.5;ca=aristas(g);zoc=T(c,.72) if st!='V' else T(('a8b8b4','c8a078','b0a890')[int(hh(8)*3)],.62 if al else 1.);ar=g.area
    fa=b.get('fa') if not rui else None;nc=len(ca);gi=lambda a,d:abs(np.degrees(np.arctan2(crz(ca[a][1],ca[d][1]),np.dot(ca[a][1],ca[d][1]))))
    for j,(q,nn,L) in enumerate(ca):
        F=Marco(o,q[0],q[1],nn);ns=max(1,int(L/1.1));v=[] # vecinos a lo largo de la cara
        for a in range(ns):
            u=(a+.5)*L/ns;P=F(u,0,.5);X,Y=int(P[0]*Q),int(P[2]*Q);k=ido[Y,X] if 0<=X<Ww and 0<=Y<Hh else 0;v.append(HB[k] if k and k!=i+1 else(99. if k==i+1 and 0 else 0.))
        mi=min(v);li=sum(a<1 for a in v)/ns
        if b.get('fa') and li>.5: # las caras que dan a un patio no llevan gala
            z=0
            for a in range(ns):P=F((a+.5)*L/ns,0,3.);X,Y=int(P[0]*Q),int(P[2]*Q);z+=0<=X<Ww and 0<=Y<Hh and ido[Y,X]==0
            if z<ns*.55:li=.5
        y0=-.4 # entera aunque la tape el vecino: si el vecino se agacha, se ve la medianera
        if y0<H+.4:F.cara([(0,y0,0),(L,y0,0),(L,H,0),(0,H,0)],c,m)
        if rui:continue
        chaf=fa and 1.9<=L<4.9 and li>.7 and n>=2 and nc>4 and 18<gi(j-1,j)<72 and 18<gi(j,(j+1)%nc)<72
        # pretil
        if fa and li>(.5 if 't' in fa else .55) and L>=1.3 and not chaf:pass
        else:pr=.55 if st!='S' else .2;cp=bl if st in 'MVR' else T(c,1.1);F.cara([(0,H,0),(L,H,0),(L,H+pr,0),(0,H+pr,0)],T(c,1.05),m);F.cara([(0,H+pr,0),(L,H+pr,0),(L,H+pr,-.2),(0,H+pr,-.2)],cp,'liso');F.cara([(L,H,-.2),(0,H,-.2),(0,H+pr,-.2),(L,H+pr,-.2)],T(c,.95),m)
        if st=='S':
            k=max(1,int(L/1.15))
            if L>1. and mi<H-.5:
                for a in range(k):u=(a+.5)*L/k;F.caja(u-.27,H+.2,-.28,u+.27,H+.78,.02,T(c,1.06),'sillar')
                F.caja(0,H-.5,0,L,H-.28,.10,T(c,1.12),'sillar',sin='BN')
                for a in range(int(L/3.4)):
                    if hh(20+a+j)<.5 and li>.5:F.h('s_saet',(a+.5)*3.4,1.7)
            continue
        if li<.2 and mi>H-2.2:continue
        if fa and L>=1.15:
            import centro3 as ce;ce.fachada(F,L,n,H,H1,hf,fa,c,bl,al,hh,j,li,lambda u:v[max(0,min(ns-1,int(u/L*ns)))],int(hh(11+j)*max(1,round(L/1.98))),chaf);continue
        # molduras
        if li>.3 and det:
            F.caja(0,-.3,0,L,.62 if st!='I' else .35,.05,zoc,'revoco',sin='BN')
            if st=='M' or st in 'VP' and hh(9)<.5:
                for a in range(1,n):F.caja(0,H1+(a-1)*hf-.12,0,L,H1+(a-1)*hf+.08,.12,bl,sin='BN')
        F.caja(0,H-.10,0,L,H+.14,.26 if st=='M' else .12,bl if st in 'MVR' else T(c,1.12),sin='BN')
        if L<1.15:continue
        paso=dict(V=2.1,M=1.95,R=2.05,P=2.0,I=2.5,C=2.1)[st];nb=max(1,int(round(L/paso)));a_=L/nb;tien=(st in 'PM' and z in(2,3,5,10) and hh(13)<.72 or st in 'PMR' and hh(13)<.22);ti=int(hh(14)*6)%6;hb=hh(15);ba=(4 if hb<.5 else 0) if st=='M' else(3 if hb<.35 else 1 if hb<.8 else 2);per=hh(16);pu=int(hh(11+j)*nb)
        libre=lambda u:v[min(ns-1,int(u/L*ns))]
        mira_u=None
        if st=='M' and n>=3 and li>.7:
            if L>=1.9 and L<5. and hh(41)<.75:mira_u=L/2;mw=min(2.9,L-.35)
            elif nb>=3 and hh(42+j)<.5:mira_u=(nb//2+.5)*a_;mw=min(a_*1.0,2.6)
            if mira_u:mirador(F,mira_u,mw,H1+.12,H1+(n-1)*hf-(hf if n>3 and hh(43)<.5 else 0)-.05,hf,c,bl,int(60+hh(44)*190))
        pil=st=='M' and hh(45)<.55 and li>.5
        if pil:
            for a in range(nb+1):u=min(L-.14,max(.14,a*a_));F.caja(u-.14,H1,0,u+.14,H-.1,.07,bl,sin='BNA')
        arco=int(hh(23)*6)%6;v2=int(hh(24)*3)
        for a in range(nb):
            u=(a+.5)*a_;lb=libre(u);P=F(u,0,0);w_=min(1.6,a_-.12)
            for f in range(n):
                yy=0. if f==0 else H1+(f-1)*hf
                if lb>yy+.6:continue
                r=hsh(P[0]*5+f*3,P[2]*5-f,j+17);lz=int(40+r*200) if hsh(P[0]*7,P[2]*7+f,71)<.62 else 0
                if f==0:
                    if st=='I':
                        if a==pu or r<.34:F.h('gar%d'%int(r*8%3),u,0,min(a_-.2,2.4),2.9)
                        else:F.h('i_alta',u,.5,luz=lz)
                    elif tien:F.h(f't_pue{ti}' if a==pu and nb>1 else f't_esc{(ti+(a>nb//2 and hh(18)<.4))%6}',u,0,min(1.95,a_-.05),2.75,luz=230)
                    elif a==pu:F.h({'V':'v_pue%d'%int(hh(21)*3),'M':'m_pue','R':'r_pue%d'%int(hh(21)*4),'P':'p_por','C':'r_pue%d'%int(hh(21)*4)}[st],u,0,luz=lz)
                    elif st in 'RC' and r<.2:F.h('gar%d'%int(hh(22)*3),u,0,min(a_-.1,1.9))
                    elif st=='P' and r<.45:F.h('gar%d'%int(hh(22)*3),u,0,min(a_-.1,1.9))
                    elif r<.94:F.h({'V':'v_ven%d'%int(hh(23)*4),'M':'m_ven%d'%(arco%4),'R':'r_ven%d'%(3+int(hh(23)*2) if hh(24)<.7 else int(r*9%3)),'P':'r_ven%d'%int(r*9%5),'C':'r_ven%d'%int(r*9%5)}[st],u,.05,luz=lz)
                else:
                    if mira_u and abs(u-mira_u)<mw/2+.25:continue
                    if st=='M':
                        if v2==0 or (a+f)%2==0 or f==1:F.h(LA_[arco],u,yy+.08,w_ if w_>1.3 else 1.3,luz=lz);balcon(F,u,yy+.10,w_,ba,bl)
                        else:F.h('m_ven%d'%(arco%4),u,yy+.02,luz=lz)
                        if pil and f==n-1:F.h('guir',u,yy+hf-.52,min(1.5,a_-.3),.42,.05)
                    elif st=='V':F.h('v_ven%d'%(1+2*int(hh(23)*2)),u,yy-.1,luz=lz)
                    elif st in 'RC':
                        if hh(26)<.45 and a==nb//2:F.h('p_ter%d'%int(hh(28)*3),u,yy+.06,luz=lz);balcon(F,u,yy+.08,w_,1 if hb<.6 else 3,T(c,1.1))
                        else:F.h('r_ven%d'%int((r*7+per*3)%3),u,yy-.05,luz=lz)
                    else:
                        if (a%2==int(hh(29)*2)) or hh(29)<.3:F.h('p_ter%d'%int((r*9+per*3)%3),u,yy+.06,min(1.9,a_-.1),2.3,luz=lz);balcon(F,u,yy+.08,a_-.06,ba,T(c,1.12) if hh(31)<.5 else bl,.8)
                        else:F.h('r_ven%d'%int((r*7)%3),u,yy-.05,luz=lz)
                    if r>.9 and st in 'RPC':F.caja(u+.58,yy+.2,0,u+1.02,yy+.58,.3,'dcd8d0','metal',sin='N')
        if tien and li>.8 and hh(27+j)<.6:t1,t2=TOL[ti];toldo(F,.15,L-.15,2.95,T(t1,.7 if al else 1.),T(t2,.7 if al else 1.))
        # remate modernista: pinaculos, y templete en el chaflan
        if st=='M' and li>.6 and det:
            for a in range(nb+1):u=min(L-.16,max(.16,a*a_));F.caja(u-.16,H+.5,-.26,u+.16,H+1.02,.06,bl);(F.cupula(u,-.1,.13,H+1.02,bl,1.,5,2) if hh(46)<.5 else 0)
            if hh(47)<.5 and nb>=3:F.caja(L/2-1.3,H+.5,-.22,L/2+1.3,H+1.25,.02,c,m,ca=bl);F.h('guir',L/2,H+.62,1.9,.5,.05);F.caja(L/2-1.4,H+1.25,-.28,L/2+1.4,H+1.4,.10,bl)
            if 1.9<=L<4.6 and hh(48)<.34 and mira_u and ar>24:G=F.sub(L/2,H+.5,-1.15);cu=T(('c87850','5c8c84','e8e0cc','b85c44')[int(hh(49)*4)],.7 if al else 1.);G.cil(0,0,1.05,0,1.5,c,'revoco',8);G.cil(0,0,1.2,1.5,1.7,bl,'liso',8);[G.sub(0,0,0,a).h('m_ven3',0,-.42,1.,1.8,.99) for a in(-90,0,90)];G.cupula(0,0,1.08,1.7,cu,1.15,8,4,'teja');G.cil(0,0,.07,2.9,3.7,bl,'liso',4)
    # cubierta
    if rui:tapas(o,g,.06,T('887c84'),'grava');return
    teh=('c89878','bc8c70','c8bcb0','b8b0a8','d0a888','c4b8a8','d8d0c4')[int(hh(33)*7)%7];rf,rm={'M':(teh,'azotea'),'V':('dcccb0','azotea'),'R':(teh,'azotea') if hh(32)<.7 else('bcb8b0','grava'),'C':(teh,'azotea'),'P':('c0bcb4','grava') if hh(32)<.5 else(teh,'azotea'),'I':('c0c0bc','grava'),'S':('c8ac80','sillar')}[st];rc=T(rf,.88)
    if al:rc=T((int(rc[0]*.5+14),int(rc[1]*.45+14),int(rc[2]*.66+46)))
    cubierta(o,g,H,ca,hh,rc,rm,c,m,bl) if st!='S' else tapas(o,g,H+.02,rc,rm)
    if 0 and len(pt)>1: # tabiques entre partes: si una se agacha y la de al lado no, se ve pared y no un hueco
        bo=g.boundary.buffer(.12)
        for p,an in pt:
            o.an=an
            for q,nn,L in aristas(p):
                if L>.4 and not bo.contains(Point(*(np.array(q)+np.array([nn[1],-nn[0]])*L/2)[:2])):Marco(o,q[0],q[1],nn).cara([(0,-.4,0),(L,-.4,0),(L,H,0),(0,H,0)],T(c,.97),m)
        o.an=pt
    if st=='S':return
    trastos(o,g,H,ca,hh,c,m,bl,st)
