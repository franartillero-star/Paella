"""Version 3.1: los monumentos de Melilla, modelados a mano mirando fotos de cada uno y puestos donde estan de verdad."""
import numpy as np,shapely
from shapely.geometry import Polygon,LineString,Point
from mundo3 import T,hsh
import casas3 as cs;from casas3 import Marco,BL
BLA='f6f2e6'
# casas con nombre: (color, plantas, cosas). Lo demas lo pone el generador
CASA={'Fuerte de Rostrogordo':dict(c='cc7c5c',n=1,H=4.6),'Casa de David J. Melul':dict(c='f0dcc0',n=4,H=12.2),'Grandes Almacenes La Reconquista':dict(c='e4bc7c',n=4,H=12.),'Casa de los Cristales':dict(c='e8d4a8',n=5,H=14.2),'Edificio Metropol':dict(c='f0e0b0',n=5,H=13.8),'Casa de José García Álvaro':dict(c='e8c890',n=4,H=12.),'Redacción de El Telegrama del Rif':dict(c='d0a87c',n=3,H=9.4),'Casa de Enrique Nieto':dict(c='ecd0a0',n=4,H=11.6),
 'Casa de Vicente Martínez':dict(c='d8a078',n=4,H=11.4),'Casa de José Morely':dict(c='f0d8b0',n=4,H=11.4),'Casa de Félix Saénz':dict(c='ecd8b0',n=4,H=11.6),'Casa de Antonio Iraola de Goicochea':dict(c='d8b890',n=4,H=11.8),'Casa de Antonio Baena Gómez':dict(c='f0e0c0',n=4,H=11.6),'Cámara Oficial de Comercio, Industria y Navegación':dict(c='f0e4c8',n=3,H=9.6),'Hotel Nacional':dict(c='ecd8b0',n=4,H=11.2),'Mercado Central':dict(c='f0e0c0',n=2,H=7.2),'Antiguo Edificio de Correos':dict(c='e8d4b0',n=3,H=9.6),
 'Gran Teatro Kursaal':dict(c='ecdcc0',n=3,H=10.6),'Monumental Cinema Sport':dict(c='f0e6d0',n=3,H=10.8),'Casa Salama':dict(c='e0b890',n=3,H=9.2),'Palacio de Justicia':dict(c='e8dcc8',n=4,H=11.),'Hospital del Rey':dict(c='ecdcb8',n=2,H=6.4),'Gobierno Militar':dict(c='e8c890',n=2,H=6.6),'Museo Militar':dict(c='e8d8b8',n=1,H=4.),'Autoridad Portuaria de Melilla':dict(c='f0ece0',n=3,H=8.4),'Biblioteca Pública del Estado en Melilla':dict(c='e8dcc8',n=3,H=9.),'Comandancia General de Melilla':dict(c='e8c888',n=3,H=9.4)}
def ajusta(b):
    q=CASA.get(b['n'])
    if q:b['c']=q['c'];b['n_']=q['n'];b['H']=q['H'];b['st']='S' if b['k']=='S' else 'M' if b['n'] not in('Hospital del Rey','Gobierno Militar','Museo Militar') else 'V'
    ajusta2(b)
    if b['k']=='torre':b['H']=19.
    elif b['k'] and b['k']!='S':b['H']={'ayto':10.,'casino':8.6,'banco':9.,'sagrado':9.,'mezquita':7.5,'estacion':7.,'concepcion':7.,'castrense':6.5,'mantelete':4.,'deposito':5.,'torres':6.}.get(b['k'],8.)
def ejes(g): # rectangulo minimo: centro, angulo del lado largo, largo, ancho
    R=g.minimum_rotated_rectangle;c=np.array(R.exterior.coords);a,b=c[1]-c[0],c[2]-c[1];la,lb=np.hypot(*a),np.hypot(*b);o=(c[0]+c[2])/2
    return (o,a/la,la,lb) if la>=lb else (o,b/lb,lb,la)
def marco(o,c,u,L,f=0.): # marco con origen en el extremo izquierdo de una fachada de eje u centrada en c
    n=(-u[1],u[0]);p=np.array(c)-np.array(u)*L/2;return Marco(o,p[0]+n[0]*f,p[1]+n[1]*f,(n[0],n[1]))
def muralla(o,S):
    c='d4b684'
    import plano as pl;ro=np.array(pl.cas(-1760,-2437))
    for q in S.mur:
        P=np.array(q.coords);H_=4.6;rg=np.hypot(*(P.mean(0)-ro))<45;c,c1,c2,c3_,mt=('cc7c5c','b46c50','e0c0a0','d08868','revoco') if rg else('d4b684','c8ac80','e0c698','dcc090','sillar') # el de Rostrogordo es rojizo y enlucido
        for a,b in zip(P,P[1:]):
            d=b-a;L=np.hypot(*d)
            if L<.5:continue
            d/=L;o.an=(*((a+b)/2),*(d*L/2),.6);F=Marco(o,b[0]+d[1]*.6,b[1]-d[0]*.6,(d[1],-d[0]));F.caja(0,-.5,-1.2,L,H_,0,c,mt,sin='B',ca=c1);k=max(1,int(L/1.2));F.caja(0,H_-.55,0,L,H_-.3,.12,c2,mt,sin='BN')
            for i in range(k):
                u=(i+.5)*L/k
                for z0,z1 in((-.3,0.),(-1.2,-.9)):F.caja(u-.3,H_,z0,u+.3,H_+.6,z1,c3_,mt)
def todo(o,S):
    muralla(o,S)
    for n,f in M_.items():
        o.an=(0.,)*5
        try:f(o,S)
        except KeyError as e:print('falta',n,e)
M_={}
def de(n):
    def d(f):M_[n]=f;return f
    return d
