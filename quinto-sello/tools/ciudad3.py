"""Version 3.1: las dos ciudades (r la de verdad, a la alterada) sobre el plano real. uso: ciudad3.py r|a|todo [solo=x0,y0,x1,y1 para hacer solo un trozo de las mallas]"""
import sys,os,json,struct,zlib,time,zstandard,numpy as np
from multiprocessing import Pool
from scipy import ndimage as nd
import shapely;from shapely.geometry import Polygon,LineString,Point,box;from shapely.ops import unary_union
import plano as pl;from plano import *
from mundo3 import Obra,CH,MI,SU,ruido,GM
import casas3 as cs;import monum3 as mo
Z=lambda n:REG.index(n)
# ------------------------------------------------------------- sitios de la historia, en metros sobre el plano real
SIT=dict(faro=(536,-176),ayto=(104,22),templo=(-150,-196),toros=(-300,352),kiosco=(-205,58),fuente=(33,62),santiago=(312,-128),marina=(352,-62),d1=(374,-108),d2=(-262,92),d3=(396,-262),d5=(122,-432),s1=(-560,-2480),s2=(-1640,-1180),d4=(150,330),d6=(-84,1700),d7=(-186,-120),d8=(33,10))
CARR=[(-96,18),(-44,672),(-640,-470),(-60,1540),(232,-40),(-1180,-560)]
COA=[(-30,92),(236,8),(-330,470),(-390,-90),(-60,820),(-360,1640),(-700,-560),(60,-640),(-800,-1040),(-1500,-1900),(-1000,300),(560,-20)]
def libre(S,x,y,r=1):
    return 4<=x-r and 4<=y-r and x+r<W-4 and y+r<H-4 and not S.sol[y-r:y+r+1,x-r:x+r+1].any() and not S.occ[y-r:y+r+1,x-r:x+r+1].any()
def huella(S,x,y,L,w,a): # casillas que pisa un rectangulo girado, con centro (x,y)
    c,s=np.cos(a),np.sin(a);r=int(np.hypot(L,w)/2+1.5);X0,Y0=int(x)-r,int(y)-r;yy,xx=np.mgrid[Y0:Y0+2*r+1,X0:X0+2*r+1];u=(xx+.5-x)*c+(yy+.5-y)*s;v=-(xx+.5-x)*s+(yy+.5-y)*c;m=(abs(u)<L/2+.12)&(abs(v)<w/2+.12);return yy[m],xx[m]
def pon(S,n,x,y,ang=0.,sol=True,hu=None,mar=0,luz=0): # x,y en casillas con decimales
    if hu is None:ys,xs=np.array([int(y)]),np.array([int(x)])
    else:ys,xs=huella(S,x,y,*hu)
    if len(xs)==0 or xs.min()<4 or ys.min()<4 or xs.max()>W-5 or ys.max()>H-5:return False
    if S.sol[ys,xs].any() or S.occ[ys,xs].any():return False
    S.props.append((n,x*16,y*16,ang))
    if sol:S.sol[ys,xs]=True
    x0,x1,y0,y1=xs.min()-mar,xs.max()+mar+1,ys.min()-mar,ys.max()+mar+1;S.occ[y0:y1,x0:x1]=True
    if luz:S.luces.append((x*16,y*16-34,luz))
    return True
def cerca(S,x,y,r=1,k=40,ok=None): # casilla despejada mas cercana
    b=None
    for d in range(0,k):
        for i in range(-d,d+1):
            for j in((-d,d) if abs(i)<d else range(-d,d+1)):
                a,c=int(x)+i,int(y)+j
                if libre(S,a,c,r) and (ok is None or ok(a,c)) and (b is None or i*i+j*j<b[0]):b=(i*i+j*j,a,c)
        if b and b[0]<=d*d:return b[1:]
    return b[1:] if b else None
def prepara(al):
    S=pl.carga(al);ed_=[b['g'] for b in S.ed];ar_=shapely.STRtree(ed_)
    def baja(b): # una caseta suelta no tiene cinco pisos, y un solar estrecho no es una torre
        g=b['g']
        if b['st']=='S' or b['n_']<2 or g.area>34:return
        r=g.minimum_rotated_rectangle.exterior.coords;m=min(np.hypot(r[1][0]-r[0][0],r[1][1]-r[0][1]),np.hypot(r[2][0]-r[1][0],r[2][1]-r[1][1]));pe=g.exterior.length if g.geom_type=='Polygon' else g.length
        pega=sum(g.boundary.intersection(ed_[j].buffer(.3)).length for j in ar_.query(g.buffer(.3)) if ed_[j] is not g)/max(pe,.1)
        n=b['n_'];mx=(1 if g.area<13 else 2 if g.area<24 else 3) if pega<.22 else max(1,int(m*1.05+.6));k=min(n,mx);b['H']-=(n-k)*cs.ALT[b['st']][1];b['n_']=k
    S.Z=Z;t=mayoria(S.sue);S.sue_t=t;S.mur=[];cob=S.cob>=.46
    # murallas de Melilla la Vieja y de los fuertes: lineas del plano con su almenado
    rod=[v for v in S.via if v[1] not in('footway','path','cycleway','track')];paso=unary_union([v[0].buffer(v[4]/2+.3,cap_style=2) for v in rod]+[v[0].buffer(1.2) for v in S.via if v[1]=='footway'])
    for r in S.D['infra']:
        if r['c'] in('city_wall',):
            for g in geo(r['g']):
                if g.geom_type=='Polygon':g=LineString(g.exterior.coords)
                if g.geom_type!='LineString' or g.length<2:continue
                for q in(getattr(g.difference(paso),'geoms',None) or [g.difference(paso)]):
                    if q.geom_type=='LineString' and q.length>1.2:S.mur.append(q.simplify(.3))
    L=Lienzo(0)
    for q in S.mur:L.p(q.buffer(.62,cap_style=3,join_style=2),1)
    S.mu=(L.a()>0);cob|=S.mu.reshape(H,Q,W,Q).mean((1,3))>=.30
    S.ter=t.copy();S.oc=cob;mo.solidos(S);S.ter[cob]=EDI;S.rui=np.zeros((H,W),bool)
    # alturas y estilo de cada casa
    HB=np.zeros(len(S.ed)+1,np.float32);r=np.random.default_rng(5)
    for i,b in enumerate(S.ed):
        p=b['g'].representative_point();b['z']=int(S.reg[min(H-1,max(0,int(p.y))),min(W-1,max(0,int(p.x)))]);b['st'],b['n_'],b['H']=cs.alto(b,b['z']);baja(b);mo.ajusta(b)
        if not b['k'] and not b['n'] and b['g'].area<46 and r.random()<.15:b['ruina']=1 # en la otra Melilla estan caidas
        HB[i+1]=b['H']
    for i,b in enumerate(S.ed): # el plano trae trozos de edificio dentro de otros: se dibuja solo el de fuera
        b['den']=not(b['k'] and b['k']!='S') and not b.get('mon') and any(j!=i and ed_[j].area>b['g'].area*1.2 and ed_[j].intersection(b['g']).area>.5*b['g'].area for j in ar_.query(b['g']))
    S.HB=HB;import centro3;centro3.reparte(S)
    if al:altera(S)
    return S
