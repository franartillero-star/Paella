"""Version 3: ventanas, puertas, escaparates, barandas y carteles (casillas de 48x80 px = 1,5 x 2,5 casillas del mundo).
gfx3/huecos.png (color y recorte) y gfx3/huecos_l.png (cristal que se enciende de noche). H[nombre]=(columna,fila)"""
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
# barandas (recorte): 48 px de ancho, 32 de alto pegadas abajo
def bar(t):
    def f(p):
        y=48;c=HI if t!=2 else c_('e4e0d8')
        if t==3:p.r(0,y,48,32,c_('c8beac'));p.r(0,y,48,3,c_('e0d8c8'));[p.r(x,y+6,5,22,c_('a89c8c')) for x in range(3,48,9)];return
        p.r(0,y,48,2,k(c,1.2));p.r(0,78,48,2,c)
        for x in range(1,48,5 if t else 6):p.r(x,y,1,32,c);(p.el((x-1,y+12,x+3,y+17),c) if t==0 else 0)
        if t==0:[p.d.arc((x,y+18,x+10,y+28),0,360,fill=(*c,255)) for x in range(0,48,12)]
    return f
for i in range(4):n(f'bar{i}')(bar(i))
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
if __name__=='__main__':
    R_=-(-len(L)//NC);im=Image.new('RGBA',(W*NC,Z*R_));lu=Image.new('L',im.size);J={}
    for i,(m,p) in enumerate(L):x,y=(i%NC)*W,(i//NC)*Z;im.paste(p.i,(x,y));lu.paste(p.l,(x,y));J[m]=[i%NC,i//NC]
    a=np.array(im).astype(float);r=np.random.default_rng(4);z=r.normal(0,1,a.shape[:2]);from scipy import ndimage as nd
    z=nd.gaussian_filter(z,1.1)*2.4+nd.gaussian_filter(r.normal(0,1,a.shape[:2]),5)*9;m=a[...,3]>0;a[...,:3]=np.clip(a[...,:3]*(1+.045*z[...,None]),0,255);im=Image.fromarray(a.astype(np.uint8));im.save(SAL+'huecos.png',optimize=True);lu.save(SAL+'huecos_l.png',optimize=True)
    json.dump(dict(nc=NC,nf=R_,c=J),open(SAL+'huecos.json','w'));b=Image.new('RGBA',im.size,(188,150,120,255));b.alpha_composite(im);b.resize((im.width*2,im.height*2),0).save('/tmp/claude-0/s/191856514490/scratchpad/v3/hue.png');print(len(L),im.size)
