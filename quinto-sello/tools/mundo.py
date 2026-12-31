"""Monta las dos ciudades (real y alterada) en casillas de 16 px a partir del terreno real. uso: mundo.py [r|a]"""
import sys,os,json,zlib,struct;A=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,A)
from casas import *;from scipy import ndimage as nd
GEO=os.environ.get('GEO',A+'/geo');OUT=A+'/../game/mapa/'
MAR,ORI,ARE,ROC,TIE,HIE,CAR,ACE,EDI,RIO,MUE,BOS,MUR,SEN,PIS,MAT,JAR,EST,ADO,VAC,ESC,SOM=range(22)
NAT=[ARE,TIE,SEN,MAT,HIE,JAR,BOS];TN={ARE:'ARE',TIE:'TIE',SEN:'SEN',MAT:'MAT',HIE:'HIE',JAR:'JAR',BOS:'BOS',ROC:'ROC',CAR:'CAR',ACE:'ACE',MUE:'MUE',PIS:'PIS',ADO:'ADO',EST:'ADO',EDI:'ACE',MUR:'ADO',ESC:'TIE'}
AGUA=(MAR,ORI,RIO,SOM)
REG=['mar','vieja','centro','parque','puerto','paseo','real','rastro','fuertes','acantilados','rio','cabrerizas']
def dentro(x,y,P):
    c=np.zeros(x.shape,bool);n=len(P)
    for i in range(n):
        (x1,y1),(x2,y2)=P[i],P[i-1];q=((y1>y)!=(y2>y));c^=q&(x<(x2-x1)*(y-y1)/((y2-y1) or 1e-9)+x1)
    return c
def regiones(H,W):
    y,x=np.mgrid[:H,:W];g=np.full((H,W),REG.index('rio'),np.uint8)
    def z(n,P):g[dentro(x,y,P)]=REG.index(n)
    z('cabrerizas',[(0,200),(235,200),(262,390),(160,372),(100,392),(0,440)]);z('rastro',[(0,440),(100,392),(160,372),(262,390),(236,440),(236,500),(190,520),(0,470)])
    z('fuertes',[(262,390),(470,390),(470,558),(300,558),(270,548),(246,500),(236,500),(236,440)]);z('acantilados',[(0,0),(470,0),(470,390),(262,390),(235,200),(0,200)])
    z('centro',[(236,500),(246,500),(270,548),(300,558),(300,600),(278,612),(262,612),(196,598),(196,580),(262,585),(196,555),(190,520)]);z('parque',[(188,552),(200,552),(264,586),(256,602),(192,592)])
    z('vieja',[(300,556),(470,556),(470,612),(345,612),(322,606),(300,600)]);z('puerto',[(300,600),(322,606),(345,612),(470,612),(470,760),(262,760),(236,662),(258,612),(278,612)])
    z('paseo',[(236,662),(262,760),(262,900),(186,900),(186,700),(200,690)]);z('real',[(0,730),(186,730),(186,900),(0,900)])
    return g
