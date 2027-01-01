"""Version 3.1: la planta de la ciudad sale del plano real, casa por casa. El centro, el Parque y Melilla la Vieja van a dos metros por casilla; los barrios de fuera, algo mas apretados.
Aqui: metros -> casillas, suelo a 4 puntos por casilla, solares y muros."""
import json,gzip,os,sys,numpy as np
from scipy import ndimage as nd
from PIL import Image,ImageDraw
import shapely;from shapely.geometry import Polygon,LineString,Point,box,MultiPolygon;from shapely.ops import unary_union,split;from shapely.strtree import STRtree;from shapely import affinity
from terreno import MAR,ORI,ARE,ROC,TIE,HIE,CAR,ACE,EDI,RIO,MUE,BOS,MUR,SEN,PIS,MAT,JAR,EST,ADO,VAC,ESC,SOM,REG,dentro
A=os.path.dirname(os.path.abspath(__file__));Q=4
XK=np.array([(-2250,0),(-700,434),(620,1094),(1180,1234)],float);YK=np.array([(-3150,0),(-620,506),(700,1166),(2560,1761)],float);W,H=1234,1761
def tx(x):return np.interp(x,XK[:,0],XK[:,1])
def ty(y):return np.interp(y,YK[:,0],YK[:,1])
def cas(x,y):return float(tx(x)),float(ty(y))
def met(x,y):return np.interp(x,XK[:,1],XK[:,0]),np.interp(y,YK[:,1],YK[:,0])
def hsh(x,y,k=0):return(((int(x)*73856093)^(int(y)*19349663)^(int(k)*83492791))&0x7fffffff)%1000003/1000003.
def dens(P): # para que las rectas largas se doblen donde cambia la escala
    o=[P[0]]
    for a,b in zip(P,P[1:]):
        n=max(1,int(np.hypot(b[0]-a[0],b[1]-a[1])//90)) if (min(a[0],b[0])<-650 or max(a[0],b[0])>600 or min(a[1],b[1])<-600 or max(a[1],b[1])>680) else 1
        o+=[(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for i in range(1,n+1)]
    return np.array(o,float)
def T_(P):P=dens(P);return np.stack([tx(P[:,0]),ty(P[:,1])],-1)
def geo(g): # lista del fichero -> figuras en casillas
    o=[]
    for t,*R in g:
        if t=='p' and len(R[0])>3:
            p=Polygon(T_(R[0]),[T_(r) for r in R[1:] if len(r)>3]);p=p if p.is_valid else p.buffer(0);o+=[q for q in getattr(p,'geoms',[p]) if q.geom_type=='Polygon' and q.area>.2]
        elif t=='l' and len(R[0])>1:o.append(LineString(T_(R[0])))
        elif t=='c':o.append(Point(cas(*R[0][0])))
    return o
def polis(g):return [p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and p.area>1e-6]
class Lienzo:
    def __init__(s,ini,modo='L'):s.im=Image.new(modo,(W*Q,H*Q),ini);s.d=ImageDraw.Draw(s.im)
    def p(s,g,c,hue=None):
        for q in polis(g):
            if q.interiors and hue is None: # con agujeros: por mascara
                b=[int(v*Q)+d for v,d in zip(q.bounds,(-1,-1,2,2))];w,h=b[2]-b[0],b[3]-b[1]
                if w<1 or h<1:continue
                m=Image.new('1',(w,h));d=ImageDraw.Draw(m);d.polygon([(x*Q-b[0],y*Q-b[1]) for x,y in q.exterior.coords],fill=1)
                for i in q.interiors:d.polygon([(x*Q-b[0],y*Q-b[1]) for x,y in i.coords],fill=0)
                s.im.paste(c,(b[0],b[1]),m)
            else:s.d.polygon([(x*Q,y*Q) for x,y in q.exterior.coords],fill=c)
    def a(s):return np.array(s.im)
ANC=dict(primary=7.,trunk=7.,secondary=6.2,tertiary=5.4,residential=4.4,unclassified=4.2,living_street=4.,service=3.,unknown=3.2,pedestrian=4.4,footway=1.9,steps=2.4,track=2.2,path=1.5,cycleway=1.6)
# ---------------------------------------------------------------- barrios, en metros
ZON=[('cabrerizas',[(-2300,-1700),(-900,-1700),(-900,-900),(-880,-250),(-2300,250)]),('rastro',[(-900,-1150),(-250,-1150),(-250,-345),(-560,-345),(-720,-250),(-900,-250)]),('fuertes',[(-250,-1250),(420,-1250),(420,-420),(215,-320),(150,-215),(60,-195),(-60,-245),(-250,-345)]),
 ('acantilados',[(-2300,-3200),(500,-3200),(500,-1250),(-250,-1250),(-900,-1150),(-900,-1700),(-2300,-1700)]),('centro',[(-900,-250),(-720,-250),(-560,-345),(-250,-345),(-60,-245),(60,-195),(150,-215),(160,-150),(250,-105),(300,-60),(190,60),(60,100),(-60,110),(-390,200),(-640,330),(-700,120)]),
 ('parque',[(-400,-32),(-58,18),(-52,58),(-380,160)]),('vieja',[(150,-215),(215,-320),(330,-345),(700,-345),(700,-60),(520,-35),(440,35),(300,-60),(250,-105),(160,-150)]),
 ('puerto',[(60,100),(190,60),(300,-60),(440,35),(520,-35),(1180,-120),(1180,900),(300,900),(150,520),(60,470),(20,300),(-60,110)]),('paseo',[(-60,440),(60,470),(150,520),(300,900),(1180,900),(1180,2620),(420,2620),(160,1900),(20,1480),(-110,1100),(-160,620)]),
 ('real',[(-1000,1420),(-500,1420),(20,1480),(160,1900),(420,2620),(-1100,2620)])]
def regiones():
    yy,xx=np.mgrid[:H,:W];mx,my=met(xx+.5,yy+.5);g=np.full((H,W),REG.index('rio'),np.uint8)
    for n,P in ZON:g[dentro(mx,my,P)]=REG.index(n)
    return g
# monumentos con modelo propio: se reconocen por su nombre en el plano
HITO={'Palacio de la Asamblea':'ayto','Casino Militar':'casino','Banco de España':'banco','Iglesia del Sagrado Corazón de Jesús':'sagrado','Mezquita Central':'mezquita','Torre Norte':'torre','Torre Sur':'torre','Estación Marítima de Melilla':'estacion','Iglesia de la Purísima Concepción':'concepcion','Capilla Castrense':'castrense','Mercado del Mantelete':'mantelete','Deposito de Mineral de Hierro de la CEMR':'deposito','Torres Quinto Centenario':'torres'}
SILLAR=('Baluarte','Fuerte','Fortín','Torre','Puerta','Falsa Braga','Almacén','Sala de Armas')
def carga(al=0): # la planta tarda; se guarda hecha y solo se rehace si cambia este fichero o el plano
    import pickle,hashlib,tempfile;k=hashlib.md5(open(os.path.abspath(__file__),'rb').read()+open(A+'/geo/plano.json.gz','rb').read()).hexdigest()[:12];f=tempfile.gettempdir()+f'/planta_{k}.pkl'
    if os.path.exists(f):
        S=type('S',(),{})();S.__dict__.update(pickle.load(open(f,'rb')))
    else:S=carga_();pickle.dump(S.__dict__,open(f,'wb'),4)
    S.al=al;return S
def carga_(al=0):
    D=json.load(gzip.open(A+'/geo/plano.json.gz','rt'));S=type('S',(),{})();S.al=al;S.W,S.H=W,H;S.reg=regiones();S.D=D
    # ------------------------------------------------ calles
    S.via=[]
    for i,r in enumerate(D['via']):
        if r['t']!='road' or r['u']:continue
        for g in geo(r['g']):
            if g.geom_type=='LineString' and g.length>.3:S.via.append((g,r['c'],r['n'],r['b'],ANC.get(r['c'],3.)))
    rod=[v for v in S.via if v[1] not in('footway','path','cycleway','track','steps')]
    S.cal_n=sorted({v[2] for v in S.via if v[2]})
    fr=[v[0].buffer(v[4]/2+(.95 if v[1] not in('service','unknown') else .35),cap_style=2,join_style=2,quad_segs=3) for v in rod]+[v[0].buffer(1.15,cap_style=2) for v in S.via if v[1]=='steps']+[v[0].buffer(.95,cap_style=2) for v in S.via if v[1]=='footway']
    tf=STRtree(fr)
    # ------------------------------------------------ solares
    B=[];S.hito={}
    for r in D['edif']:
        n=r['n'] or '';k=HITO.get(n)
        if n.startswith('Las Torres') or r['c']=='roof':continue
        for g in geo(r['g']):
            if r['c']=='stadium' and g.centroid.distance(Point(*cas(-365,362)))<12:k='toros';n='Plaza de Toros';e=Polygon(g.exterior);g=e.centroid.buffer(np.sqrt(e.area/np.pi)*.96,quad_segs=16)
            if k:
                S.hito.setdefault(k,[]).append(g);B.append(dict(g=g,n=n,k=k,f=r['f'] or 0,h=r['h'] or 0));continue
            x0,y0,x1,y1=g.bounds
            if x1<3 or y1<3 or x0>W-3 or y0>H-3:continue
            s=any(n.startswith(q) for q in SILLAR)
            if not s and not n:
                q=tf.query(g,'intersects')
                if len(q):g=g.difference(unary_union([fr[j] for j in q]))
            for p in polis(g):
                if p.area>1.2:B.append(dict(g=p,n=n,k='S' if s else '',f=r['f'] or 0,h=r['h'] or 0))
    print('huellas',len(B))
    # juntar lo muy pequeno con su vecino
    gs=[b['g'] for b in B];t=STRtree(gs);pad=list(range(len(B)));ar=[g.area for g in gs]
    def raiz(i):
        while pad[i]!=i:pad[i]=pad[pad[i]];i=pad[i]
        return i
    for i in np.argsort(ar):
        a=raiz(i)
        if ar[a]>=17 or B[i]['n'] or B[i]['k']:continue
        m=[]
        for j in t.query(gs[i].buffer(.22),'intersects'):
            b=raiz(j)
            if b!=a and not B[j]['n'] and not B[j]['k'] and ar[a]+ar[b]<62:
                L=gs[i].buffer(.22).intersection(gs[j]).area
                if L>.12:m.append((L/(1+ar[b]*.03),b))
        if m:b=max(m)[1];pad[a]=b;ar[b]+=ar[a]
    G={}
    for i in range(len(B)):G.setdefault(raiz(i),[]).append(i)
    L=[]
    for r_,I in G.items():
        b=B[r_]
        if len(I)>1:
            g=unary_union([gs[i].buffer(.16,join_style=2) for i in I]).buffer(-.16,join_style=2);f=[B[i]['f'] for i in I if B[i]['f']];b=dict(g=g,n='',k='',f=round(np.mean(f)) if f else 0,h=0)
        for p in polis(b['g']):L.append({**b,'g':p})
    # partir las manzanas enteras en casas
    def corta(p,mx,k=0):
        if p.area<20 or k>7:return [p]
        R=p.minimum_rotated_rectangle;c=list(R.exterior.coords) if R.geom_type=='Polygon' else None
        if not c:return [p]
        e=[np.hypot(c[i+1][0]-c[i][0],c[i+1][1]-c[i][1]) for i in(0,1)];i=int(e[1]>e[0])
        if e[i]<=mx:return [p]
        n=max(2,round(e[i]/(mx*.72))) if e[i]<mx*2.4 else 2;f=(.5+(hsh(p.centroid.x*3,p.centroid.y*3,k)-.5)*.22) if n==2 else 1/n
        a,b=np.array(c[i]),np.array(c[i+1]);d=(b-a)/e[i];o=np.array([-d[1],d[0]]);q=a+(b-a)*f
        try:z=[x for x in polis(split(p,LineString([q-o*999,q+o*999])))]
        except Exception:return [p]
        return [w for x in z for w in corta(x,mx,k+1)] if len(z)>1 else [p]
    S.ed=[]
    for b in L:
        x,y=b['g'].centroid.x,b['g'].centroid.y;z=S.reg[min(H-1,int(y)),min(W-1,int(x))];gr=b['k'] or b['n'] or z==REG.index('puerto') and b['g'].area>120
        for p in([b['g']] if gr else corta(b['g'],11.5 if z in(2,3) else 10.)):
            p=p.simplify(.28);p=p if p.is_valid else p.buffer(0)
            for q in polis(p):
                if q.area<4.2 and not b['k']:continue
                mr=q.minimum_rotated_rectangle;c=list(mr.exterior.coords) if mr.geom_type=='Polygon' else [(0,0)]*3
                if min(np.hypot(c[1][0]-c[0][0],c[1][1]-c[0][1]),np.hypot(c[2][0]-c[1][0],c[2][1]-c[1][1]))<1.5 and not b['k']:continue
                S.ed.append({**b,'g':shapely.geometry.polygon.orient(q)})
    print('casas',len(S.ed));fosa(S,D,rod);return S
# ---------------------------------------------------------------- suelo
def fosa(S,D,rod):
    al=S.al;rg=S.reg;L=Lienzo(TIE);ed=unary_union([b['g'] for b in S.ed[:0]]) if 0 else None;yy,xx=np.mgrid[:H*Q,:W*Q];big=lambda a:np.repeat(np.repeat(a,Q,0),Q,1);R4=big(rg);del yy,xx
    U=Lienzo(0)
    for b in S.ed:U.p(b['g'].buffer(5.5,quad_segs=1),1)
    for g,c,n,br,w in rod:
        if c not in('service','unknown','trunk'):U.p(g.buffer(w/2+1.5,quad_segs=2),1)
    urb=U.a()>0;t=L.a();mont=np.isin(R4,(REG.index('acantilados'),));t[~urb&mont]=MAT;t[urb]=ACE;t[urb&(R4==1)]=ADO;t[urb&(R4==4)]=MUE;t[~urb&(R4==4)]=MUE;L.im=Image.fromarray(t);L.d=ImageDraw.Draw(L.im)
    us={'forest':BOS,'wood':BOS,'scrub':MAT,'grassland':MAT,'bare_rock':ROC,'beach':ARE,'sand':ARE,'wetland':MAT}
    for k in('tierra',):
        for r in D[k]:
            c=us.get(r['c'])
            if c:[L.p(g,c) for g in geo(r['g']) if g.geom_type=='Polygon']
    uso={'golf_course':HIE,'farmland':TIE,'cemetery':SEN,'military':None,'recreation_ground':HIE,'park':JAR,'village_green':JAR,'garden':JAR,'grass':HIE,'green':HIE,'bunker':ARE,'orchard':HIE,'plant_nursery':HIE,'dog_park':HIE,'playground':PIS,'plaza':ADO,'pedestrian':ADO,'pitch':PIS,'track':PIS,'brownfield':TIE,'greenfield':TIE,'quarry':ROC,'stadium':HIE}
    for r in sorted(D['uso'],key=lambda r:list(uso).index(r['c']) if r['c'] in uso else -1):
        c=uso.get(r['c'])
        if c is not None:
            for g in geo(r['g']):
                if g.geom_type=='Polygon' and not(False):L.p(g,c)
    inf={'parking':CAR,'apron':CAR,'runway':CAR,'taxiway':CAR,'helipad':CAR,'platform':ACE}
    for r in D['infra']:
        if r['c'] in inf:
            for g in geo(r['g']):
                if g.geom_type=='Polygon':L.p(g,inf[r['c']])
                elif g.geom_type=='LineString' and r['c'] in('runway','taxiway'):L.p(g.buffer(5 if r['c']=='runway' else 2.4,cap_style=2),CAR)
    # agua
    for r in D['agua']:
        for g in geo(r['g']):
            if r['s']=='ocean' and g.geom_type=='Polygon':L.p(g,MAR)
            elif r['c'] in('river','stream','canal','drain','ditch') or r['s'] in('river','stream','canal'):
                L.p(g.buffer(1.7 if r['c']=='river' else .7) if g.geom_type=='LineString' else g,RIO)
            elif g.geom_type=='Polygon' and g.area>6 and r['c'] not in('swimming_pool',):L.p(g,RIO)
    for r in D['infra']:
        if r['c'] in('pier','breakwater'):
            for g in geo(r['g']):L.p(g.buffer(.9,cap_style=2) if g.geom_type=='LineString' else g,MUE if g.geom_type!='LineString' or r['c']=='pier' else ROC)
    # viales: primero los paseos, encima las calzadas
    for g,c,n,br,w in S.via:
        if c in('footway','path','track','cycleway'):S_=SEN;L.p(g.buffer(w/2,quad_segs=3),-1 if 0 else (254))
    t=L.a();m=t==254;base=Lienzo(0);t0=t.copy()
    if m.any():
        i=nd.distance_transform_edt(m,return_distances=False,return_indices=True);v=t[tuple(i)];del i;t[m]=np.where(np.isin(v[m],(JAR,BOS,MAT,HIE,TIE,SEN)),SEN,np.where(np.isin(v[m],(MAR,RIO)),MUE,v[m]))
    L.im=Image.fromarray(t);L.d=ImageDraw.Draw(L.im)
    for g,c,n,br,w in S.via:
        if c=='steps':L.p(g.buffer(w/2,cap_style=2),EST)
        elif c=='pedestrian':L.p(g.buffer(w/2+.9,quad_segs=3),ADO)
    for g,c,n,br,w in sorted(rod,key=lambda v:v[4]):
        if c!='pedestrian':L.p(g.buffer(w/2+.9,quad_segs=3),255)
    t2=L.a();m=t2==255;t=np.where(m&~np.isin(t,(MAR,RIO)),np.where(R4==1,ADO,np.where(R4==4,MUE,ACE)),t);t=np.where(m&np.isin(t,(MAR,RIO)),MUE,t).astype(np.uint8);L.im=Image.fromarray(t);L.d=ImageDraw.Draw(L.im)
    for g,c,n,br,w in sorted(rod,key=lambda v:v[4]):
        if c!='pedestrian':
            x,y=g.interpolate(.5,normalized=True).coords[0];L.p(g.buffer(w/2,quad_segs=4),ADO if rg[min(H-1,max(0,int(y))),min(W-1,max(0,int(x)))]==1 else CAR)
    t=L.a()
    # descampados sueltos dentro de la ciudad: los estrechos son acera; en el centro, los anchos son jardin
    m=np.isin(t,(TIE,MAT));q=m.reshape(H,Q,W,Q).mean((1,3))>.5;an=nd.binary_opening(q,iterations=2);lab,n_=nd.label(q);sz=nd.sum(q,lb:=lab,range(n_+1)) if n_ else np.zeros(1);ce=np.isin(rg,(2,3,4,5,10));ur=np.isin(rg,(2,3,4,5,6,7,10));jar=nd.binary_dilation(an,iterations=2)&ce;ac=ur&~jar&(ce|(sz[lab]<260)|~q)
    Jb=big(jar);Ab=big(ac);t=np.where(m&Jb,JAR,np.where(m&Ab,np.where(R4==4,MUE,ACE),t)).astype(np.uint8);t=np.where((t==SEN)&(R4==2),ADO,t).astype(np.uint8)
    # orilla y rocas
    mar=t==MAR;d=nd.distance_transform_edt(mar).astype(np.float32)/Q;t[mar&(d<3.2)]=ORI
    tierra=~np.isin(t,(MAR,ORI,RIO));d=nd.distance_transform_edt(tierra).astype(np.float32)/Q;dr=d.copy();cerca=(d<5.5)&tierra&np.isin(R4,(REG.index('acantilados'),REG.index('vieja'),REG.index('fuertes')))&np.isin(t,(TIE,MAT,ADO,ACE,BOS));mr=nd.distance_transform_edt(~np.isin(t,(MAR,ORI))).astype(np.float32)/Q;t[cerca&(mr<(3.4 if 0 else 4.2))]=ROC;del d,dr,mr
    # solares
    O=Lienzo(0,'I')
    for i,b in enumerate(S.ed):O.p(b['g'],i+1)
    S.ido=O.a().astype(np.int32);S.sue=t
    f=S.ido>0;S.cob=f.reshape(H,Q,W,Q).mean((1,3));del f
    # calle a la que pertenece cada casilla
    C=Lienzo(0,'I');ix={n:i for i,n in enumerate(S.cal_n)}
    for g,c,n,br,w in S.via:
        if n:C.p(g.buffer(w/2+2.,quad_segs=1),ix[n]+1)
    S.cal=C.a()[::Q,::Q].astype(np.int32)
def mayoria(a): # clase de cada casilla
    o=np.zeros((H,W),np.uint8);b=np.full((H,W),-1.)
    for c in np.unique(a):
        m=(a==c).reshape(H,Q,W,Q).mean((1,3));k=m>b;b[k]=m[k];o[k]=c
    return o
if __name__=='__main__':
    import time;t0=time.time();S=carga();print(time.time()-t0)
    P=np.array([(28,72,120),(52,120,160),(232,208,144),(148,128,104),(184,152,104),(88,160,72),(92,88,104),(200,192,182),(216,120,80),(52,120,160),(150,148,144),(44,112,64),(112,92,80),(216,196,150),(176,104,72),(160,168,96),(110,190,100),(200,192,176),(190,170,140),(24,8,48),(120,110,100),(50,80,120)],np.uint8)
    im=P[S.sue];im[S.ido>0]=(176,96,72);import pickle;Image.fromarray(im[::2,::2]).save(sys.argv[1]);x0,y0,x1,y1=434*4,506*4,1094*4,1166*4;Image.fromarray(im[y0:y1,x0:x1]).save(sys.argv[2]);print(time.time()-t0)