@de('ayto')
def _(o,S): # Palacio de la Asamblea: fachada curva de tres plantas, dos torres gemelas y pabellones ochavados en las puntas
    al=S.al;c='f0e2bc' if not al else '9c84ac';g_='b4b8bc' if not al else '8078a0';cu='5c8470';G=max(S.hito['ayto'],key=lambda g:g.area);H=9.6;o.an=cs.solar(G);ca=cs.aristas(G)
    for q,n,L in ca:
        F=Marco(o,q[0],q[1],n);F.cara([(0,-.4,0),(L,-.4,0),(L,H,0),(0,H,0)],c,'revoco');F.caja(0,-.3,0,L,1.1,.12,'a8a09c','hormi',sin='BN')
        for y in(3.55,6.75):F.caja(0,y-.1,0,L,y+.14,.14,g_,sin='BN')
        F.caja(0,H-.25,0,L,H+.1,.3,g_,sin='BN');F.cara([(0,H,0),(L,H,0),(L,H+.8,0),(0,H+.8,0)],c,'revoco');F.caja(0,H+.7,-.25,L,H+.85,.08,g_)
        k=max(1,int(round(L/2.25)));a=L/k
        for i in range(k+1):u=min(L-.2,max(.2,i*a));F.caja(u-.2,0,0,u+.2,H+.55,.2,g_,sin='BN');F.cil(u,.02,.24,H+.5,H+1.15,g_,'liso',6,.14)
        for i in range(k):
            u=(i+.5)*a;r=int(60+hsh(q[0]+i,q[1],3)*180);w=min(1.6,a-.45)
            if w<.7:continue
            F.h('ay_s',u,.95,w,2.45,.03,r);F.h('ay_b',u,3.75,w,2.95,.03,r);F.h('ay_t',u,6.85,w+.15,2.5,.03,r)
    cs.tapas(o,G,H+.02,T('c8b49c') if not al else T('6c5c88'),'azotea');pl_=S.puerta0=None
    # cuerpo central: la cara que mira a la plaza, con las dos torres
    import plano as pl;fx,fy=pl.cas(33,35);W_=[(q,n,L) for q,n,L in ca if n[0]*(fx-q[0])+n[1]*(fy-q[1])>0 and L>3];cen=np.array(G.centroid.coords[0]);best=min(W_,key=lambda e:abs(np.dot(np.array([e[0][0]+e[1][1]*e[2]/2,e[0][1]-e[1][0]*e[2]/2])-np.array([fx,fy]),np.array([-(cen[1]-fy),cen[0]-fx])))/1e3-e[2]*.0);q,n,L=best
    F=Marco(o,q[0],q[1],n).sub(L/2);F.caja(-4.4,-.3,-2.4,4.4,H+1.6,.7,c,'revoco',ca='d8c8a8');F.caja(-4.6,H+1.5,-2.5,4.6,H+1.8,.9,g_);F.caja(-4.5,3.3,.7,4.5,3.6,2.1,g_)
    for u in(-4.,-1.5,1.5,4.):F.caja(u-.2,0,1.6,u+.2,3.3,2.,g_)
    F.h('m_pue',0,0,2.,3.2,.75,200);[F.h('ay_s',u,.5,1.5,2.6,.73,120) for u in(-2.75,2.75)];[F.h('ay_b',u,3.8,1.6,2.9,.73,140) for u in(-2.75,0,2.75)];F.h('ay_o',0,7.3,2.,2.9,.73,200);[F.h('ay_t',u,7.,1.5,2.4,.73,140) for u in(-2.8,2.8)];F.h('esc',0,H+.1,1.3,1.7,.95)
    [F.h('bar3',u,3.6,2.3,2.6,2.05,rec=(0,0,1,.45)) for u in(-3.4,-1.1,1.1,3.4)]
    for s_ in(-1,1):
        G_=F.sub(s_*3.1,H+1.6,-.9);G_.caja(-1.15,0,-1.15,1.15,1.6,1.15,c,'revoco',ca=g_);[G_.sub(0,0,0,a).h('reloj',0,-.4,1.5,2.3,1.17,200) for a in(0,90,180,270)];G_.cil(0,0,1.25,1.5,1.75,g_,'liso',8);G_.cil(0,0,1.02,1.75,4.3,c,'revoco',8)
        for a in range(0,360,45):G_.sub(0,0,0,a+22.5).h('ay_l',0,1.75,.72,2.6,.97,180)
        G_.cil(0,0,1.2,4.3,4.55,g_,'liso',8);G_.cil(0,0,.9,4.55,5.1,c,'liso',8);G_.cupula(0,0,.88,5.1,cu,1.,8,3);G_.cil(0,0,.06,5.9,7.,'e0c070','metal',4)
    # pabellones ochavados de las esquinas
    P=np.array(G.minimum_rotated_rectangle.exterior.coords)[:4];P=sorted(P,key=lambda p:np.hypot(p[0]-fx,p[1]-fy))[:2]
    for p in P:
        p=p+(cen-p)/np.hypot(*(cen-p))*3.4;D=Marco(o,p[0],p[1],(fx-p[0],fy-p[1]));D.cil(0,0,3.2,-.4,H+1.4,c,'revoco',8);D.cil(0,0,3.4,H+1.2,H+1.5,g_,'liso',8);D.cil(0,0,2.7,H+1.5,H+2.6,c,'revoco',8);D.cil(0,0,2.9,H+2.6,H+2.85,g_,'liso',8)
        for a in range(0,360,45):E=D.sub(0,0,0,a+22.5);E.h('ay_s',0,.9,1.4,2.4,2.99,150);E.h('ay_b',0,3.7,1.5,2.9,2.99,150);E.h('ay_b',0,6.8,1.3,2.4,2.99,150);E.h('mez_c',0,H+1.3,2.,1.5,2.53)
# ------------------------------------------------------------- piezas comunes
def caras(o,g,H,c,m='revoco',zoc='a89c8c',bl=BLA,pisos=(),paso=2.1,pil=None,corn=(),pre='bal',lis=2.,y0=-.4,luz=.6):
    """extrusion con fachada: pisos=[(celda,base,alto,ancho)], pil=color de pilastras, corn=alturas de cornisa"""
    o.an=cs.pan(g)
    for j,(q,n,L) in enumerate(cs.aristas(g)):
        F=Marco(o,q[0],q[1],n);F.cara([(0,y0,0),(L,y0,0),(L,H,0),(0,H,0)],c,m)
        if zoc:F.caja(0,-.3,0,L,.7,.08,zoc,'hormi',sin='BN')
        for y in corn:F.caja(0,y-.12,0,L,y+.10,.14,bl,sin='BN')
        F.caja(0,H-.12,0,L,H+.14,.26,bl,sin='BN')
        if pre:F.cara([(0,H,0),(L,H,0),(L,H+.7,0),(0,H+.7,0)],c,m);F.caja(0,H+.66,-.22,L,H+.82,.06,bl)
        if L<lis:continue
        k=max(1,int(round(L/paso)));a=L/k
        if pil:
            for i in range(k+1):u=min(L-.16,max(.16,i*a));F.caja(u-.16,.6,0,u+.16,H-.1,.13,pil,sin='BN')
        for i in range(k):
            u=(i+.5)*a
            for f,(ce,yy,h,w) in enumerate(pisos):
                if ce:F.h(ce,u,yy,min(w,a-.3),h,.03,int(50+hsh(q[0]*3+i,q[1]*3+f,3)*190) if hsh(q[0]+i*5,q[1]+f,8)<luz else 0)
def cara_a(g,d,Lm=3.): # la cara larga que mejor mira hacia d
    d=np.array(d,float);d/=np.hypot(*d);return max([e for e in cs.aristas(g) if e[2]>Lm] or cs.aristas(g),key=lambda e:(e[1][0]*d[0]+e[1][1]*d[1])+e[2]*.01)
def dosaguas(F,u0,f0,u1,f1,y,h,c='b8603c',m='teja',hast=None): # cumbrera a lo largo de f; hastial delante
    u=(u0+u1)/2;v=.35;F.cara([(u0-v,y-.1,f0),(u0-v,y-.1,f1),(u,y+h,f1),(u,y+h,f0)],c,m,1);F.cara([(u1+v,y-.1,f1),(u1+v,y-.1,f0),(u,y+h,f0),(u,y+h,f1)],c,m,1)
    if hast:F.cara([(u0,y,f1-.02),(u1,y,f1-.02),(u,y+h-.05,f1-.02),(u,y+h-.05,f1-.02)],hast,'revoco');F.cara([(u1,y,f0+.02),(u0,y,f0+.02),(u,y+h-.05,f0+.02),(u,y+h-.05,f0+.02)],hast,'revoco')
def nave(F,w,l,h,c,m='revoco',y=0.): # caja de iglesia desde la fachada hacia atras
    F.caja(-w/2,y-.4,-l,w/2,h,0,c,m)
def piramide(F,u,f,r,y0,y1,c,m='liso',n=4):F.cil(u,f,r,y0,y1,c,m,n,.03,tapa=0)
def tinte(S,c):
    if not S.al:return c
    r=T(c);return(int(r[0]*.58+14),int(r[1]*.50+10),int(r[2]*.70+54))
SOLO=dict(fuente=((33,35),6.7),heroes=((-8,40),1.6),toros=((-373,364),0),faro=((548,-202),3.9)) # lo que no tiene solar propio
def solidos(S): # casillas que ocupan los que no salen en el plano, antes de colocar nada
    import plano as pl;yy,xx=np.mgrid[:pl.H,:pl.W]
    for n,(q,r) in SOLO.items():
        if not r:continue
        x,y=pl.cas(*q);m=(xx+.5-x)**2+(yy+.5-y)**2<r*r;S.oc[m]=True
    for a,b,w in((CARG[0],CARG[1],1.9),):
        a,b=np.array(pl.cas(*a)),np.array(pl.cas(*b));g=LineString([a,b]).buffer(w,cap_style=2);x0,y0,x1,y1=map(int,g.bounds)
        for y in range(y0-1,y1+2):
            for x in range(x0-1,x1+2):
                if g.contains(Point(x+.5,y+.5)) and S.ter[y,x]!=6:S.oc[y,x]=True
