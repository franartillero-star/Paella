"""Los decorados: calle de Sevilla, pasillo, oficina del Negociado y la misma oficina de fiesta. Volumenes y rampas del juego."""
from actores import *
import pinturas as PT
from pinturas import FNT,tx,ar
from PIL import Image,ImageDraw
rg=np.random.default_rng
MAT=dict(mad=ramp('a8683c',7,1.05),mao=ramp('64402e',7,1.),caf=ramp('744428',7,1.),man=ramp('f0e6d8',7,.8),bla=ramp('f4f0f0',7,.7),roj=ramp('d03840',7,1.),ver=ramp('2f8a50',7,1.),oro=R('5c3410 8c5c18 c08c28 e8bc50 f8e090 fffcd8'),pla=R('2c3044 4c5470 7c88a8 b0bcd4 dce4f4 ffffff'),
 bov=R('0c1c18 14342a 1c4c38 2c6c4c 58a078'),bot=R('1c0c18 30101c 481824 6c2830 a05058'),boa=R('3c1c0c 70340c a85c14 d88c28 f8c860'),cor_=ramp('c89058',6,1.),vin=R('300818 541024 841c34 b03048'),cav=R('a86c20 d89c38 f4cc64 ffeca0 fffce0'),cer=R('9c5410 d08418 f0ac2c ffd060'),esp=R('d8c8a8 f4ecd8 ffffff'),
 gam=ramp('f08058',7,1.),gav=ramp('f8b490',6,1.),jam=ramp('b8383c',7,1.),gra=ramp('f4c0b0',6,.9),que=ramp('f0c860',7,1.),coq=ramp('7c4a28',6,1.),pan=ramp('d89850',7,1.),mig=ramp('f4dcac',6,.9),oli=ramp('7c9038',6,1.),uva=ramp('a8c850',6,1.),cho=ramp('5c3424',6,1.),tur=ramp('e8cc98',6,1.),arr=ramp('f0b830',6,1.),neg=R('0c0a14 181622 2a2838 484a60 7c8098'),lim=ramp('f4d838',6,1.),lec=ramp('68b048',6,1.),nar=ramp('f48c28',6,1.),
 ho1=ramp('2c7c48',7,1.),ho2=ramp('1f6440',7,1.),cob=ramp('b87848',7,1.),hie=R('10101c 1c1c2c 30344c 545c7c 8c98b8'),azu=ramp('2c6cb8',7,1.),tur2=ramp('28a8a0',7,1.),mor=ramp('8c50b8',7,1.),cor=ramp('e0547c',7,1.),
 l_r=R('ff5848'),l_v=R('58f078'),l_a=R('ffc848'),l_z=R('58a8ff'),l_m=R('f070ff'),lla=R('fff0a0'),fan=R('ffd488'),far=R('ffb050'),pnl=R('f4f8ff'),pnc=R('ffe0a8'),ven=R('ffcc78'),
 gri=ramp('98a0ac',7,.9),gro=ramp('5c6474',7,1.),mes=ramp('cc9c68',7,.95),tec=ramp('d4d4d8',6,.8),cre=ramp('ecdcbc',7,.85),alb=ramp('e4a848',7,1.),teja=ramp('b4603c',7,1.),pie=ramp('c4b09c',7,.95),fol=ramp('e8c070',6,.95),pap=ramp('faf4e4',6,.6),ver2=ramp('3c6450',7,1.),puer=ramp('8c5a3c',7,1.),oli2=ramp('5c6c48',7,1.),cri=R('5c7ca8 8cb0d4 c8e0f4'),cris=R('ffc890 ffdca8'),bor=ramp('9c2c44',7,1.05),neu=ramp('24202c',7,1.),papv=R('fffaf0'),nch=R('0a0c2a 0a0c2a'))
GLO=dict(oro=(.8,0),pla=(.9,0),bov=(.9,.35),bot=(.9,.35),boa=(.9,.3),bla=(.35,0),neg=(.7,.3),roj=(.25,0),oli=(.5,0),uva=(.45,0),gam=(.35,0),jam=(.2,0),mad=(.15,0),mao=(.15,0),cob=(.7,.1),hie=(.6,0),azu=(.4,0),tur2=(.4,0),mor=(.4,0),cor=(.4,0),gri=(.45,.05),gro=(.45,.05),mes=(.25,0),tec=(.3,0),puer=(.25,0),nar=(.4,0),cri=(.8,.4),t_ter=(.35,.12),neu=(.1,0))
EMI=dict(l_r=1.5,l_v=1.4,l_a=1.5,l_z=1.5,l_m=1.4,lla=1.7,fan=1.25,far=1.3,pnl=1.12,pnc=1.1,ven=1.05,cris=.92,nch=1.)
TEX=dict(terrazo=PT.terrazo(),muro=PT.muro(),azulejo=None,cartel=PT.cartel(),rotulo=PT.rotulo(),plano=PT.plano(),plano2=PT.plano(s=5),mapa=PT.mapa(),corcho=PT.corcho(),p_ia=PT.panta('ia'),p_doc=PT.panta('doc'),p_tab=PT.panta('tab'),oficio=PT.oficio(),meta=PT.meta(),f27=PT.cuadro27(),ladrillo=PT.ladrillo(),pl1=PT.placa('PROPIEDADES','Y MEDIOAMBIENTE'),pl2=PT.placa('OBRAS','Y MANTENIMIENTO'),pl3=PT.placa('PABELLONES',''),pl4=PT.placa('ZARPE',''))
def tx_azulejo():
    n=32;Y,X=np.mgrid[:n,:n]+.5;x,y=X-16,Y-16;a=np.full((n,n,3),(236,228,214),float);r1=np.maximum(abs(x),abs(y));r2=(abs(x)+abs(y))*.7071;st=np.minimum(r1,r2)
    a[st<13]=(34,92,150);a[st<11]=(240,232,216);a[st<9.4]=(214,140,48);a[st<7]=(30,128,118);a[st<4]=(240,232,216);a[np.minimum(r1,r2)<2]=(180,52,56);c=(abs(abs(x)-16)+abs(abs(y)-16));a[c<7]=(30,128,118);a[c<4.5]=(214,140,48);a[0]=a[:,0]=(150,132,124);return a/255
