"""Convierte salas.py en mapas de casillas con su propio juego de piezas. Mismo formato que la ciudad."""
import sys,os,json,zlib,struct;A=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,A)
from casas import *;from salas import D,CASAS;from mundo import Atlas
OUT=A+'/../game/mapa/'
def hsh(x,y,k=0):return(((x*73856093)^(y*19349663)^(k*83492791))&0x7fffffff)%1000003/1000003.
def H(s):return R(s)
# tema: pared, suelo (rampa), dibujo del suelo, acento, agua
TE=dict(
 aljibe=(H('1c3038 2c4a50 44686a 68908a 9cc0b0'),H('3c4c50 50646a 687e80 809898 a0b8b4'),'losa',H('b8742c e8b050')),
 raices=(H('2c2018 483424 6c5030 94744a c0a070'),H('3c4428 505a30 687440 848e54 a4ac70'),'losa',H('3c8c44 74cc60')),
 cueva=(H('2c1c1c 4c3028 70483a 986a50 c49474'),H('5c4434 745842 8c6e54 a4866a c0a484'),'tierra',H('d88830 fcc860')),
 barco=(H('24181c 40282c 60403c 8c6450 b89070'),H('5c3c2c 7c5438 986c48 b08458 cca478'),'tablas',H('4888b0 90d0e8')),
 fuerte=(H('301820 54282c 7c3c38 a85c4c d08c70'),H('58483c 70604e 8c7a62 a4927a c0b098'),'ado',H('b83030 f0c040')),
 inundada=(H('103040 1c4c60 2c7088 4c9cac 88ccd0'),H('2c5870 3c7088 5088a0 70a4b8 98c4d0'),'azulejo',H('e08868 f8d0a0')),
 espejo=(H('30183c 4c2860 704088 9c64b4 cc9cdc'),H('483454 60486c 7c6088 9c80a8 c0a8cc'),'damero',H('e8b840 fcf0a0')),
 sello=(H('140c24 241840 3c2864 5c4090 8c6cc4'),H('201c38 302c50 444068 5c5884 7c78a4'),'azulejo',H('38c4b4 a0fce8')),
 arena=(H('5c3018 885024 b87838 dca050 f8d080'),H('b08848 c8a058 dcb870 ecd090 fce8b0'),'tierra',H('b83030 f8f0e0')),
 faro=(H('28384c 3c546c 5c7c94 8caabc c4dce4'),H('6c5440 886c50 a48864 bca47c d4c09c'),'tablas',H('d04040 fcf4e0')),
 casa=(H('6c4030 98604c c88c6c ecc09c fce4c8'),H('984c3c b46850 cc8468 e0a084 f4c4a8'),'azulejo',H('2c8078 f4e8d0')))
def azulejo(P,Q):
    im=np.zeros((64,64,3),np.uint8)
    for j in range(4):
        for i in range(4):
            x,y=i*16,j*16;im[y:y+16,x:x+16]=P[2];im[y+15,x:x+16]=P[1];im[y:y+16,x+15]=P[1]
            for q in range(16):
                for w in range(16):
                    d=abs(q-7.5)+abs(w-7.5)
                    if 5<d<7 and (i+j)%2==0:im[y+q,x+w]=P[3]
                    if d<2.2:im[y+q,x+w]=Q[1] if (i+j)%2==0 else P[1]
                    if d>13:im[y+q,x+w]=Q[0] if (i+j)%2 else P[3]
    return im
def damero(P):
    im=np.zeros((64,64,3),np.uint8)
    for j in range(4):
        for i in range(4):
            K=P[1] if (i+j)%2 else P[3];x,y=i*16,j*16;im[y:y+16,x:x+16]=K;im[y,x:x+16]=P[2] if (i+j)%2 else P[4];im[y+15,x:x+16]=P[0] if (i+j)%2 else P[2]
    return im
