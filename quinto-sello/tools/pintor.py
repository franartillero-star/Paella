"""Base de dibujo de la version 2: rampas con cambio de tono, lienzo, texturas de 128 px. Todo original."""
import numpy as np,colorsys
from PIL import Image,ImageDraw
from scipy import ndimage as nd
def hx(s):return tuple(int(s[i:i+2],16) for i in(0,2,4))
def R(s):return np.array([hx(x) for x in s.split()],np.uint8)
def ramp(base,n=7,k=1.,sat=1.,frio=.72,cal=.13): # n tonos: oscuro violaceo -> claro calido; el de en medio+1 es la base
    r,g,b=[c/255 for c in(hx(base) if isinstance(base,str) else base)];h,l,s=colorsys.rgb_to_hls(r,g,b);o=[];m=n//2+1
    for i in range(n):
        d=(i-m)/(n-1);t=abs(d)*k
        L=l*(1-t*1.35) if d<0 else l+(1-l)*t*1.9;ob=frio if d<0 else cal;dh=((ob-h+.5)%1)-.5;H=(h+dh*min(1,t*(.42 if d<0 else .35)))%1;S=min(1,s*sat*(1+t*.25 if d<0 else 1-t*.2))
        o.append([round(255*c) for c in colorsys.hls_to_rgb(H,max(.02,min(.985,L)),S)])
    return np.array(o,np.uint8)
def mez(a,b,t):return tuple(int(round(a[i]*(1-t)+b[i]*t)) for i in range(3))
class L: # lienzo rgba
    def __init__(s,w,h,c=None):s.a=np.zeros((h,w,4),np.uint8);s.w,s.h=w,h;(s.r(0,0,w,h,c) if c is not None else None)
    def r(s,x,y,w,h,c,al=255):
        x0,y0=max(0,x),max(0,y);x1,y1=min(s.w,x+w),min(s.h,y+h)
        if x1>x0 and y1>y0:s.a[y0:y1,x0:x1]=(int(c[0]),int(c[1]),int(c[2]),al)
    def p(s,x,y,c,al=255):
        if 0<=x<s.w and 0<=y<s.h:s.a[y,x]=(int(c[0]),int(c[1]),int(c[2]),al)
    def m(s,x,y,w,h,k,c=None): # multiplica (sombra) o mezcla con c
        x0,y0=max(0,x),max(0,y);x1,y1=min(s.w,x+w),min(s.h,y+h)
        if x1>x0 and y1>y0:
            q=s.a[y0:y1,x0:x1,:3].astype(float);q=q*k if c is None else q*(1-k)+np.array(c,float)*k;s.a[y0:y1,x0:x1,:3]=np.clip(q,0,255)
    def _d(s,f):
        i=Image.fromarray(s.a);f(ImageDraw.Draw(i));s.a=np.array(i)
    def g(s,P,c):s._d(lambda d:d.polygon([tuple(q) for q in P],fill=(*map(int,c),255)))
    def l(s,P,c,w=1):s._d(lambda d:d.line([tuple(q) for q in P],fill=(*map(int,c),255),width=w))
    def e(s,x,y,rx,ry,c):
        Y,X=np.mgrid[:s.h,:s.w];s.a[((X-x)/max(.1,rx+.01))**2+((Y-y)/max(.1,ry+.01))**2<=1]=(int(c[0]),int(c[1]),int(c[2]),255)
    def b(s,o,x,y): # pega otro lienzo o matriz rgba
        o=o.a if isinstance(o,L) else o;h,w=o.shape[:2];x0,y0=max(0,x),max(0,y);x1,y1=min(s.w,x+w),min(s.h,y+h)
        if x1<=x0 or y1<=y0:return
        q=o[y0-y:y1-y,x0-x:x1-x];m=q[...,3]>0;s.a[y0:y1,x0:x1][m]=q[m]
    def borde(s,c,dentro=False): # contorno de 1 px alrededor de lo pintado
        m=s.a[...,3]>0;k=np.array([[0,1,0],[1,1,1],[0,1,0]],bool)
        q=(nd.binary_dilation(m,k)&~m) if not dentro else(m&~nd.binary_erosion(m,k,border_value=1));s.a[q]=(*map(int,c),255);return s
BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.
def ruido(n,k,seed,oct=1): # ruido periodico 0..1
    r=np.random.default_rng(seed);a=np.zeros((n,n))
    for o in range(oct):a+=nd.gaussian_filter(r.standard_normal((n,n)),k/2**o,mode='wrap')*(k/2**o)*.6**o
    a-=a.mean();a/=a.std()*2.6;return np.clip(a*.5+.5,0,1)