def altera(ter,ids,reg):
    H,W=ter.shape;y,x=np.mgrid[:H,:W];t=ter.copy();r=np.random.default_rng(3)
    d=dentro(x,y,[(268,606),(302,598),(322,612),(330,640),(352,652),(372,700),(330,724),(262,712),(236,672)])&np.isin(ter,(MAR,ORI));t[d]=ARE  # el puerto seco
    t[(reg==REG.index('real'))&(ter==CAR)]=RIO;t[(ter==RIO)&(reg!=REG.index('real'))&(reg!=REG.index('acantilados'))]=SEN
    n=ids.max()+1;ar=np.bincount(ids.ravel(),minlength=n);ru=(r.random(n)<.17)&(ar<60);ru[0]=False;t[ru[ids]&(ter==EDI)]=ESC
    def grieta(P,w):
        for (a,b),(c,e) in zip(P,P[1:]):
            L=int(max(abs(c-a),abs(e-b)))*2
            for i in range(L+1):
                q=i/L;X=a+(c-a)*q+3*np.sin(i*.21)+1.5*np.sin(i*.57);Y=b+(e-b)*q+3*np.cos(i*.17);m=(x-X)**2+(y-Y)**2<=(w+np.sin(i*.31)*.8)**2;t[m&~np.isin(t,(MAR,ORI))]=VAC
    grieta([(0,508),(60,520),(118,512),(150,540),(176,530),(196,545)],2.4);grieta([(196,545),(214,520),(238,496),(262,470),(330,448)],2.2);grieta([(196,545),(188,600),(214,640),(232,690)],2.2);grieta([(0,716),(80,712),(150,724),(186,716),(214,706)],2.4);grieta([(0,372),(80,360),(150,350),(262,352),(330,372)],2.4);grieta([(294,560),(298,580),(296,604)],1.7)
    return t
class Atlas:
    def __init__(s):s.ix={};s.L=[];s.add(np.zeros((16,16,4),np.uint8))
    def add(s,a):
        k=a.tobytes()
        if k not in s.ix:s.ix[k]=len(s.L);s.L.append(a.copy())
        return s.ix[k]
