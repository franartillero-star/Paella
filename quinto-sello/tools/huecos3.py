"""Version 3: ventanas, puertas, escaparates, barandas y carteles (casillas de 48x80 px = 1,5 x 2,5 casillas del mundo).
gfx3/huecos.dat (color y recorte) y gfx3/huecos_l.dat (cristal que se enciende de noche). H[nombre]=(columna,fila)"""
import os,json,numpy as np
from PIL import Image,ImageDraw
from texturas3 import brocha,hx,SAL
W,Z,NC=48,80,16;L=[];c_=lambda s:hx(s)
def k(c,f):return tuple(int(max(0,min(255,v*f))) for v in c)
class P:
    def __init__(s):s.i=Image.new('RGBA',(W,Z));s.l=Image.new('L',(W,Z));s.d=ImageDraw.Draw(s.i);s.e=ImageDraw.Draw(s.l)
    def r(s,x,y,w,h,c):
        if w<1 or h<1:return
        s.d.rectangle((x,y,x+w-1,y+h-1),fill=(*c,255));s.e.rectangle((x,y,x+w-1,y+h-1),fill=0)
    def g(s,x,y,w,h,c=(58,78,98),luz=255,refl=1): # cristal
        for j in range(h):f=1.25-.55*j/max(1,h);s.d.line((x,y+j,x+w-1,y+j),fill=(*k(c,f),255))
        s.e.rectangle((x,y,x+w-1,y+h-1),fill=luz)
        if refl and w>4:
            for a in range(0,h-2):
                q=x+w-2-int(a*.6)
                if x<q<x+w-1:s.d.point((q,y+a),fill=(*k(c,1.9),255))
    def ln(s,p,c,w=1):s.d.line(p,fill=(*c,255),width=w);s.e.line(p,fill=0,width=w)
    def el(s,b,c):s.d.ellipse(b,fill=(*c,255));s.e.ellipse(b,fill=0)
    def pol(s,p,c):s.d.polygon(p,fill=(*c,255));s.e.polygon(p,fill=0)
    def marco(s,x,y,w,h,c,g=2):s.r(x,y,w,g,c);s.r(x,y+h-g,w,g,k(c,.7));s.r(x,y,g,h,k(c,1.08));s.r(x+w-g,y,g,h,k(c,.82))
    def hojas(s,x,y,w,h,c,n=2,tr=1,luz=255,cr=(58,78,98)): # carpinteria con cristal
        s.r(x,y,w,h,c);a=w/n
        for i in range(n):
            X=int(x+i*a);b=int(a);H=(h-3)//(tr+1)
            for j in range(tr+1):s.g(X+2,y+2+j*H,b-3,H-2,cr,luz)
        s.ln((x,y+h-1,x+w-1,y+h-1),k(c,.6))
def n(nom):
    def d(f):p=P();f(p);L.append((nom,p));return f
    return d
