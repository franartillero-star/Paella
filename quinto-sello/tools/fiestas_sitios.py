"""Donde van las cosas de las fiestas: guirnaldas de fachada a fachada, puestos en la Plaza de Espana, feria en la explanada de San Lorenzo, recorrido de la Avenida. Escribe mapa/fiestas.json (casillas)"""
import sys,os,struct,zlib,json,numpy as np
from scipy import ndimage as nd
from skimage.graph import route_through_array as RT
G=os.path.dirname(os.path.abspath(__file__))+'/../game/mapa/'
d=open(G+'r.dat','rb').read();h=struct.unpack('<8I',d[:32]);W,H=h[:2];o=32;B=[]
for l in h[2:]:B.append(zlib.decompress(d[o:o+l]) if l else b'');o+=l
col=np.frombuffer(B[2],np.uint8)[-W*H:].reshape(H,W);te=np.frombuffer(B[3],np.uint8)[:W*H].reshape(H,W);js=json.load(open(G+'r.json'));cal=np.frombuffer(B[5],'<u2').reshape(H,W);L=[str(x) for x in js['calles']]
casa=nd.binary_opening(col==1,np.ones((3,3)));dt=nd.distance_transform_edt(col==0);C=np.where(col==0,1+4./(dt**2+1.),9999.)
def camino(P,paso=1):
    out=[]
    for p,q in zip(P,P[1:]):r,_=RT(C,(p[1],p[0]),(q[1],q[0]),fully_connected=True,geometric=True);out+=[(x+.5,y+.5) for y,x in r]
    r=np.array(out);return np.stack([nd.uniform_filter1d(r[:,i],13,mode='nearest') for i in(0,1)],1)[::paso]
def guirnaldas(P,cada=9,mx=17):
    r=camino(P);R=[];u=-99
    for i in range(6,len(r)-6):
        if i-u<cada:continue
        t=r[i+6]-r[i-6];t/=np.hypot(*t)+1e-9;me=None
        for giro in np.linspace(-.5,.5,9): # la fachada mas cercana de cada lado
            n=np.array((-t[1]*np.cos(giro)-t[0]*np.sin(giro),t[0]*np.cos(giro)-t[1]*np.sin(giro)));e=[]
            for s in(1,-1):
                for k in np.arange(1,mx,.25):
                    x,y=r[i]+n*k*s
                    if casa[int(y),int(x)]:e.append((x-n[0]*s*.1,y-n[1]*s*.1,k));break
            if len(e)==2 and 5<e[0][2]+e[1][2]<mx and(me is None or e[0][2]+e[1][2]<me[2]):me=(e[0],e[1],e[0][2]+e[1][2])
        if me:R.append([round(float(v),2) for v in(*me[0][:2],*me[1][:2])]);u=i
    return R
def sitio(x,y,r):
    yy,xx=np.ogrid[:H,:W];m=(yy-y)**2+(xx-x)**2<=r*r;D=np.where(m,dt,0);b,a=np.unravel_index(D.argmax(),D.shape);return int(a),int(b),float(D[b,a])
J={};AV=[(774,807),(731,774),(699,753),(658,716),(627,701),(613,684)]
q=lambda p:sitio(*p,6)[:2]
J['ave']=guirnaldas([q(p) for p in AV]);J['ruta']=[[round(float(x),1),round(float(y),1)] for x,y in camino([q(p) for p in AV],4)]
i=L.index("Calle General O'Donnell");y,x=np.where((cal==i)&(dt>2));k=np.argsort(x);P=[(int(x[j]),int(y[j])) for j in k[np.linspace(0,len(k)-1,5).astype(int)]];J['odo']=guirnaldas(P)
for n,nom in(('mar','Calle General García Margallo'),('cas','Calle Castelar')):i=L.index(nom);y,x=np.where((cal==i)&(dt>1.5));k=np.argsort(y if n=='cas' else x);P=[(int(x[j]),int(y[j])) for j in k[np.linspace(0,len(k)-1,5).astype(int)]];J[n]=guirnaldas(P,8)
J['real']=guirnaldas([q(p) for p in((745,1470),(711,1490),(700,1530),(726,1560))],8);J['ras']=guirnaldas([q(p) for p in((560,700),(540,680),(520,720),(480,700))],8)
# plaza: huecos alrededor de la fuente
D=dt.copy();fx,fy=800.5,833.5;yy,xx=np.ogrid[:H,:W];rr=np.sqrt((yy-fy)**2+(xx-fx)**2);D[(rr<11)|(rr>40)|(te==6)]=0;S=[]
while len(S)<16:
    b,a=np.unravel_index(D.argmax(),D.shape);v=D[b,a]
    if v<2.3:break
    S.append([int(a),int(b),round(float(v),1)]);D[(yy-b)**2+(xx-a)**2<36]=0
J['plaza']=S
def claro(x,y,w,h,R=26):
    me=None
    for b in range(y-R,y+R):
        for a in range(x-R,x+R):
            if (te[b-h:b+h+1,a-w:a+w+1]==6).any() or (col[b-h:b+h+1,a-w:a+w+1]!=0).any():continue
            d=(a-x)**2+(b-y)**2
            if me is None or d<me[0]:me=(d,a,b)
    return [int(me[1]),int(me[2])] if me else None
J['iftar']=[v for v in(claro(545,690,3,3,40),claro(716,1478,3,3,40),claro(795,868,4,4),claro(660,690,4,4)) if v];print('iftar',J['iftar'])
json.dump(J,open(G+'fiestas.json','w'),separators=(',',':'));print({k:len(v) for k,v in J.items()});print(S);print(J['ave'][:4],J['ruta'][:3],J['ruta'][-2:])
