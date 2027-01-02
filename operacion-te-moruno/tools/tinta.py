"""Motor de dibujo de escenarios: trazo de tinta irregular, color plano, sombra dura, luces y neones."""
import skia,numpy as np,cv2,math,random,os
FD='/opt/w/fonts/';FN=dict(b='Bangers-Regular.ttf',l='Lobster-Regular.ttf',o='Oswald.ttf');TF={k:skia.Typeface.MakeFromFile(FD+v) for k,v in FN.items()}
INK=(.045,.025,.065)
def hx(c): return tuple(int(c[i:i+2],16)/255 for i in(0,2,4)) if isinstance(c,str) else tuple(c)
def mix(a,b,t): a,b=hx(a),hx(b);return tuple(x*(1-t)+y*t for x,y in zip(a,b))
def dk(c,k): return tuple(min(1,x*k) for x in hx(c))
def pc(c,a=1.): c=hx(c);return skia.Color4f(c[0],c[1],c[2],a)
class Lienzo:
    def __init__(s,w,h=1080,seed=1):
        s.w,s.h=w,h;s.r=random.Random(seed);s.B=skia.Surface.MakeRasterN32Premul(w,h);s.Em=skia.Surface.MakeRasterN32Premul(w,h);s.Sh=skia.Surface.MakeRasterN32Premul(w,h);s.b,s.e,s.s=s.B.getCanvas(),s.Em.getCanvas(),s.Sh.getCanvas();s.s.clear(skia.Color4f(1,1,1,1));s.L=np.zeros((h//4+1,w//4+1,3),np.float32);s.lamps=[]
    # ---------------- trazos
    def rough(s,P,amp=1.3,step=46,close=True):
        o=[];n=len(P)
        for i in range(n if close else n-1):
            (x0,y0),(x1,y1)=P[i],P[(i+1)%n];d=math.hypot(x1-x0,y1-y0);k=max(1,int(d/step));nx,ny=(-(y1-y0)/d,(x1-x0)/d) if d>0 else(0,0)
            for j in range(k): t=j/k;a=s.r.uniform(-amp,amp) if j else s.r.uniform(-amp,amp)*.5;o.append((x0+(x1-x0)*t+nx*a,y0+(y1-y0)*t+ny*a))
        if not close:o.append(P[-1])
        return o
    def path(s,P,close=True):
        p=skia.Path();p.moveTo(*P[0]);[p.lineTo(*q) for q in P[1:]]
        if close:p.close()
        return p
    def paint(s,c,a=1.,w=0,blur=0,mode=None,cap=True):
        k=dict(Color4f=pc(c,a),AntiAlias=True)
        if w:k.update(Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap if cap else skia.Paint.kButt_Cap,StrokeJoin=skia.Paint.kRound_Join)
        p=skia.Paint(**k)
        if blur:p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
        if mode:p.setBlendMode(mode)
        return p
    def poly(s,P,c=None,ink=3.4,amp=1.2,a=1.,c2=None,em=0,close=True):
        """poligono relleno con contorno; c2 = degradado vertical; em = emisivo"""
        Q=s.rough(P,amp,close=close) if amp else P;p=s.path(Q,close)
        if c is not None:
            q=s.paint(c,a)
            if c2 is not None: ys=[y for _,y in P];q.setShader(skia.GradientShader.MakeLinear([skia.Point(0,min(ys)),skia.Point(0,max(ys))],[pc(c,a).toColor(),pc(c2,a).toColor()]))
            s.b.drawPath(p,q)
            if em: q2=s.paint(dk(c,em));s.e.drawPath(p,q2)
            else: s.e.drawPath(p,s.paint((0,0,0),a,mode=skia.BlendMode.kDstOut))
        if ink:
            s.b.drawPath(p,s.paint(INK,1.,ink))
            if amp and ink>2.6: s.b.drawPath(s.path(s.rough(P,amp*.8,70,close),close),s.paint(INK,.75,ink*.45))
            if em:s.e.drawPath(p,s.paint(INK,1.,ink))
            else:s.e.drawPath(p,s.paint((0,0,0),1.,ink,mode=skia.BlendMode.kDstOut))
        return s
    def solid(s,P): s.e.drawPath(s.path(P),s.paint((0,0,0),1.,mode=skia.BlendMode.kDstOut)) # tapa emisivos de detras
    def rect(s,x,y,w,h,c=None,ink=3.2,amp=1.2,**k): return s.poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],c,ink,amp,**k)
    def line(s,P,w=2.4,c=INK,a=1.,amp=1.,em=0):
        p=s.path(s.rough(P,amp,close=False) if amp else P,False);s.b.drawPath(p,s.paint(c,a,w))
        if em:s.e.drawPath(p,s.paint(dk(c,em),a,w))
        else:s.e.drawPath(p,s.paint((0,0,0),a,w,mode=skia.BlendMode.kDstOut))
    def oval(s,x,y,rx,ry,c=None,ink=3.,a=1.,em=0,n=28): return s.poly([(x+rx*math.cos(t*2*math.pi/n),y+ry*math.sin(t*2*math.pi/n)) for t in range(n)],c,ink,.5,a,em=em)
    def shade(s,P,a=.42,c=(.10,.05,.18),blur=0): s.b.drawPath(s.path(P),s.paint(c,a,blur=blur))
    def hatch(s,x,y,w,h,step=11,ang=.9,a=.55,lw=2.):
        s.b.save();s.b.clipRect(skia.Rect.MakeXYWH(x,y,w,h));d=h*ang
        for i in range(int((w+d)/step)):
            q=x-d+i*step+s.r.uniform(-2,2);k=s.r.uniform(.55,1.);s.b.drawLine(q,y+h,q+d*k,y+h-h*k,s.paint(INK,a,lw*s.r.uniform(.6,1.2)))
        s.b.restore()
    def text(s,t,x,y,size,f='b',c='ffffff',ink=0,em=0,align=0,sx=1.,rot=0,inkc=INK,a=1.):
        F=skia.Font(TF[f],size);F.setScaleX(sx);F.setEdging(skia.Font.Edging.kAntiAlias);w=F.measureText(t);X=x-w*(.5 if align==0 else 0 if align<0 else 1)
        for cv,on in((s.b,1),(s.e,em)):
            if not on:continue
            cv.save();cv.rotate(rot,x,y)
            if ink:cv.drawString(t,X,y,F,s.paint(inkc if cv is s.b else INK,1.,ink))
            cv.drawString(t,X,y,F,s.paint(c if cv is s.b else dk(c,em),a));cv.restore()
        return w
    def neon(s,t,x,y,size,c,f='l',rot=0,k=1.):
        F=skia.Font(TF[f],size);w=F.measureText(t);X=x-w/2
        for cv in(s.b,s.e):
            cv.save();cv.rotate(rot,x,y);cv.drawString(t,X,y,F,s.paint(c,.42,size*.12,blur=size*.13));cv.drawString(t,X,y,F,s.paint(c,1.,size*.055));cv.drawString(t,X,y,F,s.paint(mix(c,'ffffff',.72),1.));cv.restore()
        s.light(x,y-size*.3,w*.75+size*1.4,c,.75*k);return w
    def tube(s,P,c,w=6,k=.5,close=False):
        p=s.path(P,close)
        for cv in(s.b,s.e): cv.drawPath(p,s.paint(c,.5,w*2.2,blur=w));cv.drawPath(p,s.paint(c,1.,w));cv.drawPath(p,s.paint(mix(c,'ffffff',.8),1.,w*.4))
        s.light(sum(q[0] for q in P)/len(P),sum(q[1] for q in P)/len(P),160,c,k)
    # ---------------- luz
    def light(s,x,y,r,c,k=1.,sy=1.):
        c=np.array(hx(c),np.float32);x/=4;y/=4;r/=4;x0,x1=int(max(x-r,0)),int(min(x+r+1,s.L.shape[1]));y0,y1=int(max(y-r*sy,0)),int(min(y+r*sy+1,s.L.shape[0]))
        if x0>=x1 or y0>=y1:return
        yy,xx=np.mgrid[y0:y1,x0:x1];d=np.clip(1-np.hypot(xx-x,(yy-y)/sy)/r,0,1);q=np.floor(d*7)/7*.45+d*.55;s.L[y0:y1,x0:x1]+=(q**1.5*k)[...,None]*c
    def cone(s,x,y,w0,x1,y1,w1,c,k=.5): # haz de farola con borde de comic
        m=np.zeros(s.L.shape[:2],np.float32);cv2.fillPoly(m,[np.array([[x-w0,y],[x+w0,y],[x1+w1,y1],[x1-w1,y1]],np.float32).reshape(-1,1,2).__truediv__(4).astype(np.int32)],1.);m=cv2.GaussianBlur(m,(0,0),3);g=np.clip(1-(np.arange(s.L.shape[0])*4-y)/max(y1-y,1)*.75,0,1);s.L+=(m*g[:,None]*k)[...,None]*np.array(hx(c),np.float32)
    def cast(s,P,a=1.): s.s.drawPath(s.path(P),s.paint((0,0,0),a))   # sombra arrojada del sol
    def arr(s,S): return S.toarray(colorType=skia.kRGBA_8888_ColorType)
    def finish(s,amb='8088b0',amb2=None,sun='ffe0a8',sk=.6,bloom=.55,grain=.085,sat=1.08,opaque=False,fy=None,emk=1.05):
        """compone: base x (ambiente + sol*mascara + lamparas) + emisivo + resplandor"""
        B=s.arr(s.B).astype(np.float32)/255;al=B[...,3:];rgb=B[...,:3]/np.maximum(al,1e-3) if not opaque else B[...,:3];E=s.arr(s.Em).astype(np.float32)/255;S=cv2.GaussianBlur(s.arr(s.Sh)[...,0].astype(np.float32)/255,(0,0),1.2)[...,None];h,w=s.h,s.w
        t=np.linspace(0,1,h,dtype=np.float32)[:,None,None];A=np.array(hx(amb),np.float32)*(1-t)+np.array(hx(amb2 or amb),np.float32)*t;L=cv2.resize(s.L,(s.L.shape[1]*4,s.L.shape[0]*4),interpolation=cv2.INTER_LINEAR)[:h,:w]
        rng=np.random.default_rng(3);n=sum(cv2.resize(rng.normal(size=(h//q+2,w//q+2)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*k for q,k in((90,.5),(26,.4),(6,.28)))[...,None]
        c=rgb*(1+grain*n)*(A+np.array(hx(sun),np.float32)*sk*S+L);ea=E[...,3:];c*=1 if fy is None else np.where(np.arange(h)[:,None,None]>fy,.80,1.)*(1-.16*np.clip(1-np.arange(h)[:,None,None]/300,0,1));c=c*(1-ea)+E[...,:3]*emk
        g=cv2.GaussianBlur(cv2.resize(E[...,:3]*ea,(w//4,h//4),interpolation=cv2.INTER_AREA),(0,0),9);g2=cv2.GaussianBlur(g,(0,0),22);c+=cv2.resize(g*.6+g2*.9,(w,h))*bloom
        y=(c@np.array([.3,.59,.11],np.float32))[...,None];c=np.clip(y+(c-y)*sat,0,None);c=np.where(c>.8,.8+.2*np.tanh((c-.8)/.35),c);o=np.dstack([np.clip(c,0,1),al if not opaque else np.ones_like(al)]);return (o*255+.5).astype(np.uint8)
# ==================================================================== PIEZAS
def reja(s,x,y,w,h,step=15,c=(.07,.06,.09)):
    """balcon de hierro forjado con volutas"""
    s.line([(x,y),(x+w,y)],5,c);s.line([(x,y+h),(x+w,y+h)],5,c);n=max(2,int(w/step))
    for i in range(n+1): q=x+w*i/n;s.line([(q,y),(q,y+h)],2.3,c,amp=.4)
    m=max(1,int(w/62))
    for i in range(m):
        q=x+w*(i+.5)/m
        for sg in(-1,1): P=[(q+sg*(3+9*math.sin(t*.55)*(1-t*.05)),y+h*.5-14+t*3.) for t in range(10)];s.line(P,2.6,c,amp=0)
        s.oval(q,y+h*.5,4,4,c,0)
def flor(s,x,y,r,c='f4ead2'):
    """relieve floral modernista"""
    for i in range(6): a=i*math.pi/3;s.oval(x+math.cos(a)*r*.62,y+math.sin(a)*r*.62,r*.36,r*.36,c,1.8,n=12)
    s.oval(x,y,r*.34,r*.34,dk(c,.85),1.8,n=12)
def guirnalda(s,x,y,w,c='f4ead2',n=5):
    for i in range(n): t=i/(n-1);flor(s,x+w*t,y+math.sin(t*math.pi)*w*.10,w*.045+6,c)
def ventana(s,x,y,w,h,k=0,frame='efe6d2',glass='3a5878',on=None,shut=None,arch=0):
    """ventana con moldura; arch>0 = arco; on = color de luz interior"""
    m=w*.10;top=lambda X,W,Y,r:[(X,Y+r)]+[(X+W/2-W/2*math.cos(t*math.pi/10),Y+r-r*math.sin(t*math.pi/10)) for t in range(1,10)]+[(X+W,Y+r)] if r>0 else [(X,Y),(X+W,Y)]
    r=arch*w;s.poly(top(x-m,w+2*m,y-m,r*1.15)+[(x+w+m,y+h+m*.4),(x-m,y+h+m*.4)],frame,3.);P=top(x,w,y,r)+[(x+w,y+h),(x,y+h)];s.poly(P,on or glass,3.,c2=dk(on or glass,.65),em=.9 if on else 0)
    if not on: s.b.save();s.b.clipPath(s.path(P));s.poly([(x-10,y+h*.75),(x+w*.55,y-10),(x+w*.8,y-10),(x-10,y+h*1.05)],mix(glass,'ffffff',.35),0,0,.55);s.b.restore()
    s.line([(x+w/2,y-(0 if r==0 else r*.0)),(x+w/2,y+h)],4,frame);s.line([(x+w/2,y),(x+w/2,y+h)],1.4);s.line([(x,y+h*.33),(x+w,y+h*.33)],4,frame);s.line([(x,y+h*.33),(x+w,y+h*.33)],1.4)
    if shut:
        for q in((x-m-w*.42),(x+w+m)):
            s.rect(q,y,w*.42,h,shut,2.6)
            for i in range(int(h/11)): s.line([(q+5,y+8+i*11),(q+w*.42-5,y+8+i*11)],1.6,a=.7,amp=.3)
    s.rect(x-m*1.5,y+h+m*.4,w+3*m,m*.8,dk(frame,.9),2.6)
def toldo(s,x,y,w,d=74,cols=('c8302c','f4ead2'),n=None,sc=1):
    n=n or max(4,int(w/46));q=w/n;o=26
    for i in range(n):
        a=x+q*i;b=a+q;A=x-o+(w+2*o)*i/n;B=x-o+(w+2*o)*(i+1)/n;s.poly([(a,y),(b,y),(B,y+d),(A,y+d)],cols[i%2],2.4,.6);s.poly([(A,y+d)]+[(A+(B-A)*t/6,y+d+17*math.sin(t/6*math.pi)+7) for t in range(7)]+[(B,y+d)],dk(cols[i%2],.8),2.2,0)
    s.line([(x,y),(x+w,y)],4.5);s.shade([(x-o,y+d+18),(x+w+o,y+d+18),(x+w+o-14,y+d+74),(x-o+14,y+d+74)],.45)
def pared(s,x,y,w,h,c,k=0,plinth=70,junta=True):
    s.rect(x,y,w,h,c,3.4);r=s.r
    for i in range(int(w/170)): # desconchones y manchas
        X=x+r.uniform(20,w-60);Y=y+r.uniform(20,h-90);q=r.uniform(16,42);P=[(X+q*r.uniform(.6,1.2)*math.cos(t*.7),Y+q*.7*r.uniform(.5,1.2)*math.sin(t*.7)) for t in range(9)];s.poly(P,mix(c,'8a6a50',.45),1.8,.6)
        if r.random()<.6: [s.line([(X-q*.5,Y-q*.2+j*9),(X+q*.4,Y-q*.2+j*9)],1.4,a=.6) for j in range(3)]
    for i in range(int(w/120)): X=x+r.uniform(10,w-10);s.b.drawRect(skia.Rect.MakeXYWH(X,y,r.uniform(4,15),h*r.uniform(.15,.5)),s.paint((.15,.08,.15),.10,blur=4))
    if plinth: s.rect(x,y+h-plinth,w,plinth,dk(c,.52),3.);[s.line([(x+i*92,y+h-plinth),(x+i*92,y+h)],2.) for i in range(1,int(w/92)+1)] if junta else None
def graf(s,t,x,y,size,c='20b0c8',rot=-6,f='b'): s.text(t,x,y,size,f,c,7,rot=rot,inkc=INK);s.text(t,x-2,y-3,size,f,mix(c,'ffffff',.25),0,rot=rot,a=.55)
def cartel(s,x,y,w,h,t,c='f4e6c0',tc='b0202a',f='b',em=0,sub=None,ink=4):
    s.rect(x,y,w,h,c,ink,em=em);s.rect(x+6,y+6,w-12,h-12,None,1.8);F=skia.Font(TF[f],h*.62);z=min(h*(.60 if not sub else .46),h*.62*(w-34)/max(F.measureText(t),1));s.text(t,x+w/2,y+h*(.5 if not sub else .40)+z*.36,z,f,tc,em=1 if em else 0)
    if sub: G=skia.Font(TF['o'],h*.22);q=min(h*.22,h*.22*(w-30)/max(G.measureText(sub),1));s.text(sub,x+w/2,y+h*.84,q,'o',dk(tc,.8),em=1 if em else 0)
    if em:s.light(x+w/2,y+h/2,w*.8+120,c,.55)
def poster(s,x,y,w,h,t,sub='',c='e8d8a0',tc='1c2a50'):
    a=s.r.uniform(-4,4);s.b.save();s.b.rotate(a,x,y);s.rect(x,y,w,h,c,2.4);s.poly([(x+w-16,y),(x+w,y),(x+w,y+18)],dk(c,.6),2.,0)
    for i,l in enumerate(t.split('\n')): F=skia.Font(TF['b'],40);z=min(h*.26,40*(w-14)/max(F.measureText(l),1));s.text(l,x+w/2,y+h*.22+i*h*.25,z,'b',tc)
    if sub:F=skia.Font(TF['o'],20);s.text(sub,x+w/2,y+h*.92,min(17,20*(w-12)/max(F.measureText(sub),1)),'o',tc)
    s.b.restore()
def puerta(s,x,y,w,h,c='5a3420',arch=0,frame='efe6d2',num=None):
    m=16;r=arch*w;top=lambda X,W,Y,q:[(X,Y+q)]+[(X+W/2-W/2*math.cos(t*math.pi/12),Y+q-q*math.sin(t*math.pi/12)) for t in range(1,12)]+[(X+W,Y+q)] if q>0 else [(X,Y),(X+W,Y)]
    s.poly(top(x-m,w+2*m,y-m,r*1.12)+[(x+w+m,y+h),(x-m,y+h)],frame,3.4);s.poly(top(x,w,y,r)+[(x+w,y+h),(x,y+h)],c,3.4,c2=dk(c,.6));s.line([(x+w/2,y),(x+w/2,y+h)],3.)
    for q in(0,1):
        for j in range(3): X=x+w*(.08+.5*q);Y=y+max(r,10)+10+(h-r-30)*j/3;s.rect(X,Y,w*.34,(h-r-30)/3-12,dk(c,1.18),2.2);s.line([(X+4,Y+(h-r-30)/3-16),(X+w*.34-3,Y+(h-r-30)/3-16)],3,a=.6)
    s.oval(x+w*.45,y+h*.55,5,5,'e8c050',2.);s.shade([(x,y+r),(x+w,y+r),(x+w,y+r+26),(x,y+r+44)],.4)
    if num:s.rect(x+w/2-20,y-m-34,40,26,'2a4a9a',2.);s.text(str(num),x+w/2,y-m-13,21,'o','ffffff')
def escaparate(s,x,y,w,h,on='ffd890',things='ropa',frame='2a2028'):
    s.rect(x-9,y-9,w+18,h+18,frame,3.4);s.rect(x,y,w,h,on,3.,c2=dk(on,.72),em=.80);s.light(x+w/2,y+h*.6,w*.8+130,on,.42);r=s.r;P=lambda q,c,ink=3.:s.poly(q,c,ink,.8,em=.8)
    n=max(1,int(w/92))
    for i in range(n):
        X=x+w*(i+.5)/n;Y=y+h-8
        if things=='ropa':
            c=r.choice(['c02838','2060a8','208a5a','e0a020','7a3a9a','e8e0d0']);P([(X-17,Y-128),(X+17,Y-128),(X+38,Y-104),(X+26,Y-86),(X+20,Y-92),(X+24,Y-30),(X-24,Y-30),(X-20,Y-92),(X-26,Y-86),(X-38,Y-104)],c);P([(X-6,Y-150),(X+6,Y-150),(X+5,Y-128),(X-5,Y-128)],'d8b090');P([(X-14,Y-178),(X+14,Y-178),(X+13,Y-154),(X,Y-144),(X-13,Y-154)],'e0b898');P([(X-4,Y-30),(X+4,Y-30),(X+4,Y),(X-4,Y)],'505058',2.)
        elif things=='pan':
            for j in range(3):
                YY=y+h*(.36+.29*j);P([(X-46,YY),(X+46,YY),(X+46,YY+7),(X-46,YY+7)],'8a5a30',2.)
                for k in range(3):s.oval(X-28+k*28,YY-9,14,9,r.choice(['d89a48','c07a30','f0c880','e8b0a0']),2.2,em=.8)
        elif things=='tech':
            P([(X-34,Y-120),(X+34,Y-120),(X+34,Y-74),(X-34,Y-74)],r.choice(['2a6ad0','20a880','d04a80']));P([(X-10,Y-74),(X+10,Y-74),(X+16,Y-58),(X-16,Y-58)],'303038',2.)
            for k in range(3):P([(X-36+k*26,Y-42),(X-18+k*26,Y-42),(X-18+k*26,Y-6),(X-36+k*26,Y-6)],r.choice(['202028','e0e0e8','c03050']),2.2)
        elif things=='bar':
            P([(X-46,Y-52),(X+46,Y-52),(X+46,Y),(X-46,Y)],'7a4424');[P([(X-40+k*20,y+h*.30),(X-28+k*20,y+h*.30),(X-28+k*20,y+h*.52),(X-40+k*20,y+h*.52)],r.choice(['2a7a3a','a03020','d8b040','e8e0c8']),2.) for k in range(4)];P([(X-46,y+h*.52),(X+46,y+h*.52),(X+46,y+h*.55),(X-46,y+h*.55)],'5a3018',2.);s.oval(X,Y-92,17,20,r.choice(['b07850','e0b090','7a4a30']),2.6,em=.8);P([(X-26,Y-52),(X-20,Y-74),(X+20,Y-74),(X+26,Y-52)],r.choice(['f0f0f0','2a4a7a','a02838']))
        elif things=='oro':
            for k in range(2):s.oval(X-20+k*40,Y-60,14,18,None,6);s.oval(X-20+k*40,Y-60,14,18,None,3.4,em=0);P([(X-34+k*40,Y-28),(X-6+k*40,Y-28),(X-10+k*40,Y),(X-30+k*40,Y)],'2a1a4a');s.line([(X-20+k*40+13*math.cos(t*.5),Y-58+17*math.sin(t*.5)) for t in range(13)],4.5,'ffd040',em=1)
    for q in(.18,.62): s.b.drawPath(s.path([(x+w*q,y),(x+w*(q+.10),y),(x+w*(q-.02),y+h),(x+w*(q-.12),y+h)]),s.paint('ffffff',.16));s.e.drawPath(s.path([(x+w*q,y),(x+w*(q+.10),y),(x+w*(q-.02),y+h),(x+w*(q-.12),y+h)]),s.paint('ffffff',.14))
def farola(s,x,y,h=520,on=True,c='ffdc90',k=1.):
    """farola fernandina"""
    q=(.10,.13,.14);s.poly([(x-22,y),(x+22,y),(x+15,y-26),(x+9,y-60),(x-9,y-60),(x-15,y-26)],q,3.);s.poly([(x-6,y-60),(x+6,y-60),(x+4,y-h+70),(x-4,y-h+70)],mix(q,'ffffff',.10),3.,.5)
    for i in(.25,.6):s.oval(x,y-h*i,10,6,q,2.4)
    for sg in(-1,1):s.line([(x,y-h+96),(x+sg*22,y-h+84),(x+sg*26,y-h+104),(x+sg*14,y-h+108)],4,q,amp=0)
    T=y-h;s.poly([(x-17,T+66),(x+17,T+66),(x+27,T+14),(x-27,T+14)],c if on else '9aa8b0',3.,.4,em=1 if on else 0);s.line([(x,T+14),(x,T+66)],2.);s.poly([(x-32,T+14),(x+32,T+14),(x+15,T-8),(x+5,T-14),(x,T-32),(x-5,T-14),(x-15,T-8)],q,3.,.4)
    if on:s.light(x,T+40,400,c,.8*k);s.cone(x,T+60,24,x,1080,330,c,.26*k);s.light(x,y+140,420,c,.45*k,.42)
def palmera(s,x,y,h=520,k=1.,seed=None,c=('2c6a34','4a9a3c','8ac04a'),trunk='8a6238'):
    r=random.Random(seed or int(x));lean=r.uniform(-24,24)*k;n=int(h/(24*k));q=lambda t:(x+lean*t*t,y-h*t)
    for i in range(n):
        a,b=q(i/n),q((i+1)/n);w0=(20-7*i/n)*k;w1=(20-7*(i+1)/n)*k;s.poly([(a[0]-w0,a[1]),(a[0]+w0,a[1]),(b[0]+w1*1.28,b[1]),(b[0]-w1*1.28,b[1])],mix(trunk,'4a3020',(i%2)*.4),2.4*k+.6,.5)
        s.line([(a[0]-w0*.6,a[1]-10*k),(a[0]-w0*.1,a[1]-3*k),(a[0]+w0*.6,a[1]-11*k)],1.8*k,amp=0)
    X,Y=q(1);s.shade([(X+4*k,Y+8),(X+20*k,Y+10),(x+22*k,y),(x+6*k,y)],.38)
    L=sorted([(-math.pi*.5+(i-8)/8*2.5+r.uniform(-.1,.1),i) for i in range(17)],key=lambda t:-abs(t[0]+math.pi/2))
    for a,i in L:
        R=r.uniform(170,225)*k;dr=95*k*(1-abs(math.sin(a))*.35)+20*k;P=[(X+R*t/9*math.cos(a),Y+R*t/9*math.sin(a)+dr*(t/9)**2.0) for t in range(10)];up=[];dn=[]
        for t,(px,py) in enumerate(P): w=(23*math.sin(min(1,(t+.6)/9*1.05)*math.pi)**.8+2)*k;z=(7*k if t%2 else -3*k);up.append((px,py-w*.55-z*.4));dn.append((px+z*.5,py+w+z))
        s.poly(up+dn[::-1],c[0] if abs(a+math.pi/2)>1.6 else c[1] if i%2 else mix(c[1],c[0],.4),2.6*k+.5,0);s.line(P,2.6*k,c[2],amp=0)
    for i in range(5):s.oval(X-14*k+i*7*k,Y+14*k+(i%2)*7*k,6*k,7*k,'e0902a',1.8)
def arbol(s,x,y,h=460,k=1.,c=('1f5a34','2f7a3a','5aa848')):
    r=random.Random(int(x)+7);s.poly([(x-22*k,y),(x+22*k,y),(x+11*k,y-h*.5),(x+34*k,y-h*.72),(x+22*k,y-h*.74),(x,y-h*.56),(x-26*k,y-h*.74),(x-36*k,y-h*.70),(x-10*k,y-h*.48)],'6a4428',3.4);s.hatch(x+2,y-h*.45,18*k,h*.45,9,.4)
    for l in range(3):
        for i in range(8-l*2):
            a=r.uniform(0,6.28);R=(95-24*l)*k;X=x+math.cos(a)*R*1.25-l*14*k;Y=y-h*.86+math.sin(a)*R*.62-l*26*k;q=(66-9*l)*k;P=[(X+q*(1+.16*math.sin(t*2.4+i))*math.cos(t*.45),Y+q*.72*(1+.16*math.cos(t*2.1))*math.sin(t*.45)) for t in range(14)];s.poly(P,c[l],3.2 if l<2 else 1.6,1.6)
def banco(s,x,y,w=230,c='8a5228'):
    for q in(x+22,x+w-22):s.line([(q-16,y),(q-8,y-52),(q+12,y-54),(q+4,y)],7,(.08,.1,.1));s.line([(q-8,y-52),(q-14,y-112)],7,(.08,.1,.1))
    for i in range(3):s.rect(x,y-116+i*19,w,14,c if i%2 else dk(c,1.15),2.6)
    for i in range(2):s.rect(x-6,y-60+i*10,w+12,11,dk(c,.95),2.6)
def papelera(s,x,y): s.poly([(x-24,y-84),(x+24,y-84),(x+18,y),(x-18,y)],'2c5a48',3.);s.oval(x,y-84,26,8,'14241e',3.);[s.line([(x-16+i*11,y-74),(x-13+i*9,y-8)],2.) for i in range(4)];s.poly([(x-10,y-88),(x+4,y-104),(x+16,y-92),(x+8,y-84)],'e8e0c8',2.)
def maceta(s,x,y,k=1.,f='e04870'):
    s.poly([(x-34*k,y-54*k),(x+34*k,y-54*k),(x+24*k,y),(x-24*k,y)],'b8603a',3.);s.rect(x-38*k,y-66*k,76*k,15*k,'c87048',3.)
    for i in range(12):a=i*.55-3.3;s.poly([(x,y-64*k),(x+60*k*math.sin(a*.5)-8*k,y-96*k-30*k*math.cos(a*.5)),(x+72*k*math.sin(a*.5),y-88*k-34*k*math.cos(a*.5))],'2f7a3a' if i%2 else '4a9a48',2.,0)
    for i in range(6):s.oval(x-36*k+i*15*k,y-(98+(i*37%34))*k,8*k,8*k,f,1.8)
def coche(s,x,y,c='c83028',k=1.,taxi=False):
    P=lambda q:[(x+a*k,y-b*k) for a,b in q];s.poly(P([(0,34),(6,86),(40,104),(108,112),(160,168),(330,172),(392,116),(456,104),(470,70),(468,30)]),c,4.);s.poly(P([(0,34),(4,62),(470,58),(468,30)]),dk(c,.55),0,0)
    s.poly(P([(126,114),(168,158),(232,160),(232,114)]),'24344a',3.);s.poly(P([(246,114),(246,160),(322,162),(368,116)]),'24344a',3.);s.poly(P([(140,116),(172,152),(190,152),(160,116)]),'8ab0c8',0,0);s.line(P([(239,34),(239,112)]),2.6);s.line(P([(120,36),(120,112)]),2.6);s.line(P([(6,76),(466,74)]),2.4,mix(c,'ffffff',.5));s.poly(P([(2,82),(26,92),(30,74),(4,70)]),'ffe8b0',2.6);s.poly(P([(448,98),(468,90),(469,72),(450,74)]),'d02020',2.6);s.rect(x+250*k,y-100*k,22*k,6*k,'202024',2.)
    for q in(88,376):s.oval(x+q*k,y-32*k,40*k,40*k,'16141c',4.);s.oval(x+q*k,y-32*k,22*k,22*k,'b8bcc4',3.);[s.line([(x+q*k,y-32*k),(x+(q+20*math.cos(a))*k,y-(32+20*math.sin(a))*k)],2.) for a in(0,1.25,2.5,3.77,5.02)]
    if taxi:s.rect(x+215*k,y-190*k,60*k,18*k,'fff0b0',2.6);s.text('TAXI',x+245*k,y-175*k,17*k,'o','202020')
def suelo(s,y0,kind,c1,c2=None,curb=None,slant=.62,x0=0,x1=None):
    """suelo en perspectiva oblicua: hiladas que se ensanchan y juntas diagonales"""
    x1=x1 or s.w;h=s.h-y0;Y=[y0]
    q=22.
    while Y[-1]<s.h:Y.append(Y[-1]+q);q*=1.23
    s.b.save();s.b.clipRect(skia.Rect.MakeLTRB(x0,y0,x1,s.h));s.poly([(x0,y0),(x1,y0),(x1,s.h),(x0,s.h)],c1,0,0,c2=dk(c1,.82));r=s.r;W=118
    for j in range(len(Y)-1):
        a,b=Y[j],Y[j+1];oa,ob=(a-y0)*slant,(b-y0)*slant;n=int((x1-x0+h)/W)+3
        for i in range(-1,n):
            X=x0-h*slant+i*W;P=[(X+oa,a),(X+W+oa,a),(X+W+ob,b),(X+ob,b)]
            if kind=='damero': col=c1 if (i+j)%2 else c2
            elif kind=='losa': col=mix(c1,c2 or dk(c1,.8),r.random()*.55)
            elif kind=='onda': col=c1 if ((i*3+j*2)//3)%2 else c2
            elif kind=='adoquin': col=mix(c1,c2 or dk(c1,.75),r.random()*.9)
            else: col=None
            if col is not None:s.b.drawPath(s.path(P),s.paint(col))
            if kind in('losa','damero','onda'): s.b.drawLine(P[0][0],P[0][1],P[3][0],P[3][1],s.paint(INK,.62,1.8))
            if kind=='adoquin':
                for t in(0,.5): z=(j%2)*.25+t;s.b.drawLine(P[0][0]+W*z,a,P[3][0]+W*z,b,s.paint(INK,.55,1.8))
            if r.random()<.05:s.line([(P[0][0]+30,a+3),(P[0][0]+48,(a+b)/2),(P[0][0]+40,b-2)],1.8,a=.8)
        if kind!='asfalto':s.b.drawLine(x0,b,x1,b,s.paint(INK,.62,1.9+j*.12))
    if kind=='asfalto':
        for i in range(int((x1-x0)/26)):X=r.uniform(x0,x1);Yy=r.uniform(y0,s.h);s.line([(X,Yy),(X+r.uniform(8,60),Yy+r.uniform(-1,1))],1.4,dk(c1,r.choice([.6,1.3])),.6,0)
        for i in range(int((x1-x0)/420)):
            X=r.uniform(x0,x1);Yy=r.uniform(y0+30,s.h-20);P=[(X,Yy)]
            for t in range(7):P.append((P[-1][0]+r.uniform(12,44),P[-1][1]+r.uniform(-12,12)))
            s.line(P,2.2)
    s.b.restore();s.line([(x0,y0),(x1,y0)],4)
def bordillo(s,y,h=26,c='b8b0a4'):
    s.rect(-10,y,s.w+20,h,c,3.4);s.b.drawRect(skia.Rect.MakeXYWH(0,y+h*.45,s.w,h*.55),s.paint((.1,.05,.15),.45));[s.line([(i*150+20,y),(i*150+14,y+h)],2.2) for i in range(s.w//150+1)]
def charco(s,x,y,w,c='5a78a0'): P=[(x+w*(.5+.08*math.sin(t*3.))*math.cos(t*.4),y+w*.11*(1+.2*math.cos(t*2.))*math.sin(t*.4)) for t in range(16)];s.poly(P,c,2.4,.4,.75);s.line([(x-w*.25,y-w*.03),(x+w*.1,y-w*.035)],3,'ffffff',.7)
def nube(s,x,y,w,c,c2,k=0):
    r=random.Random(int(x*7+y));P=[(x-w/2,y)]
    n=7
    for i in range(n):
        cx=x-w/2+w*(i+.5)/n;R=w/n*(.62+.55*math.sin((i+.5)/n*math.pi)*r.uniform(.8,1.2));P+=[(cx+R*math.cos(a),y-R*.9*math.sin(a)*1.1-w*.05*math.sin((i+.5)/n*math.pi)) for a in(2.6,2.,1.4,.8)]
    P.append((x+w/2,y));s.poly(P,c,k,0);s.poly([(px,y-(y-py)*.45) for px,py in P],c2,0,0)
def cielo(w,h,cols,stars=0,sun=None,clouds=(),seed=2):
    s=Lienzo(w,h,seed);n=len(cols);g=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,h)],[pc(c).toColor() for c in cols]);p=skia.Paint(AntiAlias=True);p.setShader(g);s.b.drawRect(skia.Rect.MakeWH(w,h),p)
    for i in range(stars):x,y=s.r.uniform(0,w),s.r.uniform(0,h*.7);s.b.drawCircle(x,y,s.r.uniform(.8,2.4),s.paint('fff4d8',s.r.uniform(.4,1)))
    if sun:
        x,y,R,c=sun
        for i in range(5):s.b.drawCircle(x,y,R*(3.2-i*.5),s.paint(c,.10))
        s.b.drawCircle(x,y,R,s.paint(mix(c,'ffffff',.55)))
    for x,y,W,c,c2 in clouds:nube(s,x,y,W,c,c2)
    return s
# ---------------- edificio lejano completo (modernista melillense)
def edificio(s,x,y,w,floors,c,fh=118,style='mod',trim='f4ead2',on=.35,shop=True,seed=0,name=None,dome=None,shut=None):
    r=random.Random(seed+int(x));n=max(2,int(w/92));H=floors*fh+(140 if shop else 0);T=y-H;q=w/n;s.solid([(x,T),(x+w,T),(x+w,y),(x,y)]);s.rect(x,T,w,H,c,3.4);ww=q*.42;b0=y-(140 if shop else 0)
    s.shade([(x+w*.90,T),(x+w,T),(x+w,y),(x+w*.90,y)],.28)
    for f in range(floors):
        Y=b0-(f+1)*fh
        for i in range(n):
            X=x+q*(i+.5);lit=('ffd070' if r.random()<.6 else 'ffb060') if r.random()<on else None;mir=style=='mod' and i in(0,n-1) and n>3 and f<floors
            if mir: # mirador acristalado
                s.rect(X-q*.40,Y+8,q*.80,fh-10,trim,3.);[s.rect(X-q*.34+k*q*.235,Y+20,q*.20,fh*.50,lit or '3a5878',2.,em=.85 if lit else 0) for k in range(3)];s.rect(X-q*.34,Y+fh*.72,q*.68,fh*.16,dk(c,.9),2.);continue
            ventana(s,X-ww/2,Y+24,ww,fh*.62,frame=trim,on=lit,arch=.5 if style=='mod' and f==floors-1 else .22 if style=='mod' else 0,shut=shut)
            if style!='liso' and (f+i)%2==0 or style=='mod': s.rect(X-q*.40,Y+fh*.90,q*.80,8,trim,2.4);reja(s,X-q*.38,Y+fh*.90-34,q*.76,34,10)
            if style=='mod' and f<floors-1 and i%2==0:flor(s,X,Y+10,8,trim)
        s.rect(x-4,Y-3,w+8,9,trim,2.4)
    # remate
    if style=='mod':
        s.rect(x-10,T-14,w+20,16,trim,3.)
        for i in range(n):X=x+q*(i+.5);s.poly([(X-q*.34,T-14)]+[(X-q*.34+q*.68*t/8,T-14-34*math.sin(t/8*math.pi)*(1.35 if i==n//2 else .8)) for t in range(9)]+[(X+q*.34,T-14)],c if i%2 else trim,2.8);flor(s,X,T-26,7,trim)
        for i in range(n+1):X=x+q*i;s.poly([(X-7,T-14),(X+7,T-14),(X+6,T-54),(X,T-66),(X-6,T-54)],trim,2.6)
    else: s.rect(x-8,T-12,w+16,14,trim,3.);[s.rect(x+w*i/9+2,T-34,w/9-7,22,dk(c,1.05),2.) for i in range(9)] if style=='clas' else None
    if dome:X=x+w*dome[0];R=dome[1];s.rect(X-R,T-70-R*.3,2*R,60+R*.3,c,3.);[ventana(s,X-R*.6+k*R*.7,T-60,R*.34,40,frame=trim,arch=.5) for k in range(2)];s.poly([(X-R*1.1,T-70-R*.3)]+[(X-R*1.05*math.cos(t*math.pi/12),T-70-R*.3-R*1.05*math.sin(t*math.pi/12)) for t in range(13)]+[(X+R*1.1,T-70-R*.3)],dome[2],3.);s.line([(X,T-70-R*1.35),(X,T-90-R*1.6)],4)
    if shop:
        s.rect(x,b0,w,140,dk(c,.62),3.);m=max(2,int(w/130))
        for i in range(m):X=x+w*(i+.5)/m;W=w/m*.72;s.rect(X-W/2,b0+40,W,100,'ffd890' if r.random()<.75 else '3a4a5a',2.6,em=.75);toldo(s,X-W/2,b0+22,W,26,r.choice([('b82a2a','f4ead2'),('1f6a4a','f4ead2'),('2a4a8a','f4ead2'),('d89020','f4ead2')]),max(4,int(W/16)))
        if name:cartel(s,x+w*.2,b0-6,w*.6,30,name,'2a1a20','f4d890',ink=2.4)
    return T