def altera(S): # la otra Melilla: el puerto seco, el Real anegado, grietas y casas caidas
    t=S.ter;yy,xx=np.mgrid[:H,:W];mx,my=met(xx+.5,yy+.5);s=S.sue;Yb=lambda m:np.repeat(np.repeat(m,Q,0),Q,1)
    def cambia(m,c,de):m=m&np.isin(t,de);t[m]=c;M=Yb(m)&np.isin(s,de);s[M]=c
    cambia(dentro(mx,my,[(90,40),(300,-70),(480,60),(470,190),(330,260),(620,420),(900,760),(700,960),(260,900),(180,520),(70,300)]),ARE,(MAR,ORI))
    m=(S.reg==Z('real'))&dentro(mx,my,[(-420,1560),(60,1500),(150,1800),(-250,1960)])&~dentro(mx,my,[(-150,1470),(-20,1470),(-20,1722),(-150,1722)]);cambia(m,RIO,(CAR,));cambia(S.reg!=Z('acantilados'),SEN,()) 
    for i,b in enumerate(S.ed):
        if b.get('ruina'):
            x0,y0,x1,y1=b['g'].bounds;x0,y0,x1,y1=max(0,int(x0)-1),max(0,int(y0)-1),min(W,int(x1)+2),min(H,int(y1)+2);I=np.s_[y0:y1,x0:x1];J=np.s_[y0*Q:y1*Q,x0*Q:x1*Q];m=S.ido[J]==i+1;s[J][m]=ESC;q=m.reshape(y1-y0,Q,x1-x0,Q).mean((1,3))>=.46;t[I][q]=ESC;S.oc[I][q]=False;S.rui[I]|=q
    L=Lienzo(0)
    def grieta(P,w):
        for a,b in zip(P,P[1:]):
            a,b=np.array(cas(*a)),np.array(cas(*b));n_=max(2,int(np.abs(b-a).max()/1.5));c=[]
            for i in range(n_+1):p=a+(b-a)*i/n_+np.array([3*np.sin(i*.5)+1.5*np.sin(i*1.3),3*np.cos(i*.4)]);c.append((p,w+np.sin(i*.72)*.7))
            for (p,u),(q,v) in zip(c,c[1:]):L.p(LineString([p,q]).buffer((u+v)/2),1)
    grieta([(-900,-700),(-620,-560),(-400,-420),(-250,-330)],2.2);grieta([(-640,520),(-420,640),(-180,760)],2.2);grieta([(-900,1120),(-600,1180),(-300,1230),(-40,1180)],2.2);grieta([(-1500,-1400),(-1000,-1250),(-500,-1150)],2.4)
    s[(L.a()>0)&~np.isin(s,(MAR,ORI))&(S.ido==0)]=VAC;v=(s==VAC).reshape(H,Q,W,Q).mean((1,3))>.5;t[v&(t!=EDI)]=VAC