CARG=((92,318),(236,404))
# ------------------------------------------------------------- Plaza de Espana y centro
@de('fuente')
def _(o,S): # el monumento del centro: corro de cesped con pretil de ladrillo, doble taza con chorros, obelisco de piedra con su figura, el soldado de bronce delante y la Victoria alada detras
    import plano as pl;x,y=pl.cas(33,35);F=Marco(o,x,y,(-.45,.89));p=tinte(S,'d4bc90');q=tinte(S,'b8a078');t=tinte(S,'9c9080');a=tinte(S,'5c98ac');w=tinte(S,'e8f6fc');b=tinte(S,'4c5a4c')
    F.cil(0,0,6.5,-.2,.50,tinte(S,'b07c58'),'ladrillo',28,ca=tinte(S,'dcc8a0'));F.cil(0,0,6.15,.3,.54,tinte(S,'64963c'),'liso',28)
    F.cil(0,0,4.7,.3,.95,t,'sillar',24,ca=tinte(S,'c4b8a0'));F.cil(0,0,4.4,.5,.98,a,'azulejo',24);F.cil(0,0,3.,.6,1.55,t,'sillar',20);F.cil(0,0,3.25,1.5,1.8,t,'hormi',20,ca=tinte(S,'ccc0a8'));F.cil(0,0,3.,1.5,1.84,a,'azulejo',20)
    for i in range(30):
        g=i*12.;G=F.sub(0,0,0,g);G.caja(-.17,.95,3.2,.17,1.62,3.3,w,'liso') # la cortina de agua que cae de la taza de arriba
    for i in range(14):
        G=F.sub(0,0,0,i*360/14);P=[(4.25,1.),(4.05,1.9),(3.75,2.55),(3.35,2.75),(2.95,2.5),(2.65,1.9)]
        for (f0,y0),(f1,y1) in zip(P,P[1:]):G.cara([(-.07,y0,f0),(.07,y0,f0),(.07,y1,f1),(-.07,y1,f1)],w,'liso',1);G.cara([(0,y0-.07,f0),(0,y1-.07,f1),(0,y1+.09,f1),(0,y0+.09,f0)],w,'liso',1)
    for i in range(10):
        g=i*np.pi/5+.3;F.cil(np.sin(g)*2.45,np.cos(g)*2.45,.15,1.8,3.2+.7*(i%2),w,'liso',5,.03)
    F.caja(-1.9,1.2,-1.5,1.9,2.5,1.5,p,'sillar');F.caja(-2.7,1.2,-.55,2.7,3.4,.35,p,'sillar');F.caja(-1.25,2.5,-1.05,1.25,4.6,1.05,p,'sillar',ca=q);F.caja(-.92,4.6,-.80,.92,6.2,.80,p,'sillar',ca=q)
    F.caja(-.68,6.2,-.60,.68,12.2,.60,p,'sillar');F.caja(-.30,6.2,.60,.30,12.0,.68,tinte(S,'e0cca0'),'sillar');F.caja(-.80,12.2,-.72,.80,12.5,.72,q,'hormi')
    # la figura de arriba
    F.cil(0,0,.50,12.5,13.9,p,'liso',8,.30);F.cil(0,0,.32,13.9,14.6,p,'liso',8,.24);F.cil(0,0,.21,14.6,15.1,p,'liso',8,.14);F.caja(-.52,13.7,-.05,-.28,14.5,.35,p,'liso');F.caja(.28,13.7,-.05,.52,14.5,.35,p,'liso');F.caja(-.3,13.6,.2,.3,14.0,.5,q,'liso')
    # el soldado de bronce, con sombrero y capote
    G=F.sub(0,2.5,1.45);G.caja(-.42,0,-.35,.42,.25,.35,q,'hormi');G.caja(-.30,.25,-.14,-.04,1.25,.14,b,'metal');G.caja(.04,.25,-.14,.30,1.25,.14,b,'metal');G.cil(0,0,.44,.95,2.15,b,'metal',8,.36);G.caja(-.58,1.25,-.12,-.36,2.1,.20,b,'metal');G.caja(.36,1.25,-.12,.58,2.1,.20,b,'metal');G.cil(0,0,.20,2.15,2.6,b,'metal',8);G.cil(0,0,.46,2.56,2.64,b,'metal',10);G.cil(0,0,.24,2.6,2.85,b,'metal',8);G.caja(.50,.3,.14,.58,2.5,.22,b,'metal')
    # la Victoria alada
    G=F.sub(0,2.5,-1.35,180);G.cil(0,0,.52,0,1.3,q,'liso',8,.36);G.cil(0,0,.34,1.3,2.1,q,'liso',8,.26);G.cil(0,0,.20,2.1,2.55,q,'liso',8);[G.caja(s_*.3+(0 if s_>0 else -1.5),1.1+k*.3,-.25,s_*.3+(1.5 if s_>0 else 0),1.36+k*.3,-.05,p,'sillar') for s_ in(-1,1) for k in range(4)]
    G=F.sub(0,.5,5.2);G.cara([(-.95,.05,.55),(.95,.05,.55),(.95,.75,-.25),(-.95,.75,-.25)],tinte(S,'f4f0e8'),'liso',1);G.caja(-.95,0,-.3,.95,.3,.3,t,'sillar')
@de('heroes')
def _(o,S): # monumento a los Heroes de las Campanas
    import plano as pl;x,y=pl.cas(-8,40);F=Marco(o,x,y,(-.5,.87));p=tinte(S,'dcd0b8');b=tinte(S,'5c6858')
    F.cil(0,0,1.9,-.2,.35,p,'hormi',4);F.caja(-1.1,.3,-1.1,1.1,1.5,1.1,p,'sillar');F.caja(-.75,1.5,-.75,.75,6.6,.75,p,'sillar');F.caja(-.95,6.5,-.95,.95,6.9,.95,p,'hormi')
    F.caja(-.3,1.5,.8,.3,3.,1.2,b,'metal');F.cil(0,1.,.22,3.,3.45,b,'metal',6);F.caja(.3,2.1,.9,.42,4.1,1.02,b,'metal');F.cil(0,0,.36,6.9,8.4,b,'metal',6,.2);F.cil(0,0,.24,8.4,8.9,b,'metal',6);F.caja(-1.3,7.7,-.1,1.3,7.95,.1,b,'metal');F.h('esc',0,3.9,1.1,1.4,.78)
@de('casino')
def _(o,S):
    g=S.hito['casino'][0];c=tinte(S,'ecd4a0');H=8.8;caras(o,g,H,c,pil=tinte(S,'fbf6e8'),pisos=(('ay_s',.9,2.6,1.6),('ay_b',4.5,3.1,1.6)),corn=(3.9,4.2),paso=2.4,bl=tinte(S,'fbf6e8'));cs.tapas(o,g,H+.02,tinte(S,'c8b49c'),'azotea')
    import plano as pl;fx,fy=pl.cas(33,35);e=g.centroid;q,n,L=cara_a(g,(fx-e.x,fy-e.y),6);F=Marco(o,q[0],q[1],n).sub(L/2);b=tinte(S,'fbf6e8');F.caja(-3.2,-.3,-.4,3.2,H+.3,.6,c,'revoco')
    F.cara([(-3.4,H+.3,.6),(3.4,H+.3,.6),(0,H+2.2,.6),(0,H+2.2,.6)],c,'revoco');F.cara([(3.4,H+.3,-.4),(-3.4,H+.3,-.4),(0,H+2.2,-.4),(0,H+2.2,-.4)],c,'revoco');[F.cara([(s*3.5,H+.25,-.5),(s*3.5,H+.25,.75),(0,H+2.35,.75),(0,H+2.35,-.5)][::s],b,'liso',1) for s in(1,-1)]
    [F.h('m_pue',u,0,1.7,3.1,.64,200) for u in(-1.9,0,1.9)];[F.h('ay_b',u,4.3,1.7,3.3,.64,180) for u in(-1.9,0,1.9)];F.caja(-3.3,3.5,.6,3.3,3.8,1.5,b);[F.h('bar4',u,3.8,2.2,2.4,1.46,rec=(0,0,1,.45)) for u in(-2.2,0,2.2)];F.h('esc',0,H+.45,1.,1.3,.65);F.h('rot2',0,7.75,3.4,.8,.66,220);F.caja(-.05,H+2.2,.1,.05,H+4.6,.2,'d8d8d8');F.cara([(.05,H+3.3,.15),(1.7,H+3.2,.15),(1.7,H+4.3,.15),(.05,H+4.5,.15)],'d83c30' if not S.al else '803060','tela',1);F.cara([(.05,H+3.65,.17),(1.7,H+3.55,.17),(1.7,H+3.95,.17),(.05,H+4.1,.17)],'f0c838','tela',1)
