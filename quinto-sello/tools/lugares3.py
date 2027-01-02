"""Version 3.1: puertas, vecinos, bancos, duelos y cofres sobre el plano real. Comprueba que se puede llegar andando o cambiando de dimension. Va despues de ciudad3.py."""
import json,zlib,struct,os,pickle,glob,sys,re,numpy as np
from scipy import ndimage as nd
import plano as pl;from plano import cas,W,H
import casas3 as cs
O=os.path.dirname(os.path.abspath(__file__))+'/../game/mapa/'
def lee(i):
    b=open(O+i+'.dat','rb').read();h=struct.unpack('<8I',b[:32]);w,hh=h[:2];assert (w,hh)==(W,H);p=32;B=[]
    for n in h[2:]:B.append(zlib.decompress(b[p:p+n]) if n else b'');p+=n
    P=np.frombuffer(B[1],'<i2').reshape(-1,4);g=lambda k:np.frombuffer(B[k],np.uint8).reshape(H,W);return g(2),g(3),g(4),json.load(open(O+i+'.json')),P
cr,tr,rr,jr,Pr=lee('r');ca,ta,ra,ja,Pa=lee('a')
def mata(t,c):
    y,x=np.mgrid[:H,:W].astype(np.int64);h=((x*7349)^(y*9151)^((x*y)&255)*37)&1023;q=lambda dy,dx:np.roll(np.roll(c,-dy,0),-dx,1)==0
    return np.isin(t,(4,5,15,16))&(h<np.where(t==15,46,26))&(c==0)&q(1,0)&q(0,1)&q(0,-1)
fx,fy=jr['sitios']['fuente']
def alcance(agua=False):
    fr=(cr==0)|(agua&(cr==2));fa=(ca==0)|(agua&(ca==2));lr,_=nd.label(fr);la,_=nd.label(fa);R=lr==lr[fy,fx];A=np.zeros_like(R)
    for _ in range(12):
        k=np.unique(la[R&fa]);A2=np.isin(la,k[k>0]);k=np.unique(lr[A2&fr]);R2=np.isin(lr,k[k>0])
        if (R2==R).all() and (A2==A).all():break
        R,A=R2,A2
    return R,A
R,A=alcance();Rn=nd.label(cr==0)[0];Rn=Rn==Rn[fy,fx];R2,A2=alcance(True);print('real',R.sum(),'solo andando',Rn.sum(),'alterada',A.sum(),'con flotador',R2.sum(),A2.sum())
mal=[]
for j,M1,M2,n_ in((jr,R,R2,'r'),(ja,A,A2,'a')):
    for n,(x,y) in j['sitios'].items():
        if not M1[y,x]:mal.append((n_,n,'flotador' if M2[y,x] else 'NO SE LLEGA'))
print('sitios con pega:',mal)
usado=np.zeros((H,W),bool)
for j in(jr,ja):
    for x,y in j['sitios'].values():usado[max(0,y-4):y+4,max(0,x-4):x+5]=1
def cerca(ok,q,k=60,m=2):
    x,y=cas(*q);r=int(k);x,y=int(x),int(y);X0,Y0=max(0,x-r),max(0,y-r);ys,xs=np.where((ok&~usado)[Y0:y+r+1,X0:x+r+1]);assert len(xs),('nada cerca de',q);d=(xs+X0-x)**2+(ys+Y0-y)**2;i=d.argmin();X,Y=int(xs[i]+X0),int(ys[i]+Y0);usado[Y-m:Y+m+1,X-m:X+m+1]=1;return [X,Y]
# puertas: en una fachada de verdad que mire al sur (o casi), con la calle despejada delante
S=pl.carga(0);AR=[]
for i,b in enumerate(S.ed):
    if b['k'] and b['k']!='S':continue
    for q,n,L in cs.aristas(b['g']):
        if n[1]>.86 and L>3.2:AR.append((q[0]+n[1]*L/2,q[1]-n[0]*L/2,n[0],n[1],L,i))
AR=np.array(AR);print('fachadas al sur',len(AR));D={}
casas=dict(bar=((-70,-40),'c83c3c'),archivo=((400,-190),'3c6ca8'),yamina=((-130,1560),'e0a030'),mercado=((-90,1735),'38905c'),casa_abuela=((-540,-330),'b858a0'),pena=((30,480),'2c88a8'),hospital=((-540,330),'e8e8f0'),taller=((-240,-270),'8c6c3c'),
 cafe=((-98,-32),'44586c'),libros=((-138,-72),'6c4830'),telas=((-168,-112),'94485c'),discos=((-188,-152),'503878'),portal=((-218,-192),'5c6c5c'),barbero=((-268,-112),'b04048'),churros=((-48,168),'d86838'),ultra=((-448,-232),'507848'),teteria=((-528,-232),'2c6c70'),portal_real=((-78,1650),'b86848'),motos=((-348,1494),'c85830'),chiringo=((32,1056),'2c88b0'))
for n,(q,c) in casas.items():
    x,y=cas(*q);d=np.hypot(AR[:,0]-x,AR[:,1]-y)
    for k in np.argsort(d)[:400]:
        ax,ay,nx,ny,L,i=AR[k];X=int(round(ax))-1;Y=int(np.floor(ay+.45))
        if (cr[Y+1:Y+4,X:X+2]!=0).any() or not Rn[Y+1,X] or usado[Y:Y+3,X:X+2].any():continue
        usado[Y-2:Y+4,X-2:X+4]=1;D[n]=[X,Y,c,round(float(np.arctan2(nx,ny)),3),round(float(ax*16-(X*16+16)),1),round(float(ay*16-(Y*16+2)),1)];print(n,'a',round(float(d[k])*2),'m',S.ed[int(i)]['n'] or '');break
    else:print('SIN PUERTA',n)
