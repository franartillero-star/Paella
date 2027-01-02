"""Edificios de Melilla: modernista, ciudad vieja, barrio, pisos, nave y piedra. Fachada + azotea. Todo original."""
from pintor import *
LUZ=250 # alfa de los cristales que se encienden de noche
CREMA=ramp('e9e2d6',7,.8);BLA=ramp('f2eee6',7,.75);HI=R('16202a 26323e 3c4c58 5c707c 8ca0a8');MAD=ramp('9a6238',7);TEJ=ramp('c4623a',7);VID=R('1c3048 2c4c6c 4a7898 86b8cc d8f0f4');PIE=ramp('bfa582',7,.8);VER=ramp('4f9a3e',7);BUG=ramp('d8408c',7);TERR=ramp('c07a52',7,.7);ZIN=ramp('8e9aa6',7,.8)
PAST=['e8a48a','ecc06a','a9cfae','a8c6e2','e6b4bc','e2d2ac','d98c62','c8b8d8','f0d9a0','9cc8c4'];BAR=['f0ece0','ecd8b0','e4b48c','b8d4d8','ecc8b8','d8e0c0','f0e0a0','d4c4dc'];PIS=['d8ccb8','c89878','b8b4b0','e0c8a0','a8b0b8','c8a890']
TOL=[R('b83038 f4ece0'),R('2070a0 f0ece4'),R('2c8458 f4ecc8'),R('d07820 fcf0d8'),R('7c3c90 f0e4f4'),R('207878 f4f0e0')]
class E:
    def __init__(s,w,h,F,est,seed):
        s.W=w*16;s.H=h;s.w=w;s.F=F;s.est=est;s.rn=np.random.default_rng(seed);s.z=L(s.W,h);s.c=s.rn.random
    def el(s,L_):return L_[int(s.rn.integers(len(L_)))]
