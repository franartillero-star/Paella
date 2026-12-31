"""Portada en 4 capas (gfx/portada0-3.png, 360 de alto): cielo, monte y ciudad, Melilla la Vieja sobre la roca, mar y muelle."""
import sys;from multiprocessing import Pool
from escultor import *
import os;G=os.path.dirname(os.path.abspath(__file__))+'/../game/gfx/';PI=np.pi;H=360
BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.-.47
def rampa(v,cols): # v en 0..1 -> color con tramado
    C=np.array([[int(c[i:i+2],16) for i in(0,2,4)] for c in cols.split()],float);h,w=v.shape;b=np.tile(BAY,(h//4+1,w//4+1))[:h,:w];k=np.clip(np.floor(v*(len(C)-1)+.5+b*.95),0,len(C)-1).astype(int);return C[k]
def ruido(h,w,ex,ey,s,oct=4):
    r=np.random.default_rng(s);o=np.zeros((h,w));a=1.;t=0
    for i in range(oct):
        gh,gw=int(h/ey)+3,int(w/ex)+3;g=r.random((gh,gw));y=np.arange(h)/ey;x=np.arange(w)/ex;yi,xi=y.astype(int),x.astype(int);fy,fx=y-yi,x-xi;fy,fx=(fy*fy*(3-2*fy))[:,None],(fx*fx*(3-2*fx))[None]
        o+=a*((g[yi][:,xi]*(1-fx)+g[yi][:,xi+1]*fx)*(1-fy)+(g[yi+1][:,xi]*(1-fx)+g[yi+1][:,xi+1]*fx)*fy);t+=a;a*=.5;ex=max(1.5,ex/2);ey=max(1.5,ey/2)
    return o/t
def cielo():
    W=760;y=np.arange(H)[:,None]/250.;x=np.arange(W)[None];sx,sy=470,196;d=np.hypot((x-sx)*.8,(np.arange(H)[:,None]-sy)*1.5)
    v=np.clip(y*.92,0,1)*np.ones((1,W))+.16*np.exp(-d/120.);a=np.zeros((H,W,4),np.uint8);a[...,3]=255
    a[...,:3]=rampa(np.clip(v,0,1),'140c38 1c1048 2c1860 442474 643084 883c88 b04c84 d8607c f07c6c fc9c60 ffbc68 ffd888 fff0b4')
    r=np.random.default_rng(4)
    for i in range(210):
        xx,yy=int(r.integers(0,W)),int(r.random()**1.7*150);c=(255,240,214) if r.random()<.7 else(170,236,240);k=1-yy/170.;a[yy,xx,:3]=a[yy,xx,:3]*(1-k)+np.array(c)*k
        if r.random()<.10:
            for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):a[min(H-1,max(0,yy+dy)),min(W-1,max(0,xx+dx)),:3]=a[min(H-1,max(0,yy+dy)),min(W-1,max(0,xx+dx)),:3]*(1-k*.4)+np.array(c)*k*.4
    # sol poniente
    m=d<23;a[m,:3]=(255,250,214);m=(d>=23)&(d<27);a[m,:3]=(255,232,160)
    # luna doble: el otro lado asoma
    lx,ly=150,64;dl=np.hypot(x-lx,np.arange(H)[:,None]-ly);m=dl<19;s=np.hypot(x-lx+5,np.arange(H)[:,None]-ly+5)/26.;a[m,:3]=rampa(np.clip(1-s,0,1),'4c3c94 7060b8 9c8cd8 c8bcf0 ece4ff')[m]
    for cx,cy,rr in((-6,5,3.4),(5,-4,2.6),(7,7,2.),(-3,-9,1.8)):q=np.hypot(x-lx-cx,np.arange(H)[:,None]-ly-cy)<rr;a[q,:3]=a[q,:3]*.86
    m=(dl>=21)&(dl<22.4);a[m,:3]=a[m,:3]*.5+np.array((110,230,220))*.5
    # nubes en tiras con la barriga encendida
    n=ruido(H,W,150,17,9,5);yy=np.arange(H)[:,None];den=n-.53+.10*np.exp(-((yy-150)/52.)**2)-.12*(yy<34);nb=den>0;up=np.zeros_like(den);up[3:]=den[:-3];lz=np.clip((den-np.roll(den,-5,0))*9+.5,0,1);T_=np.clip(yy/200.,0,1)*np.ones((1,W))
    c1=rampa(T_,'2c1c58 40246c 603078 8c3c80 b85078 d86c6c');c2=rampa(T_,'5c3c88 8c4c94 c0648c ec8078 ffa868 ffd488');k=(lz>.55);col=np.where(k[...,None],c2,c1);b=np.tile(BAY,(H//4+1,W//4+1))[:H,:W];nb=den>b*.045;a[nb,:3]=col[nb]
    return a
def monte():
    W=860;a=np.zeros((H,W,4),np.uint8);x=np.arange(W);r=np.random.default_rng(12);yy=np.arange(H)[:,None]
    def cresta(b,am,f,s):
        r=np.random.default_rng(s);o=np.zeros(W)+b
        for i in range(7):o-=am/(1.7**i)*np.abs(np.sin(x*f*(1.9**i)+r.uniform(0,6)))
        return o
    for y0,cols in((cresta(196,62,.0046,3),'7c3c80 6c3478 5c2c70 502868'),(cresta(218,44,.0072,8),'5c2c6c 502664 44205c 3a1c54')):
        m=yy>=y0;n=ruido(H,W,22,30,5,4);v=np.clip((yy-y0)/90.+(n-.5)*.9,0,1);c=rampa(v,cols);a[m,:3]=c[m];a[m,3]=255;q=m&(yy<y0+1.6);a[q,:3]=(216,104,124)
    # la ciudad moderna, bloque a bloque
    for cp,(yb,co,lu,al) in enumerate(((206,'542c68','ffc878',(16,44)),(216,'40225a','ffd080',(12,44)))):
        xx=-10
        while xx<W:
            w=int(r.integers(12,34));h=int(r.integers(*al)*(1.2 if 200<xx<420 or xx>600 else .8));t=yb-h;c=np.array([int(co[i:i+2],16) for i in(0,2,4)]);x0,x1=max(0,xx),min(W,xx+w)
            if x1>x0:
                a[t:260,x0:x1,:3]=c;a[t:260,x0:x1,3]=255;a[t:260,max(0,x1-3):x1,:3]=(c*.78).astype(int);a[t:t+1,x0:x1,:3]=np.minimum(255,c*1.9);a[t:240,x0:x0+1,:3]=np.minimum(255,c*1.35)
                ty=r.integers(0,5);mx=(x0+x1)//2
                if ty==0:a[t-6:t,mx-3:mx+3,:3]=c;a[t-6:t,mx-3:mx+3,3]=255
                elif ty==1:a[t-9:t,mx,:3]=c;a[t-9:t,mx,3]=255;a[t-7,max(0,mx-3):mx+4,:3]=c;a[t-7,max(0,mx-3):mx+4,3]=255
                elif ty==2 and w>16:
                    for k in range(7):q=int(np.sqrt(max(0,49-k*k)));a[t-k-1,max(0,mx-q):mx+q,:3]=c;a[t-k-1,max(0,mx-q):mx+q,3]=255
                for wy in range(t+4,yb-4,6):
                    for wx in range(xx+3,xx+w-4,5):
                        if r.random()<.34 and 0<=wx<W-2:a[wy:wy+3,wx:wx+2,:3]=[int(lu[i:i+2],16) for i in(0,2,4)] if r.random()<.86 else(110,226,214)
            xx+=w+int(r.integers(-3,3))
    return a
def _trozo(a):
    """un pano de la fortaleza"""
    q,W,x0=a;e=Esc();r=np.random.default_rng(31);V_=[]
    def muro(x,y,w,h,z=0,m='mur',al=1):
        e.grupo();e.caja((x,y+h/2,z),(w/2,h/2,8),m,.6);e.grupo();e.caja((x,y+h+.8,z+1),(w/2+.8,1.2,8.6),'pie',.5)
        if al:
            for i in range(int(w/9)):e.grupo();e.caja((x-w/2+4.5+i*9*(w/9)/max(1,int(w/9)),y+h+4,z+6),(2.6,2.6,2),m,.5)
    def torre(x,y,r_,h,z=4):
        e.grupo();e.cil((x,y+h/2,z),r_*1.12,r_,h/2,'mur',0,None,.6);e.grupo();e.cil((x,y+h+1.4,z),r_*1.2,r_*1.2,1.6,'pie',0,None,.4)
        for i in range(12):an=i*TAU/12+.2;e.grupo();e.caja((x+np.sin(an)*r_*1.02,y+h+5.4,z+np.cos(an)*r_*1.02),(1.9,2.6,1.3),'mur',.4,0,ry(an))
        V_.append((x,y+h*.62,z+r_+1))
    def casa(x,y,w,h,z,m,te='tej',cu=0):
        e.grupo();e.caja((x,y+h/2,z),(w/2,h/2,7),m,.4)
        if cu:e.grupo();e.cil((x,y+h+3,z),w*.30,w*.30,3.4,'cal',0,None,.4);e.grupo();e.esf((x,y+h+5.5,z),(w*.29,w*.28,w*.29),'cup');e.grupo();e.cap((x,y+h+5+w*.27,z),(x,y+h+5+w*.44,z),.7,.5,'oro')
        else:e.grupo();e.caja((x,y+h+1.6,z),(w/2+1.6,1.8,8.4),te,.7)
        for i in range(max(1,int(w/9))):
            for k in range(max(1,int(h/12))):
                xx=x-w/2+5+i*9.;yy=y+6+k*11.;l=r.random()<.62;e.grupo();e.caja((xx,yy,z+7),(1.5,2.6,.8),'luz' if l else 'ven',.2);e.grupo();e.caja((xx,yy-3.2,z+7.4),(2.2,.5,.9),'pie',.1)
    TAU=2*PI
    # roca viva
    for i in range(170):
        x=r.uniform(-20,900);t=np.clip(min((x+10)/120.,(890-x)/150.),0,1);y=r.uniform(-8,8+14*t);e.grupo();s=r.uniform(8,17);e.caja((x,y-4,r.uniform(-4,16)),(s,s*r.uniform(.5,.9),s*.6),'roc',3.5,0,rz(r.uniform(-.25,.25))@ry(r.uniform(-.8,.8)))
    # recintos amurallados, de abajo arriba
    muro(250,24,330,30,8);muro(560,20,300,34,10);muro(760,14,150,26,8);muro(120,20,130,20,10)
    torre(92,18,17,44,14);torre(230,20,20,52,16);torre(402,20,22,60,16);torre(596,18,20,54,16);torre(712,14,17,44,14);torre(826,8,15,34,14)
    muro(330,54,210,22,-2);muro(520,56,190,26,-4);muro(196,48,90,16,-2)
    for d in((150,44,26,20,-8,'cal'),(176,46,22,28,-12,'ocr'),(262,72,30,26,-14,'cal'),(292,74,26,34,-18,'ros'),(322,76,34,24,-14,'ocr'),(356,76,28,36,-20,'cal'),(438,78,34,28,-18,'cal'),(470,80,28,38,-22,'azc'),(500,82,30,26,-16,'cal'),(532,82,34,34,-22,'ocr'),(566,80,26,24,-16,'cal'),(622,50,30,26,-10,'cal'),(650,48,28,34,-14,'ros'),(680,44,30,22,-10,'cal'),(744,38,26,18,-10,'ocr'),(772,36,24,22,-12,'cal')):casa(*d)
    # la iglesia con su cupula y espadana
    casa(396,78,40,40,-14,'cal',cu=1);e.grupo();e.caja((372,104,-8),(8,26,6),'cal',.4);e.grupo();e.caja((372,132,-8),(9.4,1.6,7),'pie',.4);e.grupo();e.cil((372,140,-8),6,.6,8,'tej',0,None,.3);e.grupo();e.cil((372,118,-1.6),3.4,3.4,.8,'luz',0,rx(PI/2),.2);e.grupo();e.cap((372,148,-8),(372,154,-8),.6,.5,'oro')
    # el faro sobre la muralla
    e.grupo();e.cil((690,86,-2),11,8.6,36,'far',0,None,.6);[(e.grupo(),e.cil((690,60+k*18,-2),10.9-k*.8,10.9-k*.8,1.,'pie',0,None,.3)) for k in range(4)];e.grupo();e.cil((690,123,-2),12.6,12.6,1.6,'pie',0,None,.4);e.grupo();e.toro((690,128,-2),11.6,.7,'neg');[(e.grupo(),e.cap((690+np.sin(i*TAU/14)*11.6,123,-2+np.cos(i*TAU/14)*11.6),(690+np.sin(i*TAU/14)*11.6,128,-2+np.cos(i*TAU/14)*11.6),.4,.4,'neg')) for i in range(14)]
    e.grupo();e.cil((690,131,-2),6.4,6.4,7,'foc',0,None,.4);[(e.grupo(),e.cap((690+np.sin(i*TAU/8)*6.6,124,-2+np.cos(i*TAU/8)*6.6),(690+np.sin(i*TAU/8)*6.6,138,-2+np.cos(i*TAU/8)*6.6),.5,.5,'neg')) for i in range(8)];e.grupo();e.esf((690,138,-2),(8,6.4,8),'cup');e.grupo();e.cap((690,144,-2),(690,151,-2),.8,.4,'neg');[(e.grupo(),e.caja((690,72+k*17,7.8-k*.7),(1.6,2.8,1.4),'luz' if k!=1 else 'ven',.2)) for k in range(3)]
    # palmeras, banderines y saeteras
    for x,y,h in((214,50,20),(306,58,18),(452,60,20),(604,56,24),(730,38,20),(134,42,18)):
        e.grupo();e.cap((x,y,4),(x+2,y+h,4),1.3,.9,'tco',.5)
        for i in range(9):an=i*TAU/9;p=V(x+2,y+h,4);c=p+V(np.cos(an)*6,3.4,np.sin(an)*6);f=p+V(np.cos(an)*11.5,-2.5,np.sin(an)*11);e.grupo();e.cap(p,c,.8,1.5,'hoj',.5);e.cap(c,f,1.5,.4,'hoj',.5)
    for x,y,z in V_:e.grupo();e.caja((x,y,z),(1.1,3.4,1.),'luz' if r.random()<.6 else 'ven',.2)
    e.grupo();e.caja((478,34,20),(8,11,2),'ven',.3);e.grupo();e.cil((478,45,20),8,8,1.6,'ven',0,rx(PI/2),.2);e.grupo();e.toro((478,45,21.4),9.,1.4,'pie',0,rx(PI/2));e.grupo();e.caja((478,30,21),(5.6,7,1.4),'luz',.3)
    for i in range(0,30):x=r.uniform(110,840);y=r.uniform(26,44);e.grupo();e.caja((x,y,18.6),(1.,2.6,1.2),'ven',.2)
    e.L=[l for l in e.L if not(l[4]<x0-60 and l[0]!=1) and not(l[4]>x0+W+60 and l[0]!=1)]
    ram=dict(mur=R('2c1838 4a2848 6c3c54 945860 c07c68 e4a474 f8cc8c'),pie=R('3a2044 5c3450 845060 b07868 d8a078 f8d094'),roc=R('1c1030 2c1840 402450 5c3458 804c60 a86c68'),cal=R('3c2850 604068 8c607c bc8c8c e4bc9c fce4bc'),ocr=R('482038 743448 a4544c d07c50 f0a860 fcd084'),ros=R('48204c 78345c a84c68 d46c70 f0987c fcc494'),azc=R('283058 3c4c78 58709c 849cb4 b4c8c4 e4ecd4'),tej=R('401c38 682c40 94403f c0583f e47c4c fca860'),cup=R('1c3450 28586c 388884 58b498 90dcac d0f8c4'),oro=R('784018 c07820 f4bc3c fff0a0'),luz=R('ffb048 ffd070 fff0b0'),ven=R('241438 34204c 482c60'),far=R('38243c 5c3c4c 88605c b48870 dcb488 f8dca8'),foc=R('fff0b0 fffce0 ffffff'),neg=R('140c20 241834 3c2c4c'),tco=R('3a2030 5c3440 8c5448'),hoj=R('142c38 1c4840 2c6c48 4c9450 8cc060'))
    return pixela(e,ram,W,190,-x0,176,0.,.10,3,dz=3.,sel=.35,ruido={'mur':.10,'roc':.14,'far':.06})[0]
def vieja():
    with Pool(4) as p:L=p.map(_trozo,[(0,225,i*225) for i in range(4)])
    f=np.concatenate(L,1);a=np.zeros((H,900,4),np.uint8);a[88:88+190]=f;a[262:]=0;return a
def mar(fort,mon,cie):
    W=960;a=np.zeros((H,W,4),np.uint8);y0=256;yy=np.arange(H)[:,None];t=np.clip((yy-y0)/104.,0,1);x=np.arange(W)[None];r=np.random.default_rng(8);n=ruido(H,W,34,3.2,3,4);d=np.abs(x-560)/(60+t*190)
    v=np.clip(.86-t*.92+.30*np.exp(-d*d)+(n-.5)*.62,0,1);c=rampa(v,'120c34 181440 201c54 302868 48347c 6c4490 9c5894 cc7090 f0907c ffb874 ffdc94')
    # reflejo de la fortaleza, roto por las ondas
    f=np.zeros((H,W,4),float);f[:,30:930]=fort
    for y in range(y0,H):
        s=int(y0+4-(y-y0)*1.45)
        if s<60:break
        dx=(np.sin(np.arange(W)*.09+y*1.7)*(1+(y-y0)*.05)).astype(int);xs=np.clip(np.arange(W)+dx,0,W-1);k=f[s,xs,3]/255.*(.62-.55*(y-y0)/104.);c[y]=c[y]*(1-k[:,None])+f[s,xs,:3]*np.array([.72,.62,.92])*k[:,None]
    a[y0:,:,:3]=np.clip(c[y0:],0,255);a[y0:,:,3]=255
    es=ruido(H,W,18,2.2,14,3)>(.70+.10*t);es[:y0+1]=0;a[es,:3]=(np.clip(a[es,:3]*1.25+np.array((34,26,30)),0,255)).astype(np.uint8)
    a[y0:y0+1,:,:3]=(255,214,160);q=(ruido(H,W,7,2,2,2)>.5);m=np.zeros((H,W),bool);m[y0+1:y0+3]=q[y0+1:y0+3];a[m,:3]=(255,206,170)
    # muelle en primer plano
    y1=334;m=yy>=y1;g=ruido(H,W,8,4,6,3);c=rampa(np.clip(.65-(yy-y1)/50.+(g-.5)*.5,0,1)*np.ones((1,W)),'0c081c 140e28 201636 302046 482e58 6c4468');mm=np.broadcast_to(m,(H,W));a[mm,:3]=c[mm];a[y1:y1+1,:,:3]=(232,140,116);a[y1+1:y1+2,:,:3]=(140,80,100);a[y1+8:y1+9,:,:3]=(12,8,24)
    for i in range(0,W,46):a[y1+2:y1+8,i:i+1,:3]=(24,16,42);a[y1+9:,(i+20)%W:(i+20)%W+1,:3]=(12,8,24)
    return a
if __name__=='__main__':
    c,m=cielo(),monte();f=vieja();s=mar(f,m,c)
    for i,k in enumerate((c,m,f,s)):Image.fromarray(k).save(G+'portada%d.png'%i,optimize=True)
    b=Image.new('RGBA',(700,360))
    for k,q in((c,.5),(m,.5),(f,.5),(s,.5)):im=Image.fromarray(k);b.alpha_composite(im,(0,0),(int((im.width-700)*q),0))
    b.save('/opt/q/ver.png')