def esc(v,rp,am=.35): # valor 0..1 -> rampa, con un punto de tramado
    n=len(rp);h,w=v.shape;b=np.tile(BAY,(h//4+1,w//4+1))[:h,:w];return rp[np.clip(np.floor(v*(n-1)+.5+(b-.5)*am),0,n-1).astype(int)]
# ---------------------------------------------------------------- texturas de suelo, 128x128 periodicas
def t_hierba(P,seed,flor=None):
    v=ruido(128,14,seed,2)*.42+.27;im=esc(v,P,.0);r=np.random.default_rng(seed+1)
    for _ in range(210): # briznas en grupo
        x,y=r.integers(0,128,2);k=int(np.argmin(np.abs(P.astype(int)-im[y,x]).sum(1)));c=P[min(len(P)-1,k+1)];d=P[max(0,k-1)]
        for dx,dy,q in((0,0,c),(0,-1,c),(2,0,c),(2,-1,c),(1,1,d),(0,1,d),(2,1,d))[:r.integers(3,8)]:im[(y+dy)%128,(x+dx)%128]=q
    for _ in range(22): # trebol
        x,y=r.integers(0,128,2);k=P[4]
        for dx,dy in((0,0),(2,0),(1,-1),(1,1)):im[(y+dy)%128,(x+dx)%128]=k
        im[(y+2)%128,(x+1)%128]=P[1]
    if flor is not None:
        for _ in range(9):
            x,y=r.integers(0,128,2);f=flor[r.integers(len(flor))]
            for a in range(r.integers(2,5)):
                X,Y=(x+r.integers(-6,7))%128,(y+r.integers(-5,6))%128;im[Y,X]=f;im[(Y+1)%128,X]=P[1]
    return im
def t_tierra(P,seed,pied=26):
    v=ruido(128,10,seed,3)*.44+.30;im=esc(v,P,.2);r=np.random.default_rng(seed+1)
    for _ in range(pied):
        x,y=r.integers(0,128,2);w,h=int(r.integers(2,5)),int(r.integers(1,3))
        for b in range(h+1):
            for a in range(w):im[(y+b)%128,(x+a)%128]=P[1] if b==h else P[5 if b==0 else 4]
    for _ in range(90):x,y=r.integers(0,128,2);im[y,x]=P[1+int(r.integers(2))*3]
    return im
def t_arena(P,seed):
    y,x=np.mgrid[:128,:128];w=np.sin((y+3.5*np.sin(x*np.pi/32)+2*np.sin(x*np.pi/16+1))*np.pi/8);v=.52+.10*(w>.55)-.08*(w<-.75)+(ruido(128,16,seed)-.5)*.30;im=esc(v,P,.25);r=np.random.default_rng(seed)
    for _ in range(60):a,b=r.integers(0,128,2);im[b,a]=P[2];im[(b-1)%128,a]=P[5]
    return im
def t_asfalto(P,seed):
    im=esc(ruido(128,18,seed,2)*.24+.40,P,.0);r=np.random.default_rng(seed)
    for _ in range(520):x,y=r.integers(0,128,2);im[y,x]=P[int(r.choice([2,4,4]))]
    for q in range(3): # parches y grietas
        x,y=r.integers(8,100,2);w,h=int(r.integers(10,22)),int(r.integers(7,14));im[y:y+h,x:x+w]=np.where((im[y:y+h,x:x+w]==P[4]).all(2)[...,None],P[3],P[2]);im[y,x:x+w]=P[1];im[y+h-1,x:x+w]=P[1]
    for q in range(3):
        x,y=map(int,r.integers(0,128,2))
        for _ in range(int(r.integers(16,40))):im[y%128,x%128]=P[1];x+=int(r.integers(-1,2));y+=1
    return im
def t_losa(P,seed,al=False): # baldosa hidraulica de acera: cuadro de 8 con cuatro pastillas y relieve
    im=np.zeros((128,128,3),np.uint8);r=np.random.default_rng(seed)
    for j in range(16):
        for i in range(16):
            c=int(r.choice([3,3,3,3,4,2],p=[.3,.25,.2,.1,.1,.05]));x,y=i*8,j*8;im[y:y+8,x:x+8]=P[c];im[y+7,x:x+8]=P[c-1];im[y:y+8,x+7]=P[c-1];im[y,x:x+7]=P[c+1]
            for a,b in((2,2),(5,2),(2,5),(5,5)):im[y+b,x+a]=P[c-1]
    for _ in range(5):x,y=(r.integers(0,16,2)*8);im[y:y+7,x:x+7]=(im[y:y+7,x:x+7]*.93).astype(np.uint8)
    return im
def t_paseo(P,Q,seed): # paseo maritimo: olas de dos colores
    y,x=np.mgrid[:128,:128];w=(y+4*np.sin(x*np.pi/16))%32;a=(w<13);im=np.where(a[...,None],P[4],Q[4]);e=(w<1)|((w>=13)&(w<14));im=np.where(e[...,None],Q[2],im);g=((x+(y//4)*2)%8==0)|(y%4==3);im=np.where(g[...,None]&~e[...,None],np.where(a[...,None],P[3],Q[3]),im);return im.astype(np.uint8)
def t_adoquin(P,seed): # empedrado de la ciudad vieja: hiladas onduladas con piedras redondeadas
    im=np.zeros((128,128,3),np.uint8)+P[1];r=np.random.default_rng(seed);j=0
    for y0 in range(0,128,8):
        x=int(r.integers(0,6));fin=x+128
        while x<fin-3:
            w=int(min(r.integers(7,12),fin-x));w=w if fin-x-w>=5 or fin-x==w else fin-x;c=int(r.choice([2,3,3,3,4,4]))
            for b in range(7):
                for a in range(w-1):
                    if b in(0,6) and a in(0,w-2):continue
                    t=c+(1 if b<=1 and a<w-2 else 0)-(1 if b>=5 or a==w-2 else 0);im[(y0+b)%128,(x+a)%128]=P[max(1,min(len(P)-1,t))]
            x+=w
    for _ in range(26): # verdin entre piedras
        x,y=r.integers(0,128,2);im[(y//8*8+7)%128,x]=(112,132,84) if P[4][0]>P[4][2] else P[2]
    return im
def t_roca(P,seed):
    r=np.random.default_rng(seed);n=26;pt=r.integers(0,128,(n,2));y,x=np.mgrid[:128,:128];d=np.stack([np.hypot((x-a+64)%128-64,((y-b+64)%128-64)*1.35) for a,b in pt]);o=np.sort(d,0);k=d.argmin(0);e=o[1]-o[0];h=r.random(n)
    cx=np.array([(x-pt[i,0]+64)%128-64 for i in range(n)]);cy=np.array([(y-pt[i,1]+64)%128-64 for i in range(n)]);sx=np.take_along_axis(cx,k[None],0)[0];sy=np.take_along_axis(cy,k[None],0)[0]
    v=.50+(h[k]-.5)*.16-(sx+sy*1.4)/60+(ruido(128,5,seed,2)-.5)*.18;v[e<1.6]=.08;v[(e>=1.6)&(e<3)&(sx+sy<0)]+=.16;return esc(v,P,.12)
def t_madera(P,seed,alto=8):
    im=np.zeros((128,128,3),np.uint8);r=np.random.default_rng(seed)
    for j in range(128//alto):
        c=int(r.choice([3,3,4,2]));off=int(r.integers(0,64))
        for b in range(alto):im[j*alto+b,:]=P[c+(1 if b==0 else -2 if b==alto-1 else 0)]
        for q in(off,off+64):im[j*alto:(j+1)*alto-1,q%128]=P[max(0,c-2)];im[j*alto+2,(q+2)%128]=P[1];im[j*alto+alto-3,(q+2)%128]=P[1]
        for _ in range(9):x=int(r.integers(0,128));y=j*alto+int(r.integers(1,alto-1));l=int(r.integers(4,16));im[y,np.arange(x,x+l)%128]=P[c-1]
    return im
def otra(im,seed=0): # paleta de la otra dimension: violeta profundo con luz turquesa
    a=im[...,:3].astype(float);l=(a@np.array([.3,.59,.11]))/255;K=np.array([[14,8,34],[38,22,74],[70,44,118],[106,76,158],[146,124,196],[196,186,228],[240,240,252]],float);t=np.clip(l*1.02,0,1)*6;i=np.minimum(t.astype(int),5);f=(t-i)[...,None];b=K[i]*(1-f)+K[i+1]*f
    mx,mn=a.max(-1),a.min(-1);c=mx-mn;s=(c/np.maximum(mx,1))[...,None];d=np.maximum(c,1);h=np.where(mx==a[...,0],((a[...,1]-a[...,2])/d)%6,np.where(mx==a[...,1],(a[...,2]-a[...,0])/d+2,(a[...,0]-a[...,1])/d+4))/6
    # los calidos se van a magenta, los verdes y azules a turquesa; el resto queda en violeta
    ca=((h<.13)|(h>.86))[...,None];am=((h>=.13)&(h<.22))[...,None];lz=l[...,None];ac=np.where(ca,np.array([1.18,.34,.86]),np.where(am,np.array([1.10,.62,.98]),np.array([.26,1.02,1.06])));ac=ac*(38+230*lz);k=np.clip((s-.30)*1.5,0,.72);o=b*(1-k)+ac*k;q=im.copy();q[...,:3]=np.clip(o,0,255);return q
def ver(a,n,k=3,f=(90,110,90)):
    a=np.asarray(a);a=np.dstack([a,np.full(a.shape[:2],255,np.uint8)]) if a.shape[2]==3 else a;i=Image.fromarray(a);o=Image.new('RGBA',i.size,(*f,255));o.alpha_composite(i);o.convert('RGB').resize((i.width*k,i.height*k),0).save(n)
