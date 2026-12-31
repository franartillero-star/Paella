"""Paletas, texturas y piezas de escenario dibujadas por programa. Todo original."""
import numpy as np
from PIL import Image,ImageDraw
def hx(s):return tuple(int(s[i:i+2],16) for i in(0,2,4))
def R(s):return np.array([hx(x) for x in s.split()],np.uint8)
r0=np.random.default_rng(7)
BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.
def blur(a,k):
    for ax in(0,1):a=sum(np.roll(a,i,ax) for i in range(-k,k+1))/(2*k+1)
    return a
def ruido(n,k,seed):
    a=blur(np.random.default_rng(seed).random((n,n)),k);return(a-a.min())/(a.max()-a.min())
def dit(v,ramp,am=.5): # valor 0..1 a rampa con tramado
    n=len(ramp);h,w=v.shape;b=np.tile(BAY,(h//4+1,w//4+1))[:h,:w];i=np.clip(np.floor(v*(n-1)+.5+(b-.5)*am),0,n-1).astype(int);return ramp[i]
# ------------------------------------------------------------------ texturas de 64x64 (periodo 4 casillas)
def hierba(P,seed):
    v=ruido(64,5,seed)*.35+.32;im=dit(v,P,.35);r=np.random.default_rng(seed+1)
    for _ in range(70):
        x,y=r.integers(0,64,2);
        for dx,dy,c in((0,0,3),(0,-1,3),(1,-2,4),(-1,-1,3),(2,-1,3),(0,1,0),(1,0,0)):im[(y+dy)%64,(x+dx)%64]=P[c]
    return im
def tierra(P,seed):
    im=dit(ruido(64,4,seed)*.4+.32,P,.3);r=np.random.default_rng(seed+1)
    for _ in range(38):
        x,y=r.integers(0,64,2);im[y,x]=P[4];im[y,(x+1)%64]=P[3];im[(y+1)%64,x]=P[1];im[(y+1)%64,(x+1)%64]=P[1]
    for _ in range(60):x,y=r.integers(0,64,2);im[y,x]=P[1]
    return im
def arena(P,seed):
    y,x=np.mgrid[:64,:64];v=.55+.10*np.sin((y*2+3*np.sin(x*np.pi/16))*np.pi/8)+(ruido(64,3,seed)-.5)*.35;im=dit(v,P,.3);r=np.random.default_rng(seed)
    for _ in range(30):a,b=r.integers(0,64,2);im[b,a]=P[1]
    return im
def losa(P,seed,w=16,h=8,ro=True): # acera de Melilla: baldosa
    im=np.zeros((64,64,3),np.uint8);r=np.random.default_rng(seed)
    for j in range(64//h):
        for i in range(64//w):
            x=(i*w+(w//2 if ro and j%2 else 0))%64;y=j*h;c=int(r.choice([2,2,2,3,3]))
            for yy in range(h):
                for xx in range(w):
                    k=c
                    if yy==h-1 or xx==w-1:k=1
                    elif yy==0 or xx==0:k=min(4,c+1)
                    im[(y+yy)%64,(x+xx)%64]=P[k]
    return im
def asfalto(P,seed):
    im=dit(ruido(64,6,seed)*.3+.35,P,.25);r=np.random.default_rng(seed)
    for _ in range(170):x,y=r.integers(0,64,2);im[y,x]=P[int(r.choice([1,3]))]
    x,y=20,8
    for _ in range(26):im[y%64,x%64]=P[0];x+=int(r.integers(-1,2));y+=1
    return im
def adoquin(P,seed): # empedrado de la ciudad vieja
    im=np.zeros((64,64,3),np.uint8)+P[0];r=np.random.default_rng(seed);y=0;j=0
    while y<64:
        x=-(j%2)*4
        while x<60:
            w=8;c=int(r.choice([2,2,3,3,2]))
            for yy in range(7):
                for xx in range(w-1):
                    if (yy in(0,6)) and (xx in(0,w-2)):continue
                    im[(y+yy)%64,(x+xx)%64]=P[min(4,c+1) if yy==0 or xx==0 and yy<4 else(c-1 if yy==6 or xx==w-2 else c)]
            x+=w
        y+=8;j+=1
    return im
def roca(P,seed):
    r=np.random.default_rng(seed);pts=r.integers(0,64,(26,2));y,x=np.mgrid[:64,:64];d=[]
    for a,b in pts:dx=np.abs(x-a);dx=np.minimum(dx,64-dx);dy=np.abs(y-b);dy=np.minimum(dy,64-dy);d.append(np.hypot(dx,dy*1.35))
    d=np.sort(np.array(d),0);o=np.argsort(np.array(d),0);e=d[1]-d[0];n=np.argmin(np.array([np.hypot(np.minimum(np.abs(x-a),64-np.abs(x-a)),np.minimum(np.abs(y-b),64-np.abs(y-b))*1.35) for a,b in pts]),0)
    v=np.clip(.35+e/16+((n*37)%7-3)*.05,0,1);up=np.roll(e,-2,0)-np.roll(e,2,0);v=v+np.sign(up)*.08;im=dit(np.clip(v,0,1),P,.25);im[e<1.2]=P[0];return im
def tablas(P,seed):
    im=np.zeros((64,64,3),np.uint8);r=np.random.default_rng(seed)
    for j in range(8):
        c=int(r.choice([2,2,3]))
        im[j*8:j*8+8]=P[c];im[j*8]=P[c+1];im[j*8+7]=P[0]
        for _ in range(6):x=int(r.integers(0,60));im[j*8+int(r.integers(2,6)),x:x+int(r.integers(3,9))]=P[c-1]
        x=int(r.integers(0,8))*8;im[j*8:j*8+7,x]=P[0];im[j*8+2,(x+2)%64]=P[0];im[j*8+2,(x-2)%64]=P[0]
    return im
def pista(P,seed):return dit(ruido(64,8,seed)*.15+.42,P,.2)
# ------------------------------------------------------------------ paletas de los dos mundos
REAL=dict(hie=R('2f6b32 3f8238 559a40 74b34b 9cca5c'),mat=R('6f7436 868a3e 9c9c4a b4b05c ccc878'),bos=R('274f34 31603a 3f7342 54874a 74a058'),jar=R('2c7038 3c8a40 54a44a 78bf56 a6d868'),tie=R('9a6a40 b28050 c69660 d6aa72 e6c088'),are=R('c8a868 dcc080 ead498 f4e4b0 fff2cc'),ace=R('8c8274 aca292 c6bcaa d8d0be ece6d6'),car=R('484856 565664 626270 70707e 84848e'),sen=R('b48c58 caa26c dab680 e8c896 f4dcb0'),roc=R('4c4038 6c5a4a 8c7660 aa927a c8b498'),mue=R('5e5648 80755f 9c9078 b4a88e ccc2a8'),pis=R('2a7a62 338a6e 3e9a7a 50aa8a 6cbc9c'),ado=R('6a5a4a 8e7a62 a8927a bea88c d4c2a4'),azu=R('184878 1f5c94 2a74ae 3c90c4 6ab4d8'))
ALTE=dict(hie=R('2a2050 3a2c68 4c3c80 645298 8c74b4'),mat=R('3c2c50 503c64 645078 7c668c 9c86a4'),bos=R('1c1840 28225200'[:6]+' 282252 383066 4c427c 685c96'),jar=R('1c4458 266070 367c84 509c98 7cc0b0'),tie=R('3c2c48 50405c 665470 7e6c86 9a889e'),are=R('56506c 6c6680 847e94 9e98a8 bab4be'),ace=R('343450 48486a 5e5e80 767696 9696b0'),car=R('20203a 2a2a48 343456 424266 565678'),sen=R('4c3c60 625276 78688a 9080a0 aa9cb8'),roc=R('1e1a36 302a4c 443c62 5e547c 7e749a'),mue=R('2c2844 403c5a 565272 6e6a8a 8a86a4'),pis=R('1c3c58 264c66 325e74 447284 5c8a98'),ado=R('2a2444 3e3658 524a6c 6a6284 86809e'),azu=R('0c1c40 122a54 1a3c68 285480 4480a4'))
def texs(P):return dict(HIE=hierba(P['hie'],1),MAT=hierba(P['mat'],3),BOS=hierba(P['bos'],5),JAR=hierba(P['jar'],7),TIE=tierra(P['tie'],9),ARE=arena(P['are'],11),ACE=losa(P['ace'],13),CAR=asfalto(P['car'],15),SEN=tierra(P['sen'],17),ROC=roca(P['roc'],19),MUE=tablas(P['mue'],21),PIS=pista(P['pis'],23),ADO=adoquin(P['ado'],25))
# ------------------------------------------------------------------ dibujo de piezas (RGBA)
class Pz:
    def __init__(s,w,h):s.w,s.h=w,h;s.im=Image.new('RGBA',(w,h));s.d=ImageDraw.Draw(s.im)
    def r(s,x,y,w,h,c):
        if w>0 and h>0:s.d.rectangle((x,y,x+w-1,y+h-1),fill=tuple(c)+((255,) if len(c)==3 else ()))
    def e(s,x,y,w,h,c):s.d.ellipse((x,y,x+w-1,y+h-1),fill=tuple(c)+((255,) if len(c)==3 else ()))
    def p(s,x,y,c):
        if 0<=x<s.w and 0<=y<s.h:s.im.putpixel((int(x),int(y)),tuple(int(v) for v in c)+((255,) if len(c)==3 else ()))
    def l(s,a,b,c,w=1):s.d.line((*a,*b),fill=tuple(c)+((255,) if len(c)==3 else ()),width=w)
    def g(s,pts,c):s.d.polygon([tuple(p) for p in pts],fill=tuple(c)+((255,) if len(c)==3 else ()))
    def a(s):return np.array(s.im)
def contorno(a,c,dentro=False): # linea exterior de 1 px
    m=a[...,3]>0;p=np.pad(m,1);n=(p[:-2,1:-1]|p[2:,1:-1]|p[1:-1,:-2]|p[1:-1,2:])&~m;o=a.copy();o[n]=(*c,255);return o
def bola(P,w,h,seed,luz=(-.45,-.6),hojas=True): # masa de hojas con volumen
    y,x=np.mgrid[:h,:w];X=(x-w/2+.5)/(w/2);Y=(y-h/2+.5)/(h/2);r=np.random.default_rng(seed);q=np.hypot(X,Y)
    an=np.arctan2(Y,X);b=1-.09*np.abs(np.sin(an*4.5+seed));m=q<b;v=.52+(X*luz[0]+Y*luz[1])*.55
    if hojas:
        for _ in range(int(w*h/38)):
            a,c=r.random()*w,r.random()*h;d=np.hypot(x-a,(y-c)*1.2);v=v+np.where(d<3.6,(.16 if d is not None else 0)*(1-(y-c+3)/5),0)
    o=np.zeros((h,w,4),np.uint8);o[...,:3]=dit(np.clip(v,0,1),P,.35);o[...,3]=m*255;return o
def pega(b,a,x,y):
    h,w=a.shape[:2];x0,y0=max(0,x),max(0,y);x1,y1=min(b.shape[1],x+w),min(b.shape[0],y+h)
    if x1<=x0 or y1<=y0:return
    s=a[y0-y:y1-y,x0-x:x1-x];m=s[...,3:4]>0;t=b[y0:y1,x0:x1];t[:]=np.where(m,s if b.shape[2]==4 else s[...,:3],t)
def sombra(b,x,y,w,h,f=.62): # sombra ovalada sobre RGBA: pixel negro translucido
    yy,xx=np.mgrid[:h,:w];m=np.hypot((xx-w/2+.5)/(w/2),(yy-h/2+.5)/(h/2))<1
    for j in range(h):
        for i in range(w):
            if m[j,i] and 0<=y+j<b.shape[0] and 0<=x+i<b.shape[1] and b[y+j,x+i,3]==0:b[y+j,x+i]=(20,12,40,90)
TR=R('3c2418 5c3a24 7c5434 9c7048 bc9064')
def pino(P,seed=0,al=False): # 32x48: tronco abajo (casilla central) y copa
    a=np.zeros((48,32,4),np.uint8);T=TR if not al else R('181030 281c44 3a2c58 4e3e6c 66567f'[:-1]+'0')
    for y in range(26,46):
        w=3 if y<42 else 4
        for x in range(16-w+1,16+w-1):a[y,x]=(*T[1 if x>16 else(3 if x<15 else 2)],255)
    a[45,12:20]=(*T[1],255)
    for (x,y,w,h,s) in((1,12,17,16,1),(14,11,17,17,2),(5,1,22,20,3)):pega(a,contorno(np.pad(bola(P,w,h,seed+s),((1,1),(1,1),(0,0))),P[0]//2),x-1,y-1)
    return contorno(a,P[0]//2)
def palmera(P,seed=0,al=False): # 48x64
    z=Pz(48,64);T=TR if not al else R('181030 281c44 3a2c58 4e3e6c 665680')
    for y in range(22,62):
        x=23+int(round(1.6*np.sin(y/11.+seed)));z.r(x-1,y,4,1,T[2]);z.p(x-1,y,T[3]);z.p(x+2,y,T[1])
        if y%4==0:z.r(x-1,y,4,1,T[0]);z.p(x-2,y,T[1])
    z.r(20,60,8,2,T[1]);cx,cy=24,21
    for k,(an,L,c) in enumerate(((-2.9,21,1),(-.25,21,1),(2.55,20,1),(.6,20,1),(-2.35,22,2),(-.8,22,2),(3.05,22,2),(.12,22,2),(-1.9,19,3),(-1.25,19,3))):
        for t in range(L):
            q=t/L;x=cx+np.cos(an)*t;y=cy+np.sin(an)*t*.75+q*q*13
            for n in range(-3,4):
                ln=(1-abs(q-.45)*1.1)*3.4
                if abs(n)<=ln and (t+abs(n))%2==0 or n==0:z.p(round(x),round(y+abs(n)*.9),P[min(4,c+(1 if n==0 else 0))] if abs(n)<3 else P[c-1])
    z.e(20,19,4,4,R('b8742c')[0]);z.e(24,20,4,4,R('d89440')[0]);return contorno(z.a(),P[0]//2)
def ficus(P,seed=0,al=False): # 64x64 arbol grande de parque
    a=np.zeros((64,64,4),np.uint8);T=TR if not al else R('181030 281c44 3a2c58 4e3e6c 665680');z=Pz(64,64)
    z.g([(26,40),(38,40),(41,60),(46,63),(18,63),(23,60)],T[2]);z.g([(26,40),(30,40),(28,60),(18,63),(23,60)],T[3]);z.g([(35,40),(38,40),(41,60),(46,63),(37,62)],T[1])
    for x in(30,33):z.l((x,42),(x-1,60),T[1])
    pega(a,z.a(),0,0)
    for(x,y,w,h,s) in((2,16,26,24,1),(36,16,26,24,2),(18,20,28,24,3),(8,3,26,24,4),(28,2,28,24,5),(18,8,28,22,6)):pega(a,contorno(np.pad(bola(P,w,h,seed+s),((1,1),(1,1),(0,0))),P[0]//2),x-1,y-1)
    return contorno(a,P[0]//2)
def arbusto(P,seed=0):
    a=np.zeros((16,16,4),np.uint8);pega(a,bola(P,14,13,seed+3),1,2);return contorno(a,P[0]//2)
def farola(P,al=False):
    z=Pz(16,48);F=R('1c2430 2c3c48 40545e 607880') if not al else R('141028 241c40 3a305c 5c5080');L=R('fff0b0 ffd060 e8963c') if not al else R('b0fff0 58e0d8 3090b8')
    z.r(7,14,2,32,F[2]);z.r(8,14,1,32,F[0]);z.r(5,44,6,3,F[1]);z.r(6,42,4,2,F[2]);z.r(5,13,6,1,F[1]);z.g([(4,12),(11,12),(10,5),(5,5)],L[1]);z.r(6,6,2,5,L[0]);z.r(4,4,8,1,F[1]);z.r(6,2,4,2,F[2]);z.r(7,1,2,1,F[1]);z.r(10,24,4,1,F[2]);return contorno(z.a(),F[0]//2)
