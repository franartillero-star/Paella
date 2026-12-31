"""Las texturas de la pelicula, pintadas punto a punto: Sevilla, carteles, planos, pantallas, suelos."""
import numpy as np,glob,os
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
A=os.path.dirname(os.path.abspath(__file__));S,C,PI=np.sin,np.cos,np.pi;rg=np.random.default_rng
FNT=(glob.glob(A+'/../../quinto-sello/game/**/*.ttf',recursive=True)+[''])[0];FN2=(glob.glob('/usr/share/fonts/**/DejaVuSansMono-Bold.ttf',recursive=True)+[FNT])[0]
def tx(d,s,x,y,px,c,cen=1,f=None,som=None):
    f=ImageFont.truetype(f or FNT,px);b=d.textbbox((0,0),s,font=f);x=x-(b[2]+b[0])/2 if cen else x
    if som:d.text((x+1,y+1),s,font=f,fill=som)
    d.text((x,y),s,font=f,fill=c);return b[2]-b[0]
ar=lambda im:np.asarray(im.convert('RGB')).astype(float)/255
# ------------------------------------------------------------------ Sevilla
W_,H_=760,360
def _casa(d,x,y,w,h,c,r,te,noche):
    c=np.array(c);d.rectangle((x,y,x+w,H_),fill=tuple(int(v) for v in c));d.rectangle((x,y,x+max(1,w//6),H_),fill=tuple(int(v) for v in np.minimum(255,c*1.10)));d.rectangle((x+w-max(1,w//5),y,x+w,H_),fill=tuple(int(v*.80) for v in c))
    if te:d.polygon([(x-2,y),(x+w//2,y-max(3,w//6)),(x+w+2,y)],fill=(150,76,58));d.line((x-2,y,x+w+2,y),fill=(104,48,48))
    else:d.rectangle((x-1,y-2,x+w+1,y),fill=tuple(int(v*.72) for v in c))
    for i in range(x+4,x+w-4,8):
        for j in range(y+6,min(H_,y+h),11):
            on=r.random()<(.55 if noche else .30);d.rectangle((i,j,i+3,j+5),fill=(255,206,110) if on else (58,52,82));d.line((i-1,j+6,i+4,j+6),fill=tuple(int(v*.6) for v in c))
def giralda(d,x,b,k=1.):
    L=(238,190,128);M=(208,152,100);O=(158,104,82);D_=(110,66,66);q=lambda a:int(round(a*k));w=q(30);y=b-q(176)
    d.rectangle((x-w//2,y,x+w//2,b),fill=M);d.rectangle((x-w//2,y,x-w//2+q(5),b),fill=L);d.rectangle((x+w//2-q(7),y,x+w//2,b),fill=O)
    for j in range(5): # panos de sebka y balcones
        yy=y+q(10)+j*q(32)
        for s_ in(-1,1):d.rectangle((x+s_*q(8)-q(3),yy,x+s_*q(8)+q(3),yy+q(24)),fill=O);[d.point((x+s_*q(8)+((i*2+j2)%(2*q(3)))-q(3),yy+j2*2),fill=L) for i in range(3) for j2 in range(q(12))]
        d.rectangle((x-q(2),yy+q(2),x+q(2),yy+q(12)),fill=D_);d.rectangle((x-q(2),yy+q(15),x+q(2),yy+q(24)),fill=D_);d.line((x-q(4),yy+q(25),x+q(4),yy+q(25)),fill=L)
    d.rectangle((x-w//2-q(2),y-q(3),x+w//2+q(2),y),fill=L);y2=y-q(22);d.rectangle((x-q(13),y2,x+q(13),y-q(3)),fill=M);d.rectangle((x+q(8),y2,x+q(13),y-q(3)),fill=O)
    for i in(-9,-3,3,9):d.rectangle((x+q(i)-q(1.6),y2+q(5),x+q(i)+q(1.6),y-q(4)),fill=(70,40,60));d.point((x+q(i),y2+q(9)),fill=(255,220,130))
    d.rectangle((x-q(15),y2-q(3),x+q(15),y2),fill=L);[d.line((x+q(i),y2-q(8),x+q(i),y2-q(3)),fill=M) for i in(-14,-7,7,14)]
    y3=y2-q(17);d.rectangle((x-q(8),y3,x+q(8),y2-q(3)),fill=M);[d.rectangle((x+q(i)-1,y3+q(4),x+q(i)+1,y2-q(4)),fill=(70,40,60)) for i in(-4,1,5)];d.rectangle((x-q(9),y3-q(2),x+q(9),y3),fill=L)
    y4=y3-q(12);d.rectangle((x-q(5),y4,x+q(5),y3-q(2)),fill=M);d.rectangle((x-q(6),y4-q(1),x+q(6),y4),fill=L);d.ellipse((x-q(4),y4-q(8),x+q(4),y4+1),fill=(196,128,84));d.line((x,y4-q(22),x,y4-q(7)),fill=(90,60,60),width=max(1,q(1.5)));d.polygon([(x,y4-q(22)),(x+q(5),y4-q(17)),(x,y4-q(13))],fill=(120,84,70));d.ellipse((x-q(1.5),y4-q(25),x+q(1.5),y4-q(21)),fill=(150,110,84))
def torre_oro(d,x,b,k=1.):
    q=lambda a:int(round(a*k));L=(246,206,142);M=(222,168,108);O=(168,114,84)
    for r,y0,y1 in((22,0,58),(12,58,84),(6,84,96)):
        d.rectangle((x-q(r),b-q(y1),x+q(r),b-q(y0)),fill=M);d.rectangle((x-q(r),b-q(y1),x-q(r*.4),b-q(y0)),fill=L);d.rectangle((x+q(r*.45),b-q(y1),x+q(r),b-q(y0)),fill=O);[d.rectangle((x+q(i),b-q(y1)-q(3),x+q(i)+q(2),b-q(y1)),fill=L if i<0 else M) for i in range(-r,r,5)]
        for i in range(-r+4,r-2,7):d.rectangle((x+q(i),b-q(y1)+q(8),x+q(i)+q(2),b-q(y1)+q(15)),fill=(80,46,60))
    d.ellipse((x-q(6),b-q(104),x+q(6),b-q(92)),fill=(240,196,92));d.line((x,b-q(112),x,b-q(103)),fill=(240,196,92))
def sevilla(noche):
    r=rg(5);Y,X=np.mgrid[:H_,:W_].astype(float);g=np.clip(Y/235,0,1)
    P=[(0,(12,14,44)),(.45,(30,26,78)),(.8,(74,42,104)),(1,(132,66,112))] if noche else [(0,(52,66,140)),(.35,(150,96,160)),(.62,(244,142,112)),(.84,(255,196,112)),(1,(255,226,150))]
    q=np.stack([np.interp(np.floor(g*26)/26+.018*((X+Y)%2),[a for a,_ in P],[c[k] for _,c in P]) for k in range(3)],-1)/255
    n=nd.gaussian_filter(r.random((H_,W_)),(4,26),mode='wrap');n+=nd.gaussian_filter(r.random((H_,W_)),(2,11),mode='wrap')*.3;n=(n-n.min())/(n.max()-n.min());w=np.clip((n-.60)*5,0,1)*(Y<215);w=np.floor(w*4)/4
    cl=np.array((.44,.28,.52) if noche else (1.,.74,.58));q=q*(1-w[...,None]*.42)+cl*w[...,None]*.42
    if noche:
        for _ in range(230):x,y=r.integers(0,W_),int(r.random()**1.4*190);q[y,x]=np.array((.9,.92,1.))*r.uniform(.45,1.)
        m=np.hypot(X-636,Y-58);q[m<17]=(1.,.96,.82);q[np.hypot(X-628,Y-53)<15]=q[40,600];q+=np.exp(-(m/46)**2)[...,None]*np.array((.20,.18,.26))
    else:m=np.hypot(X-250,Y-226);q+=np.exp(-(m/90)**2)[...,None]*np.array((.42,.26,.05));q[(m<24)&(Y<236)]=(1.,.95,.70)
    im=Image.new('RGBA',(W_,H_),(0,0,0,0));d=ImageDraw.Draw(im);b=268
    for i in range(0,W_,9):h=int(10+9*S(i*.031)+6*S(i*.083));d.rectangle((i,226-h,i+9,b),fill=(116,84,118) if not noche else (92,72,116)) # loma del Aljarafe
    cs=[(236,216,196),(246,232,212),(228,184,130),(240,200,150),(222,206,206),(210,150,116)]
    x=-6
    while x<W_:w=int(r.integers(16,34));h=int(r.integers(26,58));_casa(d,x,b-h,w,h,np.array(cs[r.integers(6)])*.86,r,r.random()<.6,noche);x+=w-1
    # catedral y Giralda
    cx=470;d.rectangle((cx-86,b-74,cx+72,b),fill=(196,148,112));d.rectangle((cx-86,b-74,cx+72,b-70),fill=(236,196,146));d.rectangle((cx-34,b-94,cx+34,b-70),fill=(206,158,118));d.ellipse((cx-17,b-112,cx+17,b-82),fill=(172,112,92));d.ellipse((cx-13,b-112,cx+3,b-88),fill=(206,142,108));d.rectangle((cx-2,b-120,cx+2,b-108),fill=(220,170,126))
    for i in range(-84,74,12):d.polygon([(cx+i-3,b-74),(cx+i,b-90),(cx+i+3,b-74)],fill=(226,180,130));d.rectangle((cx+i+3,b-60,cx+i+7,b-40),fill=(96,58,76));d.arc((cx+i+1,b-66,cx+i+9,b-54),180,360,fill=(240,200,150))
    [d.line((cx+i,b-70,cx+i+14,b-50),fill=(166,116,96)) for i in range(-80,64,24)]
    giralda(d,cx+104,b,.92)
    x=-6
    while x<W_:
        w=int(r.integers(22,46));h=int(r.integers(14,40));
        if not 196<x<262:_casa(d,x,b+4-h,w,h+10,np.array(cs[r.integers(6)]),r,r.random()<.45,noche)
        x+=w-1
    torre_oro(d,226,b+6,.98)
    for i in range(0,W_,17): # palmeras y naranjos del paseo
        y=b+4
        if i%51==0:d.line((i,y,i+1,y-26),fill=(104,66,60),width=2);[d.line((i+1,y-26,i+1+int(12*C(a)),y-26+int(7*S(a))-2),fill=(46,98,72),width=2) for a in np.linspace(-.5,PI+.5,9)]
        else:d.ellipse((i-6,y-13,i+7,y),fill=(38,92,64));d.ellipse((i-5,y-13,i+2,y-6),fill=(66,128,76));[d.point((i+int(r.integers(-4,5)),y-int(r.integers(3,11))),fill=(255,150,50)) for _ in range(3)]
    d.rectangle((0,b+4,W_,b+11),fill=(196,156,122));d.rectangle((0,b+4,W_,b+5),fill=(240,206,160));d.rectangle((0,b+11,W_,b+16),fill=(124,84,88))
    for i in range(12,W_,46):d.line((i,b+4,i,b-10),fill=(60,44,66));d.rectangle((i-2,b-14,i+2,b-9),fill=(255,224,140))
    # rio
    a=np.asarray(im).astype(float)/255;y0=b+16;ag=np.array((.12,.13,.32) if noche else (.62,.42,.50));m=H_-y0;re=a[y0-m:y0][::-1].copy();sk=q[y0-m:y0][::-1]
    for j in range(m):k=int(round(2.2*S(j*1.1)+1.2*S(j*2.7)));re[j]=np.roll(re[j],k,0);v=re[j,:,3:]*.62;a[y0+j,:,:3]=(sk[j]*(1-v)+re[j,:,:3]*v)*.62+ag*.38;a[y0+j,:,3]=1
    for _ in range(150):x,y=int(r.integers(0,W_-16)),int(r.integers(y0+2,H_));a[y,x:x+int(r.integers(4,14)),:3]*=1.28
    # puente de Triana
    im2=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8));d=ImageDraw.Draw(im2);yb=y0+16
    d.rectangle((0,yb-9,152,yb-4),fill=(84,96,112));d.rectangle((0,yb-10,152,yb-9),fill=(186,196,200))
    for i in range(3):
        cx=22+i*48;d.arc((cx-24,yb-6,cx+24,yb+34),180,360,fill=(96,110,124),width=3)
        for s_,rr in((-17,5),(-8,3),(8,3),(17,5)):d.ellipse((cx+s_-rr,yb-3,cx+s_+rr,yb-3+2*rr),outline=(118,132,142))
        d.rectangle((cx+21,yb-4,cx+27,yb+34),fill=(190,150,116));d.rectangle((cx+21,yb-4,cx+23,yb+34),fill=(226,190,146))
    a=np.asarray(im2).astype(float)/255;c=a[...,:3]
    if noche:l=c@np.array([.3,.5,.2]);v=(c[...,0]>.92)&(c[...,1]>.70)&(c[...,2]<.70);k=(c*.72+l[...,None]*.28)*np.array((.42,.42,.76));gi=(X>560)&(X<592)&(Y<b)|(abs(X-226)<24)&(Y<b)&(Y>150)|(X>384)&(X<544)&(Y<b)&(Y>140);k[gi]=(c*np.array((.88,.66,.52)))[gi];k[v]=np.array((1.,.80,.42));c=k
    else:c=c*np.array((1.,.86,.88))
    return np.clip(q,0,1),np.concatenate([c,a[...,3:]],-1)
# ------------------------------------------------------------------ carteles
def cartel(w=300,h=104):
    im=Image.new('RGB',(w,h),(30,58,46));d=ImageDraw.Draw(im);d.rectangle((0,0,w-1,h-1),outline=(222,182,96),width=2);d.rectangle((4,4,w-5,h-5),outline=(146,112,60))
    tx(d,'EJÉRCITO DE TIERRA',w/2,9,19,(250,228,168),som=(10,24,20));d.line((70,38,w-70,38),fill=(222,182,96));tx(d,'SUIGE 2 — SEVILLA',w/2,42,19,(255,248,226),som=(10,24,20));tx(d,'NEGOCIADO DE INFRAESTRUCTURA',w/2,71,15,(250,228,168),som=(10,24,20));return ar(im)
def rotulo(w=300,h=26):
    im=Image.new('RGB',(w,h),(30,58,46));d=ImageDraw.Draw(im);d.rectangle((0,0,w-1,h-1),outline=(222,182,96));tx(d,'NEGOCIADO DE INFRAESTRUCTURA',w/2,3,16,(255,244,214),som=(10,24,20));return ar(im)
def placa(s1,s2,w=84,h=30):
    im=Image.new('RGB',(w,h),(238,232,218));d=ImageDraw.Draw(im);d.rectangle((0,0,w-1,h-1),outline=(120,104,92));tx(d,s1,w/2,2,10,(40,62,54));tx(d,s2,w/2,16,7,(120,84,64));return ar(im)
def plano(w=190,h=120,s=1):
    im=Image.new('RGB',(w,h),(24,72,136));d=ImageDraw.Draw(im);r=rg(s);c=(196,224,248);[d.line((i,0,i,h),fill=(34,86,152)) for i in range(0,w,10)];[d.line((0,i,w,i),fill=(34,86,152)) for i in range(0,h,10)]
    d.rectangle((4,4,w-5,h-5),outline=c);X=[16,60,96,134,w-20];Y=[16,48,78,h-26];d.rectangle((X[0],Y[0],X[-1],Y[-1]),outline=c,width=3);[d.line((x,Y[0],x,Y[r.integers(1,4)]),fill=c,width=2) for x in X[1:-1]];d.line((X[0],Y[1],X[2],Y[1]),fill=c,width=2);d.line((X[2],Y[2],X[-1],Y[2]),fill=c,width=2)
    for x,y in((X[0]+14,Y[1]),(X[2]+16,Y[2]),(X[3],Y[0]+14)):d.pieslice((x,y-9,x+18,y+9),0,90,outline=(250,236,170))
    for i in range(4):d.rectangle((X[-1]-24+i*5,Y[0]+4,X[-1]-20+i*5,Y[0]+20),outline=c)
    d.line((X[0],h-16,X[-1],h-16),fill=(250,236,170));[d.line((x,h-19,x,h-13),fill=(250,236,170)) for x in X];d.rectangle((w-62,h-13,w-7,h-7),fill=c);return ar(im)
def mapa(w=130,h=96): # mapa inventado, sin datos reales
    r=rg(8);n=nd.gaussian_filter(r.random((h,w)),9,mode='wrap');n=(n-n.min())/(n.max()-n.min());a=np.zeros((h,w,3));a[:]=(224,214,172)
    for k,c in((.42,(206,208,150)),(.55,(182,198,134)),(.68,(204,176,124)),(.80,(180,142,104))):a[n>k]=c
    im=Image.fromarray(a.astype(np.uint8));d=ImageDraw.Draw(im);d.line([(0,64),(24,58),(50,66),(80,48),(104,52),(w,36)],fill=(86,142,190),width=4);d.line([(18,0),(30,40),(66,58),(92,96)],fill=(200,84,64),width=2);[(d.ellipse((x-3,y-3,x+3,y+3),fill=(210,48,56)),d.point((x-1,y-1),fill=(255,220,220))) for x,y in((30,38),(66,56),(98,28),(48,78),(110,72))];d.rectangle((0,0,w-1,h-1),outline=(120,96,80),width=2);return ar(im)
def corcho(w=150,h=96):
    r=rg(3);a=(np.array((190,136,88))[None,None]*(.86+.22*r.random((h,w,1))));im=Image.fromarray(a.astype(np.uint8));d=ImageDraw.Draw(im)
    for i,(x,y,ww,hh,c) in enumerate(((8,8,30,38,(250,246,232)),(44,6,24,24,(255,226,104)),(74,10,34,26,(168,218,240)),(114,6,28,36,(250,246,232)),(44,36,26,30,(250,170,170)),(76,42,32,40,(250,246,232)),(10,52,28,24,(170,230,160)),(114,48,28,26,(255,226,104)))):
        d.rectangle((x+2,y+2,x+ww+2,y+hh+2),fill=(120,80,56));d.rectangle((x,y,x+ww,y+hh),fill=c);[d.line((x+4,j,x+ww-4-(j*7)%9,j),fill=tuple(int(v*.62) for v in c)) for j in range(y+8,y+hh-3,4)];d.ellipse((x+ww//2-2,y+1,x+ww//2+2,y+5),fill=((214,48,56),(48,96,200),(40,150,80))[i%3])
    return ar(im)
def oficio(w=150,h=200): # el oficio del reves
    im=Image.new('RGB',(w,h),(252,248,236));d=ImageDraw.Draw(im);tx(d,'OFICIO',w/2,5,15,(40,40,58));d.line((10,26,w-10,26),fill=(90,90,110))
    tx(d,'ASUNTO:',10,31,11,(180,40,44),0);r=rg(4);[d.line((10,46+j*5,w-10-int(r.integers(0,30)),46+j*5),fill=(96,94,108)) for j in range(17)];tx(d,'CUERPO:',10,136,11,(180,40,44),0);tx(d,'SOLICITUD.',10,152,11,(40,40,58),0);d.ellipse((92,150,140,190),outline=(200,60,60),width=3);tx(d,'¿?',116,157,18,(200,60,60));return ar(im)
def panta(k,t=0.,w=160,h=100):
    im=Image.new('RGB',(w,h),(16,20,36));d=ImageDraw.Draw(im)
    if k=='ia':
        cs=[(120,220,255),(255,190,110),(170,240,150),(240,150,220),(200,204,230)];r=rg(7);o=int(t*9);d.rectangle((0,0,w,11),fill=(44,56,92));tx(d,'OPTIMIZADOR-IA',4,1,8,(220,240,255),0)
        for j in range(12):
            g=rg((j+o)//1+40);x=6+int(g.integers(0,3))*6
            while x<94:l=int(g.integers(5,22));d.rectangle((x,16+j*6,min(94,x+l),18+j*6),fill=cs[g.integers(5)]);x+=l+4
        d.rectangle((102,16,w-6,60),outline=(90,130,190));c=(131,38);[d.line((c[0],c[1],c[0]+int(19*C(a+t)),c[1]+int(15*S(a+t))),fill=(70,120,190)) for a in np.linspace(0,2*PI,8)[:-1]];[d.ellipse((c[0]+int(19*C(a+t))-3,c[1]+int(15*S(a+t))-3,c[0]+int(19*C(a+t))+3,c[1]+int(15*S(a+t))+3),fill=(120,220,255)) for a in np.linspace(0,2*PI,8)[:-1]];d.ellipse((c[0]-5,c[1]-5,c[0]+5,c[1]+5),fill=(255,220,120))
        d.rectangle((102,68,w-6,78),outline=(170,240,150));d.rectangle((103,69,103+int(50*.99),77),fill=(90,200,110));tx(d,'99 %',129,80,11,(170,240,150));d.rectangle((0,92,w,h),fill=(30,38,64))
    elif k=='doc':
        im.paste((236,240,246),(0,0,w,h));d.rectangle((0,0,w,12),fill=(56,104,176));d.rectangle((34,18,126,h),fill=(255,255,255),outline=(180,186,200));tx(d,'ASUNTO',80,22,10,(180,40,44));[d.line((42,38+i*5,116-(i*13)%22,38+i*5),fill=(120,124,140)) for i in range(12)]
    else:
        im.paste((240,244,240),(0,0,w,h));d.rectangle((0,0,w,12),fill=(52,136,96));r=rg(3)
        for j in range(12):
            for i in range(6):c=(255,255,255) if (i+j)%2 else (226,238,230);c=(255,214,120) if r.random()<.10 else c;d.rectangle((4+i*26,16+j*7,28+i*26,21+j*7),fill=c);d.line((7+i*26,18+j*7,7+i*26+int(r.integers(6,17)),18+j*7),fill=(110,130,130))
    return ar(im)
def terrazo(n=64):
    r=rg(2);a=np.zeros((n,n,3));a[:]=(190,176,160);Y,X=np.mgrid[:n,:n]
    for _ in range(330):x,y=r.integers(0,n,2);s=r.uniform(.6,1.9);m=((X-x+n//2)%n-n//2)**2+((Y-y+n//2)%n-n//2)**2<s*s;a[m]=[(150,112,96),(222,212,198),(116,96,96),(204,166,128),(168,156,150)][r.integers(5)]
    a[0]=a[:,0]=(146,130,120);a[1,1:]=a[1:,1]=(214,202,188);return a/255
def muro(n=96,c=(232,216,186)):
    g=rg(3);k=nd.gaussian_filter(g.random((n,n)),5,mode='wrap');k=(k-k.min())/(k.max()-k.min());return np.array(c)[None,None]*(.95+.08*np.floor(k*4)/4)[...,None]/255
def ladrillo(n=64):
    a=np.zeros((n,n,3));a[:]=(228,196,160);r=rg(6)
    for j in range(8):
        for i in range(5):x=i*16-(j%2)*8;c=np.array((186,104,74))*r.uniform(.86,1.1);x0,x1=max(0,x+1),min(n,x+16);a[j*8+1:j*8+8,x0:x1]=c;a[j*8+1,x0:x1]=c*1.12
    return np.clip(a/255,0,1)
def meta(w=120,h=30):
    a=np.ones((h,w,3));Y,X=np.mgrid[:h,:w];m=((X//6+Y//6)%2==0)&((Y<6)|(Y>=h-6));a[m]=.08;im=Image.fromarray((a*255).astype(np.uint8));tx(ImageDraw.Draw(im),'META',w/2,5,17,(210,40,48));return ar(im)
def cuadro27(w=170,h=60):
    im=Image.new('RGB',(w,h),(120,26,44));d=ImageDraw.Draw(im);d.rectangle((2,2,w-3,h-3),outline=(250,210,110),width=2);tx(d,'¡FELIZ 2027!',w/2,12,25,(255,238,184),som=(60,10,24));return ar(im)
if __name__=='__main__':
    O='/tmp/claude-0/s/191856514490/scratchpad/';f=[]
    for n in(0,1):a,b=sevilla(n);f.append(a*(1-b[...,3:])+b[...,:3]*b[...,3:])
    L=[cartel(),plano(),mapa(),corcho(),oficio(),panta('ia'),panta('doc'),panta('tab'),cuadro27(),ladrillo()];h=max(x.shape[0] for x in L);c=np.zeros((h,2*W_,3));x=0
    for l in L:
        if x+l.shape[1]<=2*W_:c[:l.shape[0],x:x+l.shape[1]]=l;x+=l.shape[1]+6
    Image.fromarray((np.clip(np.vstack([np.hstack(f),c]),0,1)*255).astype(np.uint8)).save(O+'pint.png')