def hsh(x,y,k=0):return(((x*73856093)^(y*19349663)^(k*83492791))&0x7fffffff)%1000003/1000003.
class Mundo:
    def __init__(s,al):
        s.al=al;z=np.load(GEO+'/terreno.npz');s.J=json.load(open(GEO+'/nombres.json'));s.ids=z['ids'];s.cal=z['cal'];t=z['ter'].copy();s.H,s.W=H,W=t.shape;s.reg=regiones(H,W);y,x=np.mgrid[:H,:W]
        t[dentro(x,y,[(-1,-1),(470,-1),(262,36),(108,80),(56,143),(-1,180)])&~np.isin(t,(MAR,ORI))]=BOS;s.monte=t*0>1;s.monte|=dentro(x,y,[(-1,-1),(470,-1),(262,34),(107,78),(55,141),(-1,178)])
        V=(s.reg==1)&(x>303);t[V&np.isin(t,(ACE,CAR,TIE,SEN))]=ADO;t[V&(t==MAR)&False]=MAR
        # pasarelas fijas para que la ciudad vieja se una siempre al resto
        for (x0,x1,y0,y1,c) in((318,330,592,600,ADO),(326,332,586,600,ADO),(300,322,585,589,ADO),(322,328,585,588,ADO)):t[y0:y1,x0:x1]=c;s.ids[y0:y1,x0:x1]=0
        s.ids[t!=EDI]=0;s.mon=[];s.P=P=ALTE if al else REAL;s.over=np.zeros((H,W),np.int32);s.solid=np.zeros((H,W),bool);s.luces=[];s.t=t;s.hitos(t)
        if al:s.t=t=altera(t,s.ids,s.reg);s.ids[t!=EDI]=0
        s.T=texs(P);s.at=Atlas();s.ao=Atlas();s.c0={}
    def hitos(s,t): # deja sitio a los monumentos: (funcion, columna izq., fila base, ancho y fondo solidos en casillas)
        al=s.al
        L=[(faro,359,594,3,2,'faro'),(ayto,276,600,11,5,'ayto'),(templo,249,541,5,4,'templo'),(plaza_toros,179,619,9,6,'toros'),(kiosco,221,578,3,2,'kiosco'),(fuente,264,595,4,2,'fuente'),(portico,320,588,4,2,'santiago'),(portico,324,601,4,2,'marina'),
         (boca,330,593,2,2,'d1'),(boca,214,580,2,2,'d2'),(boca,342,585,2,2,'d3'),(boca,313,527,2,2,'d5'),(boca,285,64,2,2,'s1'),(boca,162,97,2,2,'s2'),(carrillo,232,586,3,2,'carrillo1'),(carrillo,192,735,3,2,'carrillo2'),(carrillo,186,463,3,2,'carrillo3'),(carrillo,128,850,3,2,'carrillo4'),(carrillo,306,592,3,2,'carrillo5'),(carrillo,150,262,3,2,'carrillo6')]
        if al:L+=[(barco,284,668,9,4,'d4'),(boca,134,848,2,2,'d6'),(boca,246,547,2,2,'d7'),(boca,264,601,2,2,'d8')]
        for f,x,y,w,h,n in L:
            a=f(al) if f is not barco else f(al);B=ADO if s.reg[y,x]==1 else(ARE if n=='d4' else ACE if n not in('s1','s2','d5') else TIE)
            hh=max(h,1);t[y-hh-1:y+3,x-2:x+w+2]=np.where(np.isin(t[y-hh-1:y+3,x-2:x+w+2],(EDI,MUR,MAR,ORI,RIO,BOS,ROC,TIE,JAR,HIE)),B,t[y-hh-1:y+3,x-2:x+w+2]);s.ids[y-hh-1:y+3,x-2:x+w+2]=0;s.mon.append((a,x,y,w,h,n))
    # ---------------------------------------------------------------- suelo
    def base(s,cx,cy):
        t=s.pt[cy:cy+3,cx:cx+3];k=(t.tobytes(),cx%4,cy%4);c=t[1,1];dv=0;h=hsh(cx,cy)
        if c in(HIE,JAR,MAT,BOS) and h<.16:dv=1+int(h*50)
        elif c in(TIE,SEN,ESC) and h<.1:dv=1+int(h*60)
        elif c in(ACE,ADO) and h<.05:dv=1+int(h*60)
        elif c==ARE and h<.05:dv=1+int(h*80)
        k+=(dv,)
        if k in s.c0:return s.c0[k]
        a=s.pinta(t,cx%4*16,cy%4*16,dv);i=s.at.add(a);s.c0[k]=i;return i
    def tx(s,c,ox,oy):return s.T[TN[c]][oy:oy+16,ox:ox+16]
    def pinta(s,t,ox,oy,dv):
        c=int(t[1,1]);P=s.P;o=np.zeros((16,16,4),np.uint8);o[...,3]=255;al=s.al
        def agua(m,cl):o[m]=(*cl,128)
        if c==VAC:
            o[...]=(0,0,0,64);v=t==VAC
            for (dy,dx) in((0,1),(2,1),(1,0),(1,2)):
                if not v[dy,dx]:
                    for i in range(16):
                        d=2+int(2.5*np.sin((i+(ox if dx==1 else oy))*.8)+(6 if dy==0 else 0))
                        for q in range(max(1,d)):
                            Y,X=((q,i) if dy==0 else (15-q,i) if dy==2 else (i,q) if dx==0 else (i,15-q));o[Y,X]=(*P['roc'][1 if q<d-1 else 0],255)
            return o
        if c in(CAR,ACE,ADO,MUE,PIS,EDI,MUR,EST):
            o[...,:3]=s.tx(c,ox,oy)
            if c in(ACE,ADO,EDI):
                for(dy,dx,sl) in((0,1,(slice(0,2),slice(None))),(2,1,(slice(14,16),slice(None))),(1,0,(slice(None),slice(0,2))),(1,2,(slice(None),slice(14,16)))):
                    if t[dy,dx]==CAR:o[sl][...,:3]=P['ace'][4];
                if t[2,1]==CAR:o[15,:,:3]=P['ace'][0]
                if t[1,2]==CAR:o[:,15,:3]=P['ace'][0]
                if dv and c!=EDI:
                    r=np.random.default_rng(dv+77);x,y=int(r.integers(3,11)),int(r.integers(3,11));Q=P['ace' if c==ACE else 'ado']
                    if dv%3==0:o[y:y+5,x:x+5,:3]=Q[1];o[y+1:y+4,x+1:x+4,:3]=Q[0]
                    else:
                        for i in range(5):o[min(15,y+i),min(15,x+int(r.integers(0,3))),:3]=Q[0]
            if c==CAR:
                if t[0,1] in(ACE,ADO,EDI):o[0:2,:,:3]=P['car'][0]
                if t[1,0] in(ACE,ADO,EDI):o[:,0,:3]=P['car'][0]
            if c==MUE and t[1,2] in AGUA:o[:,14:,:3]=P['mue'][0]
            if c==PIS:
                for(dy,dx,sl) in((0,1,(1,slice(None))),(2,1,(14,slice(None))),(1,0,(slice(None),1)),(1,2,(slice(None),14))):
                    if t[dy,dx]!=PIS:o[sl][...,:3]=(244,248,240) if not al else(140,180,210)
            if c not in(EDI,MUR) and t[1,0] in(EDI,MUR):o[:,0:4,:3]=(o[:,0:4,:3]*.66+np.array([20,10,40])*.34).astype(np.uint8)
            return o
        up=np.kron(t,np.ones((16,16),np.uint8));yy,xx=np.mgrid[:48,:48];wob=WOB[(yy)%16+oy%16,(xx)%16]
        def f(m):return blur(np.pad(m.astype(float),8,mode='edge'),4)[8:-8,8:-8]+wob
        SL=(slice(16,32),slice(16,32))
        if c in AGUA:
            deep=np.isin(up,(MAR,));w=np.isin(up,AGUA);land=~w;man=np.isin(up,(CAR,ACE,ADO,MUE,PIS,EDI,MUR,ROC,VAC));nat=land&~man
            cl={MAR:0,ORI:1,RIO:2,SOM:1}[c];o[...]=(cl*40+20,0,0,128)
            if deep.any() and c==ORI:o[(f(deep)>.5)[SL]]=(20,0,0,128)
            if nat.any():
                g=f(nat)[SL];n=[q for q in NAT if (t==q).any()] or [TIE];q=n[0];m=g>.5;e=(g>.34)&~m;o[e]=(200,0,0,128);tt=s.tx(q,ox,oy);o[m,:3]=tt[m];o[m,3]=255;b=(g>.5)&(g<.6);o[b,:3]=P[TN[q].lower()][1]
            if man[SL[0].start-1,16:32].any():
                K=P['roc'] if t[0,1]==ROC else P['mue'];h=7;o[:h,:,3]=255;o[:h,:,:3]=K[1];o[0,:,:3]=K[3];o[h-1,:,:3]=K[0];o[1:h-1,(3+ox)%8::8,:3]=K[0];o[h:h+1]=(200,0,0,128)
            for (dx,sl) in((0,(slice(None),slice(0,1))),(2,(slice(None),slice(15,16)))):
                if man[24,8 if dx==0 else 40]:o[sl]=(200,0,0,128)
            if man[40,24]:o[15:,:]=(200,0,0,128)
            return o
        if c==ROC:
            o[...,:3]=s.tx(ROC,ox,oy)
            for(dy,dx,sl,q) in((0,1,(slice(0,2),slice(None)),4),(2,1,(slice(14,16),slice(None)),0),(1,0,(slice(None),slice(0,1)),3),(1,2,(slice(None),slice(15,16)),0)):
                if t[dy,dx]!=ROC:o[sl][...,:3]=P['roc'][q]
            return o
        cc=TIE if c==ESC else c;o[...,:3]=s.tx(cc,ox,oy);pr=NAT.index(cc)
        for q in NAT[pr+1:]:
            m=up==q
            if m.any():
                g=f(m)[SL];w=g>.5;tt=s.tx(q,ox,oy);o[w,:3]=tt[w];K=P[TN[q].lower()];e=w&(g<.6);o[e,:3]=K[1];e2=(g>.42)&~w;o[e2,:3]=(o[e2,:3]*.78).astype(np.uint8)
        for q in(ACE,ADO,CAR,EDI,MUR): # borde de lo construido
            if t[0,1]==q:o[0,:,:3]=(o[0,:,:3]*.7).astype(np.uint8)
        if t[1,0] in(EDI,MUR):o[:,0:4,:3]=(o[:,0:4,:3]*.66+np.array([20,10,40])*.34).astype(np.uint8)
        if dv:
            r=np.random.default_rng(dv+5);x,y=int(r.integers(3,11)),int(r.integers(4,11));K=P[TN[cc].lower()]
            if cc in(HIE,JAR,MAT,BOS):
                F=[(236,72,88),(250,220,90),(244,244,250),(226,120,200),(250,150,60)][dv%5] if not al else [(110,240,220),(200,120,255),(120,160,255)][dv%3]
                if dv%2 and cc!=BOS:
                    for X,Y in((x,y),(x+4,y+2),(x+1,y+4)):
                        for q,w in((0,-1),(0,1),(-1,0),(1,0)):o[min(15,Y+w),min(15,X+q),:3]=F
                        o[min(15,Y),min(15,X),:3]=(255,250,200)
                else:
                    for q in range(-3,4):
                        for w in range(4-abs(q)):o[y+2-w,min(15,x+q),:3]=K[4 if w>1 else 3 if q<1 else 1]
            elif cc==ARE:o[y:y+2,x:x+3,:3]=(250,240,230) if dv%2 else (232,150,130);o[y+2,x:x+3,:3]=K[0]
            else:
                o[y:y+3,x:x+4,:3]=s.P['roc'][3];o[y,x:x+3,:3]=s.P['roc'][4];o[y+3,x:x+4,:3]=s.P['roc'][0];o[y+1:y+3,x+3,:3]=s.P['roc'][1]
        if c==ESC:
            r=np.random.default_rng(ox*3+oy+dv)
            for _ in range(5):x,y=int(r.integers(0,12)),int(r.integers(0,12));K=PA[1] if al else PW[7];o[y:y+3,x:x+4,:3]=K[3];o[y+3,x:x+4,:3]=K[0]
        return o
    # ---------------------------------------------------------------- edificios
    def estilo(s,i):
        b=s.J['edif'][i] if i<len(s.J['edif']) else None;n=(b or {}).get('n') or '';g=s.reg[int(min(s.H-1,b['y'])),int(min(s.W-1,b['x']))] if b else 0;q=(i*2654435761>>7)%1000
        if any(k in n for k in('Baluarte','Fuerte','Torre','Puerta','Falsa')):return 'F',q%8,3
        if g==1:return('V',q%8,2 if q%3 else 3)
        if g==2:return('M',q%8,3 if q%4 else 4)
        if g==4:return('I',(5,7,3)[q%3],2)
        if g==6:return('R',q%8,2)
        if g in(5,10):return(('P',(5,7,1,3,0)[q%5],4) if q%3==0 else('M' if q%3==1 else 'R',q%8,3 if q%3==1 else 2))
        if g in(8,7,11):return(('R',q%8,2) if q%4 else('P',(5,7,0,3)[q%4],3))
        return('R',(5,1,7)[q%3],2)
    def casas(s):
        t,ids=s.t,s.ids;H,W=s.H,s.W;b=(t==EDI)|(t==MUR);s.solid|=b;ab=np.zeros((H,W),np.int32);run=ab.copy()
        for y in range(H-1,-1,-1):ab[y]=np.where(b[y],(ab[y+1] if y<H-1 else 0)+1,0)
        arr=ab*0
        for y in range(H):arr[y]=np.where(b[y],(arr[y-1] if y else 0)+1,0)
        run=np.where(b,ab+arr-1,0);es={}
        def st(i):
            if i not in es:es[i]=s.estilo(i)
            return es[i]
        ca={};cb={}
        for y,x in zip(*np.nonzero(b)):
            i=int(ids[y,x]);S,p,n=st(i) if t[y,x]==EDI else('S',0,2);d=ab[y,x]-1;r=run[y,x];n=min(n,max(1,r-1))
            bi=int(ids[y+d,x]) if y+d<H else i;tb=t[y+d,x]
            if d<min((st(bi)[2] if tb==EDI else 2),max(1,r-1)): # fachada, segun el edificio de la base
                S,p,n=st(bi) if tb==EDI else('S',0,2);n=min(n,max(1,r-1))
                L=lambda q:0<=q<W and b[y,q] and ab[y,q]-1==d and int(ids[y+d,q])==bi
                v=(x*7+bi*3)%12 if S!='F' else x%4;v=(x+bi)%12;lz=hsh(x,y,3)<(.4 if s.al else .10);k=(S,p,d,n,v,not L(x-1),not L(x+1),lz)
                if k not in ca:ca[k]=s.at.add(fach(S,p,d,n,v,k[5],k[6],bool(s.al),lz))
                s.suelo[y,x]=ca[k]
                if d==0 and lz and hsh(x,y,4)<.3:s.luces.append((x*16+8,y*16+6,1))
            else:
                D=lambda yy,xx:not(0<=yy<H and 0<=xx<W and b[yy,xx] and ids[yy,xx]==i and t[yy,xx]==t[y,x])
                N,So,E,O=D(y-1,x),D(y+1,x) or ab[y+1,x]-1<min((st(int(ids[y+d,x]))[2] if t[y+d,x]==EDI else 2),max(1,r-1)),D(y,x+1),D(y,x-1)
                h=hsh(x,y,9);dc=0
                if not(N or So or E or O) or h<.05:dc=1+int(h*4) if hsh(x,y,8)<.3 else 0
                S2=S;m=(PA[p%len(PA)] if s.al else PW[p%8]) if S not in('F','S') else s.P['ado'];kk=(i%4 if S not in('F','S') else 1);k=(kk,x%2,y%2,N,So,E,O,dc if S not in('F','S') else 0,S in('F','S'),p%8 if S not in('F','S') else 0)
                if k not in cb:cb[k]=s.at.add(azotea(kk,x%2,y%2,N,So,E,O,s.al,k[7],m))
                s.suelo[y,x]=cb[k]
    # ---------------------------------------------------------------- piezas sueltas
    def pon(s,im,px,py,filas): # imagen con esquina en pixeles; las ultimas 'filas' casillas van al suelo y el resto por encima
        h,w=im.shape[:2];x0,y0=px//16,py//16;x1,y1=(px+w-1)//16,(py+h-1)//16;c=np.zeros(((y1-y0+1)*16,(x1-x0+1)*16,4),np.uint8);pega(c,im,px-x0*16,py-y0*16)
        for j in range(y0,y1+1):
            for i in range(x0,x1+1):
                q=c[(j-y0)*16:(j-y0)*16+16,(i-x0)*16:(i-x0)*16+16]
                if not(0<=j<s.H and 0<=i<s.W) or not q[...,3].any():continue
                if j>y1-filas:b=s.at.L[s.suelo[j,i]].copy();pega(b,q,0,0);s.suelo[j,i]=s.at.add(b)
                else:b=s.ao.L[s.over[j,i]].copy();pega(b,q,0,0);s.over[j,i]=s.ao.add(b)
    def pieza(s,im,cx,cy,w=1,h=1,filas=None): # centrada sobre la huella, apoyada en la fila cy
        H,W=im.shape[:2];s.pon(im,cx*16+(w*16-W)//2,(cy+1)*16-H,filas or h);s.solid[cy-h+1:cy+1,cx:cx+w]=True;s.occ[max(0,cy-h-1):cy+3,max(0,cx-2):cx+w+2]=True
    def libre(s,x,y,m=1):
        z=s.solid[y-m:y+m+1,x-m:x+m+1];return 3<x<s.W-4 and 3<y<s.H-4 and not s.occ[y,x] and not z.any()
    def todo(s):
        H,W=s.H,s.W;s.pt=np.pad(s.t,1,mode='edge');s.suelo=np.zeros((H,W),np.int32);s.occ=np.zeros((H,W),bool);t=s.t;al=s.al;P=s.P
        for y in range(H):
            for x in range(W):s.suelo[y,x]=s.base(x,y)
        print('suelo',len(s.at.L));s.casas();print('casas',len(s.at.L));s.solid|=np.isin(t,(MAR,VAC,ROC))
        for a,x,y,w,h,n in s.mon:s.pieza(a,x,y,w,h)
        for a,x,y,w,h,n in s.mon:
            if n in('santiago','marina'):s.solid[y-h+1:y+1,x+1:x+3]=False # se pasa por debajo
            if n[0] in 'ds' and n[1:].isdigit():s.solid[y,x:x+w]=False
        s.puerta={n:(x+w//2,y+1) for a,x,y,w,h,n in s.mon};free=~s.solid
        PI=[pino(P['bos'],k,al) for k in(1,5)];PM=[palmera(P['hie'],0,al),palmera(P['jar'],2,al)];FI=[ficus(P['hie'],3,al)];AR=[arbusto(P[k],1) for k in('hie','bos')];FA=farola(P,al)
        import math;MTc=s.reg==REG.index('parque')
        for a,b in s.J['arboles']:
            x,y=int(a),int(b)
            if 0<=x<W and 0<=y<H and s.libre(x,y):s.pieza(PM[(x+y)%2] if s.reg[y,x] in(2,3,5) else PI[x%2],x,y)
        for y in range(4,H-4): # parques, bosques, paseo, calles
            for x in range(4,W-4):
                c=t[y,x]
                if c in(CAR,ACE,ADO) and s.reg[y,x]==0:continue
                if s.solid[y,x] or s.occ[y,x]:continue
                h=hsh(x,y,1)
                if c==BOS:
                    if s.monte[y,x]:continue
                    if (x+(y//2%2)*2)%4==0 and y%2==0 and h<.8 and s.libre(x,y,0):s.pieza(PI[int(h*9)%2],x,y);s.occ[y-1:y+2,x-1:x+2]=False;s.occ[y,x]=True
                elif c in(HIE,JAR) and h<.055 and s.libre(x,y):s.pieza(FI[0] if h<.012 and MTc[y,x] else PM[x%2] if h<.03 else PI[0],x,y)
                elif c==MAT and h<.03 and s.libre(x,y):s.pieza(PI[1],x,y)
                elif c==TIE and h<.010 and s.libre(x,y):s.pieza(PI[1] if h<.005 else palmera(P['mat'],1,al),x,y)
                elif c==ACE and t[y,x+1:x+4].tolist().count(ARE)>=2 and y%5==0 and s.libre(x,y):s.pieza(PM[0],x,y)
                elif c in(ACE,ADO) and h<.03 and s.libre(x,y) and (t[y-1:y+2,x-1:x+2]==CAR).any():s.pieza(FA,x,y);s.luces.append((x*16+8,y*16-26,2))
                elif c==ADO and h<.02 and s.libre(x,y):s.pieza(FA,x,y);s.luces.append((x*16+8,y*16-26,2))
                elif c==SEN and h<.02 and MTc[y,x] and s.libre(x,y):s.pieza(banco(),x,y,1)
                elif c==CAR and h<.012 and (t[y-1:y+2,x-2:x+3]==CAR).all() and s.libre(x,y):s.pieza(coche(int(h*9999),al),x,y,2)
                elif c==ARE and h<.02 and s.reg[y,x] in(5,9) and not al and s.libre(x,y):s.pieza(sombrilla(int(h*999)),x,y)
        mon=np.zeros((H,W),bool)
        for y in range(2,H-2): # el monte del limite: arbolado cerrado
            for x in range(1,W-2):
                if s.monte[y,x] and t[y,x]==BOS:
                    s.solid[y,x]=True
                    if (x+y%2)%2==0:s.pon(PI[(x+y)%2],x*16-8,y*16-32,1)
        s.solid[:3]=s.solid[-3:]=True;s.solid[:,:3]=s.solid[:,-3:]=True
        for x in range(3,W-3,2):
            if not s.solid[H-4,x] :s.pieza(obra(),x,H-4,2)
        for y in range(3,H-3,2):
            if not s.solid[y,3]:s.pieza(obra(),3,y,2)
        if not al:
            for k,(x,y) in enumerate(((262,612),(288,640),(180,640),(208,560),(192,745),(120,858),(188,470),(290,470),(246,330),(140,268),(112,585),(316,596))):
                q=[(abs(i)+abs(j),x+i,y+j) for i in range(-9,10) for j in range(-9,10) if s.libre(x+i,y+j,2) and not s.solid[y+j-1:y+j+3,x+i-2:x+i+4].any()]
                if q:_,a,b=min(q);s.pieza(parada(),a,b,3);s.puerta[f'coa{k}']=(a+1,b+1)
                else:print('sin parada',x,y)
        agua=np.isin(t,(ORI,RIO,SOM));col=np.zeros((H,W),np.uint8);col[agua]=2;col[s.solid]=1;col[t==MAR]=3;col[t==VAC]=4
        lab,n=nd.label(col==0);c0=lab[606,266];big=lab==c0;print('libres',int((col==0).sum()),'unidas',int(big.sum()),'sitios sueltos',[k for k,(x,y) in s.puerta.items() if lab[y,x]!=c0])
        s.col=col;print('atlas suelo',len(s.at.L),'alto',len(s.ao.L));return s
    def guarda(s):
        k='a' if s.al else 'r';os.makedirs(OUT,exist_ok=True)
        for n,at in(('s',s.at),('o',s.ao)):
            N=len(at.L);c=128;f=(N+c-1)//c;im=np.zeros((f*16,c*16,4),np.uint8)
            for i,a in enumerate(at.L):im[i//c*16:i//c*16+16,i%c*16:i%c*16+16]=a
            Image.fromarray(im).save(f'{OUT}{k}_{n}.dat',format='PNG',optimize=True)
        lz=[[int(a),int(b),int(c)] for a,b,c in s.luces]
        z=lambda a:zlib.compress(a.tobytes(),9)
        bl=[z(s.suelo.astype('<u2')),z(s.over.astype('<u2')),z(s.col),z(s.t.astype(np.uint8)),z(s.reg),z(s.cal.astype('<u2'))]
        open(f'{OUT}{k}.dat','wb').write(struct.pack('<IIIIIIII',s.W,s.H,*map(len,bl))+b''.join(bl))
        json.dump(dict(w=s.W,h=s.H,sitios={a:[int(c) for c in b] for a,b in s.puerta.items()},luces=lz,calles=s.J['calles'] if not s.al else []),open(f'{OUT}{k}.json','w'),ensure_ascii=False,separators=(',',':'))
        np.savez_compressed(f'/opt/q/m_{k}.npz',s=s.suelo,o=s.over,col=s.col,t=s.t);import pickle;pickle.dump((s.at.L,s.ao.L),open(f'/opt/q/m_{k}.pk','wb'))
WOB=np.tile((ruido(16,2,31)-.5)*.5,(3,3))
WOB=np.pad(WOB,((0,16),(0,0)),mode='wrap')
if __name__=='__main__':
    for k in(sys.argv[1:] or ['r','a']):Mundo(int(k=='a')).todo().guarda()