@de('banco')
def _(o,S):
    g=S.hito['banco'][0];c=tinte(S,'dccfae');H=9.2;caras(o,g,H,c,'sillar',pil=None,pisos=(('ay_s',.9,2.5,1.5),('ay_t',4.1,2.,1.5),('ay_t',6.6,1.7,1.5)),corn=(3.6,8.6),paso=2.5,bl=tinte(S,'ece2c8'));cs.tapas(o,g,H+.02,tinte(S,'b8ac98'),'azotea')
    for q,n,L in cs.aristas(g):
        if L<5:continue
        F=Marco(o,q[0],q[1],n);k=max(2,int(L/2.5));[F.cil((i+.0)*L/k,.28,.3,3.7,8.5,tinte(S,'f0e8d4'),'liso',7) for i in range(1,k)]
@de('castrense')
def _(o,S): # capilla neogotica, pequena y puntiaguda
    g=S.hito['castrense'][0];o.an=cs.solar(g);(x,y),u,l,w=ejes(g);d=np.array(u);d=-d if d[1]<0 else d;c=tinte(S,'e8d8b4');b=tinte(S,'f8f2e0');P=np.array((x,y))+d*l/2;F=Marco(o,P[0],P[1],d);h=6.2;nave(F,w,l,h,c);dosaguas(F,-w/2,-l,w/2,0,h,2.9,tinte(S,'8c5c4c'),hast=c);F.h('cas_a',0,0,2.2,3.9,.05,200);F.h('cas_v',0,4.3,1.3,2.9,.05,200)
    for s in(-1,1):F.caja(s*w/2-.4,-.3,-.5,s*w/2+.4,h+.8,.4,b,'sillar');piramide(F,s*w/2,-.05,.55,h+.8,h+3.2,b);[(F.sub(s*w/2,0,-t,90*s).h('cas_v',0,1.3,1.3,3.9,.04,170),F.caja(s*w/2-.22*(1-s)-.0,-.3,-t-1.7,s*w/2+.22*(1+s),h-.4,-t-1.3,b,'sillar')) for t in np.arange(1.9,l-.8,3.1)]
    F.caja(-.7,h+2.2,-1.2,.7,h+4.,.1,c,'revoco');F.h('cas_v',0,h+2.3,.9,1.5,.13,120);piramide(F,0,-.55,1.05,h+4.,h+7.4,tinte(S,'8c98a0'));F.caja(-.05,h+7.3,-.6,.05,h+8.2,-.5,'e0c060','metal');F.caja(-.3,h+7.75,-.6,.3,h+7.85,-.5,'e0c060','metal')
@de('sagrado')
def _(o,S): # iglesia del Sagrado Corazon: dos torres con chapitel, roseton y tres puertas
    g=S.hito['sagrado'][0];o.an=cs.solar(g);(x,y),u,l,w=ejes(g);d=np.array(u);d=-d if d[1]<0 else d;c=tinte(S,'ecdcb4');b=tinte(S,'c89c70');bl=tinte(S,'f8f0dc');P=np.array((x,y))+d*l/2;F=Marco(o,P[0],P[1],d);w=min(w,12.4);h1,h2=5.6,9.
    F.caja(-w/2,-.4,-l,w/2,h1,-.5,c,'revoco');F.caja(-w*.27,h1,-l+.5,w*.27,h2,-.5,c,'revoco');dosaguas(F,-w*.27,-l+.5,w*.27,-.4,h2,2.5,tinte(S,'a85840'),hast=c)
    for s in(-1,1):F.cara([(s*(w/2+.3),h1-.1,-l),(s*(w/2+.3),h1-.1,-.5),(s*w*.27,h1+1.5,-.5),(s*w*.27,h1+1.5,-l)][::s],tinte(S,'a85840'),'teja',1);[(F.sub(s*w/2,0,-t,90*s).h('sag_v',0,1.3,1.3,3.3,.04,190),F.sub(s*w*.27,0,-t,90*s).h('sag_v',0,h1+1.3,1.,1.9,.04,190),F.caja(s*w/2-.18,-.3,-t-1.6,s*w/2+.18+.1,h1-.3,-t-1.2,b,'ladrillo')) for t in np.arange(2.6,l-1.2,2.9)]
    F.caja(-w*.28,-.4,-.6,w*.28,h2+1.2,.25,c,'revoco');F.cara([(-w*.28,h2+1.2,.25),(w*.28,h2+1.2,.25),(0,h2+3.4,.25),(0,h2+3.4,.25)],c,'revoco');F.h('sag_p',0,0,2.7,4.,.3,200);F.h('sag_r',0,5.,2.9,2.9,.3,230);F.caja(-w*.28,4.3,.2,w*.28,4.6,.42,bl);F.caja(-w*.28,h2-.5,.2,w*.28,h2-.2,.42,b,'ladrillo')
    for s in(-1,1):
        G=F.sub(s*(w/2-1.35),0,-1.1);r=1.45;G.caja(-r,-.4,-r,r,11.,r,c,'revoco');[G.caja(-r-.1,y,-r-.1,r+.1,y+.25,r+.1,bl if y<9 else b,'liso' if y<9 else 'ladrillo') for y in(4.3,7.6,10.8)]
        for a in(0,90,180,270):E=G.sub(0,0,0,a);E.h('sag_v',0,4.8,1.2,2.5,r+.03,170);E.h('ay_l',0,8.,1.7,2.7,r+.03,120);E.cara([(-r,11.,r),(r,11.,r),(0,12.9,r),(0,12.9,r)],c,'revoco')
        G.h('sag_p',0,0,1.7,3.,r+.04,160);piramide(G,0,0,r*1.35,11.2,16.6,tinte(S,'98705c'),'teja',8);G.caja(-.05,16.4,-.05,.05,17.6,.05,'e0c060','metal');G.caja(-.3,17.,-.05,.3,17.12,.05,'e0c060','metal')
@de('mezquita')
def _(o,S): # Mezquita Central: torres en las esquinas, arcos de herradura y almenas escalonadas
    g=S.hito['mezquita'][0];c=tinte(S,'f4eedc');v=tinte(S,'3c8c64');b=tinte(S,'fffaf0');H=7.6;caras(o,g,H,c,pisos=(('mez_v',.8,2.5,1.5),('mez_v',4.1,2.7,1.5)),corn=(3.8,),paso=2.3,bl=b,pre='');cs.tapas(o,g,H+.02,tinte(S,'b8a890'),'azotea')
    for q,n,L in cs.aristas(g):
        F=Marco(o,q[0],q[1],n);k=max(1,int(L/.95));[(F.caja((i+.5)*L/k-.3,H+.1,-.2,(i+.5)*L/k+.3,H+.55,.05,b),F.caja((i+.5)*L/k-.14,H+.55,-.2,(i+.5)*L/k+.14,H+.95,.05,b)) for i in range(k)]
    q,n,L=cara_a(g,(-.45,.89),8);F=Marco(o,q[0],q[1],n).sub(L/2);F.caja(-2.6,-.4,-1.5,2.6,H+1.7,.5,c,'revoco');F.h('mez_p',0,0,3.3,4.9,.54,220);F.h('mez_c',0,5.3,4.4,1.1,.54);F.h('mez_v',0,6.5,1.4,2.2,.54,180);[F.caja(u-.3,H+1.7,-.1,u+.3,H+2.3,.5,b) for u in np.arange(-2.3,2.4,.92)]
    for s in(-1,1):
        G=F.sub(s*(L/2-1.2),0,-.9);G.cil(0,0,1.75,-.4,H+2.4,c,'revoco',8);G.cil(0,0,1.95,H+2.2,H+2.5,b,'liso',8);G.cil(0,0,1.3,H+2.5,H+4.7,c,'revoco',8);[G.sub(0,0,0,a+22.5).h('mez_v',0,H+2.7,.85,1.8,1.22,160) for a in range(0,360,45)];[G.sub(0,0,0,a+22.5).h('mez_v',0,4.3,1.1,2.4,1.64,160) for a in range(0,360,90)];G.cil(0,0,1.45,H+4.7,H+4.95,b,'liso',8);G.cupula(0,0,1.25,H+4.95,v,1.1,8,4);G.cil(0,0,.06,H+6.2,H+7.3,'e0c060','metal',4)
    for s in(-1,0,1): # lucernarios y patio de las abluciones
        for w in(4.6,8.4):
            C=F.sub(s*3.3,0,-w)
            if not g.buffer(-1.3).contains(Point(C.x,C.z)):continue
            if s==0 and w>5:C.cil(0,0,1.5,H,H+.9,c,'revoco',8);[C.sub(0,0,0,a_).h('mez_v',0,H+.1,.7,.8,1.42,170) for a_ in range(0,360,45)];C.cupula(0,0,1.5,H+.9,v,.9,8,4,'teja');C.cil(0,0,.05,H+2.2,H+2.9,'e0c060','metal',4)
            else:C.caja(-.95,H,-.95,.95,H+.45,.95,b,'revoco');C.caja(-.8,H+.45,-.8,.8,H+.62,.8,tinte(S,'88b8c8'),'metal');C.caja(-.95,H+.45,-.04,.95,H+.7,.04,v);C.caja(-.04,H+.45,-.95,.04,H+.7,.95,v)
    G=F.sub(L/2-3.,0,-min(9.,ejes(g)[3]*.6));G.caja(-1.5,H,-1.5,1.5,14.6,1.5,c,'revoco');[(G.sub(0,0,0,a).h('mez_c',0,13.1,2.7,1.,1.53),G.sub(0,0,0,a).h('mez_v',0,9.6,1.4,2.8,1.53,170)) for a in(0,90,180,270)];[G.caja(x-.25,14.6,z-.25,x+.25,15.3,z+.25,b) for x in(-1.25,0,1.25) for z in(-1.25,0,1.25) if x or z];G.caja(-.8,14.6,-.8,.8,16.6,.8,c,'revoco');G.cupula(0,0,.85,16.6,v,1.1,8,3);G.cil(0,0,.05,17.4,18.4,'e0c060','metal',4)