CP=SU[:16]+['albero']
# ------------------------------------------------------------- suelo a cuatro puntos por casilla
def suelo(S):
    s=S.sue;al=S.al;nz=lambda k,sd,o=3:np.tile(ruido(512,k,sd,o),(H*Q//512+1,W*Q//512+1))[:H*Q,:W*Q].astype(np.float32);rg4=np.repeat(np.repeat(S.reg,Q,0),Q,1)
    LY={ARE:'arena',ROC:'roca',TIE:'tierra',HIE:'hierba',CAR:'asfalto',ACE:'losa',MUE:'hormigon',BOS:'bosque',SEN:'tierra',PIS:'pista',MAT:'seco',JAR:'jardin',EST:'adoquin',ADO:'adoquin',ESC:'escombro'};R_=np.zeros_like(s)
    a,b=nz(11,31,4),nz(26,32,3);NAT=(ARE,TIE,SEN,MAT,HIE,JAR,BOS,ROC) # orillas de los suelos blandos, algo irregulares
    dy=((nz(7,51,3)-.5)*7).astype(np.int8);dx=((nz(7,52,3)-.5)*7).astype(np.int8);yy=np.clip(np.arange(H*Q)[:,None]+dy,0,H*Q-1);xx=np.clip(np.arange(W*Q)[None]+dx,0,W*Q-1);m=np.isin(s,(TIE,MAT,BOS,ROC,ARE,HIE,MAR,ORI));v=s[yy,xx];m&=np.isin(v,(TIE,MAT,BOS,ROC,ARE,HIE,MAR,ORI));s=np.where(m,v,s);del yy,xx,dy,dx,v,m
    for c,n in LY.items():R_[s==c]=8+CP.index(n)
    R_[s==MAR]=0;R_[(s==ORI)|(s==SOM)]=1;R_[s==RIO]=2;R_[s==VAC]=4;L_=lambda n:R_==8+CP.index(n)
    ace=s==ACE;R_[ace&np.isin(rg4,(Z('paseo'),))&(nd.minimum_filter(np.where(s==ARE,0,1).astype(np.uint8),29)==0)]=8+CP.index('paseo')
    mx0,my0=cas(-330,-330);cen=(s==ADO)&np.isin(rg4,(2,3,5));R_[cen]=8+CP.index('plaza');R_[(s==SEN)&(rg4==Z('parque'))]=8+CP.index('albero')
    f=S.ido>0;f|=S.mu;f&=~np.repeat(np.repeat(S.rui,Q,0),Q,1) if al else True;junto=nd.binary_dilation(f,iterations=3)&~f
    # desgaste: poco en la de verdad, mucho en la otra
    duro=np.isin(s,(CAR,ACE,ADO,MUE));u=.86 if not al else .70;R_[duro&(a>u-junto*.06)&~np.isin(rg4,(2,3) if not al else ())]=8+CP.index('maleza');R_[np.isin(s,(HIE,BOS))&(a>.72)]=8+CP.index('tierra');R_[(s==HIE)&(a<.25)]=8+CP.index('seco');R_[(s==TIE)&(b>.52)&(a>.44)]=8+CP.index('seco');R_[(s==TIE)&(a<.24)]=8+CP.index('maleza');R_[(s==MAT)&(a<.28)]=8+CP.index('tierra')
    v=nz(9,41,3);v2=nz(30,42,3);G=np.zeros(s.shape,np.float32);k=np.clip
    for n,e in(('hierba',k((v2-.40)*3.4,0,1)*.9+.12),('seco',k((v2-.30)*3,0,1)*.9+.25),('jardin',k((v2-.5)*2,0,1)*.25+.14),('bosque',k((v-.45)*3,0,1)*.6+.05),('maleza',k((v-.42)*4,0,1)*.9),('tierra',k((v-.70)*5,0,1)*.6)):m=L_(n);G[m]=e[m]
    G[(s==SEN)]=0;G=k(G*127,0,127).astype(np.uint8);G[f]=0;del v,v2
    # pintura de la calzada, a partir de los ejes de las calles de verdad
    P=Lienzo(0);car=s==CAR
    for g,c,n,br,w in S.via:
        if c not in('primary','secondary','tertiary','residential','trunk') or g.length<5 or w<4.3:continue
        for d in np.arange(2.5,g.length-3.4,2.9):
            p,q=g.interpolate(d),g.interpolate(d+1.25);P.d.line([(p.x*Q,p.y*Q),(q.x*Q,q.y*Q)],fill=128,width=1)
    tr=STRtree([v[0] for v in S.via]);ro=[v for v in S.via]
    for r in S.D['infra']: # pasos de cebra
        if r['c']!='crossing':continue
        for g in geo(r['g']):
            p=g if g.geom_type=='Point' else g.interpolate(.5,normalized=True);j=[i for i in tr.query(p.buffer(1.4),'intersects') if ro[i][1] in ANC and ro[i][1] not in('footway','steps','path','cycleway','service','track')]
            if not j:continue
            i=min(j,key=lambda i:ro[i][0].distance(p));l,w=ro[i][0],ro[i][4]
            if l.length<2:continue
            d=l.project(p);a_,b_=l.interpolate(max(0,d-.6)),l.interpolate(min(l.length,d+.6));e=np.array([b_.x-a_.x,b_.y-a_.y]);e/=np.hypot(*e)+1e-9;h=np.array([-e[1],e[0]]);o=np.array([(a_.x+b_.x)/2,(a_.y+b_.y)/2])
            P.d.polygon([tuple((o+e*x+h*y)*Q) for x,y in((-1.1,-w/2),(1.1,-w/2),(1.1,w/2),(-1.1,w/2))],fill=0)
            for y in np.arange(-w/2+.35,w/2-.2,.86):P.d.polygon([tuple((o+e*x+h*z)*Q) for x,z in((-1.,y),(1.,y),(1.,y+.42),(-1.,y+.42))],fill=130)
    pm=P.a();m=(pm>0)&car&(R_==8+CP.index('asfalto'));G[m]=0;bo=car&nd.binary_dilation(~car,iterations=2)&(nz(60,77,2)>.66)&np.isin(rg4,(2,3,5,6,10))&(G<128);G[bo]=0 # desde la 7, la pintura y los bordillos son mallas (calles3.py)
    ag=R_<4;d=nd.distance_transform_edt(ag).astype(np.float32)/Q;G[ag]=np.clip(d[ag]*16,0,255).astype(np.uint8);G[~ag&(G>=128)&(R_!=8+CP.index('asfalto'))]=0
    # se guarda por trozos de 32 casillas, para no cargar la ciudad entera
    nx,ny=-(-W//CH),-(-H//CH);N=CH*Q;A_=np.zeros((ny*N,nx*N,2),np.uint8);A_[:H*Q,:W*Q,0]=R_;A_[:H*Q,:W*Q,1]=G;ix=[];bl=b''
    for y in range(ny):
        for x in range(nx):z=zlib.compress(A_[y*N:(y+1)*N,x*N:(x+1)*N].tobytes(),9);ix+=[len(bl),len(z)];bl+=z
    j=json.dumps(CP).encode();open(GM+('a' if al else 'r')+'_s.dat','wb').write(struct.pack('<IIII',W*Q,H*Q,len(j),nx)+j+struct.pack('<%dI'%len(ix),*ix)+bl);print('suelo KB',len(bl)//1024)
# ------------------------------------------------------------- mobiliario
COCHES=['coche%df'%i for i in range(7)]+['furgo0f','furgo1f']
def amuebla(S):
    al,t,rg=S.al,S.ter,S.reg;S.props=[];S.luces=[];S.puerta={};S.sol=S.oc|np.isin(t,(MAR,VAC,ROC));S.occ=np.zeros((H,W),bool);S.fondo=[];h=hsh
    reserva=lambda x,y,r:S.occ.__setitem__((slice(y-r,y+r+1),slice(x-r,x+r+1)),True)
    # entradas y sitios con nombre
    pu=('ayto','templo','toros','fuente','santiago','marina','faro')
    for n,q in SIT.items():
        if n in('d4','d6','d7','d8') and not al:continue
        x,y=cas(*q)
        if n in('toros','faro'): # la puerta va pegada al edificio, por el lado del sur
            (mx,my),_=mo.SOLO[n];x,y=map(int,cas(mx,my));x-=2 if n=='faro' else 0
            while S.sol[y:y+2,x-1:x+1].any():y+=1
            S.sol[y-1,x-1:x+1]=True;S.occ[y-2:y+4,x-3:x+4]=True;S.puerta[n]=(x,y+1);S.luces.append(((x-1.6)*16,(y+1)*16,2));continue
        if n in pu:c=cerca(S,x,y,2);S.puerta[n]=c;continue
        r=2;c=cerca(S,x,y,r)
        if c is None:print('SIN SITIO',n);continue
        x,y=c
        if n=='kiosco':pon(S,'kiosco',x+.5,y,0,True,(3,2,0),1);S.puerta[n]=(x,y+2);continue
        # entrada: dos por dos, se entra por abajo
        S.props.append((n,(x)*16.,(y)*16.,0.));S.sol[y-1:y+1,x-1:x+1]=True;S.sol[y,x-1:x+1]=False;S.occ[y-3:y+4,x-3:x+4]=True;S.puerta[n]=(x,y+1)
    for i,q in enumerate(CARR):
        c=cerca(S,*cas(*q),2)
        if c:x,y=c;S.props.append(('carrillo',(x+.5)*16,y*16,0.));S.sol[y-1:y+1,x-1:x+2]=True;S.occ[y-2:y+4,x-3:x+4]=True;S.puerta[f'carrillo{i+1}']=(x,y+1)
    if not al:
        for i,q in enumerate(COA):
            c=cerca(S,*cas(*q),2,60,lambda a,b:t[b,a]!=CAR)
            if c is None:print('sin parada',i);continue
            x,y=c;S.props.append(('parada',(x+.5)*16,(y+.5)*16,0.));S.sol[y,x-1:x+2]=True;S.occ[y-2:y+4,x-3:x+4]=True;S.puerta[f'coa{i}']=(x,y+1);S.luces.append(((x-1.5)*16,y*16-34,2))
    PALM=('palmera','palmera2','palmeron');urb=lambda x,y:rg[int(y),int(x)]
    # fuente y jardin de la Plaza de Espana; arboles de verdad, punto a punto y por hileras
    def arbol(x,y,k=0):
        if not(5<x<W-5 and 5<y<H-5):return
        g=urb(x,y);q=h(x*3,y*3,2);fe=cas(33,35);r_=np.hypot(x-fe[0],y-fe[1])
        if r_<28: # la Plaza de España es de palmeras altas
            if r_>8.5 and t[int(y),int(x)]!=CAR:pon(S,'datilera' if q<.55 else 'palmeron',x,y)
            return
        if g in(2,5,4):n=PALM[int(q*3)] if q<.8 or g!=2 else 'ficus'
        elif g==3:n=(*PALM,'palmeron','ficus','jacaranda')[int(q*6)]
        else:n=('platano','jacaranda','ficus','naranjo','palmera')[int(q*5)]
        if t[int(y),int(x)]!=CAR:pon(S,n,x,y)
    for r in S.D['tierra']:
        for g in geo(r['g']):
            if r['c']=='tree' and g.geom_type=='Point':arbol(g.x,g.y)
            elif r['c']=='tree_row' and g.geom_type=='LineString':
                for d in np.arange(1.,g.length,4.2):p=g.interpolate(d);arbol(p.x,p.y)
    # Parque Hernandez: el paseo central de palmeras y las copas a los lados
    x0,y0=cas(-60,40);x1,y1=cas(-388,70)
    for k in np.arange(0,1,.028):
        for s_ in(-1,1):x,y=x0+(x1-x0)*k,y0+(y1-y0)*k+s_*3.1;pon(S,'datilera' if int(k*36)%2 else 'palmeron',x,y)
    ys,xs=np.where(rg==Z('parque'))
    for x,y in zip(xs,ys):
        if t[y,x]==JAR and (x*2+y*3)%7==0 and h(x,y,1)<.70 and libre(S,x,y):q=h(x,y,3);pon(S,('ficus','jacaranda','palmeron','platano','cipres','naranjo','palmera','adelfa','ficus','buganvilla')[int(q*10)],x+.5,y+.5)
        elif t[y,x]==SEN and h(x,y,4)<.035 and libre(S,x,y):pon(S,'banco' if h(x,y,5)<.6 else 'farola2',x+.5,y+.5,[0,np.pi/2][int(h(x,y,6)*2)],luz=0 if h(x,y,5)<.6 else 2)
    fx,fy=cas(33,35)
    for R_,k in((12.5,14),(17.,20)):
        for a in range(k):
            x,y=fx+np.cos((a+.5)*2*np.pi/k)*R_,fy+np.sin((a+.5)*2*np.pi/k)*R_
            if t[int(y),int(x)]==JAR:pon(S,'datilera' if a%3 else 'palmeron',x,y)
    for a in range(24): # parterres de la plaza
        for R_,n in((19.5,'datilera' if a%2 else 'seto'),(14.5,'flores' if a%3 else 'adelfa')):
            x,y=fx+np.cos(a*np.pi/12+.1)*R_,fy+np.sin(a*np.pi/12+.1)*R_
            if t[int(y),int(x)]==JAR:pon(S,n,x,y)
        if a%3==0:x,y=fx+np.cos(a*np.pi/12)*10.5,fy+np.sin(a*np.pi/12)*10.5;pon(S,'banco' if a%2 else 'farola3',x,y,np.pi/2-a*np.pi/12+np.pi,luz=0 if a%2 else 2)
    # calles: farolas, arbolado y coches aparcados, siguiendo el eje
    lit={};vi_=list(S.via);arb_=shapely.STRtree([q[0] for q in vi_]);apar_=[]
    for g,c,n,br,w in S.via:
        if c in('footway','path','track','cycleway','steps','service','unknown','trunk') or g.length<4:continue
        L=g.length;xy=lambda d:(lambda p,q:(p.x,p.y,np.arctan2(q.y-p.y,q.x-p.x)))(g.interpolate(d),g.interpolate(min(L,d+.4)) if d+.4<=L else g.interpolate(L))
        m=g.interpolate(.5,normalized=True)
        if not(5<m.x<W-5 and 5<m.y<H-5):continue
        z=urb(m.x,m.y);lado=1 if h(m.x,m.y,8)<.5 else -1;of=w/2+.62
        for d in np.arange(2.2,L-1.5,4.4):
            x,y,a=xy(d);k=int(d/4.4);s_=lado*(1 if k%2 else -1);X,Y=x-np.sin(a)*of*s_,y+np.cos(a)*of*s_
            if not(5<X<W-5 and 5<Y<H-5) or t[int(Y),int(X)]==CAR:continue
            r=h(X,Y,9);haz=np.arctan2(np.sin(a)*s_,-np.cos(a)*s_) # mirando a la calzada
            yaw=np.arctan2(np.sin(a)*s_,-np.cos(a)*s_)
            if k%3==0:pon(S,'farola2' if z in(2,3) else 'farolav' if z in(4,5,6,10,8) else 'farola1',X,Y,yaw,luz=2)
            elif z in(2,3,5,10,6,7) and r<(.62 if z in(2,5) else .36) and c!='pedestrian':
                n_={2:'naranjo',3:'jacaranda',5:'palmera',10:'platano',6:'naranjo',7:'platano'}[z];pon(S,n_ if r<.5 else 'palmera',X,Y)
            elif r>.965:pon(S,('papelera','senal','macetero','bolardo')[int(r*9999)%4],X,Y,yaw)
            elif .93<r<=.965 and z in(2,3,5,6,10):pon(S,'contenedor_b' if r<.945 else 'banco',X,Y,yaw,True,(1.8,.9,a))
        if c=='pedestrian' or w<4.3 or z==1:
            if c=='pedestrian':
                for d in np.arange(3,L-2,6.5):
                    x,y,a=xy(d);r=h(x,y,12)
                    if r<.5:pon(S,('macetero','banco','terraza0','terraza1','papelera','quiosco_p')[int(r*12)],x-np.sin(a)*1.3,y+np.cos(a)*1.3,a,True,(2,1,a))
            continue
        for s_ in((1,-1) if w>5 else (lado,)): # coches, pegados al bordillo y fuera de los cruces
            for d in np.arange(4.4,L-4.4,4.5):
                x,y,a=xy(d);X,Y=x-np.sin(a)*(w/2-.78)*s_,y+np.cos(a)*(w/2-.78)*s_;r=h(X*2,Y*2,10)
                if r<.42 and 5<X<W-5 and 5<Y<H-5 and t[int(Y),int(X)]==CAR:
                    if w-1.9<2.4:continue
                    pt_=Point(X,Y);ve_=[vi_[j] for j in arb_.query(pt_.buffer(7))]
                    if any(g2 is not g and g2.distance(pt_)<w2/2+1.5 and(g2.distance(Point(g.coords[0]))>.3 and g2.distance(Point(g.coords[-1]))>.3 or min(d,L-d)<w2/2+3.2) for g2,c2,_,_,w2 in ve_ if c2 not in('footway','path','track','cycleway','steps')):continue
                    if any((X-u)**2+(Y-v)**2<16.8 for u,v in apar_):continue
                    apar_.append((X,Y))
                    di=a if s_>0 else a+np.pi;n_=COCHES[int(h(X*3,Y*3,11)*9)]
                    if r<.028:pon(S,'moto',X,Y,-di+np.pi/2,False)
                    else:pon(S,n_,X,Y,-di+np.pi/2,True,(2.7,1.15,a))
    # paradas de taxi, terrazas al pie de las casas, macetas en Melilla la Vieja
    ys,xs=np.where(np.isin(t,(ACE,ADO,MUE,ARE,BOS,MAT,TIE,HIE,JAR,ESC,SEN))&~S.sol&~S.occ)
    for x,y in zip(xs,ys):
        r=h(x,y,1);c=t[y,x];g=rg[y,x]
        if r>.12 and r<.985:continue
        if c in(ACE,ADO):
            pe=S.oc[max(0,y-1):y+2,x-1:x+2].any()
            if g==1:
                if r<.016 and libre(S,x,y):pon(S,'farola1',x+.5,y+.5,luz=2)
                elif r<.05 and pe:pon(S,('macetero','flores','cajas')[int(r*999)%3],x+.5,y+.5)
                elif r>.9975 and libre(S,x,y):pon(S,'canon_p',x+.5,y+.5,r*900)
            elif g in(2,3,5) and r<.012 and pe and libre(S,x,y+1,1):pon(S,'terraza%d'%int(r*160),x+.5,y+1.5,0,True,(2,1,0))
            elif g==7 and r<.010 and libre(S,x,y,1):pon(S,'puesto%d'%(int(r*9999)%4),x+.5,y+.5,0,True,(2,1,0))
            elif r>.9985 and libre(S,x,y,1):pon(S,('banco','flores','macetero')[int(r*30000)%3],x+.5,y+.5)
        elif c==MUE and libre(S,x,y,0):
            if np.isin(t[y-1:y+2,x-1:x+2],AG).any():
                if (x+y)%5==0:pon(S,'bolardo',x+.5,y+.5)
            elif r<.0022 and libre(S,x,y,2) and x>cas(200,0)[0]:pon(S,'contm%d'%(int(r*1e5)%2),x+.5,y+.5,0,True,(4,2,0))
            elif r<.0028 and libre(S,x,y,2):pon(S,'grua',x+.5,y+.5,0,True,(3,2,0))
            elif r<.006:pon(S,'cajas',x+.5,y+.5)
        elif c==ARE and not al and g in(5,10,4):
            if x%4==0 and y%3==0 and r<.11 and libre(S,x,y,1):pon(S,'sombrilla%d'%(int(r*99)%4),x+.5,y+.5)
            elif r<.008 and libre(S,x,y):pon(S,'hamaca',x+.5,y+.5,0,True,(2,1,0))
            elif r>.9995 and libre(S,x,y):pon(S,'socorrista',x+.5,y+.5,0,True,(2,1,0))
        elif c==ARE and r<.008:pon(S,('roca0','roca1','pita')[int(r*3e4)%3],x+.5,y+.5)
        elif c in(HIE,JAR) and r<.07 and libre(S,x,y,1):
            q=h(x,y,3);pon(S,('platano','palmera','pino','adelfa','naranjo','arbusto')[int(q*6)] if r<.05 else ('arbusto','flores','buganvilla','adelfa')[int(q*4)],x+.5,y+.5)
        elif c==MAT and r<.030 and libre(S,x,y):pon(S,('pino2','chumbera_p','pita','arbusto','roca0')[int(r*166)],x+.5,y+.5)
        elif c==TIE and r<.018 and libre(S,x,y):pon(S,('chumbera_p','pita','pino2','roca0','palmera2','arbusto')[int(r*333)],x+.5,y+.5)
        elif c==ESC and r<.05 and libre(S,x,y):pon(S,('roca0','cajas','valla')[int(r*60)],x+.5,y+.5)
        elif c==BOS and (x+(y//3%2)*2)%5<1 and y%3==0 and libre(S,x,y,1):pon(S,('pino','pino2','pino')[int(h(x,y,7)*3)],x+.5,y+.5)
    ys,xs=np.where(t==BOS)
    for x,y in zip(xs,ys):
        if (x+(y//3%2)*2)%4==0 and y%3==0 and h(x,y,15)<.85 and 5<x<W-5 and 5<y<H-5 and libre(S,x,y,1):pon(S,('pino','pino2','pino')[int(h(x,y,7)*3)],x+.5,y+.5)
    # barcos: amarrados a los pantalanes
    tier=np.isin(t,(MUE,ADO,ACE,CAR));d=nd.distance_transform_edt(~tier);ys,xs=np.where(np.isin(t,(ORI,MAR))&(d>1.6)&(d<4.2));oc2=np.zeros((H,W),bool)
    for x,y in zip(xs,ys):
        r=h(x,y,41);pd=rg[y,x] in(4,) 
        if r>(.16 if pd else .02) or not(8<x<W-9 and 8<y<H-9) or oc2[y-3:y+4,x-3:x+4].any() or tier[y-1:y+2,x-1:x+2].any():continue
        q=h(x,y,42);n_=('velero','pesquero','barca0','barca1','barca2','velero')[int(q*6)] if pd else 'barca%d'%int(q*3)
        gy,gx=d[y+1,x]-d[y-1,x],d[y,x+1]-d[y,x-1];S.props.append((n_,(x+.5)*16,(y+.5)*16,0. if abs(gx)>abs(gy) else np.pi/2));oc2[y-3:y+4,x-3:x+4]=True
    b=S.sol;b[:4]=b[-4:]=True;b[:,:4]=b[:,-4:]=True
    agua=np.isin(t,(ORI,RIO,SOM));col=np.zeros((H,W),np.uint8);col[agua]=2;col[b]=1;col[t==MAR]=np.where(S.oc[t==MAR],1,3);col[t==VAC]=4;S.col=col
    lab,_=nd.label(col==0);x,y=S.puerta['fuente'];g=lab==lab[y,x];print('libres',int((col==0).sum()),'unidas',int(g.sum()),'piezas',len(S.props),'luces',len(S.luces),'sueltos',[k for k,(x,y) in S.puerta.items() if not g[y,x]])
AG=(MAR,ORI,RIO,SOM)
def raw(t): # un trozo de malla en el formato del juego: lugar, normal, color (en A, textura o luz, mas el medio ancho del solar x256), solar y, en los huecos, recorte
    r=b''
    for k in(0,1):
        Q_=t.q[k];n=len(Q_);r+=struct.pack('<I',n)
        if not n:continue
        V=np.concatenate([q[0] for q in Q_]).astype('<f4');V=np.round(V*(64 if k==0 else 256))/(64 if k==0 else 256);N=np.repeat(np.array([q[1] for q in Q_],'<f4'),4,0);N=np.round(N*63)/63;C=np.array([q[2] for q in Q_],'<f4');D=np.array([(*q[-1],0.)[:6] for q in Q_],'<f4');C[:,3]+=256*(2*np.round(D[:,4]*16)+D[:,5]);C=np.repeat(C,4,0);D=np.repeat(np.round(D[:,:4]*16)/16,4,0).astype('<f4');r+=V.astype('<f4').tobytes()+N.astype('<f4').tobytes()+C.tobytes()+D.tobytes()+(np.array([q[3] for q in Q_],'<f4').tobytes() if k else b'')
    return r
_S=None
def _tz(a):
    (k,I,ex),S=a,_S;o=Obra();o.ori=k
    for i in I:cs.casa(o,S.ed[i],i,S,S.al)
    t=o.t.get(k)
    if ex:
        if t is None:t=ex
        else:t.q[0]+=ex.q[0];t.q[1]+=ex.q[1]
    if t is None:return k,b'',0,0
    r=raw(t);return k,zstandard.ZstdCompressor(19).compress(r),len(r),len(t.q[0])+len(t.q[1])
def mallas(S,solo=None):
    global _S;_S=S;D={};o=Obra();mo.todo(o,S);print('monumentos',sum(len(t.q[0])+len(t.q[1]) for t in o.t.values()));import calles3;calles3.calles(o,S,getattr(S,'otra_',None))
    for i,b in enumerate(S.ed):
        if b['k'] and b['k']!='S' or b.get('mon') or b['den']:continue
        x0,y0,x1,y1=b['g'].bounds
        if max(x1-x0,y1-y0)>15.:cs.casa(o,b,i,S,S.al);continue # las muy grandes se reparten cara a cara entre los trozos que pisan
        p=b['g'].representative_point();D.setdefault((int(p.x)//CH,int(p.y)//CH),[]).append(i)
    nx,ny=-(-W//CH),-(-H//CH);T_=[((x,y),D.get((x,y),[]),o.t.get((x,y))) for y in range(ny) for x in range(nx) if (D.get((x,y)) or o.t.get((x,y))) and (solo is None or solo[0]<=x*CH+CH and x*CH<=solo[2] and solo[1]<=y*CH+CH and y*CH<=solo[3])]
    with Pool(4) as p:R={k:(z,n,c) for k,z,n,c in p.imap_unordered(_tz,T_,4)}
    ix=[];bl=b'';o_=8+nx*ny*12
    for y in range(ny):
        for x in range(nx):z,n,c=R.get((x,y),(b'',0,0));ix+=[o_+len(bl),len(z),n];bl+=z
    open(GM+'r_m.dat','wb').write(struct.pack('<II',nx,ny)+struct.pack('<%dI'%len(ix),*ix)+bl);print('mallas',len(R),'trozos',sum(c for _,_,c in R.values()),'caras, el mayor',max(c for _,_,c in R.values()),'KB',len(bl)//1024)
# postales: [nombre, frase, que se mira (solar o punto en metros), hacia donde da la fachada, alto, encuadre, radio en casillas]
POS=[('Plaza de España','El corazón de Melilla. Si te pierdes, vuelve aquí.',(33,36),(-.35,.94),6.,31,16),
('Palacio de la Asamblea','El ayuntamiento: dos torres, mil balcones y un reloj que manda.','ayto','fuente',11.,27,17),
('Casa Melul y la Avenida','Aquí empieza la Avenida. A las ocho, se pasea.','Casa de David J. Melul',(.2,1),10.,24,13),
('Casino Militar','Mármol, abanicos y partidas de dominó a muerte.','casino','fuente',7.,20,10),
('Parque Hernández','Un pasillo de palmeras de punta a punta.',(-215,56),(-.5,.87),2.,26,14),
('Sagrado Corazón','Dos torres que se ven desde medio centro.','sagrado',(-.5,.86),11.,28,15),
('La Reconquista','Unos almacenes con dos torres. Hoy los harían con chapa.','Grandes Almacenes La Reconquista',(.2,1),9.,22,10),
('Teatro Kursaal','Cine, teatro y palomitas en la solapa.','Gran Teatro Kursaal',(.63,-.78),8.,22,12),
('Monumental Cinema Sport','El cine de toda la vida.','Monumental Cinema Sport',(-.45,.89),9.,23,10),
('Mezquita Central','Arcos de herradura, torres y silencio.','mezquita',(-.45,.89),9.,25,14),
('Mercado Central','Ahora se estudia música donde se vendían boquerones.','Mercado Central',(.88,.47),5.,23,16),
('Torres V Centenario','Dos torres y un platillo que nadie ha visto volar.','torres',(-.6,.8),12.,33,16),
('Cargadero de mineral','Por aquí bajaba el hierro del Rif hasta los barcos.',(160,362),(-.6,.8),4.,27,14),
('Estación Marítima','Seis horas de barco y una manta que pica.',(470,128),(-.28,.96),4.,27,20),
('Plaza de Toros','La Mezquita del Toreo, la llaman.','toros',(-.5,.87),6.,31,24),
('Puerta de Santiago','Cinco siglos y sigue sin cerrar bien.','Puerta de Santiago',(-.6,.8),6.,21,12),
('La Purísima Concepción','La iglesia más vieja de Melilla.','concepcion',(.42,.91),8.,22,12),
('Faro de Melilla','Lleva toda la vida guiñando el ojo.',(548,-202),(-.45,.89),7.,22,13),
('Hospital del Rey','Hoy guarda legajos. Antes, legionarios con paludismo.','Hospital del Rey',(-.45,.89),4.,20,13),
('Mercado del Mantelete','Arcos, sombra y alguien regateando.','mantelete',(-.7,-.7),3.,20,12),
('Ensenada de los Galápagos','Un trozo de mar metido en la muralla.',(349,-225),(-.3,.95),2.,24,12),
('Fuerte de Victoria Grande','Desde aquí se marcó el límite a cañonazos.','Fuerte de Victoria Grande',(-.45,.89),5.,26,20),
('Playa de San Lorenzo','Arena, toallas y levante.',(100,600),(-.6,.8),1.,28,14),
('Mercado del Real','Si no lo tienen aquí, no existe.','Mercado del Real',(-.45,.89),4.,22,15),
('Fuerte de María Cristina','Redondo, serio y con buenas vistas.','Fuerte de María Cristina',(-.45,.89),5.,24,16),
('Fuerte de Rostrogordo','La última merienda antes de la valla.','Fuerte de Rostrogordo',(-.45,.89),5.,24,18)]
import re
HIS=re.compile(r'^(Casa de|Casa |Edificio|Edifi|Iglesia|Parro|Mezquita|Fuerte|Fort|Baluarte|Torre|Puerta|Mercado|Gran Teatro|Teatro|Monumental|Cine |Hospital|Palacio|Convento|Capilla|Biblioteca|Museo|Casino|Banco de|Antig|Grandes Alm|Redacc|Cámara|Plaza de T|Gobierno|Comandancia|Estación|Autoridad Port|Almacén|Sala de Armas|Basílica|Conservatorio|Hotel (Reina|Nacional)|Matadero|Terminal)')
def nombres(S): # lo que sale al llegar a cada sitio
    P=[];fo=np.array(cas(33,35))
    for n,l,q,d,y,al_,r in POS:
        if S.al and n in('Casa Melul y la Avenida','Cargadero de mineral','Playa de San Lorenzo'):continue
        g=None
        if isinstance(q,str):g=max(S.hito[q],key=lambda g:g.area) if q in S.hito else next((b['g'] for b in S.ed if b['n']==q),None)
        if isinstance(q,str) and g is None:print('postal sin solar',n);continue
        if g is None:c=np.array(cas(*q));v=np.array(d,float);R_=0
        else:
            e=np.array(g.centroid.coords[0]);v=(fo-e) if d=='fuente' else np.array(d,float)
            if q in('toros','torres'):c=e
            else:z,nn,L=mo.cara_a(g,v,3.);c=np.array((z[0]-nn[0]*0+nn[1]*-0,z[1]))+np.array((nn[1],-nn[0]))*L/2;v=np.array(nn)
            R_=np.sqrt(g.area/np.pi)*.6
        P.append([n,l,round(float(c[0])*16),round(float(c[1])*16),round(float(np.degrees(np.arctan2(v[0],v[1]))),1),al_,y,round(float(r+R_),1)])
    R=[]
    for b in S.ed:
        n=b['n'] or ''
        if b['k'] in('torre','torres'):n='Torres V Centenario'
        if HIS.match(n):e=b['g'].representative_point();R.append([n.replace('Edifico','Edificio').replace('Edifcio','Edificio').replace('Parroquía','Parroquia').strip('#'),round(e.x*16),round(e.y*16),round(float(np.sqrt(b['g'].area/np.pi)*16))])
    return P,R
def guarda(S):
    k='a' if S.al else 'r';z=lambda a:zlib.compress(a.tobytes(),9);N=sorted({p[0] for p in S.props});I={n:i for i,n in enumerate(N)};pp=np.array([(I[n],round(x),round(y),round(((a+np.pi)%(2*np.pi)-np.pi)*1000)) for n,x,y,a in S.props],'<i2')
    cal=np.where(S.cal>0,S.cal-1,65535).astype('<u2');B=[b'',z(pp),z(S.col),z(S.ter.astype(np.uint8)),z(S.reg.astype(np.uint8)),z(cal)];open(f'{GM}{k}.dat','wb').write(struct.pack('<IIIIIIII',W,H,*map(len,B))+b''.join(B))
    po,ro=nombres(S);json.dump(dict(pos=po,rot=ro,w=W,h=H,np=len(pp),piezas=N,sitios={a:[int(c) for c in b] for a,b in S.puerta.items()},luces=[[int(a),int(b),int(c)] for a,b,c in S.luces],calles=S.cal_n if not S.al else []),open(f'{GM}{k}.json','w'),ensure_ascii=False,separators=(',',':'))
def _sue(_=0):return prepara(True).sue
def _otra(): # como queda el suelo en la otra Melilla, en otro proceso para no mezclar nada
    o=type('S',(),{})()
    with Pool(1) as p:o.sue=p.apply(_sue)
    return o
if __name__=='__main__':
    q=sys.argv[1];so=next((tuple(map(int,a[5:].split(','))) for a in sys.argv if a.startswith('solo=')),None);qu=[a for a in sys.argv[2:] if not a.startswith('solo=')]
    for k in(('r','a') if q=='todo' else (q,)):
        t0=time.time();S=prepara(k=='a');print('planta',round(time.time()-t0,1));amuebla(S);guarda(S);print('muebles',round(time.time()-t0,1))
        if 'nosuelo' not in qu:suelo(S);print('suelo',round(time.time()-t0,1))
        if 'nomalla' not in qu and k=='r':S.otra_=_otra();mallas(S,so);print('mallas',round(time.time()-t0,1))
