"""Coloca puertas, vecinos, bancos y cofres de la ciudad comprobando que se puede llegar (andando o cambiando de dimension)."""
import json,zlib,struct,os,numpy as np
from scipy import ndimage as nd
O=os.path.dirname(os.path.abspath(__file__))+'/../game/mapa/'
def lee(i):
    b=open(O+i+'.dat','rb').read();h=struct.unpack('<8I',b[:32]);W,H=h[:2];p=32;B=[]
    for n in h[2:]:B.append(zlib.decompress(b[p:p+n]));p+=n
    return np.frombuffer(B[2],np.uint8).reshape(H,W),np.frombuffer(B[3],np.uint8).reshape(H,W),np.frombuffer(B[4],np.uint8).reshape(H,W),json.load(open(O+i+'.json'))
cr,tr,rr,jr=lee('r');ca,ta,ra,ja=lee('a');H,W=cr.shape
def mata(t,c):
    y,x=np.mgrid[:H,:W].astype(np.int64);h=((x*7349)^(y*9151)^((x*y)&255)*37)&1023;q=lambda dy,dx:np.roll(np.roll(c,-dy,0),-dx,1)==0
    return np.isin(t,(4,5,15,16))&(h<np.where(t==15,46,26))&(c==0)&q(1,0)&q(0,1)&q(0,-1)
def libre(c): # cabe un personaje de 10x7: basta con casillas unidas por los lados
    return c==0
def alcance(agua=False):
    fr=libre(cr)|(agua&(cr==2));fa=libre(ca)|(agua&(ca==2));lr,_=nd.label(fr);la,_=nd.label(fa);x,y=267,600;R=lr==lr[y,x];A=np.zeros_like(R)
    for _ in range(12):
        k=np.unique(la[R&fa]);A2=np.isin(la,k[k>0]);k=np.unique(lr[A2&fr]);R2=np.isin(lr,k[k>0])
        if (R2==R).all() and (A2==A).all():break
        R,A=R2,A2
    return R,A
R,A=alcance();Rn=nd.label(libre(cr))[0];Rn=Rn==Rn[600,267];R2,A2=alcance(True);print('real',R.sum(),'solo andando',Rn.sum(),'alterada',A.sum(),'con flotador',R2.sum(),A2.sum())
for n,(x,y) in list(ja['sitios'].items()):print(n,'ok' if A[y,x] else('flotador' if A2[y,x] else 'NO'),end=' ')
print()
usado=np.zeros((H,W),bool)
for j in(jr,ja):
    for x,y in j['sitios'].values():usado[max(0,y-3):y+3,max(0,x-3):x+4]=1
def cerca(ok,x,y,k=60,m=2):
    ys,xs=np.where(ok&~usado);d=(xs-x)**2+(ys-y)**2;i=d.argmin();assert d[i]<k*k,(x,y,d[i]**.5);X,Y=int(xs[i]),int(ys[i]);usado[Y-m:Y+m+1,X-m:X+m+1]=1;return X,Y
def puertas(c,t,Q): # fachada que mira al sur: dos casillas de pared y calle despejada debajo
    s=lambda dy,dx:np.roll(np.roll(c,-dy,0),-dx,1);T=lambda dy,dx:np.roll(np.roll(t,-dy,0),-dx,1)
    ok=(T(0,0)==8)&(T(0,1)==8)&(T(-1,0)==8)&(T(-1,1)==8)&(s(1,0)==0)&(s(1,1)==0)&(s(2,0)==0)&(s(2,1)==0)&(c==1);ok&=np.roll(Q,-1,0)&np.roll(np.roll(Q,-1,0),-1,1);return ok