# ------------------------------------------------------------- puerto
@de('torres')
def _(o,S): # Torres V Centenario: dos torres unidas arriba por el platillo
    w=tinte(S,'dcdcd8');H=19.;az=tinte(S,'5c7488')
    for g in S.hito['torre']:
        caras(o,g,H,w,'hormi',zoc=None,pisos=[('tor_t',1.+i*2.1,1.95,2.4) for i in range(8)],paso=2.4,bl=tinte(S,'f0f0ec'),pre='',lis=1.6,luz=.5,corn=[.9+i*2.1 for i in range(9)]);cs.tapas(o,g,H+.02,tinte(S,'a8a8a4'),'grava')
    for g in S.hito['torres']:caras(o,g,5.2,tinte(S,'b08c70'),'hormi',zoc=None,pisos=(('vid',.3,1.9,2.3),('vid',2.9,1.7,2.3)),paso=2.4,bl=tinte(S,'c8a888'),pre='');cs.tapas(o,g,5.22,tinte(S,'c8b8a8'),'grava')
    e=S.hito['torres'][0].centroid;o.an=cs.solar(S.hito['torres'][0]);F=Marco(o,e.x,e.y,(0,1));F.cil(0,0,2.4,5.,H-1.,tinte(S,'c8ccd0'),'hormi',10);F.cil(0,0,3.6,H-1.4,H+.5,w,'hormi',20,8.2);F.cil(0,0,8.4,H+.5,H+.9,az,'liso',20);F.cil(0,0,8.,H+.9,H+2.5,tinte(S,'a8c0cc'),'liso',20);F.cil(0,0,8.6,H+2.5,H+3.1,az,'liso',20,ca=tinte(S,'8c98a0'));F.cil(0,0,4.,H+3.,H+3.7,tinte(S,'98a4ac'),'hormi',14)
    [F.sub(0,0,0,a+9).h('tor_v',0,H+.9,2.4,1.6,7.95,210) for a in range(0,360,18)];[F.cil(u,0,.12,H+3.6,H+8.6,'d8d8d8','metal',4,.05) for u in(-1.6,1.6)]
@de('estacion')
def _(o,S):
    for g in S.hito['estacion']:caras(o,g,6.4,tinte(S,'e8ecec'),'hormi',zoc=None,pisos=(('vid',.4,2.6,2.6),('vid',3.3,2.6,2.6)),paso=2.8,bl=tinte(S,'3c74a4'),pre='');cs.tapas(o,g,6.42,tinte(S,'ccd4d8'),'grava');(x,y),u,l,w_=ejes(g);P=Marco(o,x,y,(-u[1],u[0]));[P.caja(k-3.,6.4,-6.,k+3.,7.5,6.,tinte(S,'f0f4f4'),'hormi') for k in(-24,-8,8,24) if g.contains(Point(P(k,0,0)[0],P(k,0,0)[2]).buffer(5))]
@de('mantelete')
def _(o,S):
    for g in S.hito['mantelete']:
        H=4.2;c=tinte(S,'f0dca8');caras(o,g,H,c,pisos=(('arc_h',0,3.3,2.1),),paso=2.6,bl=tinte(S,'fbf6e8'),pre='');(x,y),u,l,w=ejes(g);d=np.array(u);P=np.array((x,y))+d*l/2;F=Marco(o,P[0],P[1],d);dosaguas(F,-w/2,-l,w/2,0,H,1.7,tinte(S,'b85c3c'),hast=c)
@de('deposito')
def _(o,S): # deposito de mineral y su cargadero sobre arcos, que entra en el agua
    c=tinte(S,'b88c64');b=tinte(S,'d8b890')
    for g in S.hito['deposito']:caras(o,g,5.2,c,'sillar',zoc=None,pisos=(('arc_h',0,3.9,2.5),),paso=3.1,bl=b,pre='');cs.tapas(o,g,5.22,tinte(S,'a8886c'),'grava')
    import plano as pl;a,e=np.array(pl.cas(*CARG[0])),np.array(pl.cas(*CARG[1]));d=e-a;L=np.hypot(*d);d/=L;n=(-d[1],d[0]);k=max(3,int(L/4.6));o.an=(*((a+e)/2),*(d*L/2),1.9)
    if n[1]<0:n=(-n[0],-n[1])
    F=Marco(o,a[0],a[1],n)
    if abs(F(1,0)[0]-a[0]-d[0])>.01:F=Marco(o,e[0],e[1],n)
    F.caja(0,4.5,-1.8,L,5.5,1.8,c,'sillar',ca=tinte(S,'a8886c'));F.caja(0,5.4,1.7,L,6.,1.95,b,'sillar');F.caja(0,5.4,-1.95,L,6.,-1.7,b,'sillar')
    for i in range(k+1):u=min(L-.7,max(.7,i*L/k));F.caja(u-.7,-1.2,-1.8,u+.7,4.6,1.8,c,'sillar')
    for i in range(k):
        u0,u1=i*L/k+.7,(i+1)*L/k-.7;w=u1-u0
        for t in range(5): # dovelas del arco
            for f in(1.8,-1.8):a0,a1=t/5*np.pi,(t+1)/5*np.pi;P=[(u0+w/2-np.cos(a0)*w/2,2.4+np.sin(a0)*2.05,f),(u0+w/2-np.cos(a1)*w/2,2.4+np.sin(a1)*2.05,f),(u0+w/2-np.cos(a1)*w/2,4.55,f),(u0+w/2-np.cos(a0)*w/2,4.55,f)];F.cara(P if f>0 else P[::-1],b,'sillar')
    for u in np.arange(1.2,L-.8,2.3):F.caja(u-.1,5.5,-.9,u+.1,7.6,-.7,'5c4438','metal');F.caja(u-.1,5.5,.7,u+.1,7.6,.9,'5c4438','metal')
    F.caja(.6,7.5,-1.,L-.4,7.8,1.,'6c5040','metal')
