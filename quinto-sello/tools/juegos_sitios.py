"""Sitios para los juegos de los cinco: circuitos de motos por calles de verdad, campo de futbito en la arena y rincones para el escondite.
Sale a game/mapa/juegos.json. Se lanza suelto, despues de la ciudad."""
import struct,zlib,json,os,numpy as np
from scipy import ndimage as nd
from skimage.graph import route_through_array as RT
G=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','game','mapa','')
d=open(G+'r.dat','rb').read();h=struct.unpack('<8I',d[:32]);W,H=h[:2];o=32;B=[]
for l in h[2:]:B.append(zlib.decompress(d[o:o+l]) if l else b'');o+=l
col=np.frombuffer(B[2],np.uint8)[-W*H:].reshape(H,W);te=np.frombuffer(B[3],np.uint8)[:W*H].reshape(H,W);reg=np.frombuffer(B[4],np.uint8)[:W*H].reshape(H,W);js=json.load(open(G+'r.json'));cal=np.frombuffer(B[5],'<u2').reshape(H,W)
dt=nd.distance_transform_edt(col==0);ca=nd.distance_transform_edt((col==0)&np.isin(te,(6,7,18)))
def junto(p,r,R=26,t=(6,)):
    me=None
    for y in range(p[1]-R,p[1]+R):
        for x in range(p[0]-R,p[0]+R):
            if 0<=y<H and 0<=x<W and te[y,x] in t and dt[y,x]>=r:
                q=(x-p[0])**2+(y-p[1])**2
                if me is None or q<me[0]:me=(q,x,y)
    return me[1:] if me else None
C=np.where(dt>=2.,1+26./(dt**2+.6)+np.where(te==6,0,2.2),np.where(col==0,160.,9999.)) # por los huecos de una casilla, ni de broma
def hue(a,b):return min(dt[int(a[1]+(b[1]-a[1])*k/6),int(a[0]+(b[0]-a[0])*k/6)] for k in range(7)) # lo mas estrecho entre dos puntos
def via(P,cierra):
    P=[junto(p,2.2) for p in P];assert all(P),P;S=[]
    for a,b in zip(P,P[1:]+(P[:1] if cierra else [])):
        r,c=RT(C,a[::-1],b[::-1],fully_connected=True,geometric=True);assert c<9000,(a,b,c);S+=r[:-1]
    S=np.array(S,float)[:,::-1]+.5;k=9
    if cierra:E=np.concatenate([S[-k:],S,S[:k]])
    else:E=np.concatenate([np.repeat(S[:1],k,0),S,np.repeat(S[-1:],k,0)])
    E=np.stack([nd.uniform_filter1d(E[:,i],7) for i in(0,1)],1)[k:-k]
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(E,axis=0).T))];n=int(s[-1]/3);u=np.linspace(0,s[-1],n,endpoint=not cierra);Q=np.stack([np.interp(u,s,E[:,i]) for i in(0,1)],1);Q0=np.stack([np.interp(u,s,np.interp(np.arange(len(E)),np.arange(len(S)),S[:,i])) for i in(0,1)],1)
    for _ in range(12): # hacia el centro de la calle: cada punto sube por la distancia a las paredes y luego se alisa
        for i in range(len(Q)):
            x,y=int(Q[i,0]),int(Q[i,1]);v=dt[y-3:y+4,x-3:x+4]
            if dt[y,x]<4.5 and v.shape==(7,7):a,b=np.unravel_index(v.argmax(),v.shape);Q[i]+=np.array([b-3,a-3])*.22
        if cierra:Q=.5*Q+.25*(np.roll(Q,1,0)+np.roll(Q,-1,0))
        else:Q[1:-1]=.5*Q[1:-1]+.25*(Q[2:]+Q[:-2])
    for _ in range(30): # donde el alisado recorta una esquina o se mete por un hueco, se vuelve al camino medido
        mal=[i for i in range(len(Q)-(0 if cierra else 1)) if hue(Q[i],Q[(i+1)%len(Q)])<1.6]
        if not mal:break
        for i in mal:
            for q in(i,(i+1)%len(Q)):Q[q]=.6*Q[q]+.4*Q0[q]
    print('  tramos estrechos',len(mal),[[round(float(v)) for v in Q[i]] for i in mal][:6])
    return [[round(float(a),1),round(float(b),1)] for a,b in Q],round(float(s[-1])*2)