def tx_camino():
    w,h=200,34;a=np.zeros((h,w,3));a[:]=(176,36,52);Y,X=np.mgrid[:h,:w];a[(Y<2)|(Y>h-3)]=(232,190,96);a[(Y==4)|(Y==h-5)]=(232,190,96)
    for i in range(0,w,20):
        x,y=X-i-10,Y-h/2+.5;r=np.hypot(x,y);t=np.arctan2(y,x);a[(r<7+2*C(6*t))]=(240,224,196);a[r<4]=(176,36,52);a[r<2]=(232,190,96)
    return a/255
TEX['azulejo']=tx_azulejo();TEX['camino']=tx_camino();SEV=[PT.sevilla(0),PT.sevilla(1)];J_=lambda a,b:a*(1-b[...,3:])+b[...,:3]*b[...,3:];TEX['ciudad']=J_(*SEV[0]);TEX['tarde']=J_(*SEV[0])
ORD=list(TEX);TMAT=dict(t_ter=('terrazo',1,1.5,0),t_mur=('muro',1,2.2,0),t_azu=('azulejo',1,2.6,0),t_car=('cartel',0,1,.62),t_rot=('rotulo',0,1,.62),t_pla=('plano',0,1,0),t_pl2=('plano2',0,1,0),t_map=('mapa',0,1,0),t_cor=('corcho',0,1,0),t_pia=('p_ia',0,1,1.1),t_pdo=('p_doc',0,1,.95),t_pta=('p_tab',0,1,.95),t_ofi=('oficio',0,1,.72),t_met=('meta',0,1,.78),t_f27=('f27',0,1,.4),t_lad=('ladrillo',1,3.2,0),t_pp1=('pl1',0,1,0),t_pp2=('pl2',0,1,0),t_pp3=('pl3',0,1,0),t_pp4=('pl4',0,1,0),t_cam=('camino',0,1,0),t_ciu=('ciudad',0,1,1.),t_tar=('tarde',0,1,1.))
ZB=-60.;YT=13.6;PX=rx(-PI/2) # pared del fondo, alto de mesa, tumbar un plano
def cate(a,b,c,n):a,b=V(*a),V(*b);return [a+(b-a)*t-V(0,c*4*t*(1-t),0) for t in np.linspace(0,1,n)]
def cj(e,p,h,m,r=.1,R_=None,g=1):
    if g:e.grupo()
    e.caja(p,h,m,r,0,R_)
def planta(e,p,k=1.,s=1):
    e.grupo();e.cil(p+V(0,2.6*k,0),2.2*k,3.1*k,2.6*k,'teja',0,None,.2);e.grupo();e.cil(p+V(0,5.1*k,0),2.8*k,2.8*k,.2,'caf',0,None,.05);r=rg(s)
    for i in range(13):a=i*2.4;h=r.uniform(7,13)*k;w=r.uniform(2.4,5)*k;q=p+V(0,5*k,0);m=q+V(C(a)*w*.5,h*.75,S(a)*w*.5);f=q+V(C(a)*w*1.25,h*.9,S(a)*w*1.25);e.grupo();e.cap(q,m,.35*k,.8*k,'ho1' if i%2 else 'ho2',.2);e.cap(m,f,.95*k,.2*k,'ho1' if i%2 else 'ho2',.4)
def carpetas(e,p,n,s,R_=I3,esc=1.): # archivadores de palanca en fila
    r=rg(s);x=0
    for i in range(n):
        w=r.uniform(.8,1.15)*esc;h=r.uniform(4.3,4.8)*esc;m=('azu','roj','ver','neg','alb','tur2','gri')[r.integers(7)];c=p+R_@V(x+w,h,0);e.grupo();e.caja(c,(w*.92,h,2.5*esc),m,.15,0,R_);e.grupo();e.caja(c+R_@V(0,.9*esc,2.5*esc),(w*.55,h*.42,.12),'bla',.05,0,R_);x+=2*w+.05
    return x
def pantalla_(e,p,w,m,g=1.): # monitor: p base, w hacia donde mira la pantalla
    R_=ry(w);e.grupo();e.cil(p+V(0,.2,0),2.6,2.4,.2,'neg',0,None,.1);e.cap(p+V(0,.3,0),p+V(0,4,0),.5,.5,'neg');e.grupo();e.caja(p+V(0,7.2*g,0),(6.6*g,4.3*g,.5),'neg',.3,0,R_);e.grupo();e.caja(p+V(0,7.2*g,0)+R_@V(0,0,.45),(6.1*g,3.8*g,.12),m,.03,0,R_)
def escri(e,ob,x,z,w,pant=None,lado=1,s=0,L=12.,canto=0):
    """escritorio delante de una silla en (x,z) que mira a w"""
    e.ob=ob;e.fl=0;e.pon(ry(w),(x,0,z));v=10.6
    e.grupo();e.caja((0,YT-.45,v),(L,.45,5.2),'mes',.25);e.grupo();e.caja((0,YT-1.3,v),(L-.5,.5,4.8),'mao',.2);[(e.grupo(),e.caja((sg*(L-1),6,v),(.6,6,4.6),'gro',.2)) for sg in(1,-1)];e.grupo();e.caja((0,8,v+3.6),(L-1.4,4.4,.35),'gro',.1)
    e.grupo();e.caja((lado*(L-4.4),6.8,v-.4),(3,5,4),'gri',.3);[(e.grupo(),e.caja((lado*(L-4.4),6.8+k*3.,v-4.5),(2.7,1.3,.2),'gri',.1)) for k in(-1,0,1)]
    e.grupo();e.caja((0,YT+.25,v-2.4),(3.6,.25,1.25),'tec',.15);[(e.grupo(),e.caja((0,YT+.55,v-3.1+j*.72),(3.2,.12,.24),'gri',.05)) for j in range(3)];e.grupo();e.esf((5.,YT+.3,v-2.4),(.6,.4,.9),'neg')
    r=rg(s+30)
    for i in range(4):e.grupo();e.caja((-lado*(L-3.6)+r.uniform(-.3,.3),YT+.25+i*.42,v+.6),(2.6,.2,3.3),('pap','fol','pap','pap')[i],.05,0,ry(r.uniform(-.15,.15)))
    e.grupo();e.cil((-lado*4.6,YT+1.,v+2.9),.8,.9,1.,('azu','roj','tur2','alb')[s%4],0,None,.1);[(e.grupo(),e.cap((-lado*4.6+.2*i,YT+1.,v+2.9),(-lado*4.6+.55*i,YT+3.3,v+2.7),.16,.14,('roj','azu','alb')[i+1])) for i in(-1,0,1)]
    if pant:pantalla_(e,V(lado*8.2,YT,v+1.8),PI-lado*.62,pant) if not canto else pantalla_(e,V(lado*(L-1.6),YT,v-.6),PI-lado*1.36,pant,.86)
    # silla
    e.grupo();e.caja((0,9.2,0),(4.6,.9,4.4),'neu',.6);e.grupo();e.caja((0,16.6,-4.7),(4.2,4.8,.7),'neu',.7);e.grupo();e.cap((0,8.6,0),(0,2.4,0),.6,.7,'gri');[(e.grupo(),e.cap((0,2.2,0),(C(a)*3.9,1.,S(a)*3.9),.45,.35,'gri')) for a in np.arange(5)*2*PI/5]
    e.fin()