BL,MD,VE,AZ,AL=c_('e8e2d4'),c_('7c4c2c'),c_('3c6c50'),c_('3c6c94'),c_('a4a8ac');HI=c_('2c2c38')
def reja(p,x,y,w,h,c=HI):
    for i in range(x,x+w+1,4):p.ln((i,y,i,y+h),c)
    p.ln((x-1,y,x+w+1,y),c);p.ln((x-1,y+h,x+w+1,y+h),c);p.ln((x-1,y+h//2,x+w+1,y+h//2),c)
def macetas(p,y,x0=8,n_=4):
    r=np.random.default_rng(y+x0)
    for i in range(n_):
        x=x0+i*8;p.r(x+1,y,6,5,c_('b0583c'));p.r(x+1,y,6,1,c_('d07850'))
        for _ in range(16):a,b=int(r.integers(-1,9)),int(r.integers(-7,1));p.r(x+a,y+b,2,1,(c_('4c8038'),c_('6ca048'),c_('3c6430'),c_('d84858'),c_('e88ca0'))[int(r.integers(5))])
def ventv(c,rj=1,ab=0): # ventana antigua de madera
    def f(p):
        p.r(8,22,32,40,k(BL,1.02));p.marco(8,22,32,40,BL,3);p.r(6,61,36,4,k(BL,.86));p.r(6,61,36,1,k(BL,1.1));p.hojas(12,26,24,34,c,2,2)
        if ab:[(p.r(x,25,8,36,c),[p.ln((x+1,y,x+6,y),k(c,.7)) for y in range(28,60,3)]) for x in(1,39)]
        if rj:reja(p,10,24,28,38)
        else:macetas(p,57,8,4)
    return f
for i,(c,r_,a) in enumerate(((VE,1,0),(AZ,0,1),(MD,1,0),(c_('5c8c8c'),0,1))):n(f'v_ven{i}')(ventv(c,r_,a))
def portonv(c):
    def f(p):
        p.r(4,16,40,64,k(BL,.96));p.el((4,4,43,43),k(BL,.96));p.r(8,24,32,56,c);p.el((8,8,39,39),c);p.ln((24,9,24,79),k(c,.5),2)
        for x in(10,26):
            for y in(26,44,62):p.marco(x,y,12,15,k(c,.82),1);p.r(x+2,y+2,8,11,k(c,1.12))
        p.g(13,13,22,9,(70,80,90));[p.ln((24,22,24+a,12),k(c,.6)) for a in(-9,0,9)];p.el((21,50,23,52),c_('e0b850'));p.r(4,77,40,3,k(BL,.7))
    return f
n('v_pue0')(portonv(MD));n('v_pue1')(portonv(c_('345c7c')));n('v_pue2')(portonv(c_('3c5c40')))
def balm(c,fl=1): # balconera modernista con guirnalda
    def f(p):
        p.r(5,8,38,72,k(BL,1.03));p.el((3,0,44,26),k(BL,1.03));p.ln((4,13,43,13),k(BL,.78));p.r(5,8,2,72,k(BL,.82));p.r(41,8,2,72,k(BL,.74));p.hojas(10,18,28,62,c,2,2);p.el((10,9,37,30),c);p.r(10,20,28,4,c);p.g(13,13,22,8,(70,90,110))
        p.ln((24,12,24,79),k(c,.6))
        if fl:p.el((18,0,29,10),k(BL,.9));p.el((20,1,27,8),k(BL,1.12));[p.el((x,4,x+4,8),k(BL,1.1)) for x in(10,14,30,34)];[p.el((x,8,x+2,10),c_('c8b070')) for x in(12,33)]
    return f
for i,c in enumerate((c_('4c6c58'),c_('7c5038'),BL,c_('4c7894'))):n(f'm_bal{i}')(balm(c))
def venm(c):
    def f(p):
        p.r(7,14,34,52,k(BL,1.03));p.r(5,10,38,5,k(BL,.96));p.r(5,10,38,1,k(BL,1.12));p.pol([(7,10),(24,1),(41,10)],k(BL,.98));p.ln((7,10,24,1),k(BL,1.14));p.r(5,65,38,5,k(BL,.86));p.hojas(12,18,24,46,c,2,2);p.el((21,4,26,9),k(BL,.78))
    return f
n('m_ven0')(venm(c_('4c6c58')));n('m_ven1')(venm(BL))
@n('m_pue')
def _(p):
    p.r(2,8,44,72,k(BL,.98));p.el((2,0,45,34),k(BL,.98));p.r(7,18,34,62,c_('5c3824'));p.el((7,5,40,34),c_('5c3824'));p.g(10,10,28,14,(90,100,100));p.r(10,24,28,2,HI)
    for x in(10,25):
        p.g(x,28,13,26,(60,74,86));[p.ln((x+a,28,x+a,54),HI) for a in(3,6,9)];[p.el((x+2,y,x+10,y+8),HI) for y in(30,42)];[p.g(x+4,y+2,5,5,(60,74,86),200,0) for y in(30,42)];p.r(x,57,13,20,k(c_('5c3824'),1.25));p.marco(x,57,13,20,k(c_('5c3824'),.8),1)
    p.ln((24,26,24,79),k(c_('5c3824'),.5),2);p.el((21,52,23,54),c_('e0b850'));p.el((26,52,28,54),c_('e0b850'));p.el((17,0,31,9),k(BL,1.12));p.el((20,2,28,7),k(BL,.84))
def venr(c,per,rj=0,pc='d4ccbc'): # ventana de barrio: aluminio y persiana
    def f(p):
        p.r(7,23,34,36,k(c,.9));p.hojas(9,25,30,32,c,2,0);q=int(32*per);p.r(9,25,30,q,c_(pc));[p.ln((9,25+y,38,25+y),k(c_(pc),.72)) for y in range(0,q,3)];p.r(5,58,38,3,c_('c8c0b0'));p.r(5,60,38,1,c_('7c746c'))
        if rj:reja(p,8,24,32,34,c_('e8e8e8') if rj==2 else HI)
    return f
for i,a in enumerate(((AL,.35),(c_('e4e4e0'),.7),(c_('6c4c38'),.2),(AL,0.,1),(c_('e4e4e0'),.5,2))):n(f'r_ven{i}')(venr(*a))
def puer(c,v=1):
    def f(p):
        p.r(8,14,32,66,k(c,.6));p.r(10,16,28,64,c);p.g(12,18,24,10,(80,96,104));p.marco(11,17,26,12,k(c,.75),1);[(p.r(13,y,22,12,k(c,1.14)),p.marco(13,y,22,12,k(c,.78),1)) for y in(34,49,64)];p.el((32,48,35,51),c_('e8d080'))
        if v:reja(p,13,18,22,10);p.r(8,77,32,3,c_('a8a094'))
    return f
for i,c in enumerate((c_('6c4028'),c_('3c5c48'),c_('585c64'),c_('7c3430'))):n(f'r_pue{i}')(puer(c))
def gar(c):
    def f(p):
        p.r(0,18,48,62,k(c,.55));p.r(2,20,44,60,c);[p.ln((2,y,45,y),k(c,.74)) for y in range(22,80,5)];[p.ln((2,y+1,45,y+1),k(c,1.14)) for y in range(22,80,5)];p.r(20,70,8,3,HI)
    return f
n('gar0')(gar(c_('9c9890')));n('gar1')(gar(c_('5c7c8c')));n('gar2')(gar(c_('8c5038')))
def venp(c,per):
    def f(p):
        p.r(3,20,42,60,k(c,.86));p.hojas(5,22,38,58,c,2,0);q=int(56*per);p.r(5,22,38,q,c_('d8d0c0'));[p.ln((5,22+y,42,22+y),k(c_('d8d0c0'),.74)) for y in range(0,q,3)]
    return f
n('p_ter0')(venp(AL,.2));n('p_ter1')(venp(c_('e4e4e0'),.55));n('p_ter2')(venp(c_('5c4c44'),0.))
@n('p_por')
def _(p):p.r(2,12,44,68,c_('b0a898'));p.r(5,16,38,64,c_('3c4048'));p.g(8,19,15,58,(76,98,108));p.g(25,19,15,58,(76,98,108));p.r(23,40,2,14,c_('d8d8d8'));p.r(14,13,20,4,c_('e8e4d8'));[p.r(36,y,3,2,c_('d8d0a0')) for y in(44,48,52)]
T_=[('b83c34','f0e0c0'),('2c7060','f0e4c8'),('e0a438','5c3420'),('34608c','f4f0e0'),('7c4c78','f4e4d0'),('e4dccc','9c3c34')]
def tienda(a,b,t): # escaparate con rotulo (trazos, sin marcas reales)
    def f(p):
        c,d=c_(a),c_(b);r=np.random.default_rng(t+3);p.r(0,6,48,74,k(c,.62));p.r(0,6,48,15,c);p.r(0,6,48,1,k(c,1.3));p.r(0,20,48,1,k(c,.5));x=6
        while x<40:w=int(r.integers(2,6));y=int(r.integers(0,2));p.r(x,10+y,w,7-y,d);(p.r(x+1,12,max(1,w-3),2,c) if w>3 else 0);x+=w+1+(r.random()<.2)*3
        p.g(3,24,42,44,(84,104,112));p.ln((24,24,24,67),k(c,.7));p.r(0,68,48,12,k(c,.8));p.r(0,68,48,1,k(c,1.2));p.ln((2,23,45,23),k(c,.4));y=67
        for i in range(7):
            x=4+i*6;q=[c_(z) for z in('d85840','e8b040','5c9c50','e0d8c0','8c5cb0','40a0a8','c87840')][int(r.integers(7))];h=int(r.integers(5,13))
            if t%3==0:p.r(x,y-h,5,h,q);p.r(x,y-h,5,1,k(q,1.3))
            elif t%3==1:p.el((x,y-6,x+5,y-1),q);p.el((x+2,y-11,x+7,y-6),k(q,1.15))
            else:p.r(x+1,y-h,3,h,q);p.r(x+2,y-h-3,1,3,k(q,.8))
        p.ln((3,50,45,50),k(c,.9))
    return f
for i,(a,b) in enumerate(T_):n(f't_esc{i}')(tienda(a,b,i))
def tpue(a):
    def f(p):c=c_(a);p.r(4,6,40,74,k(c,.62));p.r(4,6,40,15,c);p.r(4,6,40,1,k(c,1.3));p.r(8,22,32,58,k(c,.5));p.g(10,24,28,50,(84,104,112));p.r(23,24,2,50,k(c,.6));p.r(19,46,3,10,c_('e0d8c0'));p.r(12,30,8,5,c_('e8e4d4'));p.r(12,37,8,3,c_('d85840'))
    return f
for i,(a,_) in enumerate(T_):n(f't_pue{i}')(tpue(a))
n('i_alta')(lambda p:(p.r(2,18,44,26,c_('6c7078')),[p.g(4+i*11,20,9,10,(96,112,112)) for i in range(4)],[p.g(4+i*11,32,9,10,(80,98,100)) for i in range(4)]))
n('s_saet')(lambda p:(p.r(20,26,8,34,c_('8c7c68')),p.r(22,28,4,30,c_('1c1420')),p.r(18,40,12,4,c_('1c1420'))))
@n('s_arco')
def _(p):p.r(4,20,40,60,c_('9c8870'));p.el((4,4,43,43),c_('9c8870'));[p.ln((24,24,24+20*np.cos(a),24-20*np.sin(a)),c_('6c5c50')) for a in np.arange(.2,3.1,.34)];p.r(10,26,28,54,c_('3c2820'));p.el((10,12,37,40),c_('3c2820'));[p.ln((x,14,x,79),c_('2c1c18')) for x in(17,24,31)];[p.r(10,y,28,2,c_('4c4c54')) for y in(34,62)]
# ---- 3.1: modernismo del Ensanche y monumentos, dibujados mirando fotos de cada sitio
BC=c_('f6f0e2')
def arcov(c,cab=1,pers=1): # balconera de arco con persianas de librillo y cabeza de mujer o concha en la clave
    def f(p):
        p.r(5,10,38,70,BC);p.el((4,0,43,32),BC);p.r(5,10,2,70,k(BC,.8));p.r(41,10,2,70,k(BC,.72));p.r(10,18,28,62,c);p.el((9,5,38,32),c);p.g(13,10,22,12,(84,104,116))
        p.ln((24,8,24,79),k(c,.55));p.ln((13,22,35,22),k(c,.7),2)
        if pers:
            for x in(11,25):
                p.r(x,25,12,54,k(c,1.06))
                for y in range(28,77,3):p.ln((x+2,y,x+9,y),k(c,.68))
                p.r(x,50,12,2,k(c,.9))
        else:p.g(13,25,10,52,(70,90,106));p.g(26,25,10,52,(70,90,106))
        if cab:p.el((18,0,29,12),k(BC,.86));p.el((20,1,27,9),k(BC,1.03));[p.el((x,4,x+5,9),k(BC,.9)) for x in(10,33)];[p.ln((x,9,x-3*s_,16),k(BC,.84)) for x,s_ in((12,1),(36,-1))]
    return f
n('m_bal4')(arcov(c_('5c7c5c')));n('m_bal5')(arcov(c_('a07048'),0))
n('m_ven2')(lambda p:(p.r(7,14,34,52,BC),p.r(4,65,40,5,k(BC,.86)),p.r(5,9,38,6,k(BC,.96)),p.el((16,0,31,14),BC),p.el((19,3,28,11),k(BC,.82)),p.r(12,18,24,46,c_('a07048')),[p.ln((x+1,y,x+9,y),k(c_('a07048'),.66)) for x in(13,25) for y in range(21,62,3)],p.ln((24,18,24,63),k(c_('a07048'),.5))))
@n('m_ven3')
def _(p):
    p.r(9,18,30,48,BC);p.el((9,3,38,32),BC);p.r(7,65,34,5,k(BC,.86));p.r(13,20,22,44,c_('6c8c78'));p.el((13,8,34,29),c_('6c8c78'));p.g(15,20,8,42,(70,92,108));p.g(25,20,8,42,(70,92,108));p.g(17,12,14,7,(84,104,116))
@n('mir')
def _(p): # mirador de madera blanca con cristales menudos
    c=c_('f4f2ea');p.r(0,0,48,80,c);p.r(0,56,48,24,k(c,.94));p.marco(3,59,19,18,k(c,.84),1);p.marco(26,59,19,18,k(c,.84),1)
    for x in(3,14,26,37):
        p.g(x,16,8,38,(98,136,148));p.ln((x,28,x+7,28),c);p.ln((x,41,x+7,41),c);p.g(x,4,8,10,(140,176,172),255,0)
    p.r(0,54,48,2,k(c,.78));p.r(23,0,2,80,k(c,.86));p.r(0,0,48,2,k(c,.8))
@n('guir')
def _(p): # guirnalda de escayola
    c=k(BC,1.02)
    for q,o in((.74,2),(1.,0)):
        for i in range(0,49):x=i;y=18+int(22*np.sin(i/48*np.pi))+o;p.r(x,y,1,9,k(c,q))
        for x in(4,14,24,34,44):y=20+int(22*np.sin(x/48*np.pi))+o;p.el((x-5,y-4,x+5,y+8),k(c,q*(1. if x%4 else .94)));p.el((x-2,y,x+2,y+4),k(c,q*.82))
        for x in(0,42):p.el((x,8+o,x+7,20+o),k(c,q));p.r(x+2,20+o,3,26,k(c,q*.94))
@n('ay_b')
def _(p): # Asamblea, planta noble: ventana alta con persiana ocre
    c=c_('e8dcb8');g_=c_('b4b8bc');p.r(8,6,32,70,k(c,.98));p.r(8,2,32,5,g_);p.pol([(10,2),(24,0),(38,2)],g_);p.r(13,12,22,54,c_('c08848'));[p.ln((13,y,34,y),c_('a8743c')) for y in range(14,64,3)];p.r(13,48,22,18,c_('3c4450'));p.g(14,49,9,16,(64,80,92));p.g(25,49,9,16,(64,80,92));p.r(9,67,30,9,g_);[p.r(x,68,2,7,k(g_,.66)) for x in range(11,38,4)]
@n('ay_t')
def _(p): # las tres ventanillas ochavadas de arriba
    for x in(3,18,33):p.pol([(x,30),(x+3,24),(x+9,24),(x+12,30),(x+12,58),(x+9,63),(x+3,63),(x,58)],c_('b4b8bc'));p.r(x+2,29,9,30,c_('a87440'));p.r(x+2,42,9,17,c_('3c3c44'));p.ln((x+2,35,x+10,35),c_('8c5c30'))
@n('ay_s')
def _(p):g_=c_('a8acb0');p.r(8,14,32,58,g_);p.r(13,18,22,50,c_('2c343c'));p.g(14,20,9,46,(56,72,84));p.g(25,20,9,46,(56,72,84));p.r(7,72,34,4,k(g_,.8));p.r(7,11,34,4,k(g_,1.12));p.ln((14,40,34,40),g_)
n('ay_o')(lambda p:(p.el((6,20,41,55),c_('b4b8bc')),p.el((10,24,37,51),c_('f0e8cc')),p.el((13,27,34,48),c_('44586c')),p.e.ellipse((13,27,34,48),fill=220),p.ln((24,27,24,48),c_('f0e8cc'),2),p.ln((13,38,34,38),c_('f0e8cc'),2)))
@n('ay_l')
def _(p): # lucernas de la torre
    for x in(5,19,33):p.r(x,6,10,70,c_('9ca4ac'));p.r(x+2,9,6,64,c_('2c2c34'));[p.r(x+2,y,6,3,c_('d8c898')) for y in(20,34,48,62)]
@n('reloj')
def _(p):
    p.el((4,18,43,57),c_('c8b070'));p.el((7,21,40,54),c_('f8f4e4'));p.e.ellipse((7,21,40,54),fill=160)
    for a in range(12):x,y=np.cos(a*.5236),np.sin(a*.5236);p.d.line((23.5+x*13,37.5+y*13,23.5+x*15,37.5+y*15),fill=(40,36,44,255),width=1)
    p.d.line((23.5,37.5,32,34),fill=(40,36,44,255),width=2);p.d.line((23.5,37.5,20,26),fill=(40,36,44,255),width=1)
@n('sag_v')
def _(p): # ventana romanica gemela
    b=c_('e4c890');p.r(4,14,40,62,b);p.el((4,0,43,34),b)
    for x in(8,25):p.r(x,28,15,44,c_('6c4c3c'));p.el((x,20,x+14,36),c_('6c4c3c'));p.g(x+3,30,9,40,(84,96,128));p.pol([(x+3,31),(x+7,24),(x+11,31)],c_('546080'))
    p.el((18,8,29,19),c_('546080'));p.r(23,28,2,46,k(b,1.08));p.r(4,74,40,4,k(b,.8))
@n('sag_r')
def _(p): # roseton
    p.el((1,15,46,60),c_('e8d09c'));p.el((5,19,42,56),c_('6c4c3c'));p.el((8,22,39,53),c_('4c6890'));p.e.ellipse((8,22,39,53),fill=230)
    for a in range(8):x,y=np.cos(a*.785),np.sin(a*.785);p.d.line((23.5,37.5,23.5+x*16,37.5+y*16),fill=(*c_('e8d09c'),255),width=2);p.d.ellipse((23.5+x*10-3,37.5+y*10-3,23.5+x*10+3,37.5+y*10+3),fill=(*(c_('c85c48'),c_('d8b048'))[a%2],255))
    p.el((19,33,28,42),c_('e8d09c'))
@n('sag_p')
def _(p): # portada de arquivoltas
    for i,c in enumerate(('e8d09c','c8a470','dcc088','a88458','7c5438','4c3020')):p.r(i*3,22+i*3,48-i*6,58,c_(c));p.el((i*3,i*3,47-i*3,44+i),c_(c))
    p.ln((24,26,24,79),c_('2c1c14'),2);[p.ln((16,y,32,y),c_('8c6848')) for y in(40,58)]
@n('mez_v')
def _(p): # ventana de herradura
    b=c_('f8f6ee');v_=c_('4c9068');p.r(5,4,38,72,k(b,.97));p.marco(5,4,38,72,v_,2);p.el((10,10,37,38),k(b,.84));p.r(14,32,20,40,k(b,.84));p.el((13,13,34,35),c_('34505c'));p.r(16,32,16,38,c_('34505c'));p.e.rectangle((16,20,31,69),fill=210);[p.ln((x,16,x,69),b) for x in(20,24,28)];[p.ln((16,y,31,y),b) for y in range(24,70,6)]
@n('mez_p')
def _(p):
    b=c_('f8f6ee');v_=c_('4c9068');p.r(0,0,48,80,b);p.marco(0,0,48,80,v_,3);[p.r(x,5,3,3,(v_,c_('d0a848'))[(x//4)%2]) for x in range(5,42,4)];p.el((4,10,43,50),c_('d8d0b8'));p.r(9,42,30,38,c_('d8d0b8'));p.el((8,14,39,47),c_('5c3c28'));p.r(12,42,24,38,c_('5c3c28'));p.ln((24,16,24,79),c_('38241c'),2)
    for a in np.arange(.15,3.1,.42):p.ln((24+17*np.cos(a),29-17*np.sin(a),24+20*np.cos(a),29-20*np.sin(a)),c_('b05c44'),2)
@n('mez_c')
def _(p): # cenefa calada
    b=c_('f8f6ee');p.r(0,20,48,40,b)
    for x in range(0,48,12):p.pol([(x+6,24),(x+11,32),(x+6,40),(x+1,32)],c_('4c9068'));p.pol([(x+6,28),(x+8,32),(x+6,36),(x+4,32)],b);p.el((x+3,44,x+9,54),c_('a8c4b4'))
@n('sin_v')
def _(p): # Or Zaruah: arcos de herradura entre azulejo y yeseria
    b=c_('f4ecd8');o=c_('c89c58');p.r(2,2,44,76,o);p.r(4,4,40,72,b);p.el((8,8,39,40),o);p.el((10,10,37,38),b);p.el((12,12,35,36),c_('3c5874'));p.r(15,30,18,42,c_('3c5874'));p.e.rectangle((15,18,32,71),fill=220);p.ln((24,13,24,71),b,2);p.ln((15,32,32,32),b);p.ln((15,52,32,52),b);[p.el((x,62,x+4,66),o) for x in(6,38)]
@n('cin_v')
def _(p): # art deco: pano vertical de vidrio
    b=c_('f0e8d4');p.r(4,0,40,80,b)
    for x in(8,21,34):p.g(x,2,7,76,(74,104,116));[p.r(x,y,7,1,b) for y in range(10,78,10)]
    for x in(5,17,30,42):p.r(x,0,1,80,k(b,.74))
@n('cas_v')
def _(p): # Casino y bancos: hueco clasico con fronton
    b=c_('f4ecd8');p.r(8,16,32,62,b);p.pol([(4,14),(24,3),(44,14)],b);p.pol([(9,13),(24,6),(39,13)],k(b,.82));p.r(4,14,40,3,k(b,1.02));p.r(12,20,24,56,c_('7c5838'));p.g(14,22,9,40,(72,92,108));p.g(25,22,9,40,(72,92,108));p.r(13,64,22,12,k(c_('7c5838'),.86));p.ln((14,36,34,36),c_('7c5838'),2)
@n('cas_a')
def _(p):b=c_('e8dcc0');p.r(5,18,38,62,b);p.el((5,0,42,38),b);p.r(10,22,28,58,c_('5c4030'));p.el((10,7,37,36),c_('5c4030'));p.g(12,24,11,40,(70,88,100));p.g(25,24,11,40,(70,88,100));p.g(15,13,18,9,(84,104,116));p.pol([(20,2),(28,2),(26,10),(22,10)],k(b,.82))
@n('vid')
def _(p): # muro cortina azulado
    c=c_('dce4e8');p.r(0,0,48,80,c)
    for x in range(1,48,12):
        for y,h in((1,24),(27,24),(53,26)):p.g(x,y,11,h,(74,120,150) if y!=27 else (92,136,162),255,1)
@n('tor_t')
def _(p): # torres: terraza corrida blanca
    p.r(0,0,48,80,c_('e8eaec'));p.g(0,14,48,30,(60,92,118));[p.r(x,14,1,30,c_('e8eaec')) for x in(11,23,35)];p.r(0,46,48,20,c_('f8f8f6'));p.r(0,46,48,1,c_('b8c0c8'));p.r(0,66,48,14,c_('c4ccd4'));p.r(0,10,48,4,c_('a8b0bc'))
@n('tor_a')
def _(p): # plaza de toros: arco mudejar
    b=c_('f0e4c8');p.r(4,18,40,62,b);p.el((4,0,43,38),b);p.r(10,28,28,52,c_('3c2c28'));p.el((8,8,39,38),c_('3c2c28'))
    for i,a in enumerate(np.arange(.1,3.1,.3)):p.ln((23.5+15*np.cos(a),23-15*np.sin(a),23.5+20*np.cos(a),23-20*np.sin(a)),c_('b8503c') if i%2 else b,4)
n('tor_v')(lambda p:(p.r(10,20,28,40,c_('f0e4c8')),p.el((14,22,33,42),c_('44343c')),p.r(16,34,16,22,c_('44343c')),p.r(23,24,2,32,c_('f0e4c8'))))
@n('arc_h')
def _(p):b=c_('e0cca0');p.r(0,10,48,70,b);p.r(6,30,36,50,c_('4c3c38'));p.el((6,12,41,46),c_('4c3c38'));p.ln((3,28,8,28),k(b,.76),2);p.ln((40,28,45,28),k(b,.76),2)
@n('esc')
def _(p): # escudo
    p.pol([(8,18),(40,18),(40,44),(24,62),(8,44)],c_('c8a050'));p.pol([(11,21),(37,21),(37,43),(24,58),(11,43)],c_('b04038'));p.r(11,21,13,15,c_('4c78a8'));p.r(24,36,13,8,c_('e8d8a0'));p.pol([(10,16),(14,8),(19,13),(24,6),(29,13),(34,8),(38,16)],c_('e0b850'))
@n('banq')
def _(p): # letrero dorado sin texto
    p.r(0,28,48,20,c_('3c4450'));[p.r(x,33,w_,10,c_('e0c078')) for x,w_ in((4,4),(10,5),(17,3),(22,5),(29,4),(35,3),(40,4))]
def rot(t,c,b): # rotulo con letras de verdad, para los nombres propios de Melilla
    def f(p):
        from PIL import ImageFont;F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',10);p.r(0,30,48,16,c_(b))
        w_=p.d.textlength(t,font=F);z=Image.new('RGBA',(int(w_)+2,16));ImageDraw.Draw(z).text((1,1),t,font=F,fill=(*c_(c),255));z=z.resize((46,14),Image.LANCZOS);p.i.alpha_composite(z,(1,31))
    return f
for i_,(a_,b_,d_) in enumerate((('KURSAAL','f4e8c8','6c3c34'),('MONUMENTAL','f4e8c8','34506c'),('CASINO','5c4838','ece0c4'),('FARMACIA','f4f4f0','2c8c54'),('CINE','f8e0a0','8c2c34'),('BAR','f4ecd8','a83c34'),('CAFÉ','f4ecd8','5c3c2c'),('HOTEL','f4ecd8','34507c'))):n(f'rot{i_}')(rot(a_,b_,d_))
# barandas (recorte): 48 px de ancho, 32 de alto pegadas abajo
def bar(t):
    def f(p):
        if t==4: # hierro modernista, de curvas
            y=48;p.r(0,y,48,2,HI);p.r(0,78,48,2,HI);p.r(0,70,48,1,HI)
            for x in range(0,48,16):p.r(x,y,1,32,HI);p.r(x+8,y,1,32,HI);p.d.arc((x+1,y+4,x+8,y+14),90,360,fill=(*HI,255));p.d.arc((x+8,y+4,x+15,y+14),180,90,fill=(*HI,255));p.d.arc((x+1,y+12,x+15,y+24),0,180,fill=(*HI,255))
            return
        y=48;c=HI if t!=2 else c_('e4e0d8')
        if t==3:p.r(0,y,48,32,c_('c8beac'));p.r(0,y,48,3,c_('e0d8c8'));[p.r(x,y+6,5,22,c_('a89c8c')) for x in range(3,48,9)];return
        p.r(0,y,48,2,k(c,1.2));p.r(0,78,48,2,c)
        for x in range(1,48,5 if t else 6):p.r(x,y,1,32,c);(p.el((x-1,y+12,x+3,y+17),c) if t==0 else 0)
        if t==0:[p.d.arc((x,y+18,x+10,y+28),0,360,fill=(*c,255)) for x in range(0,48,12)]
    return f
for i in range(5):n(f'bar{i}')(bar(i))
def sab(c): # ropa tendida
    def f(p):
        p.r(0,40,48,1,c_('d8d8d8'));x=2
        for i,(w,h,q) in enumerate(c):p.r(x,41,w,h,c_(q));p.r(x,41,w,1,k(c_(q),1.2));[p.ln((x+a,42,x+a,40+h),k(c_(q),.86)) for a in range(3,w-1,5)];x+=w+2
    return f
n('ropa0')(sab(((16,26,'e8e4dc'),(10,15,'c84c44'),(14,22,'7ca8c8'))));n('ropa1')(sab(((9,14,'e8c050'),(20,28,'f0ece4'),(12,18,'5c8c5c'))))
def cartel(a,b,t):
    def f(p):
        r=np.random.default_rng(t);p.r(8,20,32,44,c_(a));p.r(8,20,32,1,k(c_(a),1.2));p.el((14,26,33,45),c_(b));p.el((18,30,29,41),k(c_(a),.8));[p.r(12,y,int(r.integers(12,24)),2,c_(b)) for y in(48,52,56)];p.pol([(34,64),(40,58),(40,64)],(0,0,0));p.i.paste((0,0,0,0),(36,61,40,64))
    return f
n('cartel0')(cartel('c84838','f0dca0',1));n('cartel1')(cartel('345c8c','f0e8d8',2));n('cartel2')(cartel('e0b040','6c2c38',3))
@n('azul')
def _(p): # panel de azulejo
    p.r(8,18,32,44,c_('c89c48'));p.r(10,20,28,40,c_('dce4e4'))
    for a in range(4):
        for b in range(5):x,y=10+a*7,20+b*8;p.ln((x,y,x+7,y),c_('a8b4bc'));p.ln((x,y,x,y+8),c_('a8b4bc'));p.el((x+2,y+2,x+5,y+6),c_('3c6ca8') if (a+b)%2 else c_('d08838'))
# de dentro de casa y de las mazmorras
n('d_ven')(lambda p:(p.marco(8,16,32,40,BL,3),p.hojas(11,19,26,34,BL,2,1,90,(84,128,176)),p.r(6,55,36,3,BL),[(p.r(x,12,8,48,c_('b04848')),[p.ln((x+a,12,x+a,59),k(c_('b04848'),.74)) for a in(2,5)]) for x in(3,37)],p.r(1,10,46,3,MD)))
n('d_cua0')(lambda p:(p.marco(8,24,32,26,c_('a87838'),3),p.r(11,27,26,20,c_('7ca8c4')),p.pol([(11,47),(20,34),(27,41),(33,36),(37,47)],c_('5c7c50')),p.el((29,29,34,34),c_('f0dca0'))))
n('d_cua1')(lambda p:(p.marco(12,18,24,34,c_('6c4428'),3),p.r(15,21,18,28,c_('4c3c44')),p.el((19,24,28,35),c_('d0a080')),p.pol([(16,49),(20,37),(28,37),(32,49)],c_('8c3c38'))))
n('d_est')(lambda p:(p.r(10,8,28,3,c_('d8a848')),p.r(12,11,24,46,c_('a83438')),p.r(12,11,3,46,c_('c84c48')),p.r(33,11,3,46,c_('7c2430')),p.pol([(12,57),(24,68),(36,57)],c_('a83438')),p.el((17,24,30,40),c_('e0b850')),p.r(22,20,3,24,c_('e0b850'))))
n('d_ojo')(lambda p:(p.el((8,22,39,53),c_('8c6c3c')),p.el((10,24,37,51),c_('c89c50')),p.el((13,27,34,48),c_('284868')),p.e.ellipse((13,27,34,48),fill=150),p.ln((18,38,28,30),c_('a8d0e0')),[p.el((23+13*np.cos(a)-1,37+13*np.sin(a)-1,23+13*np.cos(a)+1,37+13*np.sin(a)+1),c_('6c5030')) for a in np.arange(0,6.2,.785)]))
@n('d_arco')
def _(p):p.r(6,26,36,54,c_('8c6c58'));p.el((6,8,41,43),c_('8c6c58'));p.r(11,28,26,52,c_('140e1c'));p.el((11,13,36,40),c_('140e1c'));[p.ln((x,14,x,79),c_('4c5058')) for x in(16,21,26,31)];[p.ln((11,y,36,y),c_('4c5058')) for y in(40,58)]
@n('d_runa')
def _(p): # sol de ocho puntas
    c=c_('50d0c8')
    for r_ in(14,9):p.d.ellipse((24-r_,37-r_,24+r_,37+r_),outline=(*c,255),width=1);p.e.ellipse((24-r_,37-r_,24+r_,37+r_),outline=255,width=1)
    for a in range(8):
        x,y=np.cos(a*.7854),np.sin(a*.7854);q=[(24+x*11,37+y*11),(24+x*(19 if a%2==0 else 17),37+y*(19 if a%2==0 else 17))];p.d.line(q,fill=(*c,255),width=2);p.e.line(q,fill=255,width=2)
    p.el((21,34,27,40),c);p.e.ellipse((21,34,27,40),fill=255)
@n('d_esp')
def _(p):p.r(12,10,24,60,c_('b07c30'));p.el((12,2,35,22),c_('b07c30'));p.r(15,14,18,53,c_('90a0cc'));p.el((15,6,32,22),c_('90a0cc'));[p.ln((16,y+10,31,y),c_('c8d8f0')) for y in(18,22,44)]
n('d_tub')(lambda p:(p.r(21,0,6,80,c_('6c7c84')),p.r(21,0,2,80,c_('a0b0b4')),p.r(18,24,12,5,c_('4c5860')),p.r(18,60,12,5,c_('4c5860'))))
n('d_rai')(lambda p:[p.ln([(x+4*np.sin(y*.12+x),y) for y in range(0,int(h),3)],c_('7c5c3c'),w) for x,h,w in((8,70,3),(18,52,2),(30,78,3),(40,44,2))])
n('d_bar')(lambda p:(p.r(0,20,48,3,BL),p.r(0,40,48,3,BL)))
# ---- 4.0: el Ensanche casa por casa. Balconeras con persiana mallorquina y cuatro dinteles copiados del natural
def bpers(c,l):
    def f(p):
        p.r(5,12,38,68,BC);p.r(5,12,2,68,k(BC,.80));p.r(41,12,2,68,k(BC,.74));p.r(10,17,28,63,k(c,.55));p.g(13,18,22,11,(92,112,124));p.ln((13,23,35,23),k(c,.8))
        for x in(10,25):
            p.r(x,30,13,49,k(c,1.05));p.r(x,30,13,2,k(c,1.3));p.r(x,54,13,2,k(c,1.25))
            for y in list(range(33,53,3))+list(range(57,78,3)):p.ln((x+2,y,x+10,y),k(c,.66))
        p.ln((24,17,24,79),k(c,.4))
        if l==0: # recto, con mensulas y cornisa
            p.r(2,6,44,4,BC);p.r(2,10,44,1,k(BC,.66));p.r(4,2,40,4,k(BC,.94));[(p.r(x,11,4,8,BC),p.r(x,18,4,2,k(BC,.7)),p.r(x+3,11,1,8,k(BC,.78))) for x in(3,41)];[p.r(x,7,2,2,k(BC,.72)) for x in range(8,40,5)]
        elif l==1: # fronton curvo con flor
            p.el((3,0,44,26),BC);p.r(10,17,28,2,k(BC,.7));p.el((8,4,39,24),k(BC,.90));[p.el((x,y,x+5,y+5),q) for x,y,q in((21,6,BC),(17,9,BC),(25,9,BC),(21,12,BC))];p.el((22,9,26,13),k(BC,.72));[p.ln((24+s*3,13,24+s*12,15),k(BC,.7)) for s in(-1,1)];[p.el((24+s*13-2,11,24+s*13+2,16),BC) for s in(-1,1)]
        elif l==2: # guirnalda y cabeza de mujer
            p.r(3,8,42,4,BC);p.r(3,12,42,1,k(BC,.64));[p.ln((24+s*(5+i*2.8),9+4*np.sin(i/6*3.14)+4,24+s*(7.8+i*2.8),9+4*np.sin((i+1)/6*3.14)+4),k(BC,.66),2) for s in(-1,1) for i in range(6)];p.el((17,0,31,17),k(BC,.82));p.el((20,3,28,15),BC);p.r(22,8,1,1,k(BC,.5));p.r(26,8,1,1,k(BC,.5));p.r(23,12,3,1,k(BC,.6))
        else: # escalonado, de los anos treinta
            p.r(4,8,40,8,BC);p.r(9,4,30,4,BC);p.r(15,0,18,4,BC);[p.ln((x,2,x,15),k(BC,.72)) for x in(18,22,26,30)];p.r(4,15,40,1,k(BC,.66));p.r(4,8,5,1,k(BC,.8));p.r(39,8,5,1,k(BC,.8))
    return f
for l_ in range(4):
    for q_,c__ in enumerate(('3f7458','7c4a30','cfd2cc','3f6c92')):n(f'bp{l_}{q_}')(bpers(c_(c__),l_))
@n('fris') # cinco cenefas de 48x16: guirnalda, grecas, azulejo, medallones y denticulos
def _(p):
    for j in range(5):p.r(0,j*16,48,16,BC if j!=2 else c_('e8e4d4'));p.r(0,j*16,48,1,k(BC,1.05));p.r(0,j*16+15,48,1,k(BC,.66))
    for i in range(3):
        x=i*16;[p.r(int(x+a),int(4+5*np.sin(a/16*np.pi)),2,2,k(BC,.66)) for a in range(16)];p.el((x-2,2,x+3,7),k(BC,.74));p.el((x+6,9,x+10,13),k(BC,.80));p.r(x,8,1,5,k(BC,.72))
    for i in range(6):x=i*8;p.pol([(x,29),(x+4,19),(x+8,29)],k(BC,.72));p.pol([(x+2,29),(x+4,24),(x+6,29)],BC)
    for i in range(6):x=i*8;p.r(x,32,8,16,c_('d8ac3c') if i%2 else c_('3a74a0'));p.pol([(x+4,34),(x+7,40),(x+4,46),(x+1,40)],c_('f4ecd4'));p.r(x+3,39,2,2,c_('b04838'))
    for i in range(2):x=i*24;p.el((x+6,49,x+18,62),k(BC,.70));p.el((x+8,51,x+16,60),BC);p.r(x+11,54,2,4,k(BC,.6));[p.ln((x+a,56,x+a+4,56),k(BC,.7)) for a in(0,19)]
    for i in range(8):p.r(i*6,66,4,9,k(BC,1.02));p.r(i*6+4,66,2,9,k(BC,.55));p.r(i*6,74,4,1,k(BC,.6))
@n('capi') # capitel con voluta y placa floral para lo alto de las pilastras
def _(p):
    p.r(6,4,36,8,BC);p.r(6,11,36,1,k(BC,.6));p.r(10,12,28,60,k(BC,.97));[p.el((x,13,x+10,23),k(BC,.78)) for x in(8,30)];[p.el((x+3,16,x+7,20),BC) for x in(8,30)]
    for i in range(7):y=26+i*6;p.el((20-(i%2)*3,y,28+(i%2)*3,y+7),k(BC,.80 if i%2 else .88))
    p.pol([(16,70),(32,70),(24,79)],k(BC,.84))
@n('conc') # concha de remate
def _(p):
    for a in np.arange(.25,2.95,.34):p.pol([(24,46),(24+20*np.cos(a-.17),40-36*np.sin(a-.17)),(24+22*np.cos(a),40-39*np.sin(a)),(24+20*np.cos(a+.17),40-36*np.sin(a+.17))],BC);p.ln((24,46,24+19*np.cos(a+.17),40-34*np.sin(a+.17)),k(BC,.62))
    p.r(14,44,20,10,BC);p.r(14,53,20,1,k(BC,.6));p.r(17,54,14,26,k(BC,.94))
@n('meda') # medallon con fecha para los frontones
def _(p):
    p.el((6,20,41,60),k(BC,.76));p.el((9,23,38,57),BC);[p.el((24+15*np.cos(a)-2,40+17*np.sin(a)-2,24+15*np.cos(a)+2,40+17*np.sin(a)+2),k(BC,.82)) for a in np.arange(0,6.2,.52)]
    for i,g in enumerate((((1,0),(1,1),(1,2),(1,3),(1,4)),((0,0),(1,0),(2,0),(0,1),(2,1),(0,2),(1,2),(2,2),(2,3),(2,4)),((1,0),(1,1),(1,2),(1,3),(1,4)),((0,0),(1,0),(2,0),(0,1),(0,2),(1,2),(2,2),(2,3),(0,4),(1,4),(2,4)))):[p.r(15+i*5+a,36+b*2,1,2,k(BC,.42)) for a,b in g]
# ---- rotulos de tienda: cinco por casilla, de 48x16. Nombres inventados
ROT=('LA PERLA:20344c:f4e8c8','CALZADOS PASO:7c2c34:f8ecd0','MODAS LOLA:f4ecdc:84305c','TIC TAC:2c2c34:e8c060','SU FAROL:e0b040:5c2c20','ÓPTICA VEO:f0f4f4:2c6c94','FARMACIA:f4f8f4:2c8c50','TABACOS:6c3424:f0d070','HELADOS FRÍO:e8f4f4:c85078','FOTO SOL:d8502c:fcecc8','PASTELERÍA:f4dce0:8c3c50','MERCERÍA:4c6c5c:f4ecd0','LA BUENA VISTA:3c4c74:f0e4c4','DROGUERÍA:d8c078:3c3c34','CAFÉ DEL PARQUE:2c4c3c:ecd890','SASTRE:2c2430:d8d0c4',
 'JUGUETES BOM:d83c3c:fcf0c8','TODO A CIEN:f0d040:b82c2c','ULTRAMARINOS:3c6c4c:f8ecc8','BAZAR LA LUNA:443c7c:f0d078','PELUQUERÍA:f0ece8:484450','MUEBLES TECA:7c5434:f4e4c0','RADIO ONDA:34707c:f8f0d4','VINOS EL CORCHO:6c2438:ecd4a0','LA FLOR:ecd4dc:4c7c44','PAPELERÍA:e8e0c8:345c8c','GANGAS:c84c2c:f8f0c8','DEPORTES GOL:2c6cac:f8f4e4','JOYERÍA ORO:1c2c2c:e0c060','CINE BAR:a02c40:f8e8b0',
 'BAR LA ÚLTIMA:902c30:f8e4a8','ARCHIVO:345c8c:f0ece0','PAN YAMINA:d89830:5c2c18','MERCADO:2c7c50:f4f0d8','PEÑA PESCADOR:246c88:f4f0e0','AMBULATORIO:f0f4f4:3c8c84','RELOJERO:6c4c2c:f0d890','LA PAUSA LARGA:3c5060:f0dca8','LIBRERÍA:5c3c24:f0e4c0','TEJIDOS SALOMÓN:84405a:f4e4d4','DISCOS LA AGUJA:44306c:f0c850','PORTAL 12:505c50:f0ece0','BARBERÍA:f4f0ec:a83840','CHURROS:d06030:fcf0c8','LA ESQUINA:44703c:f4ecc8','TETERÍA:24605c:f0d898','PORTAL DEL REAL:a86044:f8ecdc','EL PISTÓN:b84c28:f4f0ec','LA MAREA ALTA:2480a8:f8f4e0','DOÑA REMEDIOS:a04c8c:f8ecf0')
def rotulos(Q):
    def f(p):
        from PIL import ImageFont;F_=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
        for j,q in enumerate(Q):
            t_,a,b=q.split(':');p.r(0,j*16,48,16,c_(a));p.r(0,j*16,48,1,k(c_(a),1.3));p.r(0,j*16+15,48,1,k(c_(a),.6));w_=p.d.textbbox((0,0),t_,font=F_);z=Image.new('RGBA',(w_[2]-w_[0]+4,w_[3]-w_[1]+4));ImageDraw.Draw(z).text((2-w_[0],2-w_[1]),t_,font=F_,fill=(*c_(b),255))
            e=min(44/z.width,11/z.height*1.);e_=min(11/z.height,e*1.9);z=z.resize((max(1,int(z.width*e)),max(1,int(z.height*e_))),Image.LANCZOS);p.i.alpha_composite(z,((48-z.width)//2,j*16+(16-z.height)//2));p.e.rectangle((0,j*16+1,47,j*16+14),fill=110)
    return f
for i in range(0,len(ROT),5):n(f'rs{i//5}')(rotulos(ROT[i:i+5]))
if __name__=='__main__':
    R_=-(-len(L)//NC);im=Image.new('RGBA',(W*NC,Z*R_));lu=Image.new('L',im.size);J={}
    for i,(m,p) in enumerate(L):x,y=(i%NC)*W,(i//NC)*Z;im.paste(p.i,(x,y));lu.paste(p.l,(x,y));J[m]=[i%NC,i//NC]
    a=np.array(im).astype(float);r=np.random.default_rng(4);z=r.normal(0,1,a.shape[:2]);from scipy import ndimage as nd
    z=nd.gaussian_filter(z,1.1)*2.4+nd.gaussian_filter(r.normal(0,1,a.shape[:2]),5)*9;m=a[...,3]>0;a[...,:3]=np.clip(a[...,:3]*(1+.045*z[...,None]),0,255);im=Image.fromarray(a.astype(np.uint8));im.save(SAL+'huecos.dat',format='PNG',optimize=True);lu.save(SAL+'huecos_l.dat',format='PNG',optimize=True)
    json.dump(dict(nc=NC,nf=R_,c=J),open(SAL+'huecos.json','w'));print(len(L),im.size)