P=puertas(cr,tr,Rn);D={}
casas=dict(bar=(243,590,'c83c3c'),archivo=(334,578,'3c6ca8'),yamina=(160,806,'e0a030'),mercado=(140,838,'38905c'),casa_abuela=(196,506,'b858a0'),pena=(250,640,'2c88a8'),hospital=(214,520,'e8e8f0'),taller=(238,556,'8c6c3c'))
for n,(x,y,c) in casas.items():X,Y=cerca(P,x,y,45,3);D[n]=[X,Y,c]
ab=(nd.uniform_filter((cr==0).astype(float),5)>.9)&Rn&~mata(tr,cr);aa=(nd.uniform_filter((ca==0).astype(float),5)>.85)&A&~mata(ta,ca)
Sx=jr['sitios'];Ax=ja['sitios']
npc=dict(pescador=(300,612),legion=(Sx['d5'][0]-8,Sx['d5'][1]+6),taxista=(272,604),enfermera=(208,524),vijay=(246,562),samuel=(236,570),chaval=(200,690),chavala=(230,588),senor=(228,583),raquel=(228,700),abdel=(136,842),yamina=(158,812))
NP={n:cerca(ab,*q) for n,q in npc.items()}
npa=dict(aguador=(330,604),panadera=(212,590),colono=(290,655),nina=(150,830),sereno=(252,556),torero=(190,626))
NA={n:cerca(aa,*q) for n,q in npa.items()}
ban=[cerca(ab,*q) for q in((270,600),(226,582),(330,590),(196,740),(150,850),(190,470),(300,620),(230,760),(300,470),(240,330),(145,266),(180,120))]
bana=[cerca(aa,*q) for q in((266,606),(214,588),(290,660),(140,836),(246,556),(330,598))]
ar=dict(fuente=cerca(ab,266,604,m=4),toro=cerca(ab&(nd.uniform_filter((cr==0).astype(float),13)>.8),186,626,m=6),farero=cerca(ab&(nd.uniform_filter((cr==0).astype(float),11)>.6),356,597,m=6),perro=cerca(ab&(nd.uniform_filter((cr==0).astype(float),13)>.75),130,820,m=6),ladron=cerca(ab&(nd.uniform_filter((cr==0).astype(float),13)>.7),238,552,m=6),prisa=cerca(ab&(nd.uniform_filter((cr==0).astype(float),13)>.95),222,790,m=6))
# cofres: rincones sin salida, repartidos por zonas; y patios a los que solo se entra por la otra Melilla
def rincon(c,ok):
    n=sum((np.roll(np.roll(c,a,0),b,1)!=0).astype(int) for a,b in((0,1),(0,-1),(1,0)))
    return ok&(n>=2)&(np.roll(c,1,0)!=0)&(np.roll(c,-1,0)==0)
g=np.random.default_rng(17);RE=['mar','vieja','centro','parque','puerto','paseo','real','rastro','fuertes','acantilados','rio','cabrerizas'];cof={'r':[],'a':[]}
bot=['duros50','caja','bocata','pet','nervio1','duros30','termo','caja','duros80','nervio1'];bota=['duros80','nervio1','caja','anillo3','petmax','duros100','caja','termo','petmax','nervio1','caja']
def elige(M,k,bt,reg):
    i=0
    for z in range(1,12):
        for _ in range(k):
            ys,xs=np.where(M&(reg==z)&~usado)
            if len(xs)==0:continue
            q=g.integers(len(xs));x,y=int(xs[q]),int(ys[q]);usado[y-6:y+7,x-6:x+7]=1;yield [x,y,bt[i%len(bt)]];i+=1
cof['r']+=list(elige(rincon(cr,Rn&~mata(tr,cr)),2,bot,rr));cof['a']+=list(elige(rincon(ca,A&~mata(ta,ca)),2,bota,ra))
pat=R&~Rn&(cr==0);ys,xs=np.where(pat);print('patios',len(xs));lb,nl=nd.label(pat);sz=nd.sum(pat,lb,range(1,nl+1));k=0
for i in np.argsort(-np.array(sz)):
    ys,xs=np.where((lb==i+1)&~usado)
    if len(xs)<2:continue
    q=len(xs)//2;x,y=int(xs[q]),int(ys[q]);usado[y-3:y+4,x-3:x+4]=1;cof['r'].append([x,y,['anillo1','caja','duros100','caja','nervio1','caja'][k%6]]);k+=1
    if k>=6:break
fl=R2&~R&(cr==0);ys,xs=np.where(fl);print('solo con flotador',len(xs))
# piezas de ceramica (mision) y sitios de la mision de carteles
piez=[cerca(ab,*q) for q in((340,570),(222,566),(150,790),(200,480),(290,440),(240,700))]
js=dict(casas=D,npc=NP,npa=NA,ban=ban,bana=bana,are=ar,cof=cof,piez=piez);json.dump(js,open(O+'lugares.json','w'),separators=(',',':'));print({k:(v[0],v[1]) for k,v in D.items()});print(NP);print(NA);print(ar);print({k:len(v) for k,v in cof.items()},k,'patios')