# ------------------------------------------------------------- Melilla la Vieja
@de('concepcion')
def _(o,S):
    g=S.hito['concepcion'][0];o.an=cs.solar(g);(x,y),u,l,w=ejes(g);d=np.array(u);d=-d if d[1]<0 else d;c=tinte(S,'f4e8cc');b=tinte(S,'d0a878');P=np.array((x,y))+d*l/2;F=Marco(o,P[0],P[1],d);w*=.82;h=6.6;F.caja(-w/2,-.4,-l,w/2,4.6,0,c,'revoco');F.caja(-w*.28,4.6,-l,w*.28,h,0,c,'revoco');dosaguas(F,-w*.28,-l,w*.28,0,h,2.1,tinte(S,'b86040'),hast=c)
    for s in(-1,1):F.cara([(s*(w/2+.3),4.5,-l),(s*(w/2+.3),4.5,0),(s*w*.28,5.9,0),(s*w*.28,5.9,-l)][::s],tinte(S,'b86040'),'teja',1);[F.sub(s*w/2,0,-t,90*s).h('s_arco',0,1.6,1.1,1.9,.03,140) for t in np.arange(2.4,l-1,3.2)]
    F.caja(-2.,-.3,0,2.,5.,.35,b,'sillar');F.h('sag_p',0,0,2.3,3.5,.39,180);F.h('ay_o',0,5.1,1.4,2.,.05,180);G=F.sub(w/2-1.3,0,-1.3);r=1.5;G.caja(-r,-.4,-r,r,9.6,r,c,'revoco');[G.caja(-r-.1,y,-r-.1,r+.1,y+.25,r+.1,b,'sillar') for y in(4.5,7.,9.4)];[G.sub(0,0,0,a).h('ay_l',0,7.3,1.5,2.1,r+.03) for a in(0,90,180,270)];G.cupula(0,0,r*.95,9.65,tinte(S,'b86040'),1.,8,3,'teja');G.cil(0,0,.05,11.,12.,'e0c060','metal',4);G.caja(-.28,11.45,-.05,.28,11.57,.05,'e0c060','metal')
def puerta(o,S,nm,d,H,torr=1,cel='arc_h'): # portada de piedra en una muralla
    b=next(b for b in S.ed if b['n']==nm);o.an=cs.pan(b['g']);q,n,L=cara_a(b['g'],d,3.);c=tinte(S,'d4b080');cl=tinte(S,'e8cca0');F=Marco(o,q[0],q[1],n).sub(L/2);w=min(3.4,L/2);F.caja(-w,-.4,-1.,w,H,.6,c,'sillar',ca=cl);F.h(cel,0,0,2.9,4.1,.64);F.h('esc',0,4.4,1.5,1.9,.64);F.caja(-w-.1,H-.4,-1.,w+.1,H-.1,.8,cl,'sillar');[F.caja(u-.33,H,-.3,u+.33,H+.75,.6,cl,'sillar') for u in np.arange(-w+.35,w,1.05)]
    if torr:
        for s in(-1,1):G=F.sub(s*(w+1.1),0,-.3);G.cil(0,0,1.9,-.4,H+1.1,c,'sillar',10);G.cil(0,0,2.1,H+.8,H+1.2,cl,'sillar',10);[G.sub(0,0,0,a).caja(-.33,H+1.2,1.5,.33,H+1.95,2.05,cl,'sillar') for a in range(0,360,45)];G.h('s_saet',0,2.4,.8,1.6,1.9)
    return F
@de('santiago')
def _(o,S):puerta(o,S,'Puerta de Santiago',(-.6,.8),7.6)
@de('vela')
def _(o,S):
    b=next(b for b in S.ed if b['n']=='Torre de la Vela');o.an=cs.pan(b['g']);p=b['g'].centroid;F=Marco(o,p.x,p.y,(-.45,.89));c=tinte(S,'d0ac7c');cl=tinte(S,'e8cca0');F.cil(0,0,3.,4.,11.2,c,'sillar',12);F.cil(0,0,3.3,10.9,11.5,cl,'sillar',12);[F.sub(0,0,0,a).caja(-.36,11.5,2.6,.36,12.4,3.25,cl,'sillar') for a in range(0,360,30)];F.caja(-1.5,11.4,-.35,1.5,14.4,.35,tinte(S,'f4e8cc'),'revoco');F.h('ay_l',0,11.8,1.5,2.,.38);F.cara([(-1.7,14.4,.4),(1.7,14.4,.4),(0,15.7,.4),(0,15.7,.4)],tinte(S,'f4e8cc'),'revoco');[F.sub(0,0,0,a).h('s_saet',0,7.,.8,1.7,2.95) for a in(0,90,180,270)]
@de('faro')
def _(o,S): # como en la foto: casa cuadrada de piedra parda, dos plantas, balaustrada clara y la torrecilla blanca con su linterna
    import plano as pl;x,y=pl.cas(548,-202);F=Marco(o,x,y,(-.45,.89));o.an=(x,y,.89*3.6,.45*3.6,3.6);c=tinte(S,'7c5c50');b=tinte(S,'f0ead8');r=3.6;H=7.4
    F.caja(-r,-.4,-r,r,H,r,c,'sillar',ca=tinte(S,'b8a088'));F.caja(-r-.12,-.3,-r-.12,r+.12,.8,r+.12,tinte(S,'5c4440'),'sillar');F.caja(-r-.1,3.5,-r-.1,r+.1,3.75,r+.1,b,sin='BN');F.caja(-r-.25,H-.2,-r-.25,r+.25,H+.12,r+.25,b)
    for a in(0,90,180,270):
        G=F.sub(0,0,0,a);G.caja(-r-.15,H+.85,r,r+.15,H+1.02,r+.2,b);[G.caja(u-.09,H+.1,r+.02,u+.09,H+.86,r+.16,b) for u in np.arange(-r,r+.1,.6)];[G.caja(s*r-.2,0,r-.2,s*r+.2,H,r+.1,tinte(S,'6c5048'),'sillar') for s in(-1,1)]
        for u in(-2.4,-.8,.8,2.4):
            if a or abs(u)>1:G.h('ay_s',u,.95,1.1,2.3,r+.03,150)
            G.h('ay_t',u,4.3,1.1,2.3,r+.03,170)
    F.h('m_pue',0,0,1.7,3.2,r+.04,200);F.cil(0,-.6,1.5,H,H+2.8,b,'revoco',8);F.cil(0,-.6,1.7,H+2.7,H+2.95,b,'liso',8);F.cil(0,-.6,1.15,H+2.95,H+5.6,tinte(S,'fffaf0'),'revoco',10);F.cil(0,-.6,1.6,H+5.5,H+5.75,b,'liso',12);G=F.sub(0,0,-.6)
    [G.sub(0,0,0,a).caja(-.4,H+6.3,1.45,.4,H+6.4,1.55,'e8e8e8','metal') for a in range(0,360,30)];[G.sub(0,0,0,a).h('s_saet',0,H+.6,.8,1.6,1.42,120) for a in(0,90,180,270)];[G.sub(0,0,0,a).h('ay_o',0,H+3.4,.8,1.3,1.14,120) for a in(0,90,180,270)]
    G.cil(0,0,.85,H+5.75,H+7.4,'ffe8a0','liso',10);[G.sub(0,0,0,a).caja(-.05,H+5.75,.82,.05,H+7.4,.9,'5c6468','metal') for a in range(0,360,36)];G.cil(0,0,1.05,H+7.4,H+7.6,b,'liso',10);G.cupula(0,0,.95,H+7.6,tinte(S,'a8b0b0'),.8,10,3,'metal');G.cil(0,0,.05,H+8.3,H+9.6,'a0a0a0','metal',4)