class Tema:
    def __init__(s,n):
        s.n=n;s.P,s.F,s.k,s.Q=TE[n];f=s.F;s.fl=dict(losa=lambda:losa(f,3,16,16,False),tierra=lambda:tierra(f,5),tablas=lambda:tablas(f,7),ado=lambda:adoquin(f,9),azulejo=lambda:azulejo(f,s.Q),damero=lambda:damero(f))[s.k]()
    def suelo(s,x,y,v):
        a=np.zeros((16,16,4),np.uint8);a[...,3]=255;a[...,:3]=s.fl[y%4*16:y%4*16+16,x%4*16:x%4*16+16];F=s.F
        if v:
            r=np.random.default_rng(v);p,q=int(r.integers(2,10)),int(r.integers(2,10))
            if v%2:
                for i in range(6):a[min(15,q+i),min(15,p+int(r.integers(0,3))),:3]=F[0]
            else:a[q:q+3,p:p+4,:3]=F[1];a[q,p:p+4,:3]=F[4]
        return a
    def pared(s,cara,N,S,E,O,x,y,v): # cara: se ve el frente
        P=s.P;z=Pz(16,16)
        if cara:
            z.r(0,0,16,16,P[2]);z.r(0,0,16,2,P[4]);z.r(0,2,16,1,P[0]);
            if s.n in('barco',):[z.r(0,3+i*4,16,1,P[1]) for i in range(4)];[z.r(0,4+i*4,16,1,P[3]) for i in range(3)]
            elif s.n=='casa':z.r(0,10,16,6,s.Q[0]);z.r(0,10,16,1,s.Q[1]);[z.r(i,11,1,5,P[1]) for i in range(0,16,8)]
            elif s.n=='cueva':[z.e((x*7+i*5)%14,4+(i*4)%9,6,5,P[1 if i%2 else 3]) for i in range(4)]
            else:
                for j in range(3):
                    z.r(0,3+j*4,16,1,P[3]);z.r(0,6+j*4,16,1,P[1]);[z.r((i*8+(4 if j%2 else 0))%16,3+j*4,1,4,P[1]) for i in range(2)]
            if s.n in('sello','inundada','espejo') and v%5==0:z.g([(8,4),(11,8),(8,12),(5,8)],s.Q[0]);z.p(8,8,s.Q[1])
            if s.n in('fuerte',) and v%7==0:z.r(6,4,4,9,(20,12,20))
            if s.n=='raices' and v%3==0:z.l((3,2),(5,15),s.Q[0],2);z.l((5,8),(9,13),s.Q[1])
            z.r(0,14,16,2,P[0]);D_=1
        else:
            z.r(0,0,16,16,P[0]);z.r(1,1,14,14,(P[0].astype(int)*3+P[1])//4)
            if v%4==0:z.r(4,5,3,2,P[1]);z.r(10,10,2,1,P[1])
            if N:z.r(0,0,16,3,P[3]);z.r(0,0,16,1,P[4]);z.r(0,3,16,1,P[1])
            if S:z.r(0,13,16,3,P[2]);z.r(0,13,16,1,P[3])
            if O:z.r(0,0,3,16,P[3]);z.r(0,0,1,16,P[4]);z.r(3,0,1,16,P[1])
            if E:z.r(13,0,3,16,P[2]);z.r(15,0,1,16,P[1]);z.r(12,0,1,16,P[1])
        a=z.a();a[...,3]=255;return a
    def agua(s,N,E,S,O,x,y,honda=1):
        a=np.zeros((16,16,4),np.uint8);a[...]=(100 if honda else 60,0,0,128)
        if N:a[:6,:,3]=255;a[:6,:,:3]=s.F[1];a[0,:,:3]=s.F[4];a[5,:,:3]=s.F[0];a[6]=(200,0,0,128)
        if O:a[6 if N else 0:,0]=(200,0,0,128)
        if E:a[6 if N else 0:,15]=(200,0,0,128)
        if S:a[15,:]=(200,0,0,128)
        return a
    def hoyo(s,N,E,S,O):
        a=np.zeros((16,16,4),np.uint8);a[...]=(0,0,0,64)
        if N:a[:7,:,3]=255;a[:7,:,:3]=s.P[1];a[0,:,:3]=s.F[4];a[1:3,:,:3]=s.P[2];a[6,:,:3]=s.P[0]
        if O:a[:,:2]=(*s.P[0],255)
        if E:a[:,14:]=(*s.P[0],255)
        return a
def mueble(k,x,T):
    z=Pz(16,32);P=MAD
    if k=='q':z.r(0,16,16,16,P[1]);z.r(0,16,16,7,P[3]);z.r(0,16,16,1,P[4]);z.r(0,23,16,1,P[0]);[z.r(i,24,1,8,P[2]) for i in(3,8,13)];(z.r(4,12,4,6,(200,220,235)),z.r(5,13,2,4,(240,190,60))) if x%3==0 else None;(z.e(8,14,7,5,(250,250,250)),z.r(10,14,3,2,(200,120,60))) if x%4==1 else None
    if k=='t':z.e(0,15,16,12,P[2]);z.e(0,14,16,11,P[3]);z.r(7,25,3,7,P[1]);z.r(5,17,3,4,(230,235,240));z.e(9,18,5,3,(210,110,70))
    if k=='a':z.e(3,20,10,6,P[3]);z.r(4,25,2,6,P[1]);z.r(10,25,2,6,P[1])
    if k=='L':
        z.r(0,2,16,30,P[1]);[z.r(1,4+i*9,14,7,P[0]) for i in range(3)];r=np.random.default_rng(x)
        for i in range(3):
            for j in range(4):c=[(200,70,60),(70,130,190),(80,160,100),(230,190,80),(240,235,220)][int(r.integers(0,5))];h=int(r.integers(3,6));z.r(2+j*3,11+i*9-h,2,h,c)
        z.r(0,2,16,1,P[4])
    if k=='z':z.r(0,4,16,28,P[2]);z.r(1,7,14,24,(236,236,244));z.r(1,14,14,17,T.Q[0]);z.r(1,14,14,2,T.Q[1]);z.r(3,8,10,5,(255,255,255))
    if k=='k':z.r(0,14,16,18,(200,204,212));z.r(0,14,16,2,(240,244,250));z.r(2,20,12,10,(40,44,56));z.r(3,24,10,5,(230,120,40));[z.r(3+i*4,17,2,2,(60,64,80)) for i in range(3)]
    if k=='u':b=bola(REAL['hie'],15,16,x);z.im.paste(Image.fromarray(b),(0,4),Image.fromarray(b));z.d=ImageDraw.Draw(z.im);z.r(4,20,8,11,(184,96,56));z.r(3,19,10,3,(212,124,76))
    return contorno(z.a(),(24,14,40)) if k not in('q','L','z','k') else z.a()
RW,RH=20,12;OP=dict(N='S',S='N',E='W',W='E');DV=dict(N=(0,-1),S=(0,1),E=(1,0),W=(-1,0))
def compila(i,d):
    T=Tema(d['tema']);S=d['salas'];gx=max(v[0] for v in S.values())+1;gy=max(v[1] for v in S.values())+1;W,HH=gx*RW,gy*RH+2;g=[['#']*W for _ in range(HH)];ent=[];salas={};at,ao=Atlas(),Atlas()
    pos={}
    for n,(a,b,t,o) in S.items():
        L=t.strip('\n').split('\n');pos[(a,b)]=n;x0,y0=a*RW+2,b*RH+2
        for y,l in enumerate(L):
            for x,c in enumerate(l):g[y0+y][x0+x]=c
        salas[n]=dict(x=a*RW,y=b*RH,**{k:v for k,v in o.items()})
    def hueco(n,s): # abre el muro de la sala n por el lado s
        a,b=S[n][:2];x0,y0=a*RW,b*RH
        if s=='N':C=[(x0+9,y0),(x0+10,y0),(x0+9,y0+1),(x0+10,y0+1)]
        if s=='S':C=[(x0+9,y0+10),(x0+10,y0+10),(x0+9,y0+11),(x0+10,y0+11)]
        if s=='W':C=[(x0,y0+5),(x0+1,y0+5),(x0,y0+6),(x0+1,y0+6)]
        if s=='E':C=[(x0+18,y0+5),(x0+19,y0+5),(x0+18,y0+6),(x0+19,y0+6)]
        for x,y in C:g[y][x]='.'
        return C
    for n,s,t in d['puertas']:
        a,b=S[n][:2];m=pos[(a+DV[s][0],b+DV[s][1])];C=hueco(n,s);C2=hueco(m,OP[s])
        if t!='a':ent.append(dict(t='puerta',k=t,x=min(c[0] for c in C),y=min(c[1] for c in C),s=n,l=s,m=m))
    C=hueco(d['ini'],'S') # salida al mundo
    a,b=S[d['ini']][:2];ini=[a*RW+10,b*RH+9];ent.append(dict(t='salida',x=C[0][0],y=C[2][1]+0,w=2))
    if b*RH+RH<HH:
        for x in(a*RW+9,a*RW+10):g[b*RH+RH][x]='.'
    suelo=np.zeros((HH,W),np.uint16);alto=suelo*0;col=np.zeros((HH,W),np.uint8);ter=col.copy();reg=col.copy();cal=suelo.copy()
    G=lambda x,y:g[y][x] if 0<=x<W and 0<=y<HH else '#'
    SOL=set('#')
    for n,(a,b,t,o) in S.items(): # objetos
        k=0;vis=set()
        for y in range(8):
            for x in range(16):
                X,Y=a*RW+2+x,b*RH+2+y;c=g[Y][X]
                if (X,Y) in vis or c in '.#~hol':
                    if c=='l':ent.append(dict(t='antorcha',x=X,y=Y,s=n))
                    if c=='h':ent.append(dict(t='hondo',x=X,y=Y,s=n))
                    continue
                q=dict(x=X,y=Y,s=n)
                if c in 'BRP':
                    [vis.add((X+i,Y+j)) for i in(0,1) for j in(0,1)];ent.append(dict(t={'B':'bloqueg','R':'rocon','P':'placag'}[c],**q))
                elif c in 'cCdD':ent.append(dict(t='cofre',k=c,q=S[n][3]['cofres'][k],**q));k+=1
                elif c in '123':ent.append(dict(t='portal',k=c,**q))
                elif c in '><v':ent.append(dict(t='llama',k=c,**q))
                elif c=='*':ent.append(dict(t='jefe',k=o['jefe'],**q))
                elif c=='S':ent.append(dict(t='cartel',txt=o['txt'],**q))
                elif c in 'eE':ent.append(dict(t='ene',k=c,**q))
                else:ent.append(dict(t={'r':'roca','b':'bloque','_':'placa','i':'inter','T':'palanca','j':'prisa','n':'rendija','y':'raiz','x':'cristal','O':'ojo','p':'poste','M':'molino','m':'olla','^':'pinchos'}[c],**q))
    for y in range(HH):
        for x in range(W):
            c=G(x,y)
            if c=='#':
                fr=G(x,y+1)!='#';v=int(hsh(x,y)*40);a=T.pared(fr,G(x,y-1)!='#',fr,G(x+1,y)!='#',G(x-1,y)!='#',x%2,y%2,v);suelo[y,x]=at.add(a);col[y,x]=1;ter[y,x]=8
            elif c in '~h':
                M=lambda q:q not in '~h'
                if c=='h':suelo[y,x]=at.add(T.suelo(x,y,0))
                else:suelo[y,x]=at.add(T.agua(M(G(x,y-1)),M(G(x+1,y)),M(G(x,y+1)),M(G(x-1,y)),x,y));col[y,x]=5;ter[y,x]=9
            elif c in 'oM' and (c=='o'):
                M=lambda q:q not in 'oM' or False;suelo[y,x]=at.add(T.hoyo(M(G(x,y-1)),M(G(x+1,y)),M(G(x,y+1)),M(G(x-1,y))));col[y,x]=4;ter[y,x]=19
            else:
                v=int(hsh(x,y,2)*100);a=T.suelo(x,y,v if 0<v<6 else 0)
                if G(x,y-1)=='#':a[:4,:,:3]=(a[:4,:,:3]*.6+np.array([16,8,32])*.4).astype(np.uint8)
                if G(x-1,y)=='#':a[:,:3,:3]=(a[:,:3,:3]*.7+np.array([16,8,32])*.3).astype(np.uint8)
                suelo[y,x]=at.add(a);ter[y,x]=7
    agu=at.add(T.agua(0,0,0,0,0,0));ag={}
    for e in ent:
        if e['t']=='hondo':
            M=lambda q:q!='h';x,y=e['x'],e['y'];e['a']=int(at.add(T.agua(M(G(x,y-1)),M(G(x+1,y)),M(G(x,y+1)),M(G(x-1,y)),x,y)))
    js=dict(w=W,h=HH,nombre=d['nombre'],tema=d['tema'],ini=ini,salas=salas,ent=ent,e=d['e'],E=d['E'],jefe=d['jefe'],osc=d['osc'],premio=d.get('premio',''),sitios={},luces=[],calles=[]);js['puente']=int(at.add(T.suelo(0,0,0)))
    escribe(i,W,HH,at,ao,suelo,alto,col,ter,reg,cal,js);return len(at.L)
def escribe(i,W,HH,at,ao,suelo,alto,col,ter,reg,cal,js):
    for n,t in(('s',at),('o',ao)):
        N=len(t.L);c=64;f=(N+c-1)//c;im=np.zeros((f*16,c*16,4),np.uint8)
        for q,a in enumerate(t.L):im[q//c*16:q//c*16+16,q%c*16:q%c*16+16]=a
        Image.fromarray(im).save(f'{OUT}{i}_{n}.dat',format='PNG',optimize=True)
    z=lambda a:zlib.compress(a.tobytes(),9);bl=[z(suelo.astype('<u2')),z(alto.astype('<u2')),z(col),z(ter),z(reg),z(cal.astype('<u2'))]
    open(f'{OUT}{i}.dat','wb').write(struct.pack('<IIIIIIII',W,HH,*map(len,bl))+b''.join(bl));json.dump(js,open(f'{OUT}{i}.json','w'),ensure_ascii=False,separators=(',',':'))
def interiores():
    T=Tema('casa');n=len(CASAS);W,HH=RW*4,RH*((n+3)//4)+1;at,ao=Atlas(),Atlas();suelo=np.zeros((HH,W),np.uint16);alto=suelo*0;col=np.ones((HH,W),np.uint8);ter=col*0+8;salas={};ent=[];g=[['#']*W for _ in range(HH)]
    for k,(i,(nm,te,t)) in enumerate(CASAS.items()):
        x0,y0=k%4*RW,k//4*RH;salas[i]=dict(x=x0,y=y0,nombre=nm)
        for y,l in enumerate(t.strip('\n').split('\n')):
            for x,c in enumerate(l):g[y0+2+y][x0+2+x]=c
        for x in(9,10):
            for y in(10,11):g[y0+y][x0+x]='.'
        ent.append(dict(t='salida',x=x0+9,y=y0+11,w=2,s=i))
    G=lambda x,y:g[y][x] if 0<=x<W and 0<=y<HH else '#'
    for y in range(HH):
        for x in range(W):
            c=G(x,y)
            if c=='#':fr=G(x,y+1)!='#';suelo[y,x]=at.add(T.pared(fr,G(x,y-1)!='#',fr,G(x+1,y)!='#',G(x-1,y)!='#',x%2,y%2,1));continue
            a=T.suelo(x,y,0)
            if G(x,y-1)=='#':a[:4,:,:3]=(a[:4,:,:3]*.6+np.array([16,8,32])*.4).astype(np.uint8)
            suelo[y,x]=at.add(a);col[y,x]=0;ter[y,x]=7
    for y in range(HH):
        for x in range(W):
            c=G(x,y)
            if c in 'qtaLzku':
                if c=='z' and G(x,y-1)=='z':continue
                m=mueble(c,x,T);yy=y+1 if c=='z' else y
                b=at.L[suelo[yy,x]].copy();pega(b,m[16:],0,0);suelo[yy,x]=at.add(b);q=m[:16]
                if q[...,3].any():
                    if c=='z':b=at.L[suelo[y,x]].copy();pega(b,q,0,0);suelo[y,x]=at.add(b)
                    else:b=ao.L[alto[yy-1,x]].copy();pega(b,q,0,0);alto[yy-1,x]=ao.add(b)
                col[yy,x]=1;col[y,x]=1
    escribe('casas',W,HH,at,ao,suelo,alto,col,ter,col*0,suelo*0,dict(w=W,h=HH,nombre='',tema='casa',ini=[10,9],salas=salas,ent=ent,e=[],E=[],jefe=None,osc=0,premio='',sitios={},luces=[],calles=[]));return len(at.L)
if __name__=='__main__':
    print({i:compila(i,d) for i,d in D.items()},interiores())