def telefono(e,p,w,desc=0):
    R_=ry(w);e.grupo();e.caja(p+V(0,.6,0),(2.,.5,1.7),'neg',.3,0,R_@rx(.2));[(e.grupo(),e.esf(p+R_@V(-.1+.6*i,1.2,.5*j),.2,'bla')) for i in(0,1,2) for j in(-1,0,1)]
    if not desc:auricular(e,p+R_@V(-1.3,1.6,0),R_)
def auricular(e,p,R_):e.grupo();e.cap(p+R_@V(0,.25,-1.4),p+R_@V(0,.25,1.4),.42,.42,'neg');e.esf(p+R_@V(0,0,-1.6),.72,'neg',.3);e.esf(p+R_@V(0,0,1.6),.72,'neg',.3)
def mancuerna(e,p,R_=I3,k=1.):
    q=lambda x:p+R_@V(x*k,0,0);e.grupo();e.cap(q(-1.7),q(1.7),.36*k,.36*k,'pla');[(e.grupo(),e.cil(q(sg*1.75),1.35*k,1.35*k,.5*k,'neg',0,R_@rz(PI/2),.2),e.grupo(),e.cil(q(sg*2.6),1.05*k,1.05*k,.4*k,'roj',0,R_@rz(PI/2),.2)) for sg in(1,-1)]
def ventana(e,noche,cx=0.,w=33.,y0=25.,y1=61.):
    c=lambda p,h,m,r=.2:cj(e,p,h,m,r);e.ob=30;e.fl=1;ym=(y0+y1)/2;hh=(y1-y0)/2
    c((0,46 if not noche else 50,-260),(168,79.6,2),'t_ciu',.05);c((0,40,-280),(500,300,2),'nch',.05)
    e.ob=31;[c((cx+sg*(w+.8),ym,ZB+.6),(1.3,hh+2,1.4),'bla') for sg in(1,-1)];c((cx,y1+.9,ZB+.6),(w+2,1.2,1.4),'bla');c((cx,y0-1.2,ZB+1.6),(w+3.4,1.1,2.8),'bla',.3);[c((cx+x*w,ym,ZB-1.),(.75,hh,.7),'bla') for x in(-.34,.34)];c((cx,y0+hh*1.42,ZB-1.),(w,.5,.6),'bla')
    if not noche: # veneciana a medio recoger
        for i in range(7):c((cx,y1-1.2-i*1.35,ZB+1.4),(w-.6,.16,1.),'cre',.05)
        for x in(-.6,.6):e.grupo();e.cap((cx+x*w,y1,ZB+2.),(cx+x*w,y1-10,ZB+2.),.12,.12,'bla')
def paredes(e,fiesta):
    c=lambda p,h,m,r=.05:cj(e,p,h,m,r);e.ob=20;e.fl=1;W=33.;y0,y1=25.,61.
    e.grupo();e.caja((0,41,ZB-3),(90,41,3),'t_mur',.05);k=e.L[-1][1];e.caja((0,(y0+y1)/2,ZB-3),(W,(y1-y0)/2,6),None,.05,-.01);e.L[-1][1]=k
    e.ob=21;c((-88,40,30),(3,42,100),'t_mur');e.ob=22;c((88,40,30),(3,42,100),'t_mur');e.ob=23;c((0,-2,30),(94,2,110),'t_ter');e.ob=24;c((0,82,30),(94,3,110),'cre');e.ob=25;c((0,40,132),(94,42,2),'t_mur')
    e.ob=26;c((0,1.6,ZB+.5),(85,1.6,.6),'ver2',.2);c((0,20.4,ZB+.4),(85,.8,.7),'mad',.2)
    for sg in(1,-1):c((sg*84.4,1.6,30),(.6,1.6,95),'ver2',.2);c((sg*84.5,20.4,30),(.7,.8,95),'mad',.2)
    c((0,77.4,ZB+1),(85,1.4,1.2),'bla',.4)
    if not fiesta:
        for x in(-46,0,46):
            for z in(-26,16,58):c((x,78.6,z),(12,.5,5.4),'pnl',.2);c((x,78.9,z),(12.8,.4,6.2),'bla',.2)
    ventana(e,fiesta)
    e.ob=32;c((0,70.2,ZB+1),(35,3.6,.8),'mao',.3);c((0,70.2,ZB+1.7),(34,2.95,.4),'t_rot',.03)