# ------------------------------------------------------------- otros
@de('toros')
def _(o,S): # Plaza de Toros: blanca con ribetes amarillos, dos pisos de arcos
    import plano as pl
    if 'toros' not in S.hito:print('sin solar: toros');return
    g=S.hito['toros'][0];o.an=cs.solar(g);e=g.centroid;r=np.sqrt(g.area/np.pi);N=28;c=tinte(S,'f8f4ea');am=tinte(S,'dca438');te=tinte(S,'c87850');h1,H=3.9,7.4;F=Marco(o,e.x,e.y,(0,1));A=lambda i,R,y:(np.sin(2*np.pi*i/N)*R,y,np.cos(2*np.pi*i/N)*R)
    for i in range(N):
        F.cara([A(i,r,-.4),A(i+1,r,-.4),A(i+1,r,H),A(i,r,H)],c,'revoco');F.cara([A(i,r-1.6,H+.1),A(i+1,r-1.6,H+.1),A(i+1,r+.3,H+.1),A(i,r+.3,H+.1)][::-1] if 0 else [A(i,r+.3,H),A(i+1,r+.3,H),A(i+1,r-2.,H+.9),A(i,r-2.,H+.9)],te,'teja',1)
        for k in range(7):R0,R1=r-2.-k*1.0,r-3.-k*1.0;y=H-.2-k*.85;F.cara([A(i,R1,y),A(i+1,R1,y),A(i+1,R0,y),A(i,R0,y)][::-1],tinte(S,'e4d8c4'),'hormi',1);F.cara([A(i+1,R1,y-.85),A(i,R1,y-.85),A(i,R1,y),A(i+1,R1,y)],c if k%2 else te,'liso',1)
        R=r-9.;F.cara([A(i+1,R-.9,0),A(i,R-.9,0),A(i,R-.9,1.3),A(i+1,R-.9,1.3)],tinte(S,'b03428'),'madera',1);F.cara([A(i,0.01,.12),A(i+1,0.01,.12),A(i+1,R,.12),A(i,R,.12)][::-1],tinte(S,'e4bc70'),'liso',1)
        G=F.sub(0,0,0,360*(i+.5)/N);R=r*np.cos(np.pi/N);a=2*r*np.sin(np.pi/N);G.h('arc_h',0,0,min(2.5,a-.5),3.2,R+.03);G.h('mez_v',0,4.3,min(1.8,a-.6),2.5,R+.03,150);G.caja(-a/2,h1-.15,R,a/2,h1+.2,R+.2,am,sin='BN');G.caja(-a/2,H-.35,R,a/2,H,R+.25,am,sin='BN');G.caja(a/2-.18,0,R-.02,a/2+.18,H,R+.16,am,sin='BN')
    G=F.sub(0,0,0,-30);R=r+.3;G.caja(-3.4,-.4,R-2.4,3.4,H+1.3,R+.8,c,'revoco');G.h('arc_h',0,0,3.,4.4,R+.84);[G.h('arc_h',s*2.4,0,1.5,3.1,R+.84) for s in(-1,1)];G.caja(-3.6,H+1.2,R-2.5,3.6,H+1.6,R+1.,am);G.cara([(-2.4,H+1.6,R+.8),(2.4,H+1.6,R+.8),(0,H+3.3,R+.8),(0,H+3.3,R+.8)],c,'revoco');G.h('reloj',0,H+.9,1.7,2.3,R+.86,160);G.h('mez_v',-2.2,4.7,1.4,2.4,R+.84,150);G.h('mez_v',2.2,4.7,1.4,2.4,R+.84,150);G.h('mez_v',0,4.9,1.6,2.7,R+.84,150)
    for s in(-1,1):G.caja(s*3.4-.9,H+1.2,R-1.4,s*3.4+.9,H+3.,R+.5,c,'revoco');G.cupula(s*3.4,R-.45,.95,H+3.,am,1.,8,3)
# edificios con nombre y fachada propia: celdas de cada planta
E_={'Gran Teatro Kursaal':('f0e4cc','c89058',(('ay_s',.6,2.6,1.6),('cin_v',4.2,2.7,1.4),('cin_v',7.3,2.4,1.4)),10.8,'rot0'),'Monumental Cinema Sport':('f2ead8','8c98a0',(('m_pue',.0,3.,1.6),('cin_v',3.9,3.3,1.3),('cin_v',7.4,2.7,1.3)),11.4,'rot1'),'Casa de Yamín Benarroch':('f0d8a0','f8f4ec',(('ay_s',.5,2.6,1.5),('sin_v',3.9,2.8,1.5),('sin_v',7.0,2.6,1.5)),10.2,None),'Antiguo Edificio de Correos':('e8d8b0','f4ecd8',(('ay_s',.6,2.5,1.6),('ay_b',3.9,2.7,1.6),('ay_t',7.0,2.2,1.5)),10.,None),'Mercado Central':('f4e4c0','c8603c',(('arc_h',0,3.3,2.),('ay_t',4.2,2.2,1.9)),7.2,None),'Mercado del Real':('f4ecd8','c8603c',(('arc_h',0,3.1,2.),),4.8,None),'Casino Español':('ecc890','f8f0e0',(('ay_s',.5,2.6,1.5),('mez_v',3.9,2.8,1.5),('mez_v',7.,2.5,1.5)),10.1,None),'Hospital del Rey':('ecdcb8','c8a070',(('s_arco',.8,1.9,1.1),('v_ven0',3.9,1.6,1.1)),6.4,None),'Museo Militar':('ecdcb8','c8a070',(('s_arco',.8,1.9,1.1),),3.8,None),'Comandancia General de Melilla':('ecc878','fbf4e0',(('ay_s',.6,2.5,1.5),('ay_b',3.9,2.7,1.5),('ay_t',7.,2.1,1.4)),9.8,None)}
def ajusta2(b):
    if b['n'] in E_:b['mon']=1;b['H']=E_[b['n']][3]
@de('varios')
def _(o,S):
    for b in S.ed:
        q=E_.get(b['n'])
        if not q:continue
        g=b['g'];c,bl,pi,H,ro=q;c,bl=tinte(S,c),tinte(S,bl);caras(o,g,H,c,pisos=pi,corn=[p[1]-.3 for p in pi[1:]],paso=2.3,bl=bl,pil=bl if len(pi)==3 else None);cs.azotea(o,g,H,tinte(S,'c8b49c'),c,bl)
        if ro=='rot0':
            te=tinte(S,'d08048');q_,n,L=cara_a(g,(.63,-.78),6);F=Marco(o,q_[0],q_[1],n).sub(L/2);F.caja(-4.,-.3,-.6,4.,H+.8,.5,c,'revoco');F.caja(-1.9,3.9,.5,1.9,4.2,1.4,bl);F.h('bar4',0,4.2,3.8,2.4,1.36,rec=(0,0,1,.45))
            for i in range(9):a0,a1=i/9*np.pi,(i+1)/9*np.pi;f=lambda a,r:(-np.cos(a)*r,6.+np.sin(a)*r*.95,.56);F.cara([f(a0,2.15),f(a1,2.15),f(a1,2.5),f(a0,2.5)],te);F.cara([(-np.cos(a0)*4.,H+.8,.5),(-np.cos(a1)*4.,H+.8,.5),(-np.cos(a1)*4.,H+.8+np.sin(a1)*1.9,.5),(-np.cos(a0)*4.,H+.8+np.sin(a0)*1.9,.5)],c,'revoco');F.cara([(-np.cos(a1)*4.,H+.8+np.sin(a1)*1.9,-.5),(-np.cos(a0)*4.,H+.8+np.sin(a0)*1.9,-.5),(-np.cos(a0)*4.,H+.8+np.sin(a0)*1.9,.6),(-np.cos(a1)*4.,H+.8+np.sin(a1)*1.9,.6)],te,'liso',1)
            [F.h('ay_t',u,4.3,1.15,3.2,.55,210) for u in(-1.2,0,1.2)];F.h('ay_o',0,6.,3.4,2.,.57,220);F.h('rot0',0,H-2.3,4.6,1.1,.58,240);[F.h('m_ven3',u,H-1.,.7,1.1,.55,150) for u in(-2.4,-1.2,0,1.2,2.4)];[F.h('gar0',u,0,1.9,2.9,.55) for u in(-2.1,0,2.1)]
            for u in(-4.,4.):F.caja(u-.5,-.3,-.6,u+.5,H+1.6,.75,c,'revoco');F.caja(u-.6,H+1.5,-.7,u+.6,H+1.8,.85,te);piramide(F,u,.05,.6,H+1.8,H+2.9,te,n=6)
            [F.caja(-4.5,y,.4,4.5,y+.18,.8,te) for y in(3.4,)]
        elif ro:
            g2=tinte(S,'7c8c98');q_,n,L=cara_a(g,(-.45,.89),6);F=Marco(o,q_[0],q_[1],n).sub(L/2);F.caja(-3.4,-.3,-.5,3.4,H+2.,.5,c,'revoco');F.caja(-2.4,H+2.,-.5,2.4,H+2.9,.5,c,'revoco');F.caja(-1.4,H+2.9,-.5,1.4,H+3.7,.5,c,'revoco');F.caja(-3.5,3.2,.4,3.5,3.6,2.,g2);F.h('rot1',0,3.66,6.2,1.3,1.8,240);[F.h('m_pue',u,0,1.7,3.1,.55,220) for u in(-2.1,0,2.1)];[F.h('cin_v',u,5.,1.3,H-4.6,.55,190) for u in(-1.8,0,1.8)];[F.caja(u-.16,3.6,.45,u+.16,H+(3.9 if abs(u)<1 else 2.9 if abs(u)<2.5 else 2.2),.8,g2) for u in(-3.2,-.9,.9,3.2)]