s=js['sitios'];print({k:v for k,v in s.items()})
J={'cir':[]}
for n,nom,P,ci,vu in(('hernandez','VUELTA AL HERNÁNDEZ',[(768,812),(752,842),(725,876),(700,905),(690,870),(722,838),(745,815)],1,2),('maritimo','DE LA PLAZA AL REAL',[(778,846),(760,930),(755,1010),(772,1110),(775,1200),(790,1290),(770,1400),(716,1470),(650,1440)],0,1),('cabrerizas','SUBIDA A CABRERIZAS',[(790,790),(770,740),(745,690),(700,620),(660,540),(620,470),(540,500),(440,545)],0,1)):
    try:
        L,m=via(P,ci);q=junto((int(L[0][0]),int(L[0][1])),2.,14,(7,18));J['cir'].append({'s':list(q) if q else [int(L[0][0]),int(L[0][1])],'id':n,'nom':nom,'p':L,'v':vu,'cierra':ci});print(nom,len(L),'puntos',m*vu,'m',L[0],L[-1],'min ancho',min(round(float(dt[int(y),int(x)]),1) for x,y in L))
    except AssertionError as e:print(nom,'NO',e)
# campo en la arena: 18 x 30 casillas sin nada, lo mas cerca posible del chiringuito
S=np.zeros((H+1,W+1),int);S[1:,1:]=np.cumsum(np.cumsum((col!=0)|(te!=2),0),1);me=None
for w,h_ in((20,32),(18,30),(16,28)):
    F=(S[h_:,w:]-S[:-h_,w:]-S[h_:,:-w]+S[:-h_,:-w])==0;y,x=np.where(F)
    if len(x):i=((x+w/2-781)**2+(y+h_/2-1294)**2).argmin();J['campo']=[int(x[i]),int(y[i]),w,h_];break
print('campo',J['campo'])
# escondites: rincones pegados a un muro, repartidos por un barrio pequeno de Melilla la Vieja, todos comunicados
an=(reg==1)&(col==0)&np.isin(te,(5,6,7,14,15,16,17,18,9,10));lab,_=nd.label(an);RA=25
K=nd.uniform_filter(((an)&(dt>=1.)&(dt<3)).astype(float),RA*2);V=nd.uniform_filter((an&(dt>3)).astype(float),RA*2);me=(-1,)
for y in range(650,830,3):
    for x in range(862,1110,3):
        if dt[y,x]>2.5 and an[y,x]:
            v=K[y,x]+.5*V[y,x]
            if v>me[0]:me=(v,x,y)
_,cx,cy=me;l0=lab[cy,cx];yy,xx=np.mgrid[:H,:W];Z=(lab==l0)&((xx-cx)**2+(yy-cy)**2<RA*RA);print('escondite en',cx,cy,'suelo',int(Z.sum()),js['calles'][min(cal[cy,cx],len(js['calles'])-1)])
geo=np.full((H,W),np.inf);from collections import deque
q=deque([(cx,cy)]);geo[cy,cx]=0
while q:
    x,y=q.popleft()
    for a,b in((1,0),(-1,0),(0,1),(0,-1)):
        if Z[y+b,x+a] and geo[y+b,x+a]==np.inf:geo[y+b,x+a]=geo[y,x]+1;q.append((x+a,y+b))
ok=(geo<90)&(dt>=1.)&(dt<2.6);y,x=np.where(ok);rng=np.random.default_rng(5);P=[]
for i in rng.permutation(len(x)):
    a,b=int(x[i]),int(y[i])
    if geo[b,a]>7 and all((a-p[0])**2+(b-p[1])**2>11 for p in P):P.append([a,b])
    if len(P)>=46:break
print('rincones',len(P));J['esc']={'c':[int(cx),int(cy)],'r':RA,'p':P}
json.dump(J,open(G+'juegos.json','w'),separators=(',',':'))