# ------------------------------------------------------------------ huecos
def cristal(z,x,y,w,h,arco=False):
    for j in range(h):
        i=(1 if w<6 else 2) if arco and j==0 else(1 if arco and j==1 and w>=6 else 0);z.r(x+i,y+j,w-2*i,1,VID[1] if j>1 else VID[0],LUZ)
    for j in range(2,h-1): # reflejo en diagonal
        q=x+w-2-(j*2)//3
        if x<=q<x+w-1:z.p(q,y+j,VID[2],LUZ)
        if x<=q-1<x+w-1 and j%4<2:z.p(q-1,y+j,VID[3],LUZ)
    z.r(x+w//2,y+(1 if arco else 0),1,h-(1 if arco else 0),BLA[3])
    if h>8:z.r(x,y+h*2//5,w,1,BLA[3])
def persiana(z,x,y,w,h,c,q=1.):
    for j in range(int(h*q)):z.r(x,y+j,w,1,c[4] if j%2 else c[2])
def balcon(z,x,y,w,c=HI,h=8,flor=None,rn=None):
    z.m(x-1,y+h+1,w+2,3,.62) # sombra debajo
    z.r(x-1,y+h-1,w+2,2,BLA[4]);z.r(x-1,y+h,w+2,1,BLA[2]);z.r(x-1,y,w+2,1,c[2])
    for i in range(0,w+1,2):z.r(x+i-(1 if i==w else 0),y+1,1,h-2,c[1])
    for i in range(1,w,4):z.p(x+i,y+3,c[3]);z.p(x+i,y+5,c[2])
    if flor is not None:
        for i in range(0,w):
            if rn.random()<.7:z.p(x+i,y-1,VER[4 if rn.random()<.5 else 3])
            if rn.random()<.45:z.p(x+i,y-(2 if rn.random()<.4 else 1),flor[4+int(rn.random()<.4)])
            if rn.random()<.3:z.r(x+i,y,1,int(rn.integers(2,5)),VER[3])
def ventana(z,x,y,w,h,P,marco=BLA,arco=False,per=None,abre=None,alf=True):
    z.r(x-2,y-1,w+4,h+2,marco[4]);z.r(x+w+1,y,1,h+1,marco[2]);z.r(x-2,y-1,w+4,1,marco[5])
    if arco:z.r(x-1,y-2,w+2,1,marco[4]);z.r(x,y-3,w,1,marco[5])
    cristal(z,x,y-(1 if arco else 0),w,h+(1 if arco else 0),arco);z.r(x,y,w,1,VID[0],LUZ) if not arco else None
    if per is not None:persiana(z,x,y,w,h,per,abre if abre is not None else .45)
    if alf:z.r(x-3,y+h+1,w+6,1,marco[5]);z.r(x-3,y+h+2,w+6,1,marco[2]);z.m(x-2,y+h+3,w+4,1,.8)
def contras(z,x,y,w,h,c): # contraventanas abiertas
    for X in(x-w//2-2,x+w+2):
        q=w//2;z.r(X,y-1,q,h+2,c[3]);z.r(X,y-1,q,1,c[5]);z.r(X+q-1,y-1,1,h+2,c[1])
        for j in range(1,h,2):z.r(X+1,y+j,max(1,q-2),1,c[2])
def puerta(z,x,y,w,h,c=MAD,marco=BLA,arco=False,cris=True):
    z.r(x-2,y-2,w+4,h+2,marco[4]);z.r(x-2,y-2,w+4,1,marco[6]);z.r(x+w+1,y-1,1,h+1,marco[2])
    if arco:z.r(x-1,y-4,w+2,2,marco[4]);z.r(x+1,y-5,w-2,1,marco[5]);z.r(x,y-3,w,3,VID[1],LUZ);z.r(x+w//2,y-3,1,3,marco[3])
    z.r(x,y,w,h,c[2]);m=w//2
    for X,W in((x,m),(x+m,w-m)) if w>7 else((x,w),):
        z.r(X,y,1,h,c[4]);z.r(X+W-1,y,1,h,c[1]);a=max(1,W-3)
        if cris:z.r(X+1,y+2,a,h//2-2,VID[1],LUZ);z.p(X+a,y+2,VID[3],LUZ)
        else:z.r(X+1,y+2,a,h//2-2,c[3])
        z.r(X+1,y+h//2+2,a,h//2-4,c[3]);z.r(X+1,y+h//2+2,a,1,c[1])
    z.p(x+m-1,y+h//2,(255,216,96));z.r(x-3,y+h-1,w+6,1,PIE[4]);z.r(x-3,y+h,w+6,1,PIE[2])
def toldo(z,x,y,w,T,h=8,onda=True):
    z.m(x,y+h,w,3,.55)
    for i in range(w):
        t=T[(i//3)%2];k=.94-.10*((i%3)==2)
        for j in range(h):z.p(x+i,y+j,np.clip(t*(k*(1.06-.03*j)),0,255))
        if onda and i%3!=0:z.p(x+i,y+h,np.clip(t*.8,0,255))
    z.r(x,y,w,1,mez(T[0],(255,255,255),.35))
def rotulo(z,x,y,w,c,rn):
    z.r(x,y,w,6,c[2]);z.r(x,y,w,1,c[4]);z.r(x,y+5,w,1,c[0]);i=x+3
    while i<x+w-3:
        k=int(rn.integers(1,4));z.r(i,y+2,min(k,x+w-3-i),2,(252,240,200));i+=k+1
def tienda(z,x,y,w,h,e,T):
    rn=e.rn;z.r(x,y,w,h,HI[1]);z.r(x+1,y+1,w-2,h-4,VID[0],LUZ);z.r(x+1,y+h-3,w-2,3,MAD[2]);z.r(x+1,y+h-3,w-2,1,MAD[4])
    k=int(rn.integers(5))
    for i in range(x+2,x+w-3,4): # genero en el escaparate
        c=[R('d84838'),R('f0b840'),R('58a848'),R('e8e0d0'),R('5088c0')][int(rn.integers(5))][0];q=int(rn.integers(2,5));z.r(i,y+h-3-q,3,q,c,LUZ);z.r(i,y+h-3-q,3,1,mez(c,(255,255,255),.5),LUZ)
    for j in range(3,h-5):
        q=x+w-3-j
        if q>x+1:z.p(q,y+j,VID[2],LUZ)
    toldo(z,x-1,y-3,w+2,T,7);rotulo(z,x,y-9,w,ramp(T[0]),rn)
def guirnalda(z,x,y,w): # escayola modernista
    for i in range(w):
        j=int(round(2.2*np.sin(i/(w-1)*np.pi)));z.p(x+i,y+j,BLA[6]);z.p(x+i,y+j+1,BLA[3])
    m=x+w//2;z.r(m-1,y+1,3,3,BLA[6]);z.p(m,y+2,BLA[3]);z.p(m-1,y+4,BLA[4]);z.p(m+1,y+4,BLA[4])
def cornisa(z,y,W,P=BLA,dent=True):
    z.r(0,y,W,2,P[5]);z.r(0,y,W,1,P[6]);z.r(0,y+2,W,1,P[4]);z.m(0,y+4+(1 if dent else 0),W,2,.76)
    if dent:
        z.r(0,y+3,W,2,P[2])
        for i in range(1,W,4):z.r(i,y+3,2,2,P[4])
def bordes(z,P,y,h):z.r(0,y,1,h,P[5]);z.m(z.w-2,y,2,h,.80)
def aplaca(z,P,y,h,tipo,rn): # textura leve del revoco
    if tipo=='liso':
        for _ in range(z.w*h//90):
            x,j=int(rn.integers(0,z.w)),int(rn.integers(y,y+h));z.r(x,j,int(rn.integers(2,5)),1,P[3])
    elif tipo=='ladrillo':
        for j in range(y,y+h):
            if (j-y)%3==2:z.r(0,j,z.w,1,P[3])
            else:
                for i in range((3 if ((j-y)//3)%2 else 0),z.w,6):z.p(i,j,P[3])
# ------------------------------------------------------------------ azoteas
def azotea(e,y0,h,suelo,P,cosas=True):
    z=e.z;W=e.W;rn=e.rn;z.r(0,y0,W,h,suelo[4])
    for j in range(y0,y0+h):
        for i in range(W):
            if (j-y0)%6==5 or (i+((j-y0)//6%2)*3)%6==5:z.p(i,j,suelo[3])
    # antepecho: claro por fuera, sombra por dentro
    z.r(0,y0,W,3,P[5]);z.r(0,y0,W,1,P[6]);z.r(0,y0+3,W,1,suelo[1]);z.r(0,y0,3,h,P[5]);z.r(0,y0,1,h,P[6]);z.r(W-3,y0,3,h,P[4]);z.r(W-1,y0,1,h,P[2]);z.m(3,y0+3,4,h-3,.80);z.m(3,y0+3,W-6,3,.80);z.r(0,y0+h-3,W,3,P[5]);z.r(0,y0+h-1,W,1,P[3]);z.r(3,y0+h-4,W-6,1,suelo[5])
    if not cosas or h<16:return
    x=6;sitio=[]
    while x<W-14:sitio.append(x);x+=int(rn.integers(15,24))
    for x in sitio:
        k=rn.random();yb=y0+h-6
        if k<.22 and h>=24: # caseta de la escalera
            z.m(x+2,yb-2,19,5,.7);z.r(x,yb-16,17,17,P[4]);z.r(x,yb-19,17,7,P[5]);z.r(x,yb-19,17,1,P[6]);z.r(x,yb-13,17,1,P[2]);z.r(x+15,yb-12,2,13,P[2]);z.r(x+5,yb-9,7,10,MAD[2]);z.r(x+6,yb-8,5,9,MAD[3]);z.p(x+10,yb-4,(250,210,90))
        elif k<.38: # deposito
            c=ramp('4878a8') if rn.random()<.6 else ramp('b0b4b8');z.m(x+2,yb-2,14,5,.7);z.r(x,yb-9,12,10,c[3]);z.r(x+1,yb-11,10,3,c[5]);z.r(x+2,yb-12,8,1,c[6]);z.r(x,yb-9,2,10,c[4]);z.r(x+10,yb-9,2,10,c[2]);z.r(x,yb-5,12,1,c[2])
        elif k<.62 and h>=20: # tendedero
            w=min(26,W-10-x);z.r(x,yb-11,1,12,HI[2]);z.r(x+w,yb-11,1,12,HI[2]);z.r(x,yb-10,w,1,HI[3]);i=x+2
            while i<x+w-4:
                c=[R('f8f4ec'),R('e85848'),R('5898d0'),R('f0c048'),R('78b868'),R('e890b0')][int(rn.integers(6))][0];q,g=int(rn.integers(3,6)),int(rn.integers(5,9));z.r(i,yb-9,q,g,c);z.r(i+q-1,yb-9,1,g,mez(c,(40,20,70),.3));z.m(i+1,yb,q,2,.8);i+=q+1
        elif k<.78: # antena y parabolica
            z.r(x+5,yb-15,1,16,HI[3]);[z.r(x+2+j//2,yb-15+j*2,7-j,1,HI[3]) for j in range(4)];z.e(x+12,yb-4,3.4,3.4,ZIN[5]);z.e(x+12,yb-4,2.2,2.2,ZIN[6]);z.r(x+12,yb-1,1,3,HI[2])
        else: # macetas
            for i in range(int(rn.integers(1,4))):
                X=x+i*7;z.r(X,yb-3,5,4,TERR[3]);z.r(X,yb-3,5,1,TERR[5]);z.e(X+2,yb-6,3,3,VER[3]);z.e(X+1.5,yb-7,2,1.6,VER[5]);(z.p(X+1,yb-7,BUG[4]),z.p(X+3,yb-6,BUG[5])) if rn.random()<.6 else None
def tejado(e,y0,h,c=TEJ): # teja arabe, aguas hacia el espectador
    z=e.z;W=e.W;cu=y0+max(2,h//3)
    for j in range(h):
        f=j/h;b=c if j>=cu-y0 else c
        for i in range(W):
            q=i%4;t=(5 if q==1 else 4 if q in(0,2) else 2)-(1 if j<cu-y0 else 0)-(1 if j%5==4 else 0);z.p(i,y0+j,c[max(0,t)])
    z.r(0,cu-1,W,2,c[6]);z.r(0,cu+1,W,1,c[1]);z.r(0,y0,W,1,c[5]);z.r(0,y0+h-1,W,1,c[1]);z.r(0,y0,1,h,c[5]);z.m(W-2,y0,2,h,.78)
# ------------------------------------------------------------------ estilos: reciben altura de fachada f, dibujan abajo
def reparte(W,paso):n=max(1,W//paso);a=W/n;return[int(round(a*i+a/2)) for i in range(n)],a
def modernista(e,f,P):
    z,W,rn=e.z,e.W,e.rn;y0=e.H-f;z.r(0,y0,W,f,P[4]);aplaca(z,P,y0,f,e.el(['liso','liso','ladrillo']),rn);n=max(1,(f-26-7)//20);pb=f-7-n*20;ce,a=reparte(W,16 if W<96 else 18);per=ramp(e.el(['3c7858','8c5030','40688c','7c3c3c','507878']));mir=len(ce)>=4 and rn.random()<.75;m=len(ce)//2
    for i in range(1,len(ce)): # pilastras
        if i%2==0 or len(ce)<4:x=int(a*i);z.r(x-1,y0+6,2,f-pb-6,P[5]);z.r(x+1,y0+6,1,f-pb-6,P[3])
    z.r(0,y0+6,3,f-pb-6,BLA[4]);z.r(3,y0+6,1,f-pb-6,P[2]);z.r(W-3,y0+6,3,f-pb-6,BLA[3])
    for j in range(0,f-pb-8,6):z.r(0,y0+8+j,3,1,BLA[2]);z.r(W-3,y0+8+j,3,1,BLA[2])
    fl=e.el([BUG,None,ramp('e85038'),None])
    for k in range(n):
        y=y0+8+k*20;z.r(3,y+18,W-6,1,BLA[5]);z.r(3,y+19,W-6,1,P[2])
        for i,x in enumerate(ce):
            if mir and i==m and k<n:continue
            ww=6 if a<18 else 7;arc=k==0
            ventana(z,x-ww//2,y+4,ww,11,P,BLA,arc,per if rn.random()<.55 else None,rn.choice([.35,.5,.5,1.]),alf=False)
            if k>0 or n==1:guirnalda(z,x-4,y-1,9)
            if (i+k)%2==0 or k==n-1:balcon(z,x-6,y+9,12,HI,8,fl if rn.random()<.6 else None,rn)
            else:z.r(x-5,y+15,11,1,BLA[5]);z.r(x-5,y+16,11,1,BLA[2])
    if mir: # mirador acristalado de madera blanca
        x=ce[m]-9;h=n*20-3;z.m(x+19,y0+10,3,h,.7);z.r(x,y0+9,19,h,BLA[4]);z.r(x,y0+9,1,h,BLA[6]);z.r(x+18,y0+9,1,h,BLA[2])
        for k in range(n):
            y=y0+11+k*20
            for X,w in((x+2,3),(x+6,7),(x+14,3)):z.r(X,y,w,9,VID[1],LUZ);z.r(X,y,w,1,VID[0],LUZ);z.p(X+w-1,y+2,VID[3],LUZ);z.p(X+w-2 if w>1 else X,y+4,VID[2],LUZ);z.r(X,y+5,w,1,BLA[3])
            z.r(x+1,y+11,17,1,BLA[2]);[z.r(x+2+i*6,y+13,4,2,BLA[5]) for i in range(3)]
        z.r(x-1,y0+9+h,21,2,BLA[5]);z.r(x-1,y0+11+h,21,1,BLA[1]);z.m(x,y0+12+h,19,3,.66);z.g([(x-1,y0+9),(x+9,y0+3),(x+19,y0+9)],BLA[5]);z.r(x+8,y0+5,3,2,P[3])
    # planta baja
    y=y0+f-pb;z.r(0,y,W,pb,P[3]);z.r(0,y,W,2,BLA[5]);z.r(0,y+2,W,1,P[1]);z.r(0,y0+f-4,W,4,PIE[3]);z.r(0,y0+f-4,W,1,PIE[5])
    for j in range(y+5,y0+f-4,5):z.r(0,j,W,1,P[2])
    D=int(rn.integers(len(ce))) if not mir else m;i=0
    while i<len(ce):
        if i==D:puerta(z,ce[i]-4,y0+f-17,9,17,ramp(e.el(['7a4a2c','2c5c50','38506c'])),BLA,pb>=25,True);i+=1
        elif i+1<len(ce) and i+1!=D and rn.random()<.8:tienda(z,ce[i]-6,y0+f-14,int(a)+13,14,e,e.el(TOL));i+=2
        else:ventana(z,ce[i]-3,y0+f-16,7,8,P,BLA);[z.r(ce[i]-3+q,y0+f-16,1,8,HI[2]) for q in(1,5)];i+=1
    cornisa(z,y0,W);bordes(z,P,y0+6,f-6)
    if W>=48: # remate curvo
        x=W//2;z.e(x,y0,13,8,BLA[4]);z.e(x,y0,11,6,P[4]);z.e(x,y0-1,3.4,3,BLA[5]);z.r(0,y0,W,2,BLA[5]);z.r(0,y0+2,W,1,BLA[3]);[z.r(i,y0-4,3,4,BLA[4]) or z.r(i,y0-5,3,1,BLA[6]) for i in(1,W-4)]
def vieja(e,f,P):
    z,W,rn=e.z,e.W,e.rn;y0=e.H-f;Q=BLA if rn.random()<.72 else ramp(e.el(['ecd8ac','e8c8b0','d8dcd0']),7,.8);z.r(0,y0,W,f,Q[5]);aplaca(z,Q,y0,f,'liso',rn);n=max(0,(f-24)//20);ce,a=reparte(W,20);D=int(rn.integers(len(ce)));c=ramp(e.el(['3870a0','387058','8a5030','2c6078','9c4438']))
    for _ in range(W//14): # desconchones de piedra
        x,y=int(rn.integers(2,W-9)),int(rn.integers(y0+5,y0+f-9));w=int(rn.integers(5,10));z.r(x,y,w,4,PIE[4]);z.r(x+1,y-1,w-3,1,PIE[4]);z.r(x+2,y+4,w-3,1,PIE[4]);z.r(x,y+2,w,1,PIE[3]);z.p(x+w//2,y,PIE[3]);z.p(x+w//2,y+1,PIE[3])
    for k in range(n):
        y=y0+5+k*20
        for x in ce:
            if rn.random()<.86:
                ventana(z,x-3,y+3,6,9,Q,MAD if rn.random()<.3 else BLA,False);(contras(z,x-3,y+3,6,9,c) if a>=20 and rn.random()<.6 else None)
                if rn.random()<.45:balcon(z,x-6,y+8,12,HI,7,BUG if rn.random()<.7 else None,rn)
    z.r(0,y0+f-6,W,6,PIE[4]);z.r(0,y0+f-6,W,1,PIE[5]);[z.r(i,y0+f-5,1,5,PIE[2]) for i in range(5,W,9)];z.r(0,y0+f-1,W,1,PIE[2])
    for i,x in enumerate(ce):
        if i==D:puerta(z,x-4,y0+f-16,9,16,c,PIE,True,False)
        else:
            ventana(z,x-3,y0+f-18,7,8,Q,PIE);[z.r(x-3+q,y0+f-18,1,8,HI[2]) for q in(1,3,5)]
            if rn.random()<.5:z.r(x-3,y0+f-9,6,3,TERR[3]);z.e(x,y0+f-11,4,2.4,VER[4]);[z.p(x-3+int(q),y0+f-12+int(rn.integers(3)),BUG[4]) for q in rn.integers(0,7,5)]
    if rn.random()<.45: # buganvilla que trepa
        x=int(rn.integers(4,W-10));h=int(f*.8)
        for q in range(h*7):
            t=rn.random();X=x+int(rn.normal(0,3+6*t));Y=y0+f-3-int(t*h);k=rn.random();z.r(X,Y,2,2,(BUG[5] if k<.25 else BUG[4] if k<.55 else BUG[3] if k<.75 else VER[3]))
    z.r(0,y0+f-1,1,1,PIE[2]);bordes(z,Q,y0,f)
def barrio(e,f,P):
    z,W,rn=e.z,e.W,e.rn;y0=e.H-f;z.r(0,y0,W,f,P[5]);aplaca(z,P,y0,f,'liso',rn);n=max(0,(f-24)//20);ce,a=reparte(W,19);D=int(rn.integers(len(ce)));c=ramp(e.el(['b84838','2f78a0','3c8858','c08828','6c5090','287878']));cp=ramp(e.el(['8a5030','387058','e8e4dc','40688c']))
    for k in range(n):
        y=y0+5+k*20
        for x in ce:
            if rn.random()<.9:
                ventana(z,x-4,y+4,8,8,P,BLA,False,cp if rn.random()<.5 else None,.5)
                if rn.random()<.3:z.r(x-6,y+14,12,2,TERR[4]);[z.p(x-6+int(q),y+13-int(rn.random()<.4),(BUG if rn.random()<.5 else VER)[4]) for q in rn.integers(0,12,9)]
                elif rn.random()<.22:z.r(x+6,y+6,6,5,BLA[4]);z.r(x+6,y+10,6,1,BLA[2]);z.e(x+9,y+8,1.6,1.6,BLA[2]) # aire acondicionado
    zc=int(rn.integers(7,12));z.r(0,y0+f-zc,W,zc,c[4]);z.r(0,y0+f-zc,W,1,c[6]);z.r(0,y0+f-2,W,2,c[2]);[z.p(i,y0+f-zc+3,c[5]) for i in range(1,W,4)]
    i=0
    while i<len(ce):
        x=ce[i]
        if i==D:puerta(z,x-4,y0+f-16,9,16,ramp(e.el(['8a5030','2c6848','3c5c88','a04030'])),BLA,False,rn.random()<.5)
        elif i+1<len(ce) and i+1!=D and rn.random()<.35:tienda(z,x-6,y0+f-14,int(a)+13,14,e,e.el(TOL));i+=1
        elif rn.random()<.18:z.r(x-7,y0+f-15,15,15,ZIN[3]);[z.r(x-7,y0+f-15+j,15,1,ZIN[5]) for j in range(0,15,3)];z.r(x-7,y0+f-15,15,1,ZIN[1])
        else:ventana(z,x-4,y0+f-19,8,8,P,BLA);[z.r(x-4+q,y0+f-19,1,8,HI[2]) for q in(1,3,6)]
        i+=1
    z.r(0,y0,W,3,P[6]);z.r(0,y0+3,W,1,P[2]);bordes(z,P,y0+3,f-3)
def pisos(e,f,P):
    z,W,rn=e.z,e.W,e.rn;y0=e.H-f;z.r(0,y0,W,f,P[4]);aplaca(z,P,y0,f,e.el(['ladrillo','liso']),rn);n=max(1,(f-22)//18);pb=f-4-n*18;ce,a=reparte(W,24);T=e.el(TOL);t=ramp(T[0])
    for k in range(n):
        y=y0+4+k*18;z.r(0,y+16,W,1,P[2])
        for x in ce:
            if a>=20: # terraza
                w=18;z.r(x-9,y+1,w,15,P[2]);z.r(x-8,y+2,w-2,8,VID[1],LUZ);z.r(x-8,y+2,w-2,1,VID[0],LUZ);z.r(x-1,y+2,1,8,BLA[3]);z.p(x+5,y+4,VID[3],LUZ);z.p(x+4,y+5,VID[2],LUZ);z.p(x-4,y+4,VID[3],LUZ)
                if rn.random()<.5:toldo(z,x-9,y+1,w,T,5,False)
                z.r(x-10,y+9,w+2,7,P[5]);z.r(x-10,y+9,w+2,1,BLA[5]);z.r(x-10,y+15,w+2,1,P[1]);z.r(x-10,y+11,w+2,3,t[4] if k%2==0 else P[6]);q=rn.random()
                if q<.35:[z.p(x-8+int(i),y+8-int(rn.random()<.5),VER[3+int(rn.random()<.5)]) for i in rn.integers(0,16,12)]
                elif q<.6:[(z.r(x-8+i*5,y+10,4,int(rn.integers(4,7)),[(240,236,228),(220,90,80),(90,150,200),(240,200,90)][int(rn.integers(4))])) for i in range(3)]
            else:ventana(z,x-4,y+4,8,8,P,BLA,False,t if rn.random()<.5 else None)
    y=y0+f-pb;z.r(0,y,W,pb,P[2]);z.r(0,y,W,1,P[1]);D=int(rn.integers(len(ce)))
    for i,x in enumerate(ce):
        if i==D:puerta(z,x-5,y0+f-16,11,16,ZIN,BLA,False,True)
        else:tienda(z,x-9,y0+f-13,18,13,e,e.el(TOL))
    z.r(0,y0,W,3,P[6]);z.r(0,y0+3,W,1,P[2]);bordes(z,P,y0+3,f-3)
def nave(e,f,P):
    z,W,rn=e.z,e.W,e.rn;y0=e.H-f;z.r(0,y0,W,f,P[4])
    for i in range(0,W,4):z.r(i,y0,1,f,P[5]);z.r(i+2,y0,1,f,P[3])
    for i in range(6,W-20,34):
        z.r(i,y0+f-19,20,19,HI[1]);[z.r(i+1,y0+f-18+j,18,1,ZIN[4] if j%3 else ZIN[2]) for j in range(18)];z.r(i-1,y0+f-20,22,1,P[1]);z.r(i+8,y0+f-3,4,1,HI[1])
        for q in range(0,22,4):z.r(i-1+q,y0+f-1,2,1,(240,190,40))
    for i in range(8,W-12,20):z.r(i,y0+5,12,5,VID[1],LUZ);z.r(i,y0+5,12,1,HI[1]);z.r(i+6,y0+5,1,5,HI[2]);z.p(i+9,y0+6,VID[3],LUZ)
    for _ in range(W//10):x=int(rn.integers(1,W-2));z.r(x,y0+3,1,int(rn.integers(4,14)),mez(P[2],(150,80,40),.5))
    z.r(0,y0,W,2,P[6]);z.r(0,y0+2,W,1,P[1]);bordes(z,P,y0+2,f-2)
def muro(e,f,P): # lienzo de muralla
    z,W,rn=e.z,e.W,e.rn;y0=e.H-f;S=PIE;z.r(0,y0,W,f,S[3])
    for j in range(0,f,7):
        x=-int(rn.integers(0,8))
        while x<W:
            w=int(rn.integers(8,15));c=int(rn.choice([3,4,4,4,5]));z.r(x,y0+j,w-1,6,S[c]);z.r(x,y0+j,w-1,1,S[min(6,c+1)]);z.r(x+w-2,y0+j+1,1,5,S[c-1]);z.r(x,y0+j+6,w,1,S[1])
            if rn.random()<.2:z.r(x+2,y0+j+3,3,1,S[c-1])
            x+=w
    for _ in range(W//9):x=int(rn.integers(0,W));z.r(x,y0+int(rn.integers(4,f-3)),1,int(rn.integers(2,6)),mez(S[2],VER[3],.5))
    for _ in range(W//22):
        x,y=int(rn.integers(2,W-6)),y0+int(rn.integers(6,max(7,f-6)));[z.p(x+int(a),y+int(b),VER[int(c)]) for a,b,c in zip(rn.integers(-3,4,14),rn.integers(0,6,14),rn.integers(2,6,14))]
    z.r(0,y0,W,3,S[6]);z.r(0,y0+3,W,1,S[1]);z.m(0,y0+f-3,W,3,.8);bordes(z,S,y0+3,f-3)
EST=dict(M=(modernista,PAST),V=(vieja,BAR),R=(barrio,BAR),P=(pisos,PIS),I=(nave,['98a4ac','b07850','7898a0','c0b088']),S=(muro,['bfa582']))
def edificio(w,h,sob,est,seed,al=False,alt=None):
    """w,h huella en casillas; sob pixeles que sobresale por el norte. Devuelve imagen, alto de fachada"""
    H=h*16+sob;e=E(w,H,0,est,seed);fn,PP=EST[est];P=ramp(e.el(PP),7,.8);mr=12 if est in('S',) else 18
    pl={'M':20,'V':20,'R':20,'P':18}.get(est,20);ba={'M':33,'V':24,'R':24,'P':24,'I':32,'S':18}[est];f=ba
    mx={'M':3,'V':1,'R':1,'P':4,'I':0,'S':0}[est] if alt is None else alt
    while mx>0 and f+pl<=H-mr:f+=pl;mx-=1
    f=min(f,H-10);ro=H-f
    if est=='V' and e.c()<.55 or est=='R' and e.c()<.2:tejado(e,0,ro)
    elif est=='I':
        c=ramp(e.el(['9ca4ac','b06848','70888c']),7,.8);e.z.r(0,0,e.W,ro,c[4]);[e.z.r(i,0,1,ro,c[3]) or e.z.r(i+1,0,1,ro,c[5]) for i in range(0,e.W,5)];e.z.r(0,0,e.W,2,c[6]);e.z.r(0,ro//2,e.W,1,c[2])
        for i in range(10,e.W-16,28):
            if ro>20:e.z.r(i,ro//2-6,14,9,VID[2]);e.z.r(i,ro//2-6,14,1,VID[4]);e.z.r(i+14,ro//2-5,1,9,c[1]);e.z.r(i,ro//2+3,14,1,c[1])
    elif est=='S':azotea(e,0,ro,ramp('c4ad8c',7,.6),PIE,False)
    else:azotea(e,0,ro,e.el([TERR,TERR,ramp('b8b0a4',7,.7),ramp('a8685c',7,.7)]),BLA if est in('M','V') else P)
    fn(e,f,P);im=e.z.a
    return(otra(im) if al else im),f
