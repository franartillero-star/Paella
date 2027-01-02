"""Mazmorras e interiores: paredes con volumen, suelos trabajados y piezas, pintados enteros y guardados por trozos como la ciudad.
   python salones.py            -> mapa/{d1..,s1..,des,casas}.dat/.json/_t.dat
   python salones.py ver d1 [sala] fichero.png"""
import sys,os,json,zlib,struct,io;A=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,A)
from pintor import *;from salas import D,CASAS,ACT,SU2
OUT=A+'/../game/mapa/';CH=512;RW,RH=20,12;OP=dict(N='S',S='N',E='W',W='E');DV=dict(N=(0,-1),S=(0,1),E=(1,0),W=(-1,0))
def hsh(x,y,k=0):return(((x*73856093)^(y*19349663)^(k*83492791))&0x7fffffff)%1000003/1000003.
r7=lambda c,k=.5,s=1.,f=.68:ramp(c,7,k,s,cal=.13,frio=f)
# ==================================================================== suelos (128x128)
def t_baldosa(P,seed,l=16,Q=None,fuga=1): # losas grandes con bisel; Q: incrustacion
    im=np.zeros((128,128,3),np.uint8);r=np.random.default_rng(seed)
    for j in range(128//l):
        for i in range(128//l):
            c=int(r.choice([3,3,3,4,2],p=[.35,.25,.15,.15,.10]));x,y=i*l,j*l;q=im[y:y+l,x:x+l];q[:]=P[c];q[0,:]=P[c+1];q[:,0]=P[c+1];q[l-2,:]=P[c-1];q[:,l-2]=P[c-1];q[l-1,:]=P[0];q[:,l-1]=P[0];q[1,1]=P[min(6,c+2)]
            for _ in range(int(r.integers(1,5))):a,b=r.integers(2,l-3,2);q[b,a]=P[c-1]
            if r.random()<.16: # grieta
                a,b=int(r.integers(3,l-4)),1
                while b<l-2:q[b,max(1,min(l-3,a))]=P[1];a+=int(r.integers(-1,2));b+=1
            if Q is not None and (i+j)%2==0:
                m=l//2-1
                for b in range(l):
                    for a in range(l):
                        d=abs(a-m)+abs(b-m)
                        if d==l//2-3:q[b,a]=Q[3]
                        if d<l//2-6:q[b,a]=Q[4 if d<1 else 2]
    return im
def t_damas(P,Q,seed):
    im=np.zeros((128,128,3),np.uint8);r=np.random.default_rng(seed)
    for j in range(8):
        for i in range(8):
            K=P if (i+j)%2 else Q;c=3;x,y=i*16,j*16;q=im[y:y+16,x:x+16];q[:]=K[c];q[0]=K[c+1];q[:,0]=K[c+1];q[15]=K[c-2];q[:,15]=K[c-2]
            for _ in range(2):
                a,b=int(r.integers(1,8)),int(r.integers(2,13))
                for k in range(int(r.integers(4,8))):q[min(14,b+k//2),min(14,a+k)]=K[c+1]
    return im
def t_hidra(P,Q,S,seed,tipo=0): # baldosa hidraulica de casa antigua
    im=np.zeros((128,128,3),np.uint8);y,x=np.mgrid[:16,:16];X,Y=np.abs(x-7.5),np.abs(y-7.5);d=X+Y;rr=np.hypot(X,Y)
    A_=np.zeros((16,16),int);B_=A_.copy()
    if tipo==0:A_[(d>6)&(d<8)]=1;A_[d<3]=2;A_[d>12.5]=2;B_[rr>8.5]=1;B_[d<2]=1
    elif tipo==1:A_[(rr>5.2)&(rr<6.8)]=1;A_[rr<2.4]=2;A_[(X<1)&(Y<5)|(Y<1)&(X<5)]=2;A_[d>13]=1;B_=A_.copy()
    elif tipo==2:A_[(X>5.8)&(Y>5.8)]=1;A_[d<4]=2;B_[(np.abs(X-Y)<1)&(d<13)]=1;B_[rr<2]=2
    else:A_[(x+y)%8<2]=1;B_[(x-y)%8<2]=1
    C=[P[4],Q[3],S[3]]
    for j in range(8):
        for i in range(8):
            q=im[j*16:j*16+16,i*16:i*16+16];g=A_ if (i+j)%2==0 else B_
            for k in range(3):q[g==k]=C[k]
            q[15]=(q[15]*.86).astype(np.uint8);q[:,15]=(q[:,15]*.86).astype(np.uint8);q[0]=np.minimum(255,q[0]*1.05).astype(np.uint8)
    return im
# ==================================================================== paredes: tira de 256 x H (H=22 fondo)
def pared(n,P,Q,seed,H=22):
    z=L(256,H,P[3]);r=np.random.default_rng(seed);k=n
    if k in('aljibe','fuerte','espejo','sello','inundada'): # sillares
        hh=7 if k!='fuerte' else 6
        for j in range(H//hh+1):
            x=-int(r.integers(0,10))
            while x<256:
                w=int(r.integers(11,19));c=int(r.choice([2,3,3,3,4]));y=H-(j+1)*hh;z.r(x,y,w,hh,P[c]);z.r(x,y,w,1,P[c+1]);z.r(x,y+hh-1,w,1,P[c-2]);z.r(x+w-1,y,1,hh,P[c-2]);z.r(x,y,1,hh-1,P[c+1]);x+=w
        for _ in range(40):x,y=int(r.integers(0,256)),int(r.integers(2,H-2));z.p(x,y,P[int(r.choice([2,4]))])
    if k=='aljibe':
        for x in range(10,256,64): # arco de ladrillo con reja y agua
            for a in range(22):
                an=np.pi*a/21;z.r(int(x+11-11*np.cos(an)),int(13-9*np.sin(an)),3,3,Q[3 if a%2 else 2])
            z.r(x+2,12,21,H-12,P[0]);z.r(x+4,7,17,H-7,P[0]);[z.r(x+5+i*4,7,1,H-7,P[2]) for i in range(5)];z.r(x-1,12,3,H-12,Q[2]);z.r(x+22,12,3,H-12,Q[2])
        for x in range(46,256,64):z.r(x,3,3,H-3,(92,104,110));z.r(x,3,1,H-3,(150,164,168));z.r(x-1,9,5,2,(60,70,80));z.r(x+1,H-5,8,3,(92,104,110))
        for _ in range(26):x=int(r.integers(0,256));h=int(r.integers(2,8));z.r(x,3,2,h,(72,128,84));z.p(x,3+h,(112,168,100))
    if k=='inundada':
        for x in range(0,256,32):
            z.r(x+4,4,24,12,Q[2]);[z.r(x+5+i*6,5,5,10,(Q[4] if i%2 else Q[3])) for i in range(4)];z.r(x+4,4,24,1,Q[5]);z.g([(x+16,6),(x+20,10),(x+16,14),(x+12,10)],(224,136,104))
        z.m(0,H-7,256,7,.82)
    if k=='espejo':
        for x in range(12,256,64):
            z.r(x,2,16,H-4,(150,104,40));z.r(x+1,3,14,H-6,(232,184,64));z.r(x+2,4,12,H-8,(120,148,200));z.g([(x+3,H-6),(x+9,4),(x+12,4),(x+5,H-6)],(196,220,248));z.r(x+6,1,4,2,(252,240,164))
            z.r(x+30,0,12,H-2,(132,44,84));[z.r(x+30+i*3,0,1,H-2,(176,68,112)) for i in range(4)];z.r(x+30,H-3,12,2,(232,184,64))
    if k=='sello':
        for x in range(8,256,32):
            g=[(0,0),(4,4),(0,8),(-4,4)] if (x//32)%2 else [(-3,0),(3,0),(3,8),(-3,8)];z.l([(x+8+a,6+b) for a,b in g+[g[0]]],Q[4]);z.p(x+8,10,Q[6]);z.p(x+8,9,Q[6])
        for x in range(0,256,64):z.r(x,2,4,H-2,P[4]);z.r(x+4,2,1,H-2,P[0]);z.r(x-1,2,6,2,P[5])
    if k=='fuerte':
        for x in range(14,256,64):z.r(x,5,4,12,(18,10,20));z.r(x+1,4,2,14,(18,10,20));z.r(x-1,5,1,12,P[5]);z.r(x-1,17,6,1,P[5])
        for x in range(38,256,64): # estandarte
            z.r(x-1,2,14,1,(232,184,64));z.r(x,3,12,12,(176,44,48));z.r(x,3,3,12,(208,72,60));z.g([(x,15),(x+5,15),(x,19)],(176,44,48));z.g([(x+7,15),(x+11,15),(x+11,19)],(150,36,44));z.r(x+4,6,4,5,(240,200,80));z.r(x+5,5,2,7,(240,200,80))
    if k in('raices','cueva'):
        T=t_roca(P,seed);z.a[...,:3]=np.concatenate([T,T],1)[30:30+H]
        z.a[:3,:,:3]=np.minimum(255,z.a[:3,:,:3]*1.15).astype(np.uint8)
    if k=='raices':
        for _ in range(13):
            x=float(r.integers(0,250));c=ramp('8a6444',7,1.);w=int(r.integers(2,4));vx=float(r.uniform(-.6,.6))
            for y in range(H):z.r(int(x),y,w,1,c[3]);z.p(int(x),y,c[5]);z.p(int(x)+w,y,c[1]);x+=vx;vx=np.clip(vx+r.uniform(-.3,.3),-.9,.9)
        for _ in range(40):x,y=int(r.integers(0,254)),int(r.integers(0,8));z.r(x,y,3,2,(84,136,72));z.p(x+1,y,(136,184,88))
    if k=='cueva':
        for x in range(20,256,70):
            for i in range(5):a,b=x+int(r.integers(-6,8)),int(r.integers(6,18));z.g([(a,b+4),(a+2,b-3),(a+4,b+4)],(100,164,220));z.l([(a+1,b+3),(a+2,b-2)],(200,236,255))
        for x in range(50,256,90):[z.r(x+i*22,1,4,H-1,(108,72,44)) or z.r(x+i*22,1,1,H-1,(160,112,68)) for i in(0,1)];z.r(x-2,1,30,4,(124,84,50));z.r(x-2,1,30,1,(176,124,76))
    if k in('barco','faro'):
        for j in range(4):
            y=j*6-2;c=[3,4,3,2][j];z.r(0,y,256,6,P[c]);z.r(0,y,256,1,P[c+1]);z.r(0,y+5,256,1,P[c-2])
            for x in range(int(r.integers(0,40)),256,48):z.r(x,y,1,5,P[0]);z.p(x+2,y+2,P[1]);z.p(x-2,y+2,P[1])
    if k=='barco':
        for x in range(18,256,64): # ojo de buey
            z.e(x+7,11,8.5,8.5,(120,84,40));z.e(x+7,11,7.5,7.5,(216,164,72));z.e(x+7,11,5.4,5.4,(28,52,92));z.e(x+7,12,5,3.6,(64,132,176));z.l([(x+4,9),(x+8,6)],(200,236,248))
        for x in range(46,256,64):z.r(x,3,1,13,(200,164,104));z.e(x,16,3.6,3,(200,164,104));z.e(x,16,1.6,1.3,P[2]);z.r(x-2,2,5,2,(90,60,40))
    if k=='faro':
        z.r(0,0,256,H,(236,232,224));z.r(0,H-9,256,9,(200,64,60));z.r(0,H-9,256,1,(240,120,100));z.r(0,H-3,256,3,(140,40,48))
        for x in range(20,256,64):z.e(x+7,8,6.6,6.6,(140,120,100));z.e(x+7,8,5,5,(84,148,196));z.r(x+7,3,1,11,(140,120,100));z.r(x+2,8,11,1,(140,120,100));z.l([(x+4,7),(x+6,5)],(220,244,252))
    if k=='arena':
        z.r(0,0,256,H,(168,44,44));z.r(0,0,256,3,(248,240,228));z.r(0,3,256,1,(110,28,36));[z.r(x,4,1,H-4,(120,30,38)) for x in range(0,256,14)];[z.r(x+1,4,1,H-4,(204,76,64)) for x in range(0,256,14)];z.r(0,14,256,2,(248,240,228));z.r(0,16,256,1,(110,28,36))
    if k.startswith('casa'): # revoco con zocalo de azulejo y moldura
        z.r(0,0,256,H,P[5]);z.r(0,0,256,3,(250,246,236));z.r(0,3,256,1,P[3])
        for _ in range(60):z.p(int(r.integers(0,256)),int(r.integers(4,13)),P[4])
        z.r(0,13,256,H-13,Q[3]);z.r(0,13,256,1,Q[5]);z.r(0,H-1,256,1,Q[1])
        for x in range(0,256,8):z.g([(x+4,14),(x+7,17),(x+4,20),(x+1,17)],(250,246,236) if (x//8)%2 else Q[5]);z.p(x+4,17,Q[1]);z.r(x,14,1,H-15,Q[2])
    z.r(0,H-2,256,1,P[1]) if k not in('arena','faro') and not k.startswith('casa') else 0;z.r(0,H-1,256,1,(20,12,28));z.r(0,0,256,1,np.minimum(255,P[6].astype(int)+10));return z.a[...,:3]
# ==================================================================== temas
S_=lambda *a:r7(*a)
TE=dict(
 aljibe=dict(P=S_('6c9088',.8),Q=S_('a88468',.7,.6),f=lambda:t_baldosa(S_('6f908e',.55,.8),3),ce=S_('58787c',.6),pr=['col_pdv','colr_pdv'],luz=1,deco=('verdin','charco','grieta')),
 raices=dict(P=S_('8c7050',.85),Q=S_('5aa050',.8),f=lambda:t_tierra(S_('a08a5c',.42),5,18),ce=S_('6a9a4c',.6),pr=['raiz_p','vasija'],luz=1,deco=('hierba','hojas','hierba')),
 cueva=dict(P=S_('8c6a54',.9),Q=S_('d88830',.8),f=lambda:t_tierra(S_('a07c60',.42),6,30),ce=S_('7c5c4c',.6),pr=['estala','cristales'],luz=1,deco=('piedras','grieta','piedras')),
 barco=dict(P=S_('8c5c40',.9),Q=S_('5890b8',.8),f=lambda:t_madera(S_('b88854',.60),7),ce=S_('8a5c3c',.7),pr=['tonel','cuerda'],luz=1,deco=('charco','clavos')),
 fuerte=dict(P=S_('a87864',.85),Q=S_('b83c34',.8),f=lambda:t_adoquin(S_('a89478',.62,.8),9),ce=S_('8c6c5c',.7),pr=['col_ped','armas','vasija'],luz=1,deco=('grieta','piedras')),
 inundada=dict(P=S_('4c90a8',.85),Q=S_('58b4b4',.8),f=lambda:t_baldosa(S_('5c94ac',.55),11,16,S_('e0906c',.7)),ce=S_('3c7890',.7),pr=['coral'],luz=3,deco=('charco','verdin','charco')),
 espejo=dict(P=S_('8c5ca8',.85),Q=S_('e8b840',.8),f=lambda:t_damas(S_('cbb4dc',.4,.7),S_('6a4c88',.6),4),ce=S_('d0a040',.7),pr=['espejo_p','candelabro'],luz=4,deco=()),
 sello=dict(P=S_('5c4488',.95),Q=S_('4cc8bc',.7),f=lambda:t_baldosa(S_('544c78',.62),13,32),ce=S_('38a098',.7),pr=['obelisco'],luz=3,deco=('grieta','runa')),
 arena=dict(P=S_('b85040',.8),Q=S_('e8c060',.7),f=lambda:t_arena(S_('e4c07c',.30,.9),7),ce=S_('f4e8d0',.5),pr=['burladero'],luz=1,deco=('piedras',)),
 faro=dict(P=S_('a09080',.7),Q=S_('d04848',.8),f=lambda:t_madera(S_('b08c64',.60),8),ce=S_('8c6c4c',.7),pr=['tonel'],luz=1,deco=('clavos',)))
CR=S_('f0dcc0',.5)
CT=dict( # interiores: revoco, zocalo, suelo
 bar=(S_('ecc484',.5),S_('2c8478',.7),lambda:t_hidra(CR,S_('b8543c',.7),S_('2c8478',.7),1,0)),archivo=(S_('d4c8b0',.5),S_('7c4c34',.8),lambda:t_madera(S_('a8703c',.6),21)),
 yamina=(S_('f0b890',.5),S_('d08830',.8),lambda:t_hidra(CR,S_('d8923c',.7),S_('b8543c',.7),2,1)),mercado=(S_('dce4dc',.5),S_('4c9060',.8),lambda:t_baldosa(S_('b8b8b0',.45,.6),22)),
 casa_abuela=(S_('ecb8bc',.5),S_('8c5ca0',.7),lambda:t_hidra(CR,S_('4878a8',.7),S_('c86878',.7),3,2)),pena=(S_('b8d4e4',.5),S_('2c6ca4',.8),lambda:t_madera(S_('8ca0a8',.55,.8),23)),
 hospital=(S_('e8f0f0',.4),S_('5cb0a4',.7),lambda:t_damas(S_('e4ecec',.35,.6),S_('a8ccc8',.5),5)),taller=(S_('d8b888',.55),S_('5c4038',.9),lambda:t_madera(S_('8c5434',.65),24)),**{k:(S_(a_,.5),S_(b_,.75),lambda c_=c_,i_=i_:t_madera(S_(c_,.55,.8),i_)) for i_,(k,a_,b_,c_) in enumerate((('cafe','e8d8b8','3c5068','c8b898'),('churros','f0e0b0','d86838','c8b08c'),('ultra','d8dcc0','507848','b0a890'),('teteria','d8b080','2c6c70','c0a070'),('barbero','e8e8ec','b04048','d8d0c8'),('discos','c8a8d8','5c3c88','7c5438'),('libros','d8c8a0','6c4830','a87848'),('telas','e8d0c0','984860','b08058'),('portal','e0d8c8','5c6c5c','c8c0b4'),('portal_real','d8e0e0','b86848','c0a888'),('motos','c0c4c8','c85830','8c8c8c'),('chiringo','c0e0e8','2c88b0','b0a080')),31)})
def techo(P,seed): # lo de dentro del muro, visto por arriba
    v=ruido(128,9,seed,3)*.5+.1;return esc(v,(ramp((P[2].astype(int)*.52).astype(int),5,.8)),.2)
# ==================================================================== pintura
def pinta(g,T,cosas,seed,salas,puertas,tema_de=None):
    """g: matriz de letras (HH x W). T(sala)->tema. Devuelve suelo rgba, alto rgba"""
    HH,W=len(g),len(g[0]);G=np.array(g);M=G=='#';h,w=HH*16,W*16;S=np.zeros((h,w,4),np.uint8);O=np.zeros_like(S);S[...,3]=255;k16=np.ones((16,16),bool);mw=np.kron(M,k16);y,x=np.mgrid[:h,:w]
    Z=lambda t:np.tile(t,(h//128+1,w//128+1,1))[:h,:w]
    # cada sala con su tema (los interiores cambian de una a otra)
    TS={n:T(n) for n in salas};fondo=np.zeros((h,w,3),np.uint8);te=fondo.copy();ca={}
    for n,o in salas.items():
        t=TS[n];X0,Y0,X1,Y1=o['x']*16,o['y']*16,(o['x']+RW)*16,(o['y']+RH)*16;fondo[Y0:Y1,X0:X1]=Z(t['F'])[Y0:Y1,X0:X1];te[Y0:Y1,X0:X1]=Z(t['C'])[Y0:Y1,X0:X1]
        if t.get('ce') is not None: # cenefa del suelo a un paso de la pared y dibujo central
            q=t['ce'];x0,y0,x1,y1=X0+44,Y0+44,X1-44,Y1-44;m=((x>=x0)&(x<x1)&(y>=y0)&(y<y1));i=m&~((x>=x0+5)&(x<x1-5)&(y>=y0+5)&(y<y1-5));u=np.where((y<y0+5)|(y>=y1-5),x,y)
            if t['cen']:
                c=np.where((u%8<4)[...,None],q[4],q[2]);e=(x==x0)|(x==x1-1)|(y==y0)|(y==y1-1)|(x==x0+4)|(x==x1-5)|(y==y0+4)|(y==y1-5);c=np.where(e[...,None],q[1],c);fondo[i]=c[i]
                if t['cen']==2:
                    cx,cy=(X0+X1)/2,(Y0+Y1)/2;d=np.hypot((x-cx)/1.0,(y-cy)/.80);an=np.arctan2(y-cy,x-cx);st=30+8*np.cos(an*8);md=(d<44)&m;b=np.where((d<st)[...,None],q[4],q[2]);b=np.where(((d<st-9))[...,None],q[1],b);b=np.where((d<13)[...,None],q[5],b);b=np.where((d<9)[...,None],q[3],b);b=np.where((d>41)[...,None],q[1],b);fondo[md]=(b[md]*.75+fondo[md]*.25).astype(np.uint8)
    S[...,:3]=fondo;r=np.random.default_rng(seed)
    # detalles sueltos
    for n,o in salas.items():
        for _ in range(26 if TS[n]['deco'] else 0):
            cx,cy=int(r.integers(o['x']+2,o['x']+RW-2)),int(r.integers(o['y']+2,o['y']+RH-2))
            if G[cy,cx]!='.' :continue
            k=TS[n]['deco'][int(r.integers(len(TS[n]['deco'])))];a,b=cx*16+int(r.integers(0,12)),cy*16+int(r.integers(0,12))
            def pt(X,Y,c,f=1.):
                if 0<=X<w and 0<=Y<h and not mw[Y,X]:S[Y,X,:3]=(S[Y,X,:3]*(1-f)+np.array(c)*f).astype(np.uint8)
            if k=='grieta':
                for i in range(int(r.integers(8,22))):pt(a,b,(24,16,34),.62);pt(a+1,b+1,(255,250,230),.14);a+=int(r.integers(-1,2));b+=int(r.integers(0,2)) if i%2 else 1
            elif k in('verdin','hierba'):
                C=((58,108,66),(94,148,82),(140,186,100)) if k=='verdin' else((60,112,54),(104,164,66),(160,204,92))
                for i in range(44 if k=='verdin' else 36):
                    q=r.normal(0,5,2);X,Y=int(a+q[0]*1.4),int(b+q[1]);pt(X,Y,C[int(r.integers(2))],.8);(pt(X,Y-1,C[2],.9),pt(X,Y-2,C[1],.7) if k=='hierba' else 0) if r.random()<.35 else 0
            elif k=='charco':
                rx_,ry_=r.uniform(7,15),r.uniform(4,8)
                for Y in range(-9,10):
                    for X in range(-16,17):
                        d=(X/rx_)**2+(Y/ry_)**2+.18*np.sin(X*.7+Y)
                        if d<1:pt(a+X,b+Y,(46,96,124) if d<.8 else(150,200,214),.46 if d<.8 else .30)
                for X in range(-4,2):pt(a+X,b-2,(220,244,250),.6)
            elif k=='piedras':
                for i in range(int(r.integers(2,6))):
                    X,Y=a+int(r.integers(-9,10)),b+int(r.integers(-6,7));c=TS[n]['P'];ww=int(r.integers(2,5));[pt(X+q,Y,c[5]) for q in range(ww)];[pt(X+q,Y+1,c[3]) for q in range(ww)];[pt(X+q,Y+2,c[0],.6) for q in range(ww)]
            elif k=='hojas':
                for i in range(7):X,Y=a+int(r.integers(-12,13)),b+int(r.integers(-9,10));c=((196,140,60),(150,170,70),(120,90,50))[i%3];pt(X,Y,c);pt(X+1,Y,c);pt(X,Y+1,(40,30,30),.4)
            elif k=='clavos':[pt(a+i*5,b,(40,28,30),.7) for i in range(3)]
            elif k=='runa':
                for q in((0,0),(1,-1),(2,-2),(3,-3),(4,-2),(5,-1),(6,0),(5,1),(4,2),(3,3),(2,2),(1,1),(3,0)):pt(a+q[0],b+q[1],(76,220,208),.75)
    # agua, hondo y hoyo
    for c,al in(('~',128),('o',64)):
        m=np.kron(G==c,k16)
        if not m.any():continue
        up=~np.roll(m,1,0);S[m]=(100 if al==128 else 0,0,0,al);n=8 if al==128 else 12;db=np.zeros((h,w),int)
        for i in range(1,n+2):db=np.where((db==0)&m&~np.roll(m,i,0),i,db)
        ed=(m&(~np.roll(m,1,1)|~np.roll(m,-1,1)|~np.roll(m,-1,0)))|(db==n+1);S[ed&m]=(200,0,0,128) if al==128 else (16,8,28,255)
        bd=(db>0)&(db<=n);P=next(iter(TS.values()))['P'];k=np.clip(4-db//(2 if al==128 else 3),0,5);S[bd,:3]=P[k][bd];S[bd,3]=255;f=(db==1);S[f,:3]=P[6];j=bd&((x+(db//4)*5)%11==0);S[j,:3]=P[1]
    # sombra de contacto junto a los muros
    ao=nd.gaussian_filter(mw.astype(np.float32),6.);no=nd.gaussian_filter(np.roll(mw,9,0).astype(np.float32),(5,2.5));k=1-np.clip(ao*.62+no*.40,0,.62);q=(~mw)&(S[...,3]==255);S[q,:3]=(S[q,:3]*k[q][:,None]+np.array([10,5,24])*(1-k[q][:,None])).astype(np.uint8)
    # muro visto por arriba: se apaga segun se aleja del pasillo
    di=nd.distance_transform_edt(np.pad(mw,1,constant_values=True))[1:-1,1:-1];up=8
    ds=np.zeros_like(di);ds[:-up]=di[up:];tw=np.zeros_like(mw);tw[:-up]=mw[up:];f=np.clip(1.05-ds/34.,.10,1.)[...,None];tp=(te*f+np.array([8,4,18])*(1-f)).astype(np.uint8)
    lt=np.array([s for s in TS.values()][0]['P'][5]);bl=tw&(ds<=2.1);
    TP=np.where(mw,1,0);S[mw,:3]=tp[mw];S[mw,3]=255
    for n,o in salas.items():
        s_=np.s_[o['y']*16:(o['y']+RH)*16,o['x']*16:(o['x']+RW)*16];P=TS[n]['P'];b=bl[s_];d=ds[s_];q=S[s_];e=b&mw[s_];q[e&(d<=1.1),:3]=P[6];q[e&(d>1.1),:3]=P[4];e=tw[s_]&(d>2.1)&(d<=3.2)&mw[s_];q[e,:3]=P[1]
        oo=O[s_];v=(tw&~mw)[s_];oo[v,:3]=tp[s_][v];oo[v,3]=255;e=v&(d<=1.1);oo[e,:3]=P[6];e=v&(d>1.1)&(d<=2.1);oo[e,:3]=P[4]
    # caras
    for cy in range(HH):
        for cx in range(W):
            if not M[cy,cx] or cy+1>=HH or M[cy+1,cx]:continue
            n=next((n for n,o in salas.items() if o['x']<=cx<o['x']+RW and o['y']<=cy<o['y']+RH),None)
            if n is None:continue
            t=TS[n];fo=cy>0 and M[cy-1,cx];H=22 if fo else 16;y1=cy*16+16;u=(cx*16)%256;c=t['W'][:,u:u+16];c=c if H==22 else np.concatenate([c[:4],c[10:]]);S[y1-H:y1,cx*16:cx*16+16,:3]=c;S[y1-H:y1,cx*16:cx*16+16,3]=255
            for s_,e in((-1,0),(1,15)): # esquinas
                if 0<=cx+s_<W and not M[cy,cx+s_]:S[y1-H:y1,cx*16+e,:3]=t['P'][6 if s_<0 else 1]
                elif 0<=cx+s_<W and cy+1<HH and M[cy+1,cx+s_]:q=S[y1-H:y1,cx*16+(0 if s_<0 else 11):cx*16+(5 if s_<0 else 16),:3];q[:]=(q*.72).astype(np.uint8)
    # arcos de paso en las puertas norte
    for n,s in puertas:
        o=salas[n]
        if s!='N':continue
        X,Y=o['x']*16+144,o['y']*16;P=TS[n]['P'];l=L(48,30)
        for i in range(48):
            d=(i-23.5)/16.;ar=int(10+12*(1-np.sqrt(max(0,1-d*d)))) if abs(d)<1 else 30
            for b in range(ar):l.p(i,b,P[4] if b<ar-3 else P[2])
            l.p(i,0,P[6]);l.p(i,1,P[5]);(l.p(i,ar-1,P[1]),l.p(i,ar-3,P[6])) if abs(d)<1 else 0
        for i in range(-2,3):l.r(23+i*7-2,2+abs(i)*2,1,6,P[2])
        l.r(21,1,6,9,P[6]);l.r(22,2,4,7,P[3]);O[Y+2:Y+32,X-8:X+40][l.a[...,3]>0]=l.a[l.a[...,3]>0]
    return S,O
def compila(i,d):
    S=d['salas'];gx=max(v[0] for v in S.values())+1;gy=max(v[1] for v in S.values())+1;W,HH=gx*RW,gy*RH+2;g=[['#']*W for _ in range(HH)];ent=[];salas={};pos={}
    for n,(a,b,t,o) in S.items():
        pos[(a,b)]=n
        for y,l in enumerate(t.strip('\n').split('\n')):
            for x,c in enumerate(l):g[b*RH+2+y][a*RW+2+x]=c
        salas[n]=dict(x=a*RW,y=b*RH,**{k:v for k,v in o.items()})
    def hueco(n,s):
        a,b=S[n][:2];x0,y0=a*RW,b*RH;C={'N':[(x0+9,y0),(x0+10,y0),(x0+9,y0+1),(x0+10,y0+1)],'S':[(x0+9,y0+10),(x0+10,y0+10),(x0+9,y0+11),(x0+10,y0+11)],'W':[(x0,y0+5),(x0+1,y0+5),(x0,y0+6),(x0+1,y0+6)],'E':[(x0+18,y0+5),(x0+19,y0+5),(x0+18,y0+6),(x0+19,y0+6)]}[s]
        for x,y in C:g[y][x]='.'
        return C
    hu=[]
    for n,s,t in d['puertas']:
        a,b=S[n][:2];m=pos[(a+DV[s][0],b+DV[s][1])];C=hueco(n,s);hueco(m,OP[s]);hu+=[(n,s),(m,OP[s])]
        if t!='a':ent.append(dict(t='puerta',k=t,x=min(c[0] for c in C),y=min(c[1] for c in C),s=n,l=s,m=m))
    C=hueco(d['ini'],'S');hu.append((d['ini'],'S'));a,b=S[d['ini']][:2];ini=[a*RW+10,b*RH+9];ent.append(dict(t='salida',x=C[0][0],y=C[2][1]+0,w=2))
    if b*RH+RH<HH:
        for x in(a*RW+9,a*RW+10):g[b*RH+RH][x]='.'
    te=TE[d['tema']];props=[];pin=[l[:] for l in g]
    for n,(a,b,t,o) in S.items():
        k=0;vis=set();gg=np.array([[c=='#' for c in l] for l in t.strip('\n').split('\n')]);lb,N=nd.label(gg)
        for q,(sy,sx) in enumerate(nd.find_objects(lb)): # bloques sueltos -> piezas esculpidas
            ww,hh=sx.stop-sx.start,sy.stop-sy.start;X,Y=a*RW+2+sx.start,b*RH+2+sy.start
            if ww==hh==1 and d['tema']!='sello' or ww==hh==1:
                nm=te['pr'][int(hsh(X,Y,3)*len(te['pr']))];pin[Y][X]='.';props.append((nm,X*16+8,Y*16+13))
            elif d['tema']=='cueva' and ww<=2 and hh<=2:
                [pin[Y+j].__setitem__(X+q_,'.') for j in range(hh) for q_ in range(ww)];props.append(('estala2',X*16+ww*8,Y*16+hh*16-4))
            elif d['tema'] in('fuerte','espejo','raices') and (ww,hh)==(2,1):
                pin[Y][X]=pin[Y][X+1]='.';props+=[({'fuerte':'estatua_g','espejo':'espejo_p','raices':'raiz_p'}[d['tema']],X*16+8+q_*16,Y*16+13) for q_ in(0,1)]
            elif d['tema']=='barco' and (ww,hh)==(4,2):
                [pin[Y+j].__setitem__(X+q_,'.') for j in range(hh) for q_ in range(ww)];props+=[('toneles',X*16+17,Y*16+27),('cajas_m',X*16+47,Y*16+27)]
        for y in range(8):
            for x in range(16):
                X,Y=a*RW+2+x,b*RH+2+y;c=g[Y][X]
                if (X,Y) in vis or c in '.#~hol':
                    if c=='l':ent.append(dict(t='antorcha',x=X,y=Y,s=n))
                    if c=='h':ent.append(dict(t='hondo',x=X,y=Y,s=n))
                    continue
                q=dict(x=X,y=Y,s=n)
                if c in 'BRP':[vis.add((X+i_,Y+j)) for i_ in(0,1) for j in(0,1)];ent.append(dict(t={'B':'bloqueg','R':'rocon','P':'placag'}[c],**q))
                elif c in 'cCdD':ent.append(dict(t='cofre',k=c,q=S[n][3]['cofres'][k],**q));k+=1
                elif c in '123':ent.append(dict(t='portal',k=c,**q))
                elif c in '><v':ent.append(dict(t='llama',k=c,**q))
                elif c=='*':ent.append(dict(t='jefe',k=o['jefe'],**q))
                elif c=='S':ent.append(dict(t='cartel',txt=o['txt'],**q))
                elif c in 'eE':ent.append(dict(t='ene',k=c,**q))
                else:ent.append(dict(t={'r':'roca','b':'bloque','_':'placa','i':'inter','T':'palanca','j':'prisa','n':'rendija','y':'raiz','x':'cristal','O':'ojo','p':'poste','M':'molino','m':'olla','^':'pinchos'}[c],**q))
    col=np.zeros((HH,W),np.uint8);ter=col+7
    for y in range(HH):
        for x in range(W):
            c=g[y][x];col[y,x],ter[y,x]={'#':(1,8),'~':(5,9),'h':(5,9),'o':(4,19)}.get(c,(0,7))
    P=te['P'];F=te['f']();tm=dict(P=P,F=F,C=techo(P,3),W=pared(d['tema'],P,te['Q'],7),ce=te['ce'],cen=1 if d['tema'] in('cueva','raices','barco','arena') else 2,deco=te['deco'])
    if d['tema'] in('cueva','raices'):tm['cen']=0
    pp=[[('.' if c not in '#~o' else c) for c in l] for l in pin];X,O=pinta(pp,lambda n:dict(tm,cen=2 if tm['cen'] and S[n][3].get('jefe') else(1 if tm['cen'] else 0)),None,len(i)*7+ord(i[-1]),salas,hu)
    luces=[]
    for n,o in salas.items(): # apliques en la pared norte
        for x in(4,15):
            if pp[o['y']+1][o['x']+x]=='#' and pp[o['y']+2][o['x']+x]!='#':luces.append([(o['x']+x)*16+8,o['y']*16+19,te['luz']])
    guarda(i,W,HH,X,O,col,ter,props,dict(w=W,h=HH,nombre=d['nombre'],tema=d['tema'],ini=ini,salas=salas,ent=ent,e=d['e'],E=d['E'],jefe=d['jefe'],osc=d['osc'],premio=d.get('premio',''),sitios={},luces=luces,calles=[]));return i,X,O,props,luces
MU=dict(bar=dict(L='e_botellas',t='mesa',u='maceta_i',k='cocina'),archivo=dict(L='e_libros',t='mesa_reloj',u='planta_i'),yamina=dict(L='e_panes',t='tetera',u='maceta_i',k='horno'),mercado=dict(L='e_fruta',q='puesto',u='planta_i'),casa_abuela=dict(L='e_libros',t='mesa2',u='maceta_i',k='cocina',z='cama'),pena=dict(L='e_cajas',t='mesa',u='tonel'),hospital=dict(L='e_cajas',z='camilla',u='planta_i'),taller=dict(L='e_relojes',t='mesa_reloj',u='maceta_i'))
# los sitios de la 4.0: que pieza es cada letra, (pieza, ancho, fondo) si ocupa varias casillas; en lista, al azar
MUS=dict(cafe='bar',churros='bar',ultra='tienda',teteria='bar',barbero='tienda',discos='tienda',libros='tienda',telas='tienda',motos='tienda',chiringo='bar',bar='bar',mercado='tienda',yamina='tienda',pena='bar')
MU.update(cafe=dict(L='e_botellas*',q='barra*',y='cafetera',v='vitrina',t='mesa',a='silla',u='planta_i'),churros=dict(L='e_panes*',f='freidora',q='barra*',v='vitrina',c='cajareg',t='mesa',a='taburete',u='maceta_i'),
 ultra=dict(L=['e_latas*','e_fruta*','e_cajas*','e_latas*'],q='barra2',c='cajareg',s=('sacos',3,1),n='nevera',u='tonel'),teteria=dict(L='e_tes*',q='barra2',k='cocina',t='tetera',p='puf',u='planta_i'),
 barbero=dict(L='e_cajas*',m=('espejob',1,1),i='sillonb',b='palob',q='barra2',c='cajareg',a='silla',t='mesa2',u='planta_i'),discos=dict(a='silla',L='e_discos*',g=('gramola',2,2),d=('cubetas',3,1),q='barra2',c='cajareg',u='planta_i'),
 libros=dict(L='e_libros*',q='barra2',c='cajareg',a='silla',t='mesa_reloj',u='planta_i'),telas=dict(L='e_telas*',h='maniqui',m=('mesat',3,1),q='barra2',o='carretes',c='cajareg',u='maceta_i'),
 portal=dict(x=('escalerap',3,3),b=('buzones',2,2),a='silla',u='planta_i'),portal_real=dict(x=('escalerap',3,3),b=('buzones',2,2),t='mesa2',a='silla',s='cubo_i',u='maceta_i'),
 motos=dict(L='e_cajas*',m=('bancoh',3,1),v='moto_i',r='ruedas',q='barra2',c='cajareg'),chiringo=dict(L='e_botellas*',n='nevera',f='freidora',q='barra*',v='vitrina',c='cajareg',a='taburete',s='sombrilla_i',u='tonel'))
NUE=('cafe','churros','ultra','teteria','barbero','discos','libros','telas','portal','portal_real','motos','chiringo')
def mueble(m,c,x,y,G,r):
    v=m[c];v=v[int(r*len(v))%len(v)] if isinstance(v,list) else v
    if isinstance(v,tuple):
        n,a,b=v;iz=ar=0
        while G(x-iz-1,y)==c:iz+=1
        while G(x,y-ar-1)==c:ar+=1
        if iz%a or ar%b:return None
        return n,a*8,b*16-4
    return(v.replace('*',str(int(r*2))) if '*' in v and not v.startswith('barra') else v.replace('*',str(int(r*3)))),8,11
def interiores():
    n=len(CASAS);W,HH=RW*4,RH*((n+3)//4)+1;salas={};ent=[];g=[['#']*W for _ in range(HH)];props=[];luces=[];hu=[];col=np.ones((HH,W),np.uint8);ter=col*0+8;tm={}
    for k,(i,(nm,te,t)) in enumerate(CASAS.items()):
        x0,y0=k%4*RW,k//4*RH;salas[i]=dict(x=x0,y=y0,nombre=nm,mus=MUS.get(i,'casa'));hu.append((i,'S'));P,Q,f=CT[i];tm[i]=dict(P=P,F=f(),C=techo(P,k+3),W=pared('casa',P,Q,k+5),ce=Q,cen=0,deco=());L_=t.strip('\n').split('\n');G=lambda x,y:L_[y][x] if 0<=x<16 and 0<=y<8 else '#'
        for y in range(8):
            for x in range(16):
                c=G(x,y);X,Y=x0+2+x,y0+2+y;m=MU[i]
                if c=='#':col[Y,X]=1;ter[Y,X]=8;continue
                dos=c==',' or c not in '.!' and any(G(x+a,y+b)==',' for a,b in((-1,0),(1,0),(0,-1),(0,1))) # lo que hay encima del otro suelo
                g[Y][X]='.';ter[Y,X]=20 if dos else 7;col[Y,X]=0 if c in '.,!' or c.isdigit() else 1
                if c=='!':salas[i]['ac']=[ACT[i][0],ACT[i][1],X,Y]
                if c.isdigit():salas[i].setdefault('p',{})[c]=[x,y]
                if c in '.,!' or c.isdigit():continue
                r=hsh(x,y,k)
                if i in NUE:
                    q_=mueble(m,c,x,y,G,r)
                    if q_:props.append((q_[0],X*16+q_[1],Y*16+q_[2]))
                    continue
                if c=='q':
                    if i=='mercado':
                        if G(x-1,y)!='q':props.append(('puesto',X*16+24,Y*16+12))
                    else:props.append((('grifo' if i=='bar' and x==5 else('barra%d'%int(r*3) if i in('bar','yamina') else 'barra2')),X*16+8,Y*16+12))
                elif c=='L':props.append((m['L']+str(int(r*2)),X*16+8,Y*16+11))
                elif c=='z':
                    if G(x-1,y)!='z' and G(x,y-1)!='z':props.append((m['z'],X*16+16,Y*16+26))
                elif c=='a':props.append(('taburete' if i in('bar','pena') else 'silla',X*16+8,Y*16+10))
                elif c=='t' and i=='taller':
                    if G(x-1,y)!='t':props.append(('mesa_reloj',X*16+8,Y*16+12))
                else:props.append((m[c],X*16+8,Y*16+12))
        for x in(9,10):
            for y in(10,11):g[y0+y][x0+x]='.';col[y0+y,x0+x]=0;ter[y0+y,x0+x]=7
        ent.append(dict(t='salida',x=x0+9,y=y0+11,w=2,s=i));luces+=[[x0*16+72,y0*16+20,2],[x0*16+248,y0*16+20,2]]
    X,O=pinta(g,lambda n:tm[n],None,5,salas,hu)
    # alfombra, cuadros y felpudo
    for k,i in enumerate(CASAS):
        o=salas[i];x0,y0=o['x']*16,o['y']*16;Q=tm[i]['ce'];l=L(36,14,Q[1]);l.r(1,1,34,12,Q[3]);l.r(3,3,30,8,Q[4]);l.r(5,5,26,4,Q[2]);[l.r(a,0,1,14,(236,224,196)) for a in(0,35)];pega(X,l.a,x0+142,y0+148)
        for a,c in((56,(96,148,188)),(168,(212,140,84)),(222,(120,168,96))):
            if i in('bar','yamina','archivo','taller'):continue
            q=L(18,11,(120,76,40));q.r(1,1,16,9,(224,176,84));q.r(2,2,14,7,c);q.r(2,6,14,3,(c[0]//2,c[1]//2,c[2]//2));q.r(9,3,3,2,(252,240,200));pega(X,q.a,x0+a,y0+11)
    guarda('casas',W,HH,X,O,col,ter,props,dict(w=W,h=HH,nombre='',tema='casa',ini=[10,9],salas=salas,ent=ent,e=[],E=[],jefe=None,osc=0,premio='',sitios={},luces=luces,calles=[]));return 'casas',X,O,props,luces
def pega(d,o,x,y):h,w=o.shape[:2];q=d[y:y+h,x:x+w];m=o[...,3]>0;q[m]=o[m]
def guarda(i,W,HH,S,O,col,ter,props,js):
    PJ=json.load(open(OUT+'../gfx/props.json'));N=sorted({p[0] for p in props});I={n:k for k,n in enumerate(N)};assert all(n in PJ for n in N),[n for n in N if n not in PJ]
    for n,x,y in props: # sombra de contacto de cada pieza
        w=PJ[n][2]*.40;Y,X=np.mgrid[max(0,y-14):min(HH*16,y+12),max(0,int(x-w-8)):min(W*16,int(x+w+8))];d=((X-x-2)/(w+3))**2+((Y-y+1)/max(5,w*.55))**2;k=np.clip((1.15-d)*1.1,0,.58);q=S[Y[0,0]:Y[-1,0]+1,X[0,0]:X[0,-1]+1];m=q[...,3]==255;q[m,:3]=(q[m,:3]*(1-k[m][:,None])+np.array([8,4,20])*k[m][:,None]).astype(np.uint8)
    nx,ny=-(-W*16//CH),-(-HH*16//CH);ix=[];bl=b'';q=8+nx*ny*16
    def web(a):
        z=np.zeros((CH,CH,4),np.uint8);z[:a.shape[0],:a.shape[1]]=a;b=io.BytesIO();Image.fromarray(z).save(b,'WEBP',lossless=True,exact=True,quality=90,method=4);return b.getvalue()
    for y in range(ny):
        for x in range(nx):
            s=np.s_[y*CH:(y+1)*CH,x*CH:(x+1)*CH];c=web(S[s]);d=web(O[s]) if O[s][...,3].any() else b'';ix+=[q+len(bl),len(c)];bl+=c;ix+=[q+len(bl) if d else 0,len(d)];bl+=d
    open(OUT+i+'_t.dat','wb').write(struct.pack('<II',nx,ny)+struct.pack('<%dI'%len(ix),*ix)+bl);js['np']=len(props);js['piezas']=N
    z=lambda a:zlib.compress(a.tobytes(),9);pp=np.array([(I[n],x,y,0) for n,x,y in props] or np.zeros((0,4)),'<i2');B=[z(np.zeros(W*HH*32,np.uint8)),z(pp),z(col),z(ter),z(col*0),z(np.zeros((HH,W),'<u2'))]
    open(f'{OUT}{i}.dat','wb').write(struct.pack('<IIIIIIII',W,HH,*map(len,B))+b''.join(B));json.dump(js,open(f'{OUT}{i}.json','w'),ensure_ascii=False,separators=(',',':'))
def _t(k):r=interiores() if k=='casas' else compila(k,D[k]);return r
def compon(r):
    i,S,O,props,lu=r;a=S.copy();w=a[...,3]==128;a[w,:3]=(48,130,176);a[a[...,3]==64,:3]=(24,10,44);a[...,3]=255;PJ=json.load(open(OUT+'../gfx/props.json'));at=np.array(Image.open(OUT+'../gfx/props.png'));im=Image.fromarray(a)
    for n,x,y in sorted(props,key=lambda p:p[2]):X,Y,w,h,ox,oy,_=PJ[n];q=at[Y:Y+h,X:X+w].copy();q[q[...,3]>0,3]=255;im.alpha_composite(Image.fromarray(q),(max(0,x-ox),max(0,y-oy)))
    im.alpha_composite(Image.fromarray(np.where(O[...,3:]>0,O,0).astype(np.uint8)));return im.convert('RGB')
if __name__=='__main__':
    if len(sys.argv)>1:compon(_t(sys.argv[2])).save(sys.argv[3])
    else:
        from multiprocessing import Pool
        with Pool(4) as p:print([r[0] for r in p.map(_t,['casas',*D],1)])