am=lambda c,k:nd.uniform_filter((c==0).astype(np.float32),k)
ab=(am(cr,5)>.9)&Rn&~mata(tr,cr)&(tr!=6);ab0=(am(cr,5)>.9)&Rn&~mata(tr,cr);aa=(am(ca,5)>.85)&A&~mata(ta,ca)
pu=lambda n,dx=-3,dy=4:pl.met(D[n][0]+dx,D[n][1]+dy);s=lambda j,n,dx,dy:pl.met(j['sitios'][n][0]+dx,j['sitios'][n][1]+dy)
npc=dict(pescador=(215,95),legion=s(jr,'d5',-8,6),taxista=(-28,112),enfermera=pu('hospital'),vijay=(-190,-90),samuel=pu('taller'),chaval=(-330,640),chavala=(-120,-40),senor=(-150,-50),raquel=(50,700),abdel=pu('mercado'),yamina=pu('yamina'))
NP={n:cerca(ab,q) for n,q in npc.items()}
npa=dict(aguador=(330,-70),panadera=(-150,-60),colono=(130,420),nina=(-160,1640),sereno=(-150,-230),torero=(-300,385));NA={n:cerca(aa,q,90) for n,q in npa.items()}
ban=[cerca(ab,q,80) for q in((60,70),(-120,-110),(340,-90),(-300,560),(-150,1680),(-650,-420),(90,430),(-30,820),(130,-430),(-620,-800),(-1680,-1350),(-1500,-2100))]
bana=[cerca(aa,q,90) for q in((50,72),(-170,-90),(140,410),(-160,1690),(-140,-260),(330,-75))]
ar=dict(fuente=cerca(ab&(am(cr,9)>.9),(33,64),m=4),toro=cerca(ab0&(am(cr,13)>.8),(-300,395),m=6),farero=cerca(ab&(am(cr,11)>.6),(490,-180),m=6),perro=cerca(ab0&(am(cr,13)>.8),(-170,1590),m=6),ladron=cerca(ab0&(am(cr,13)>.72),(-170,-250),m=6),prisa=cerca(ab0&(am(cr,13)>.95),(20,860),m=6))
def rincon(c,ok):
    n=sum((np.roll(np.roll(c,a,0),b,1)!=0).astype(int) for a,b in((0,1),(0,-1),(1,0)));return ok&(n>=2)&(np.roll(c,1,0)!=0)&(np.roll(c,-1,0)==0)
g=np.random.default_rng(17);cof={'r':[],'a':[]};bot=['duros50','caja','bocata','pet','nervio1','duros30','termo','caja','duros80','nervio1'];bota=['duros80','nervio1','caja','anillo3','petmax','duros100','caja','termo','petmax','nervio1','caja']
def elige(M,k,bt,reg):
    i=0
    for z in range(1,12):
        for _ in range(k):
            ys,xs=np.where(M&(reg==z)&~usado)
            if len(xs)==0:continue
            q=g.integers(len(xs));x,y=int(xs[q]),int(ys[q]);usado[y-6:y+7,x-6:x+7]=1;yield [x,y,bt[i%len(bt)]];i+=1
cof['r']+=list(elige(rincon(cr,Rn&~mata(tr,cr)),3,bot,rr));cof['a']+=list(elige(rincon(ca,A&~mata(ta,ca)),2,bota,ra))
pat=R&~Rn&(cr==0);print('patios a los que se entra por la otra Melilla',int(pat.sum()));lb,nl=nd.label(pat);sz=nd.sum(pat,lb,range(1,nl+1)) if nl else [];k=0
for i in np.argsort(-np.array(sz)):
    ys,xs=np.where((lb==i+1)&~usado)
    if len(xs)<2:continue
    q=len(xs)//2;x,y=int(xs[q]),int(ys[q]);usado[y-3:y+4,x-3:x+4]=1;cof['r'].append([x,y,['anillo1','caja','duros100','caja','nervio1','caja'][k%6]]);k+=1
    if k>=6:break
piez=[cerca(ab,q,90) for q in((330,-100),(-230,-130),(-200,1420),(-600,-500),(60,-520),(-60,560))]
# losas gemelas: ocho casillas seguidas libres
fr=(cr==0).astype(np.uint8);fa=(ca==0).astype(np.uint8);fila=lambda f:nd.minimum_filter(f,size=(4,11),origin=(0,-4))>0;par={}
for n,mp,q in(('g1','r',(-280,-60)),('g2','r',(-60,640)),('g3','r',(360,-120)),('g4','r',(-200,1690)),('g5','a',(60,110))):par[n]=cerca(fila(fr if mp=='r' else fa)&(Rn if mp=='r' else A),q,120,5)
# la hoguera de la portada: delante del Palacio, mirando a su fachada
pa=next(p for p in jr['pos'] if p[0].startswith('Palacio'));am9=am(cr,9);ca_=np.radians(pa[4]);b_=None
for r in range(7,24):
    for d in range(-8,9):
        x,y=int(pa[2]/16+np.sin(ca_)*r+np.cos(ca_)*d),int(pa[3]/16+np.cos(ca_)*r-np.sin(ca_)*d);q=am9[y,x]-abs(r-13)*.012-abs(d)*.01
        if b_ is None or q>b_[0]:b_=(q,x,y)
fuego=[b_[1],b_[2],pa[4]];print('hoguera',fuego,round(float(b_[0]),2))
js=dict(fuego=fuego,casas=D,npc=NP,npa=NA,ban=ban,bana=bana,are=ar,cof=cof,piez=piez,par=par);json.dump(js,open(O+'lugares.json','w'),separators=(',',':'));print(NP);print(NA);print(ar);print(par);print({k:len(v) for k,v in cof.items()},k,'patios')