@de('iglesias')
def _(o,S): # parroquias y mezquitas de barrio, con su espadana o su alminar
    for b in S.ed:
        n_=b['n'] or ''
        if b['k'] or not any(w in n_ for w in('Parro','Basílica','Capilla de San','Mezquita ','Iglesia')):continue
        g=b['g'];o.an=cs.pan(g);e=g.representative_point();q,n,L=cara_a(g,(-.45,.89),2.5);F=Marco(o,q[0],q[1],n).sub(L/2);H=b['H'];c=tinte(S,'f8f4ec');b_=tinte(S,'e0ac3c')
        if 'Mezquita' in n_:
            G=F.sub(0,0,-1.6);G.caja(-1.2,H-1,-1.2,1.2,H+5.4,1.2,c,'revoco');[(G.sub(0,0,0,a).h('mez_v',0,H+2.,1.2,2.3,1.23,150),G.sub(0,0,0,a).h('mez_c',0,H+4.5,2.1,.8,1.23)) for a in(0,90,180,270)];[G.caja(x-.2,H+5.4,z-.2,x+.2,H+6.,z+.2,c) for x in(-1,0,1) for z in(-1,0,1) if x or z];G.cupula(0,0,.8,H+5.4,tinte(S,'3c8c64'),1.2,8,3);F.h('mez_p',0,0,2.2,3.3,.06,200)
        else:F.caja(-1.9,-.3,-.5,1.9,H+1.,.3,c,'revoco');F.caja(-1.9,-.3,.3,1.9,1.,.36,b_);[F.caja(s_*1.9-.18,1.,.1,s_*1.9+.18,H+1.1,.38,b_) for s_ in(-1,1)];F.h('sag_p',0,0,2.1,3.3,.34,190);F.h('sag_r',0,H-1.6,1.6,1.6,.34,180);F.caja(-1.2,H+1.,-.3,1.2,H+3.4,.3,c,'revoco');F.h('ay_l',0,H+1.3,1.2,1.8,.33);F.cara([(-1.4,H+3.4,.33),(1.4,H+3.4,.33),(0,H+4.6,.33),(0,H+4.6,.33)],b_,'revoco');F.caja(-.05,H+4.5,-.05,.05,H+5.6,.05,'e0c060','metal');F.caja(-.3,H+5.,-.05,.3,H+5.12,.05,'e0c060','metal')
# ------------------------------------------------------------- torreones y remates de las casas modernistas con nombre, segun las fotos
def torreon(o,g,d,H,c,bl,cu,tipo='cupula',r=1.7,piso=3.3,hf=2.65,S=None): # cuerpo redondo en la esquina que mira hacia d
    o.an=cs.pan(g);d=np.array(d,float);d/=np.hypot(*d);P=np.array(g.minimum_rotated_rectangle.exterior.coords)[:4];e=np.array(g.centroid.coords[0]);p=max(P,key=lambda q:(q-e)@d);p=np.array(shapely.ops.nearest_points(g,Point(*p))[0].coords[0]);p=p+(e-p)/np.hypot(*(e-p))*r*.75
    F=Marco(o,p[0],p[1],tuple(d));F.cil(0,0,r,-.4,piso,c,'revoco',12);y=piso
    while y<H-.6:
        F.cil(0,0,r+.28,y-.12,y+.12,bl,'liso',12);F.cil(0,0,r+.12,y,min(H,y+hf),c,'revoco',12);[F.sub(0,0,0,a).h('mir',0,y+.15,1.0,min(hf,H-y)-.3,r+.12,170) for a in range(-105,106,30)];y+=hf
    F.cil(0,0,r+.4,H-.1,H+.2,bl,'liso',12);F.cil(0,0,r-.1,H+.2,H+2.,c,'revoco',12);[F.sub(0,0,0,a).h('m_ven3',0,H+.45,.75,1.35,r-.08,150) for a in range(0,360,45)];F.cil(0,0,r+.15,H+1.95,H+2.2,bl,'liso',12)
    if tipo=='cresta': # corona abierta con un arco, como la del Telegrama
        for a in range(-90,91,30):F.sub(0,0,0,a).caja(-.16,H+2.1,r-.3,.16,H+2.9,r+.05,bl)
        for i in range(10):a0,a1=i/10*np.pi,(i+1)/10*np.pi;f=lambda a,q:(-np.cos(a)*q,H+2.2+np.sin(a)*1.7*q/(r+.1),r*.2);[F.cara(Q_,bl,'revoco',1) for Q_ in([f(a0,r-.15),f(a1,r-.15),f(a1,r+.1),f(a0,r+.1)],)]
    elif tipo=='cupula':F.cupula(0,0,r-.1,H+2.2,cu,1.05,12,4,'teja');F.cil(0,0,.08,H+3.8,H+4.8,bl,'metal',4)
    else:F.cil(0,0,r-.1,H+2.2,H+3.,cu,'teja',10,r*.9,tapa=0);F.cil(0,0,r*.9,H+3.,H+5.4,cu,'teja',10,.28);F.cil(0,0,.2,H+5.4,H+5.9,bl,'liso',6,.3);F.cil(0,0,.06,H+5.9,H+7.2,bl,'metal',4)
    return F
TORR={'Casa de David J. Melul':(((1,.6),(-.6,1)),'punta','4c5460'),'Grandes Almacenes La Reconquista':(((-.2,1),(.9,.5)),'punta','b45c38'),'Casa de José García Álvaro':(((-.4,1),),'cupula','5c8454'),'Edificio Metropol':(((.9,.7),),'cupula','a8a070'),'Redacción de El Telegrama del Rif':(((-.5,.9),),'cresta','b89878'),'Casa de Enrique Nieto':(((-.3,1),),'cupula','5c8454'),'Casa de José Morely':(((-.5,1),),'cupula','b0603c'),'Casa de los Cristales':(((-.6,1),),'cupula','6c8c9c')}
@de('torreones')
def _(o,S):
    for b in S.ed:
        q=TORR.get(b['n'])
        if not q:continue
        D,t,cu=q;c=tinte(S,b.get('c','f0e0c0'));bl=tinte(S,BLA);H=b['H']
        if t=='cresta':
            F=torreon(o,b['g'],D[0],H-1.9,c,bl,c,'cresta',1.9,3.3);continue
        for d in D:torreon(o,b['g'],d,H,c,bl,tinte(S,cu),t,1.5)
        if 'Melul' in b['n'] or 'Reconq' in b['n']: # gran arco central con su remate
            q_,n,L=cara_a(b['g'],(D[0][0]+D[-1][0],D[0][1]+D[-1][1]),5);F=Marco(o,q_[0],q_[1],n).sub(L/2);F.caja(-2.,3.3,0,2.,H+.9,.45,c,'revoco');[F.h('mir',u,y,1.2,2.5,.49,190) for u in(-1.25,0,1.25) for y in(3.6,6.2)];F.h('ay_o',0,8.8,3.2,H-8.2,.49,210);F.cil(0,-.05,.1,H+.9,H+2.2,bl,'metal',4)
            for i in range(8):a0,a1=i/8*np.pi,(i+1)/8*np.pi;F.cara([(-np.cos(a0)*2.1,H+.9,.45),(-np.cos(a1)*2.1,H+.9,.45),(-np.cos(a1)*2.1,H+.9+np.sin(a1)*1.3,.45),(-np.cos(a0)*2.1,H+.9+np.sin(a0)*1.3,.45)],c,'revoco')