def armario(e,p,w,h,n,s): # estanteria metalica con archivadores
    e.grupo();e.caja(p+V(0,h/2,-3.),(w,h/2,.4),'gro',.1);[(e.grupo(),e.caja(p+V(sg*w,h/2,0),(.5,h/2,3.4),'gri',.15)) for sg in(1,-1)];dy=(h-1.)/n
    for i in range(n+1):e.grupo();e.caja(p+V(0,.6+i*dy,0),(w,.45,3.4),'gri',.1)
    r=rg(s)
    for i in range(n):
        x=-w+.9
        while x<w-3.4:
            m=int(min((w-1-x)//2.15,r.integers(3,7)));x+=carpetas(e,p+V(x,1.1+i*dy,.2),m,s*10+i+int(x*3)+90,esc=min(1.,(dy-1.6)/9.6)) if m>0 else 9;x+=r.uniform(.3,2.2)
def plotter(e,p,w=0.):
    R_=ry(w);c=lambda q,h,m,r=.3:(e.grupo(),e.caja(p+R_@V(*q),h,m,r,0,R_));[c((sg*9,6,0),(.8,6,2.6),'gro') for sg in(1,-1)];c((0,14,0),(12,3.2,4.2),'gri',.8);c((0,17.6,-.5),(11.6,.6,3.2),'neg',.4);c((9.6,16.4,3.),(2.,1.3,1.6),'neg',.3);c((9.6,17,4.5),(1.3,.6,.2),'l_v',.1);c((-1.2,13.2,4.2),(9,.4,.4),'neg',.1)
def reloj(e,p,seg,R_=I3,r=6.):
    """seg: segundos de reloj desde las 12"""
    e.grupo();e.cil(p,r*1.12,r*1.12,.7,'mao',0,R_@rx(PI/2),.4);e.grupo();e.cil(p+R_@V(0,0,.9),r,r,.4,'bla',0,R_@rx(PI/2),.1)
    for i in range(12):a=i*PI/6;d=V(S(a),C(a),0);k=.17 if i%3==0 else .1;e.grupo();e.cap(p+R_@(d*r*(.88-k)+V(0,0,1.45)),p+R_@(d*r*.88+V(0,0,1.45)),.22,.22,'neg')
    h=seg/43200*2*PI;m=(seg%3600)/3600*2*PI;s=np.floor(seg%60)/60*2*PI
    for a,l,w,mt in((h,.52,.36,'neg'),(m,.8,.27,'neg'),(s,.84,.14,'roj')):d=V(S(a),C(a),0);e.grupo();e.cap(p+R_@(-d*.7+V(0,0,1.7)),p+R_@(d*l*r+V(0,0,1.7)),w,w*.7,mt)
SILLAS=dict(bernal=(-52,-28,.42),riano=(33,-28,-.22),sergio=(62,-22,-.62),maria=(-62,20,.95),eli=(64,24,-.95))
def oficina():
    e=Esc2();paredes(e,0);c=lambda p,h,m,r=.1:cj(e,p,h,m,r)
    e.fl=0;e.ob=33;armario(e,V(-52,0,ZB+5),12,42,4,3);e.ob=34;armario(e,V(55,0,ZB+5),17,42,4,5)
    e.fl=1;e.ob=35;c((-76.,46,ZB+1),(8.4,6.2,.6),'mao',.3);c((-76.,46,ZB+1.6),(7.7,5.6,.3),'t_map',.03)
    reloj(e,V(0,0,0),0) if 0 else None
    # paredes laterales: corcho, planos, puerta, carteles
    R1=ry(PI/2);e.ob=36;e.grupo();e.caja((-84.2,44,-22),(.6,10.6,16.4),'mad',.3);e.grupo();e.caja((-83.6,44,-22),(15.4,9.8,.3),'t_cor',.03,0,R1)
    e.grupo();e.caja((-84.2,24,34),(.8,24,11),'mao',.2);e.grupo();e.caja((-83.6,22.6,34),(.7,22.4,9.8),'puer',.2);e.grupo();e.esf((-82.4,22,26.4),(.9,.9,.9),'oro')
    R2=ry(-PI/2)
    for z,m in((-24,'t_pla'),(14,'t_pl2')):e.grupo();e.caja((84.2,44,z),(.6,11.4,17.4),'mao',.3);e.grupo();e.caja((83.6,44,z),(16.4,10.4,.3),m,.03,0,R2)
    # escritorios
    escri(e,40,*SILLAS['bernal'],'t_pia',-1,0,13.);escri(e,41,*SILLAS['riano'],'t_pdo',-1,1,12.,1);escri(e,42,*SILLAS['sergio'],'t_pta',1,2,12.,1);escri(e,43,*SILLAS['maria'],'t_pta',1,3,12.,1);escri(e,44,*SILLAS['eli'],'t_pdo',-1,1,12.,1)
    q=lambda n,u,v,y=0.:V(SILLAS[n][0],0,SILLAS[n][1])+ry(SILLAS[n][2])@V(u,YT+y,v)
    e.ob=45;mancuerna(e,q('bernal',4.2,14.0,1.35),ry(.9));p=q('bernal',.4,14.4);e.grupo();e.cil(p+V(0,2.1,0),1.15,1.35,2.1,'neg',0,None,.3);e.grupo();e.cil(p+V(0,4.5,0),1.4,1.2,.4,'roj',0,None,.2) # batido
    for n,u in(('maria',-.8),('eli',.8),('riano',5.4)):telefono(e,q(n,u,14.4),SILLAS[n][2]+PI,desc=n=='maria')
    e.ob=46;p=q('riano',-6.2,14.6);e.grupo();e.cil(p+V(0,.9,0),.9,1.05,.9,'bla',0,None,.1);planta(e,q('eli',10.,14.4,0),.36,5);planta(e,q('maria',-10.,14.4,0),.36,6)
    # mesa de planos, delante de la ventana
    e.ob=47;c((-1,YT-.5,-41),(20,.5,6.4),'mes',.3);[c((-1+x,6.4,-41+z),(.8,6.4,.8),'gro') for x in(-18,18) for z in(-5,5)];c((-1,YT-1.6,-41),(19,.6,5.6),'mao',.2)
    e.grupo();e.caja((-6,YT+.12,-41),(11.5,5.4,.12),'t_pla',.02,0,PX);e.grupo();e.caja((11,YT+.16,-40.4),(7.4,4.8,.12),'t_pl2',.02,0,ry(.22)@PX);[(e.grupo(),e.cap((-17+i*2.2,YT+.9+.2*i,-44.6),(-8+i*2,YT+.9+.2*i,-45.2),.85,.85,('pap','azu','pap')[i])) for i in range(3)];e.grupo();e.cil((16,YT+1.,-44),.9,1.,1.,'roj',0,None,.1)
    e.ob=48;plotter(e,V(-77,0,-40),.55)
    e.ob=49;planta(e,V(37,0,-54),1.35,2);planta(e,V(-79,0,58),1.4,3);planta(e,V(78,0,-50),1.3,4)
    e.ob=50;c((-80,13,2),(3.6,13,9),'gri',.3);[c((-76.2,4+k*6.2,2),(.3,2.7,8.2),'gri',.1) for k in range(4)];[(e.grupo(),e.caja((-75.6,5.4+k*6.2,2),(.3,.4,1.6),'neg',.1)) for k in range(4)];carpetas(e,V(-80,26,8),6,9,ry(PI/2))
    e.ob=51;e.grupo();e.cil((79,4.,46),2.6,3.4,4.,'neg',0,None,.2);[(e.grupo(),e.esf((79+C(i*2.4)*1.6,8.2+.5*(i%2),46+S(i*2.4)*1.6),1.1,'pap')) for i in range(6)]
    return e
def pasillo():
    e=Esc2();c=lambda p,h,m,r=.08:cj(e,p,h,m,r);e.fl=1;W=26.;H=54.;Z0,Z1=-262.,70.;zc,hz=(Z0+Z1)/2,(Z1-Z0)/2
    e.ob=20;c((0,-2,zc),(W+4,2,hz),'t_ter');e.ob=21;c((0,H+2,zc),(W+4,2,hz),'cre')
    for sg,o in((1,22),(-1,23)):e.ob=o;c((sg*(W+2),H/2,zc),(2,H/2+1,hz),'t_mur');c((sg*(W-.1),7.5,zc),(.35,7.5,hz),'t_azu');c((sg*(W-.2),15.6,zc),(.7,.7,hz),'mad',.2);c((sg*(W-.3),H-1.4,zc),(.8,1.4,hz),'bla',.3)
    e.ob=24;c((0,H/2,Z0-2),(W+4,H/2+2,2),'t_mur');c((0,H/2,Z1+2),(W+4,H/2+2,2),'t_mur');c((0,30,Z1-.4),(13.5,15.5,.6),'bla',.3);c((0,30,Z1-.9),(12.4,14.4,.4),'cris',.1);c((0,30,Z1-1.4),(.6,14.4,.4),'bla',.1);c((0,30,Z1-1.4),(12.4,.5,.4),'bla',.1);c((0,7.5,Z1-.2),(W,7.5,.4),'t_azu')
    for z in range(-240,70,38):e.ob=25;c((0,H-.2,z),(9,.5,5),'pnl',.2);c((0,H,z),(10,.4,6),'bla',.2)
    # puerta del fondo con el letrero
    e.ob=26;c((0,18,Z0+.6),(15,18.6,1.2),'mao',.3)
    for sg in(1,-1):c((sg*6.9,17.4,Z0+1.8),(6.4,17,.8),'puer',.2);c((sg*6.9,24,Z0+2.6),(4.2,8,.3),'cris',.1);e.grupo();e.cap((sg*1.6,13,Z0+3.4),(sg*1.6,19,Z0+3.4),.45,.45,'oro')
    c((0,43.6,Z0+1.),(20.6,7.9,.8),'mao',.3);c((0,43.6,Z0+1.8),(19.6,6.9,.4),'t_car',.03);[(e.grupo(),e.cap((x,52.5,Z0+1),(x,52.2,Z0+5),.3,.3,'oro'),e.grupo(),e.cil((x,51.4,Z0+5.4),1.5,.7,1.,'oro',0,None,.2)) for x in(-10,10)]
    pl=['t_pp1','t_pp2','t_pp3','t_pp4'];k=0
    for z in(-216,-160,-104,-48,8):
        for sg in(1,-1):
            zz=z+(14 if sg<0 else -6);e.ob=30+k%8;c((sg*(W-.3),17.6,zz),(.9,18.,8.6),'mao',.2);c((sg*(W-.9),17,zz),(.8,17,7.4),'puer',.2);c((sg*(W-1.7),23,zz),(.3,7,4.6),'cris' if (k*7)%3 else 'cri',.1);e.grupo();e.esf((sg*(W-2.2),16,zz+sg*5.6),.8,'oro');e.grupo();e.caja((sg*(W-.8),39.6,zz),(6.6,2.4,.4),pl[k%4],.03,0,ry(-sg*PI/2));k+=1
    r=rg(3)
    for i,z in enumerate((-188,-132,-76,-20,36)):
        for sg in(1,-1):
            zz=z+(12 if sg<0 else -8);e.ob=40+i;m=('t_pla','t_map','t_cor','t_pl2')[(i*2+(sg>0))%4];c((sg*(W-.4),32,zz),(.6,7.4,10.4),'mao',.3);e.grupo();e.caja((sg*(W-1.),32,zz),(9.6,6.6,.3),m,.03,0,ry(-sg*PI/2))
            if (i+(sg>0))%2:planta(e,V(sg*(W-4.6),0,zz),1.05,i+3)
            else:c((sg*(W-4),7.6,zz),(3.2,.8,8),'mad',.3);[c((sg*(W-4),3.6,zz+z2),(2.6,3.6,.6),'gro') for z2 in(-6,6)]
    e.ob=46;[(e.grupo(),e.cap((sg*(W-2.2),12,z),(sg*(W-2.2),18,z),1.5,1.5,'roj'),e.grupo(),e.cap((sg*(W-2.2),19.4,z),(sg*(W-2.6),20.4,z+1.6),.4,.3,'neg')) for sg,z in((1,-88),(-1,-28),(1,24),(-1,-196))]
    return e
def naranjo(e,p,s,k=1.):
    r=rg(s);e.grupo();e.cil(p+V(0,3.4,0)*k,5.4*k,6.*k,3.4*k,'pie',0,None,.3);e.grupo();e.cap(p+V(0,6,0)*k,p+V(.6,21,0)*k,1.5*k,1.1*k,'caf');e.grupo();c=p+V(.6,29,0)*k
    for i in range(15):a=i*2.4;h=r.uniform(-6,7.5);w=8.6*np.sqrt(max(.1,1-(h/9.5)**2));e.esf(c+V(C(a)*w*.75,h,S(a)*w*.75)*k,r.uniform(3.6,5.2)*k,'ho1' if i%3 else 'ho2',.6)
    for i in range(24):a=i*2.399;h=r.uniform(-8,8);w=12.4*np.sqrt(max(.1,1-(h/11.5)**2));e.grupo();e.esf(c+V(C(a)*w,h,S(a)*w)*k,1.15*k,'nar')
def farola(e,p):
    e.grupo();e.cil(p+V(0,1.6,0),2.2,1.5,1.6,'hie',0,None,.3);e.cap(p+V(0,3,0),p+V(0,37,0),.8,.6,'hie',.3);e.grupo();e.cap(p+V(-6,36,0),p+V(6,36,0),.45,.45,'hie');[(e.grupo(),e.cil(p+V(sg*6,40,0),1.5,2.4,3.,'fan',0,None,.3),e.grupo(),e.cil(p+V(sg*6,43.8,0),2.9,.6,.9,'hie',0,None,.2),e.grupo(),e.cap(p+V(sg*6,36,0),p+V(sg*6,37,0),.9,1.2,'hie')) for sg in(1,-1)]
def calle():
    e=Esc2();c=lambda p,h,m,r=.1:cj(e,p,h,m,r);e.fl=1;e.ob=20;c((-60,88,-460),(440,208.4,2),'t_tar',.03);c((820,88,-461),(440,208.4,2),'t_tar',.03);e.ob=21;c((0,-2,-60),(400,2,220),'t_ter',.05)
    X=58.;Z=-70.;e.ob=22;c((X,46,Z-20),(74,46,20),'cre',.3);c((X,8,Z+.6),(74.6,8,.8),'pie',.2) # fachada blanca y albero
    e.ob=23
    for y in(46,92):c((X,y,Z+.8),(75,1.3,1.6),'alb',.4)
    for sg in(1,-1):c((X+sg*72.6,46,Z+.8),(2.6,46,1.4),'alb',.2)
    c((X,95.4,Z-18),(77,2.2,22),'teja',.6);[(e.grupo(),e.cil((X-75+i*4.1,97.4,Z+1.5),1.5,1.5,3.6,'teja',0,rx(PI/2),.3)) for i in range(37)]
    for x in(-54,-31,31,54):
        for y in(26,69):
            e.ob=24;c((X+x,y,Z+.9),(7.4,11.4,1.2),'alb',.3);c((X+x,y,Z+1.5),(5.8,9.8,1.),'ven',.1);[c((X+x+u,y,Z+2.6),(.5,9.8,.3),'mao',.05) for u in(-5.6,0,5.6)];[c((X+x,y+u,Z+2.6),(5.8,.45,.3),'mao',.05) for u in(-3.4,3.4)]
            if y>50:c((X+x,y-12.4,Z+4.),(8.8,.7,3.6),'pie',.2);[(e.grupo(),e.cap((X+x+u,y-12,Z+7),(X+x+u,y-5.6,Z+7),.28,.28,'hie')) for u in np.arange(-8.4,8.5,2.1)];c((X+x,y-5.4,Z+7),(8.8,.35,.35),'hie',.1);[(e.grupo(),e.esf((X+x+u,y-9.6,Z+7.6),(1.6,1.2,1.),'ho1'),e.grupo(),e.esf((X+x+u,y-8.6,Z+8.),.9,'cor')) for u in(-6.4,-2.2,2.2,6.4)]
            else:[(e.grupo(),e.cap((X+x+u,y-10,Z+3.6),(X+x+u,y+10,Z+3.6),.28,.28,'hie')) for u in(-4.4,-2.2,0,2.2,4.4)]
    e.ob=25;c((X,16,Z+1.4),(15.4,17,2.2),'alb',.4);e.grupo();e.cil((X,33,Z+1.4),15.4,15.4,2.2,'alb',0,rx(PI/2),.4) # portada
    c((X,17,Z+3.0),(11.4,17.6,1.6),'mao',.2)
    for sg in(1,-1):c((X+sg*5.5,17,Z+4.),(5.,17,.6),'puer',.2);[c((X+sg*5.5,9+k*12.4,Z+4.8),(3.6,4.4,.4),'mao',.3) for k in(0,)];c((X+sg*5.5,24,Z+4.8),(3.6,7.6,.3),'cris',.1);e.grupo();e.cap((X+sg*1.3,13,Z+5.6),(X+sg*1.3,18,Z+5.6),.45,.45,'oro')
    c((X,57.6,Z+2.2),(22.,8.4,1.),'mao',.4);c((X,57.6,Z+3.1),(21.,7.3,.5),'t_car',.03);[(e.grupo(),e.cap((X+x,67.9,Z+2),(X+x,67.4,Z+8),.4,.4,'oro'),e.grupo(),e.cil((X+x,66.4,Z+8.6),2.,.9,1.2,'oro',0,None,.2)) for x in(-12,12)]
    [c((X,.8+k*.9,Z+12-k*3.),(18-k*2,.9,6),'pie',.2) for k in range(2)];[(e.grupo(),e.cil((X+sg*17.4,20,Z+5.),1.3,2.1,2.8,'fan',0,None,.3),e.grupo(),e.cil((X+sg*17.4,23.4,Z+5),2.5,.5,.8,'hie',0,None,.2),e.grupo(),e.cap((X+sg*17.4,17,Z+5),(X+sg*17.4,15,Z+2),.5,.5,'hie')) for sg in(1,-1)]
    e.fl=0;e.ob=26;naranjo(e,V(X-34,0,Z+24),4);naranjo(e,V(X+36,0,Z+24),7);naranjo(e,V(-44,0,Z+34),9,1.1);e.ob=27;farola(e,V(-14,0,-34));farola(e,V(-96,0,-46));farola(e,V(118,0,-30))
    e.ob=28;c((-70,5.6,-40),(11,.7,3.),'mad',.2);[c((-70+x,2.8,-40),(.6,2.8,2.6),'hie') for x in(-9,9)];c((-70,10.4,-43),(11,1.6,.5),'mad',.2)
    e.fl=1;e.ob=29;c((-150,7,-96),(130,1.4,1.4),'pie',.3);[(e.grupo(),e.cil((-280+i*6.,3.4,-96),.8,1.1,3.2,'pie',0,None,.3)) for i in range(44)]
    return e
# ------------------------------------------------------------------ la fiesta
def platoo(e,p,r=3.2,m='bla'):e.grupo();e.cil(p+V(0,.25,0),r*.62,r,.25,m,0,None,.12);e.grupo();e.toro(p+V(0,.5,0),r*.92,.18,'oro' if m=='bla' else m)
def gamba(e,p,a,k=1.,m='gam'):
    e.grupo();n=6;P_=[p+ry(a)@V(C(.3+i*.62)*1.25*k,S(.3+i*.62)*.35*k+.35,S(.3+i*.62)*1.25*k-1.) for i in range(n)]
    for i in range(n-1):e.cap(P_[i],P_[i+1],(.62-.07*i)*k,(.55-.07*i)*k,m if i%2 else 'gav',.1)
    e.cap(P_[0],P_[0]+ry(a)@V(.5,.3,-.9)*k,.6*k,.25*k,m,.2);e.esf(P_[0]+ry(a)@V(.35,.45,-.35)*k,.17*k,'neg')
def botella(e,p,m,et,cap,h=1.):
    k=.80;h=h*k;e.grupo();e.cil(p+V(0,3.1*h,0),1.55*k,1.55*k,3.1*h,m,.0,None,.35);e.cap(p+V(0,6.2*h,0),p+V(0,7.6*h,0),1.3*k,.62*k,m,1.2);e.cap(p+V(0,7.6*h,0),p+V(0,9.8*h,0),.60*k,.55*k,m,.3);e.grupo();e.cil(p+V(0,3.*k,0),1.68*k,1.68*k,1.35*k,et,0,None,.1);e.grupo();e.cil(p+V(0,9.2*h,0),.74*k,.70*k,1.0*k,cap,0,None,.15)
def copa(e,p,R_=I3,liq='cav',niv=.62):
    q=lambda *v:p+R_@V(*v);ob=e.ob;fl=e.fl;e.fl=3;e.grupo();e.cil(q(0,.12,0),1.35,1.25,.12,'pla',0,R_,.08);e.cap(q(0,.2,0),q(0,2.5,0),.2,.22,'pla',.4);e.cil(q(0,4.9,0),.75,1.22,2.4,'pla',.5,R_,.12)
    if niv>.03:e.fl=1;e.grupo();h=2.2*niv;e.cil(q(0,2.75+h,0),.62,.62+.42*niv,h,liq,0,R_,.06);e.grupo();e.cil(q(0,2.75+2*h,0),.62+.42*niv,.6+.42*niv,.1,'esp' if liq=='cav' else liq,0,R_,.05)
    e.ob=ob;e.fl=fl
LUC=[]
def arbol(e,p):
    e.ob=60;e.fl=0;e.grupo();e.cil(p+V(0,3,0),4.4,5.4,3,'roj',0,None,.4);e.grupo();e.cap(p+V(0,5,0),p+V(0,14,0),1.6,1.4,'caf');r=rg(11)
    for k in range(9):
        y=11+k*5.2;R_=16.5*(1-k/9.6);e.grupo();e.cil(p+V(0,y+2.4,0),R_*.80,R_*.28,3.2,'ho2',1.2,None,.6);n=max(5,int(R_*1.1))
        for i in range(n):a=i*2*PI/n+k*.6;q=p+V(C(a)*R_*.62,y+1.4,S(a)*R_*.62);e.cap(q,p+V(C(a)*R_,y-1.6+r.uniform(-.5,.5),S(a)*R_),1.7,.55,'ho1' if i%3 else 'ho2',.9)
    MB=['roj','oro','azu','cor','pla']
    for k in range(34):
        t=k/34;y=11+t*42;R_=16.*(1-(y-11)/50);a=k*2.399;q=p+V(C(a)*R_*.93,y,S(a)*R_*.93)
        if S(a)>-.5:e.grupo();e.esf(q,1.25,MB[k%5]);e.grupo();e.cap(q+V(0,1.1,0),q+V(0,1.6,0),.3,.3,'oro')
    for k in range(46):
        t=k/46;y=10+t*44;R_=17.*(1-(y-10)/52);a=k*1.35+.4
        if S(a)>-.4:LUC.append((p+V(C(a)*R_*.98,y,S(a)*R_*.98),.62,k))
    e.fl=1;e.grupo();c=p+V(0,60.5,0);[e.cap(c,c+V(S(i*2*PI/5)*3.6,C(i*2*PI/5)*3.6,0),1.15,.25,'l_a',.4) for i in range(5)];e.fl=0
    for x,z,h,m,m2 in((8,12,3.,'cor','oro'),(-7,13,3.8,'azu','pla'),(14,7,2.4,'ver','roj'),(1,16,2.2,'mor','oro')):e.grupo();e.caja(p+V(x,h,z),(h*1.1,h,h*.9),m,.3);e.grupo();e.caja(p+V(x,h,z),(h*.18,h*1.03,h*.93),m2,.1);e.grupo();[e.esf(p+V(x+s_*h*.35,h*2.1,z),(h*.4,h*.24,h*.25),m2,.3) for s_ in(1,-1)]
GUI_=[]
def fiesta():
    e=Esc2();paredes(e,1);c=lambda p,h,m,r=.1:cj(e,p,h,m,r);e.fl=0;e.ob=33;armario(e,V(60,0,ZB+5),17,42,4,5)
    R1=ry(PI/2);e.fl=1;e.ob=36;e.grupo();e.caja((-84.2,44,-10),(.6,10.6,16.4),'mad',.3);e.grupo();e.caja((-83.6,44,-10),(15.4,9.8,.3),'t_cor',.03,0,R1);R2=ry(-PI/2)
    for z,m in((-24,'t_pla'),(14,'t_pl2')):e.grupo();e.caja((84.2,44,z),(.6,11.4,17.4),'mao',.3);e.grupo();e.caja((83.6,44,z),(16.4,10.4,.3),m,.03,0,R2)
    c((61,53,ZB+1),(17,6.6,.7),'oro',.4);c((61,53,ZB+1.7),(16.2,5.8,.3),'t_f27',.03);arbol(e,V(-62,0,-40))
    # mesa larga con mantel
    e.ob=50;e.fl=0;L,D=37.,8.;c((0,YT-.5,0),(L,.5,D),'man',.3);c((0,8.4,D-.1),(L+.2,5.,.5),'man',.3);c((0,8.4,-D+.1),(L+.2,5.,.5),'man',.3);[c((sg*L,8.4,0),(.5,5.,D),'man',.3) for sg in(1,-1)];[(e.grupo(),e.cap((-L+i*3.1,YT-1,D+.3),(-L+i*3.1,4.,D+.9),.45,.95,'man',.8)) for i in range(25)];c((0,YT-1.2,D+.5),(L+.4,.4,.4),'oro',.2)
    e.grupo();e.caja((0,YT+.05,0),(30,3.2,.06),'t_cam',.02,0,PX)
    t=lambda x,z,y=0:V(x,YT+y,z);r=rg(6);p=t(-13,2.6);e.ob=51;e.grupo();e.cil(p+V(0,.35,0),3.4,5.0,.35,'pla',0,np.diag([1,1,1.35]),.15);e.grupo();e.esf(p+V(0,.7,0),(4.,.6,2.7),'lec')
    for i in range(15):a=i*2.4;q=np.sqrt(i/15);gamba(e,p+V(C(a)*3.1*q,.75+.75*(1-q),S(a)*1.9*q),a+r.uniform(-.4,.4),.92)
    e.ob=52;p=t(11.5,2.4);platoo(e,p,3.6,'azu')
    for i in range(13):a=i*2.4;q=np.sqrt(i/13)*2.7;e.grupo();e.esf(p+V(C(a)*q,.75+.02*i,S(a)*q),(1.25,.16,.8),'jam',0,ry(a)@rz(.12));e.grupo();e.esf(p+V(C(a)*q+.3,.86+.02*i,S(a)*q),(.8,.13,.2),'gra',0,ry(a)@rz(.12))
    e.ob=53
    for x in(-25,24):p=t(x,3.4);e.grupo();e.caja(p+V(0,.35,0),(3.4,.35,2.5),'mad',.2,0,ry(.3));[(e.grupo(),e.caja(p+ry(.3)@V(-2.1+i*.95,1.3,.2+.2*(i%2)),(.36,.95,1.3),'que',.1,0,ry(.3)@rz(.25)),e.grupo(),e.caja(p+ry(.3)@V(-2.1+i*.95,1.3,1.6+.2*(i%2)),(.38,1.,.16),'coq',.05,0,ry(.3)@rz(.25))) for i in range(5)]
    e.ob=54
    for x,z,m in((-3.4,4.6,'cob'),(19,-3.6,'tur2'),(-20,-3.8,'cob'),(31,2.,'cob'),(-32,1.6,'tur2')):p=t(x,z);platoo(e,p,2.3,m);[(e.grupo(),e.esf(p+V(C(i*2.4)*1.4*np.sqrt(i/9),.8+.1*(i%2),S(i*2.4)*1.4*np.sqrt(i/9)),.52,('oli','uva','coq')[int(abs(x))%3])) for i in range(10)]
    for x in(4.4,-7.8):p=t(x,-3.8);platoo(e,p,2.6);[(e.grupo(),e.caja(p+V(-1.2+.85*(i%4),.8+.62*(i//4),.3*(i%2)),(.38,.3,1.2),('tur','cho')[i%2],.08,0,ry(.4))) for i in range(7)]
    e.ob=55;p=t(0,.2);e.grupo();e.cil(p+V(0,.8,0),1.8,2.2,.8,'oro',0,None,.2)
    for i in range(9):a=i*2*PI/9;e.grupo();e.esf(p+V(C(a)*1.7,1.8+.3*(i%2),S(a)*1.7),(1.5,.3,.7),'roj' if i%3 else 'ho1',0,ry(-a)@rz(.35))
    for x in(-5.6,5.8,-19,18.4):q=t(x,.2);e.grupo();e.cil(q+V(0,.3,0),1.2,.9,.3,'oro',0,None,.1);e.grupo();e.cil(q+V(0,2.,0),.6,.56,1.7,'roj',0,None,.12)
    e.ob=56;botella(e,t(-29,-3),'bov','cav','oro',.85);botella(e,t(28,-3.6),'bov','cav','oro',.85);botella(e,t(-10,-5),'bot','esp','roj',.82);botella(e,t(13.,-4.6),'boa','esp','oro',.8)
    # guirnalda del mantel y espumillon de la sala
    n=8;r=rg(31);e.ob=57
    for k in range(n):
        a=V(-L+k*2*L/n,YT-1.4,D+1.);b=V(-L+(k+1)*2*L/n,YT-1.4,D+1.);P_=cate(a,b,3.6,9);e.grupo()
        for p,q in zip(P_[:-1],P_[1:]):e.cap(p,q,.62,.62,'ho1',.15);u=r.normal(size=3)*.8;e.cap(p-u,p+u,.28,.16,'ho2')
        for j,p in enumerate(P_[1:-1]):
            if j%2:e.grupo();e.esf(p+V(0,-.5,.5),.55,('oro','roj')[j//2%2])
            else:LUC.append((p+V(0,-.55,.6),.36,j*3+k*5))
    for k in range(n+1):p=V(-L+k*2*L/n,YT-1.4,D+1.5);e.grupo();[e.esf(p+V(s_*1.0,.25,0),(1.05,.62,.4),'roj',.2,rz(s_*.35)) for s_ in(1,-1)];e.grupo();e.esf(p+V(0,.1,.35),.42,'oro')
    e.fl=1;r=rg(9)
    for a,b,cc,m in(((-84,74,ZB+3),(-37,75.4,ZB+4),7,'oro'),((-37,75.4,ZB+4),(0,75.6,ZB+4),.8,'roj'),((0,75.6,ZB+4),(37,75.4,ZB+4),.8,'roj'),((37,75.4,ZB+4),(84,74,ZB+3),7,'oro')):
        P_=cate(a,b,cc,20);e.ob=58;e.grupo()
        for p,q in zip(P_[:-1],P_[1:]):e.cap(p,q,1.1,1.1,'ho1',.2);u=r.normal(size=3)*1.5;e.cap(p-u,p+u,.45,.25,m)
    for sg in(1,-1):
        for z0 in(-55,5,65):P_=cate((sg*83,72,z0),(sg*83,72,z0+60),7,16);e.grupo();[e.cap(p,q,1.1,1.1,'ho1',.2) for p,q in zip(P_[:-1],P_[1:])]
    for x0 in(-60,-20,20,60): # guirnaldas de bombillas que cruzan el techo
        P_=cate((x0,79,ZB+4),(x0*.8,79,70),9,15);e.ob=59;e.grupo();[e.cap(p,q,.22,.22,'ho2',.1) for p,q in zip(P_[:-1],P_[1:])];GUI_.extend(p-V(0,1.2,0) for p in P_[1:-1])
    for a,b,cc in(((-84,72,ZB+5),(-37,73,ZB+6),8),((37,73,ZB+6),(84,72,ZB+5),8)):GUI_.extend(p-V(0,1.4,0) for p in cate(a,b,cc,12)[1:-1])
    # globos
    r=rg(4)
    for i in range(18):
        sg=1 if i%2 else -1;p=V(sg*r.uniform(40,78),r.uniform(58,74),r.uniform(-50,10));m=('oro','roj','azu','cor','tur2','pla')[i%6];e.ob=62+i%6;e.grupo();e.esf(p,(3.6,4.3,3.6),m);e.cap(p-V(0,4.2,0),p-V(0,4.8,0),.5,.3,m);e.grupo();e.cap(p-V(0,4.8,0),p-V(.6,15,0),.10,.10,'bla')
    return e
def bombillas(e,t):
    e.fl=1;e.ob=16;M_=('l_r','l_a','l_v','l_z','l_m')
    for p,r,i in [(p,.95,i) for i,p in enumerate(GUI_)]+LUC:
        on=S(t*2.6+i*1.7)+.55*S(t*1.1+i*.9);e.grupo();e.esf(p,r*(1. if on>-.5 else .72),M_[i%5] if on>-.5 else 'mao')
def llamas(e,t):
    e.fl=1;e.ob=17
    for i,x in enumerate((-5.6,5.8,-19,18.4)):q=V(x,YT+3.9,.2);k=S(t*11+i*2)*.12+S(t*17.3+i)*.08;e.grupo();e.cap(q,q+V(k,1.0+.15*S(t*13+i),0),.36,.10,'lla',.3)
    e.fl=0
