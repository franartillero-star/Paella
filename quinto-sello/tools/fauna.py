"""Los cuarenta bichos, esculpidos. Cada uno: f(e,a,t) con a en mov (6) avi (2) act (3) dol (1). Celda 48x48, 5 direcciones."""
from figuras import *
from poses import ciclo,est,reposo,tajo
import poses
S,C,PI=np.sin,np.cos,np.pi
r=lambda c,n=7,k=1.05:ramp(c,n,k) if isinstance(c,str) else c
RA=dict(bl=R('c0b8d0 f0ecf4 ffffff'),pu=R('140c20 1c1228'),ro=r('d84038'),nar=r('ec8c34'),am=r('f0c03c'),ve=r('54a848'),vo=r('2c7848'),az=r('4488d0'),mo=r('9058c8'),gr=r('8c90a0'),go=r('4c4c60'),ma=r('9c6438'),mc=r('c89058'),cr=r('ecdcb8'),ne=r('3a3248'),rs=r('ec90a8'),tu=r('38b8b0'),met=R('34384c 585e78 8890a8 b8c0d0 e4e8f0 ffffff'),osc=R('0c0818 140e24 1c1432'),cej=R('1c1028 241636'),luz=R('ffd860 fff0a0 ffffff'),fue=R('f05818 f88c28 ffc848 fff098'),mag=R('5820a0 9038e0 d078ff ffc0ff'),pie=PIEL[1],hu=r('e4dcc4'),vl=R('38e0d0 a0fff0 ffffff'),dor=R('8c5c18 c89030 f0c850 fff0a0'))
PE=dict(pu=1.7,bl=2.,cej=1.5,luz=2.,vl=1.8,vl2=2.)
B={}
def b(n):
    def d(f):B[n]=f;return f
    return d
def ojos(e,c,sep,rr=1.7,R=np.eye(3),enf=.5,mal='cej',cie=0,pup='pu',bl='bl',mira=0):
    c=V(*c)
    for sg in(1,-1):
        o=c+R@V(sg*sep,0,0);e.grupo()
        if cie:e.cap(o+R@V(-rr*.8,0,rr*.4),o+R@V(rr*.8,0,rr*.4),.55,.55,'cej');continue
        e.esf(o,(rr,rr*1.12,rr*.8),bl,0,R);e.grupo();e.esf(o+R@V(mira-sg*rr*.30,-rr*.12,rr*.62),(rr*.46,rr*.60,rr*.42),pup,0,R)
        if enf:e.grupo();e.cap(o+R@V(-sg*rr*.95,rr*(1.0-enf*.45),rr*.75),o+R@V(sg*rr*1.0,rr*(1.2+enf*.45),rr*.45),.30,.34,mal)
def patas(e,L,t,m,rr=.8,paso=1.6,alz=1.2):
    for i,(x,z,y) in enumerate(L):f=(t+(i%2)*.5)%1.;dz,dy,_=poses.pie(f,paso,alz);e.grupo();e.cap((x,y,z),(x*1.05,.7+dy,z+dz),rr*1.1,rr,m);e.esf((x*1.05,.6+dy,z+dz+.5),(rr*1.15,.7,rr*1.5),m,.4)
def ala(e,p,sg,an,L,m,m2,fl=0.): # ala que bate
    d=V(sg*C(an),S(an),-.15);p=V(*p);e.grupo()
    for i in range(4):q=p+d*L*(i+1)/4.5+V(0,-(i==3)*.4,-i*.5+fl);e.cap(p+d*L*i/4.5+V(0,0,-i*.35),q,1.5-.2*i,1.3-.25*i,m if i<3 else m2,1.2);e.cap(q,q+V(sg*.4,-.4-.3*i,-3.6+.3*i),1.1,.5,m2 if i>1 else m,1.)
def dent(e,c,w,n,m='hu',ab=1,R=np.eye(3)):
    for i in range(n):x=-w+2*w*i/(n-1);e.grupo();e.cap(V(*c)+R@V(x,0,0),V(*c)+R@V(x,-1.3*ab,.2),.55,.22,m)
@b('rata')
def _(e,a,t):
    j=.4*abs(S(2*PI*t));k=a=='act';av=a=='avi';y=3.4+j-(.8 if av else 0);z=2. if k else(-1. if av else 0);patas(e,((2.2,3,3),(-2.2,3,3),(2.4,-3,3),(-2.4,-3,3)),t,'rs',.75,2.2 if a=='mov' else(3.4 if k else 0));e.grupo();e.esf((0,y+.6,-1.6+z),(3.5,3.5,5.),'gr',1.4);e.esf((0,y+.9,3.+z),(2.7,2.7,3.),'gr',1.5);e.esf((0,y+.1,5.8+z),(1.5,1.4,1.8),'gr',1.2);e.grupo();e.esf((0,y+.4,7.5+z),.8,'rs')
    for s in(1,-1):e.grupo();e.esf((s*2.4,y+3.7,1.9+z),(1.7,1.9,.7),'gr',.3);e.grupo();e.esf((s*2.4,y+3.7,2.5+z),(1.,1.2,.4),'rs')
    ojos(e,(0,y+1.7,4.9+z),1.4,1.05,enf=.7);e.grupo();p=V(0,y,-5.6+z)
    for i in range(5):q=p+V(S(2*PI*t+i*.9)*1.2,.5+.35*i,-1.5);e.cap(p,q,.8-.1*i,.7-.1*i,'rs',.5);p=q
    if k or av:e.grupo();e.cap((0,y-1.,6.2+z),(0,y-2.1,6.3+z),.6,.4,'bl')
def pajaro(e,a,t,c,c2,cu,pi,tam,cop=0):
    k=a=='act';av=a=='avi';an=S(2*PI*t)*.95+.15 if not k else -.35+.25*S(2*PI*t);y=6.;R=rx(.45 if k else -.15);P=lambda *v:V(0,y,0)+R@(V(*v)*tam);e.grupo();e.esf(P(0,0,-.4),V(3.,2.9,4.6)*tam,c,1.2,R);e.esf(P(0,2.6,3.),V(2.4,2.4,2.4)*tam,cu,1.4);e.cap(P(0,.4,2.),P(0,2.4,2.8),2.*tam,1.9*tam,cu,1.2);e.grupo();[e.cap(P(x,.2,-4.),P(x*2.,.6,-7.6),1.*tam,.6*tam,c2,.7) for x in(-.9,.9)]
    for s in(1,-1):ala(e,P(s*2.2,1.2,.4),s,an,8.5*tam,c2 if not cop else c,c2,.0)
    e.grupo();ab=.9 if (av or k) else .15;e.cap(P(0,2.5+ab*.4,5.),P(0,2.2+ab*.9,7.6),.95*tam,.35*tam,pi);e.cap(P(0,1.9-ab*.3,5.),P(0,1.6-ab*1.2,7.),.75*tam,.3*tam,pi);ojos(e,P(0,3.5,4.5),1.25*tam,1.*tam,enf=.8)
    for s in(1,-1):e.grupo();e.cap(P(s*1.2,-2.2,-.6),P(s*1.2,-4.4,-1.8),.45*tam,.4*tam,pi);e.cap(P(s*1.2,-4.4,-1.8),P(s*1.2,-4.8,-.4),.4*tam,.35*tam,pi)
@b('gaviota')
def _(e,a,t):pajaro(e,a,t,'bl2','gr','bl2','nar',1.)
@b('paloma')
def _(e,a,t):pajaro(e,a,t,'gr','go','tu','rs',.86,1)
@b('gato')
def _(e,a,t):
    k=a=='act';av=a=='avi';y=4.6-(1.4 if av else 0)+.4*abs(S(2*PI*t));z=-1.5 if av else(2 if k else 0);patas(e,((1.9,3,4),(-1.9,3,4),(2.,-3.4,4),(-2.,-3.4,4)),t,'ne',.95,2.2 if a=='mov' else(4. if k else .2),1.6);e.grupo();e.cap((0,y+.6,-3.4+z*.5),(0,y+.4+(1.8 if av else 0),0),2.8,2.7,'ne',1.6);e.cap((0,y+.4+(1.8 if av else 0),0),(0,y+.8,2.6+z),2.7,2.5,'ne',1.6);e.esf((0,y+3.,4.4+z),(3.3,2.9,2.8),'ne',1.);R=np.eye(3)
    for s in(1,-1):e.grupo();e.cap((s*2.1,y+5.,4.+z),(s*2.7,y+7.4,3.6+z),1.4,.35,'ne',.5)
    ojos(e,(0,y+3.3,6.6+z),1.5,1.15,enf=.8,bl='vl2');e.grupo();e.esf((0,y+2.,7.3+z),(.7,.5,.5),'rs');e.grupo();p=V(0,y+1.4,-5.4+z*.4)
    for i in range(5):q=p+V(S(2*PI*t+i*.8)*.9,1.7+.1*i,-1.1+.45*i);e.cap(p,q,1.1,1.0,'ne',.6);p=q
    if av or k:e.grupo();e.cap((-1.,y+1.,7.+z),(1.,y+1.,7.+z),.6,.6,'bl')
@b('cucaracha')
def _(e,a,t):
    for i in range(6):s=1 if i%2 else -1;zz=(i//2-1)*2.8;f=S(2*PI*(t*2+(i%2)*.5+(i//2)*.33));e.grupo();e.cap((s*2.4,2.2,zz),(s*5.4,3.2,zz+f*1.2),.55,.5,'ma');e.cap((s*5.4,3.2,zz+f*1.2),(s*6.8,.5,zz+f*2.),.5,.35,'ma')
    e.grupo();e.esf((0,2.9,-1.),(3.9,2.5,5.8),'mr',1.);e.grupo();e.cap((0,5.1,-1.),(0,3.4,-6.),.5,.4,'ma');e.grupo();e.esf((0,3.1,3.8),(3.2,2.2,2.2),'mc',.8);e.grupo();e.esf((0,2.7,5.9),(2.,1.6,1.5),'ma');ojos(e,(0,3.9,6.6),1.2,1.05,enf=.7)
    for s in(1,-1):e.grupo();e.cap((s*.9,3.6,7.),(s*(2.8+S(2*PI*t*2)*.8),6.6,9.6),.42,.32,'ma')
@b('avispa')
def _(e,a,t):
    k=a=='act';y=7.;R=rx(-.5 if not k else .25);P=lambda *v:V(0,y,0)+R@V(*v)
    for i,(z,rr,m) in enumerate(((-1.6,2.7,'am'),(-3.2,2.8,'ne'),(-4.8,2.5,'am'),(-6.2,1.9,'ne'))):e.grupo();e.esf(P(0,-.4,z),(rr,rr,1.5),m,0,R)
    e.grupo();e.cap(P(0,-.4,-7.),P(0,-.6,-9.8),.7,.18,'pu2');e.grupo();e.esf(P(0,.2,1.6),(2.4,2.4,2.5),'am',.5,R);e.grupo();e.esf(P(0,.8,4.6),(2.5,2.4,2.),'am');ojos(e,P(0,1.3,6.),1.4,1.4,enf=.9);w=S(2*PI*t*3)*.7+.6
    for s in(1,-1):
        e.grupo();e.esf(P(s*4.4,2.6+w*2.4,-.4),(4.2,.35,2.),'ala',0,rz(s*w));e.grupo();e.cap(P(s*.8,2.8,5.4),P(s*1.8,5.2,7.2),.4,.5,'ne')
        for z in(0,2):e.grupo();e.cap(P(s*1.6,-1.6,z),P(s*2.6,-3.8,z+.5),.42,.32,'ne')
@b('cangrejo')
def _(e,a,t):
    k=a=='act';av=a=='avi';y=4.4+.4*S(4*PI*t)
    for s in(1,-1):
        for i in range(3):f=S(2*PI*(t+i*.33+(s>0)*.5));zz=(i-1)*2.2-1;e.grupo();e.cap((s*4.6,y-.4,zz),(s*7.6,y+.8+f*.6,zz),.8,.7,'ro');e.cap((s*7.6,y+.8+f*.6,zz),(s*8.8,.5+max(0,f),zz+f*.6),.7,.4,'ro')
        h=3.4 if av or k else 1.4*S(2*PI*t)*s*.5+1.;w=V(s*7.4,y+1.4+h,4.2+(2.4 if k else 0));e.grupo();e.cap((s*4.4,y+.4,2.4),w,1.,1.1,'ro');e.grupo();e.esf(w+V(0,1.6,.8),(2.3,2.6,1.8),'ro',.4);e.grupo();[e.cap(w+V(d*1.3,3.,1.2),w+V(d*(.2 if k else 1.5),5.4,1.6),.95,.4,'ro',.4) for d in(-1,1)]
    e.grupo();e.esf((0,y+.6,0),(6.1,3.7,4.4),'ro',1.);e.esf((0,y-1.,.6),(5.,2.2,3.8),'nar',.6)
    for s in(1,-1):e.grupo();e.cap((s*1.9,y+3.4,2.4),(s*2.1,y+5.6,2.9),.65,.6,'ro')
    ojos(e,(0,y+6.6,3.2),2.1,1.6,enf=.7);e.grupo();e.cap((-1.5,y+.2,4.7),(1.5,y+.2,4.7),.55,.55,'pu')
@b('medusa')
def _(e,a,t):
    p=S(2*PI*t);y=9.+p*.9;el=a=='act';m='am' if el else 'mo';e.grupo();e.esf((0,y,0),(6.1+p*.5,4.8-p*.5,6.1+p*.5),m,.8);e.grupo();e.toro((0,y-2.2,0),5.3+p*.4,1.1,'rs');e.grupo();e.esf((0,y+2.6,2.6),(1.8,.9,1.2),'bl');ojos(e,(0,y+.2,5.3),1.9,1.35,enf=.3)
    for i in range(7):
        an=i*2*PI/7;x,z=C(an)*3.4,S(an)*3.4;q=V(x,y-2.6,z);e.grupo()
        for j in range(3):n=q+V(S(2*PI*t+j*1.1+i)*.9,-2.1,C(2*PI*t+j+i)*.5);e.cap(q,n,.85-.2*j,.65-.2*j,'rs' if i%2 else m,.4);q=n
@b('pez')
def _(e,a,t):
    k=a=='act';y=5.4+abs(S(2*PI*t))*1.4;R=rx(-.35 if k else -.1)@ry(S(2*PI*t)*.35);P=lambda *v:V(0,y,0)+R@V(*v);e.grupo();e.esf(P(0,0,0),(3.3,4.3,5.4),'az',1.,R);e.esf(P(0,-1.6,1.),(2.9,2.6,4.),'cr',1.,R);w=S(2*PI*t*2)*1.6
    for s in(1,-1):e.grupo();e.cap(P(0,0,-4.6),P(w,s*3.6,-8.),1.3,.7,'tu',.5);e.grupo();e.cap(P(s*2.8,-1.,1.),P(s*5.4,-2.6+w*.5,-.6),1.1,.7,'tu')
    e.grupo();[e.cap(P(0,3.6,1.5-i*1.8),P(0,6.4-i*.5,-.4-i*1.8),.9,.4,'tu',.4) for i in range(3)];ojos(e,P(0,1.2,4.),2.1,1.7,enf=.3);e.grupo();e.esf(P(0,-1.4,5.2),(1.6,1.1 if a!='mov' else .6,.9),'pu')
@b('charco')
def _(e,a,t):
    p=S(2*PI*t);k=a=='act';h=5.4+p*1.2+(2 if k else 0);w=6.6-p*.7;e.grupo();e.cil((0,.6,0),w+1.4,w+.6,.4,'az',0,None,.5);e.esf((0,h*.5,0),(w*.86,h*.62,w*.76),'az',2.);e.esf((0,h*.95,0),(w*.42,h*.32,w*.42),'az',2.2);e.grupo();e.esf((-2.4,h*.92,3.),(1.3,.8,.7),'bl');ojos(e,(0,h*.62,w*.70),1.9,1.5,enf=.4);e.grupo();e.esf((0,h*.62-2.6,w*.74),(1.7,.8+k*.8,.6),'pu')
    for i in range(3):an=2*PI*(t+i/3.);e.grupo();e.esf((C(an)*(w+1.),.8,S(an)*(w)*.9),1.,'az')
@b('erizo')
def _(e,a,t):
    g=1.28 if a=='avi' else(1.5 if a=='act' else 1.);y=5.4+.3*S(2*PI*t);e.grupo();e.esf((0,y,0),(4.4,4.2,4.4),'go2');n=30
    for i in range(n):
        h=1-2*(i+.5)/n;R_=np.sqrt(1-h*h);an=i*2.39996;d=V(C(an)*R_,h,S(an)*R_)
        if d[1]<-.6 or(d[2]>.72 and abs(d[0])<.5):continue
        e.grupo();e.cap(V(0,y,0)+d*3.8,V(0,y,0)+d*(7.6*g),.8,.16,'mo' if i%3 else 'rs')
    ojos(e,(0,y+.6,4.2),1.7,1.5,enf=.9);e.grupo();e.cap((-1.1,y-1.7,4.4),(1.1,y-1.7,4.4),.45,.45,'pu')
@b('pulpo')
def _(e,a,t):
    y=7.8+.4*S(2*PI*t);k=a=='act'
    for i in range(6):
        an=i*PI/3+.3;q=V(C(an)*3.2,y-3.4,S(an)*2.8);e.grupo()
        for j in range(3):n=V(C(an)*(3.6+2.0*(j+1)*.9),max(.8,y-3.4-2.2*(j+1)+(j==2)*1.2),S(an)*(3.+1.8*(j+1)*.9))+V(S(2*PI*t+j+i)*.8,0,0);e.cap(q,n,1.5-.3*j,1.2-.3*j,'mg',.7);q=n
    e.grupo();e.esf((0,y+1.6,-.6),(4.7,5.4,4.7),'mg',1.6);e.esf((0,y-1.4,1.),(4.1,2.7,3.6),'mg',1.6);e.grupo();[e.toro((s*2.,y+.6,4.3),1.6,.35,'pu2',0,rx(PI/2)) for s in(1,-1)];ojos(e,(0,y+.6,3.6),2.,1.4,enf=.6);e.grupo();e.cap((0,y-3.4,4.3),(0,y-6.4,4.8),.7,1.,'ro') # corbata
    e.grupo();e.cap((0,y-2.4,4.6),(0,y-2.6,6.2 if k else 5.2),.95,.8,'mg');e.grupo();e.esf((0,y-2.6,6.6 if k else 5.6),(.6,.6,.3),'pu')
@b('caracol')
def _(e,a,t):
    d=a in('avi','dol');z=S(2*PI*t)*.5;e.grupo();e.cap((0,1.5,-4.6),(0,1.6,3.6+z),1.5,1.9,'cr',1.2)
    if not d:
        e.cap((0,1.8,3.6+z),(0,5.4,5.2+z),1.7,1.5,'cr',1.2)
        for s in(1,-1):e.grupo();e.cap((s*.9,6.,5.4+z),(s*1.5,8.6,6.2+z),.5,.4,'cr')
        ojos(e,(0,9.2,6.4+z),1.6,1.1,enf=.6)
    for i in range(4):rr=5.4-i*1.25;e.grupo();e.toro((0,5.8+i*.25,-1.6+i*.2),max(.2,rr-1.2),1.75-.25*i,'nar' if i%2==0 else 'ma',0,rz(PI/2))
    e.grupo();e.esf((0,5.8,-1.6),(2.3,4.2,4.2),'nar')
@b('planta')
def _(e,a,t):
    k=a=='act';av=a=='avi';s0=S(2*PI*t)*1.2;e.grupo();e.cil((0,2.2,0),2.9,3.8,2.,'te',0,None,.4);e.grupo();e.cil((0,4.2,0),4.3,4.3,.7,'te',0,None,.3);e.grupo();h=V(s0,12.6-(1.5 if av else 0),(-1.6 if av else(4. if k else 1.)));e.cap((0,4.6,0),(-s0*.6,8.,-.6),1.1,1.,'ve',.6);e.cap((-s0*.6,8.,-.6),h+V(0,-2,-1),1.,1.,'ve',.6)
    for s in(1,-1):e.grupo();e.esf((s*4.6,6.4+S(2*PI*t+s)*.5,0),(3.,.8,1.6),'ve',0,rz(s*.4))
    R=rx(-.15);ab=.85 if av or k else .4+.2*S(2*PI*t);e.grupo();e.esf(h+R@V(0,1.3+ab,.2),(4.7,2.9,4.6),'ro',.0,R@rx(-ab*.5));e.grupo();e.esf(h+R@V(0,-1.2-ab*.6,.4),(4.3,2.2,4.3),'ro',0,R@rx(ab*.5));e.grupo();e.esf(h+V(0,.1,.6),(3.8,1.7,3.8),'pu');dent(e,h+V(0,1.6+ab*.3,4.4),3.,5);[e.grupo() or e.cap(h+V(x,-1.6-ab*.5,4.4),h+V(x,-.2-ab*.5,4.5),.5,.2,'hu') for x in(-2.2,-.8,.8,2.2)]
    for x,yy,z in((-2.4,3.4,2.),(1.6,4.,1.6),(3.,2.6,0)):e.grupo();e.esf(h+V(x,yy+ab*.6,z),(1.,.6,1.),'cr')
@b('chumbera')
def _(e,a,t):
    y=.4*abs(S(2*PI*t));g=1.1 if a=='avi' else 1.;patas(e,((1.8,0,3),(-1.8,0,3)),t,'ma',1.2,1.6 if a=='mov' else 0,1.);e.grupo();e.esf((0,7.+y,0),(4.5*g,5.4*g,2.7),'ve');e.grupo();e.esf((4.6,12.+y,-.4),(3.*g,3.8*g,1.9),'ve',0,rz(-.5));e.grupo();e.esf((-4.4,11.4+y,-.6),(2.8*g,3.5*g,1.9),'ve',0,rz(.6))
    for x,yy in((6.4,15.4),(4.,16.2),(-6.2,14.4),(-4.,15.2),(.6,12.9),(-1.4,12.6)):e.grupo();e.esf((x*g,yy*g+y,0),(1.15,1.5,1.1),'rs' if x>0 else 'ro')
    ojos(e,(0,8.2+y,2.7),1.7,1.45,enf=.9);e.grupo();e.esf((0,5.2+y,2.7),(1.6,.7+(a=='act')*.6,.6),'pu')
    for x,yy in((-3.,5.),(3.,5.),(-2.6,10.4),(2.6,10.4),(0,3.6),(5.,12.6),(-5.,12.)):e.grupo();e.cap((x,yy+y,2.),(x*1.15,yy+y+.3,4.4),.4,.18,'hu')
@b('hoja')
def _(e,a,t):
    y=7.;R=ry(2*PI*t)@rx(.5 if a!='act' else .1);P=lambda *v:V(0,y,0)+R@V(*v);e.grupo();[e.esf(P(0,0,z),(w,.55,2.1),'ve',1.2,R) for z,w in((-3.6,1.8),(-1.6,3.5),(.8,4.),(3.,3.),(5.,1.6))];e.grupo();e.cap(P(0,.3,-7.6),P(0,.6,5.4),.45,.32,'vo');[e.cap(P(0,.6,z),P(s*2.6,.6,z+1.8),.35,.25,'vo') for z in(-2.,.6) for s in(1,-1)];ojos(e,(0,y+1.6,2.2),1.5,1.35,enf=1.)
@b('raiz')
def _(e,a,t):
    k=a=='act';h=1. if k else(.45 if a=='avi' else .8+.1*S(2*PI*t))
    for i in range(3):an=i*2.1+.4;q=V(C(an)*3.,.4,S(an)*2.6);e.grupo();[e.cap(q+V(C(an)*j*-.6,j*1.2*h,0),q+V(C(an)*(j+1)*-.6,(j+1)*1.2*h,0),1.1-.2*j,.9-.2*j,'ma',.4) for j in range(3)]
    e.grupo();p=V(0,.4,0)
    for i in range(7):q=V(S(i*.8+2*PI*t)*(1.+i*.35),(i+1)*2.6*h,C(i*.7+2*PI*t)*1.1+(i*.5 if k else 0));e.cap(p,q,2.5-.29*i,2.25-.29*i,'ma',.9);p=q;
    for i in range(6):yy=(i+1)*2.3*h;x=S((i+.4)*.8+2*PI*t)*(1.+i*.3);s=1 if i%2 else -1;e.grupo();e.cap((x+s*1.4,yy,.6),(x+s*3.6,yy+1.2,1.2),.7,.15,'hu')
    e.grupo();e.esf((0,.4,0),(5.,1.,4.4),'ti');ojos(e,(S(2.4+2*PI*t)*1.8,8.*h,2.4),1.3,1.15,enf=.8,bl='luz')
@b('murcielago')
def _(e,a,t):
    y=7.;an=S(2*PI*t)*.9;e.grupo();e.esf((0,y,0),(2.9,3.1,2.7),'mo2',.8);e.grupo()
    for s in(1,-1):
        e.grupo();e.cap((s*1.4,y+2.2,.2),(s*2.2,y+5.6,-.2),1.1,.35,'mo2');e.grupo();p=V(s*2.,y+.8,-.4);q=p+V(s*C(an)*5.2,S(an)*5.2+1.4,-.4);u=q+V(s*C(an*.7-.4)*4.6,S(an*.7-.4)*4.6,-.2);e.cap(p,q,.8,.65,'mo2',.4);e.cap(q,u,.65,.3,'mo2',.4)
        for f in(.0,.33,.66,1.):w=p+(q-p)*f;e.cap(w,w+V(s*.8,-3.2+f*.6,-.2),1.1,.4,'mr2',.9)
        w=(q+u)/2;e.cap(w,w+V(s*.4,-2.6,-.2),1.,.35,'mr2',.9)
    ojos(e,(0,y+.8,2.4),1.3,1.15,enf=.8,bl='am');dent(e,(0,y-.8,2.7),.7,2,'bl')
@b('farolillo')
def _(e,a,t):
    y=8.+.6*S(2*PI*t);k=a=='act';e.grupo();e.cil((0,y+4.2,0),4.,2.2,1.1,'go',0,None,.3);e.grupo();e.toro((0,y+6.4,0),1.5,.45,'go',0,rx(PI/2));e.grupo();e.cil((0,y-4.2,0),2.6,3.7,.9,'go',0,None,.3);e.grupo();e.caja((0,y,0),(2.9,3.4,2.9),'fue',.8)
    for x in(-1,1):
        for z in(-1,1):e.grupo();e.cap((x*2.9,y-3.4,z*2.9),(x*3.2,y+3.4,z*3.2),.55,.55,'go')
    ojos(e,(0,y+.6,3.),1.4,1.2,enf=.8);e.grupo();e.esf((0,y-1.7,3.),(1.4,.5+k*.7,.5),'pu')
    for i in range(3):an=2*PI*(t+i/3.);e.grupo();e.esf((C(an)*5.6,y-1+S(an*2)*2,S(an)*5.),.8,'fue')
def tela(e,y,m,w,t,h,n=7,col=None):
    for i in range(n):an=2*PI*i/n;x,z=C(an)*w,S(an)*w*.8;q=V(x*1.15+S(2*PI*t+i)*.6,1.1+.9*abs(S(2*PI*t+i*1.7)),z*1.15);e.cap((x*.75,y,z*.75),q,1.9,1.1,m if not col or i%2 else col,1.6)
@b('fantasma')
def _(e,a,t):
    y=8.+.5*S(2*PI*t);k=a=='act';e.grupo();e.esf((0,y+2.6,0),(4.4,4.6,4.),'fan',1.6);e.cil((0,y-1.6,0),4.3,3.9,2.6,'fan',1.6,None,.6);tela(e,y-3,'fan',4.,t,3);[e.cap((s*3.6,y+.4,1.),(s*6.4,y+(3. if k else -.6)+S(2*PI*t)*.6,3.4),1.6,1.1,'fan',1.2) for s in(1,-1)]
    for s in(1,-1):e.grupo();e.esf((s*1.6,y+3.2,3.8),(1.,1.6,.7),'pu');e.grupo();e.esf((s*2.9,y+1.4,3.3),(.8,.5,.4),'rs')
    e.grupo();e.esf((0,y+.6,4.),(1.,1.4 if k else .6,.6),'pu')
@b('sabana')
def _(e,a,t):
    y=9.+S(2*PI*t)*.6;n=9
    for i in range(n):
        x=-6.+12.*i/(n-1);e.grupo() if i==0 else None;z=S(2*PI*t+i*.8)*1.2;p=V(x,y+4.4-.6*S(PI*i/(n-1)),z*.4);m=V(x,y+.2,z);q=V(x+S(2*PI*t+i*.5)*.5,y-4.4+S(2*PI*t+i)*.8,z*1.5);c='bl2' if i%3 else 'az';e.cap(p,m,1.05,1.05,c,.7);e.cap(m,q,1.05,.9,c,.7)
    for x in(-5.,5.):e.grupo();e.caja((x,y+5.4,.2),(.7,1.5,.8),'mc',.2)
    for s in(1,-1):e.grupo();e.esf((s*2.1,y+1.8,1.2),(.7,1.1,.6),'pu')
    e.grupo();e.cap((-1.,y-1.,1.3),(1.,y-1.,1.3),.4,.4,'pu')
def hum(e2,s,q): # reutiliza el cuerpo de las personas
    p=persona(s,q);o=len(e2.M);
    for l,h in zip(p.L,p.HT):n=p.M[int(l[1])-1];l=list(l);l[1]=e2.mat('h_'+n);l[2]+=1000;e2.L.append(l);e2.HT.append(h)
    return p
def fh(**k):return dict(sincara=1,**k)
RH={}
def ficha(n,**k):RH[n]={'h_'+a:b_ for a,b_ in k['ram'].items()};return k
def rh(piel,cam,pan,zap,**k):
    p=piel if not isinstance(piel,str) else r(piel);d=dict(piel=p,pel=r('4a3c38'),cam=r(cam),pan=r(pan),zap=r(zap),sue=r('302830'),cin=r('6c4828'),heb=RA['dor'],gua=r('e8e4dc'),fal=r(pan),cor=RA['dor'],bar=r('4a3c38'),gor=r('303448'),vis=r('181824'),cha=r(cam),abr=r(cam),cta=r(cam),pau=r(cam),cap=r(cam));d.update({a:(r(c) if isinstance(c,str) else c) for a,c in k.items()});return d
FS=ficha('soldado',an=.98,gr=.9,pelo='calvo',ex=('cinto','bandolera','guantes'),bota=3.4,ram=rh('e8e0c8','c03838','e8e4d8','2c2838',cin='f0ece0'));FA=ficha('artillero',an=1.16,gr=1.1,panza=.7,pelo='calvo',ex=('cinto','guantes'),bota=3.4,ram=rh('e8e0c8','34549c','c03840','2c2838',cin='f0c040'))
def pose_h(a,t,A=None):
    if a=='mov':return ciclo(t*6,6,3.4,2.2,3.,.08,.7)
    if a=='avi':return est(-1.,2.,-1.4,incl=-.12,tor=-.4)
    if a=='act':return est(4.4,-3.2,-2.2,incl=.24,z=1.4)
    return est(-2.,2.4,-1.,incl=-.3,cx=-.3,md=(3.4,-3.4,3.),mi=(3.4,-3.4,3.))
def crane(e,c,z=1.):
    c=V(*c)
    for s in(1,-1):e.grupo();e.esf(c+V(s*2.1,.2,5.2)*z,V(1.5,1.7,.9)*z,'pu')
    e.grupo();e.esf(c+V(0,-2.1,6.)*z,V(.55,.7,.4)*z,'pu');[(e.grupo(),e.cap(c+V(x,-3.8,5.)*z,c+V(x,-5.,4.7)*z,.32,.32,'pu')) for x in(-1.2,0,1.2)]
@b('soldado')
def _(e,a,t):
    q=pose_h(a,t);z=5. if a=='act' else(-1.5 if a=='avi' else 0);q.update(mi=(-1.,-4.6,3.2+z*.6),md=(-3.2,-3.4,6.2+z*.6));p=hum(e,FS,q);cb=[c for n,c in p.an if n=='cab'][0];crane(e,cb,1.);h=[c for n,c in p.an if n=='mi'][0];g=[c for n,c in p.an if n=='md'][0];d=(g-h);d=d/np.linalg.norm(d);e.grupo();e.cap(h-d*4,g+d*3.4,.95,.75,'ma');e.grupo();e.cap(g+d*3.4,g+d*8.,.6,.6,'met');e.grupo();e.cap(g+d*8.,g+d*12.4,.7,.15,'bl');e.grupo();e.cil(cb+V(0,7.2,-.4),4.6,4.,3.2,'ne2',0,None,.3);e.grupo();e.caja(cb+V(0,4.2,3.8),(3.6,.4,1.8),'pu2',.2);e.grupo();e.esf(cb+V(0,7.2,4.1),(1.5,1.7,.6),'dor');e.grupo();e.cap(cb+V(0,10.,2.),cb+V(0,13.,1.6),1.,1.4,'ro')
@b('artillero')
def _(e,a,t):
    q=pose_h(a,t);u=a=='avi';q.update(md=(-1.6,(5. if u else -3.6),(-1.4 if u else 4.6)),mi=(-1.6,(5. if u else -3.6),(-1.4 if u else 4.6)))
    if a=='act':q.update(md=(.6,-2.,7.),mi=(.6,-2.,7.))
    p=hum(e,FA,q);cb=[c for n,c in p.an if n=='cab'][0];crane(e,cb);h=sum(c for n,c in p.an if n in('mi','md'))/2;e.grupo();e.cap(cb+V(-6.4,4.4,-.4),cb+V(0,8.8,-.4),1.5,2.2,'ne2',.8);e.cap(cb+V(0,8.8,-.4),cb+V(6.4,4.4,-.4),2.2,1.5,'ne2',.8);e.grupo();e.cap(cb+V(-6.,4.8,1.4),cb+V(6.,4.8,1.4),.55,.55,'dor')
    if a!='act' or t<.3:o=h+V(0,2.6,1.);e.grupo();e.esf(o,3.3,'ne2');e.grupo();e.cap(o+V(1.,2.6,0),o+V(2.2,5.2,0),.5,.4,'cr');e.grupo();e.esf(o+V(2.4,5.8,0),(1.1,1.3,1.1),'fue')
@b('armadura')
def _(e,a,t):
    q=pose_h(a,t);q.update(md=(-1.,-4.2,5.4));an={'mov':-2.4,'avi':-2.8,'act':-1.6+t*3.2,'dol':-2.}[a];d=(S(an)*.95,.35 if a!='act' else 0.,C(an)*.95);q.update(mi=(-S(an)*4.-1.,-3. if a!='avi' else 3.,C(an)*4.4+1.5))
    s=FM;p=hum(e,s,q);A=dict(p.an);cb=A['cab'];h=A['mi'];g=A['md'];d=V(*d);e.grupo();e.esf(cb+V(0,.6,0),(5.4,6.,5.6),'met',.6);e.grupo();e.caja(cb+V(0,.8,4.9),(3.6,1.,1.4),'pu',.3);[(e.grupo(),e.esf(cb+V(s_*1.7,.8,6.),(.9,.7,.7),'vl')) for s_ in(1,-1)];e.grupo();e.cap(cb+V(0,5.8,1.),cb+V(0,8.6,-3.4),.9,1.3,'ro',.6);e.cap(cb+V(0,8.6,-3.4),cb+V(0,4.,-6.6),1.3,.7,'ro',.6);[(e.grupo(),e.cap(cb+V(x,-1.6,4.6),cb+V(x,-3.6,4.2),.3,.3,'pu')) for x in(-1.4,0,1.4)]
    e.grupo();e.caja(g+V(0,-.4,1.8),(4.2,5.2,.6),'met',.9);e.grupo();e.caja(g+V(0,-.4,2.5),(3.1,4.1,.4),'ro',.8);e.grupo();e.cap(g+V(0,-4.,3.),g+V(0,3.4,3.),.6,.6,'dor');e.cap(g+V(-2.6,.6,3.),g+V(2.6,.6,3.),.6,.6,'dor');e.grupo();e.cap(h-d*2,h+d*1.6,.8,.8,'ma');e.grupo();e.cap(h+d*2.4,h+d*14.,1.2,.4,'bl')
FM=ficha('armadura',an=1.28,gr=1.22,pelo='calvo',ex=('cinto','hombrera'),bota=5.,ram=rh(RA['met'],'8c94ac','7880a0','585e78',cin='8c5c30',gua=RA['met']));FM['ram']['cam']=RA['met'];RH['armadura']['h_cam']=RA['met'];RH['armadura']['h_pan']=RA['met'];RH['armadura']['h_zap']=R('24283c 40465c 687088 98a0b4 ccd4e0');RH['armadura']['h_cin']=RA['met']
@b('gargola')
def _(e,a,t):
    q=a=='avi' and t<.3;y=6.4+.5*S(2*PI*t);an=S(2*PI*t)*.7+.4 if not q else 1.3
    for s in(1,-1):
        e.grupo();p=V(s*2.6,y+2.4,-2.);w=p+V(s*C(an)*6.4,S(an)*6.+1.,-1.4);u=w+V(s*C(an-.7)*5.,S(an-.7)*5.,0);e.cap(p,w,1.1,.9,'pi',.4);e.cap(w,u,.9,.4,'pi',.4);[e.cap(p+(w-p)*f,p+(w-p)*f+V(s*.8,-4.2+f,0),1.3,.5,'pi2',1.) for f in(.2,.6,1.)];e.cap((w+u)/2,(w+u)/2+V(s*.3,-3.6,0),1.2,.4,'pi2',1.)
        e.grupo();e.cap((s*2.2,y-2.6,.4),(s*3.,1.6,1.4),1.7,1.3,'pi',.6);e.esf((s*3.,1.,2.4),(1.6,1.,2.2),'pi',.6);e.grupo();e.cap((s*3.6,y+1.,.8),(s*4.6,y-2.+(4. if a=='act' else 0),3.8),1.4,1.2,'pi',.6)
    e.grupo();e.esf((0,y,0),(3.9,4.5,3.2),'pi',1.4);e.esf((0,y+5.6,1.6),(3.6,3.1,3.2),'pi',1.);e.esf((0,y+4.4,4.),(2.,1.5,1.7),'pi',.9)
    for s in(1,-1):e.grupo();e.cap((s*2.,y+7.6,1.),(s*3.8,y+10.6,.2),1.1,.3,'pi2')
    ojos(e,(0,y+6.2,4.4),1.5,1.05,enf=.9,bl='luz' if not q else 'pi2');dent(e,(0,y+3.8,5.6),1.2,3,'hu')
FQ=ficha('maniqui',an=.94,gr=.88,pelo='calvo',ram=rh('ecd0a8','ecd0a8','ecd0a8','c89860',bar='ecd0a8'))
@b('maniqui')
def _(e,a,t):
    q=ciclo(t*6,6,3.,1.6,0,.0,.4) if a=='mov' else est(1.,-1.,-.6);k=S(2*PI*t);q.update(md=(1.4,-2.+2*k,5.6),mi=(1.4,-2.-2*k,5.6));q.update(lado=.12*k,cz=.35 if a!='mov' else .15);p=hum(e,FQ,q);A=dict(p.an);cb=A['cab']
    for s in(1,-1):e.grupo();e.esf(cb+V(s*2.2,.6,5.3),(.8,.8,.7),'pu')
    e.grupo();e.cap(cb+V(-1.2,-2.8,5.2),cb+V(1.2,-2.8,5.2),.4,.4,'ro');e.grupo();e.cil((0,14.,0),4.2,4.4,2.2,'rs',0,None,.5);e.grupo();e.cap((-4.6,18.,.5),(4.6,18.,.5),1.6,1.6,'rs',.8);e.grupo();e.caja((2.4,13.4,3.6),(1.6,1.1,.3),'bl',.1,0,rz(.2))
@b('espejo')
def _(e,a,t):
    y=9.4+.4*S(2*PI*t);R=rz(.08*S(2*PI*t))@rx(-.1 if a!='act' else .25);P=lambda *v:V(0,y,0)+R@V(*v);patas(e,((2.6,1,3),(-2.6,1,3)),t,'dor',.8,1.4 if a=='mov' else 0);e.grupo();e.cil(P(0,0,0),5.6,5.6,.9,'dor',0,R@rx(PI/2)@np.diag([1.,1.,1/1.35]),.5);e.grupo();e.cil(P(0,0,.7),4.2,4.2,.7,'cri',0,R@rx(PI/2)@np.diag([1.,1.,1/1.40]),.2);e.grupo();[e.esf(P(x,yy,.4),1.5,'dor') for x,yy in((0,8.2),(-2.2,7.2),(2.2,7.2))];e.grupo();e.cap(P(-2.4,-1.,1.8),P(2.,3.8,1.8),.5,.5,'bl');ojos(e,P(0,1.,1.8),1.7,1.35,enf=1.);e.grupo();e.esf(P(0,-2.6,1.7),(1.6,.7+(a=='act')*.7,.4),'pu')
@b('reloj')
def _(e,a,t):
    k=a!='mov';y=7.6+.7*abs(S(2*PI*t));R=rz(.14*S(4*PI*t)*(2 if k else 1));P=lambda *v:V(0,y,0)+R@V(*v);patas(e,((2.4,0,3),(-2.4,0,3)),t,'go',.85,1.8 if not k else .4);e.grupo();e.cil(P(0,0,0),5.6,5.6,2.,'ro',0,R@rx(PI/2),.7);e.grupo();e.cil(P(0,0,2.),4.4,4.4,.9,'cr',0,R@rx(PI/2),.2)
    for s in(1,-1):e.grupo();e.esf(P(s*3.6,6.2,0),(2.6,1.9,2.4),'dor',0,R@rz(-s*.5))
    e.grupo();e.cap(P(0,6.,0),P(1.4*S(6*PI*t),8.6,0),.5,.9,'go');ojos(e,P(0,1.4,2.8),1.6,1.35,enf=1.);an=2*PI*t;e.grupo();e.cap(P(0,-1.6,3.1),P(S(an)*2.4,-1.6+C(an)*1.6,3.1),.38,.38,'pu');e.cap(P(0,-1.6,3.1),P(1.6,-2.2,3.1),.38,.38,'pu')
@b('candil')
def _(e,a,t):
    y=5.+.5*abs(S(2*PI*t));k=a=='act';patas(e,((2.,0,3),(-2.,0,3)),t,'dor',.8,1.8 if a=='mov' else .2);e.grupo();e.esf((0,y,0),(4.6,3.,4.6),'dor',.9);e.cap((0,y+.4,3.6),(0,y+2.6,7.4),1.8,1.,'dor',1.2);e.grupo();e.cil((0,y+3.4,0),2.8,1.,1.2,'dor',0,None,.3);e.grupo();e.toro((0,y+.6,-5.4),2.2,.6,'dor',0,rz(PI/2));f=1.+.25*S(4*PI*t)+(.6 if k else 0);e.grupo();e.esf((0,y+4.6,7.8),(1.5*f,2.1*f,1.5*f),'fue',.6);e.cap((0,y+4.8,7.8),(S(4*PI*t)*.8,y+8.*f,7.4),1.2*f,.2,'fue',.7);ojos(e,(0,y+.7,4.),2.,1.3,enf=.8)
@b('buzon')
def _(e,a,t):
    k=a in('avi','act');j=1.+.03*S(2*PI*t);e.grupo();e.cil((0,1.2,0),4.6,4.4,1.,'go',0,None,.3);e.grupo();e.cil((0,8.4*j,0),4.4,4.4,6.4*j,'am',0,None,.4);e.grupo();e.esf((0,15.*j,0),(4.9,2.8,4.9),'am');ab=1.6 if k else .8+.3*S(2*PI*t);e.grupo();e.caja((0,10.,3.9),(3.2,ab,1.2),'pu',.3);dent(e,(0,10.+ab,4.9),2.5,5,'bl');[(e.grupo(),e.cap((x,10.-ab,4.9),(x,11.-ab,4.9),.5,.2,'bl')) for x in(-1.9,-.6,.6,1.9)];ojos(e,(0,13.6,4.),1.9,1.4,enf=1.);e.grupo();e.caja((0,5.2,4.3),(2.3,1.6,.5),'bl',.2)
    if k:e.grupo();e.caja((0,9.4,6.4),(2.,.25,2.2),'bl2',.1,0,rx(.3))
@b('cono')
def _(e,a,t):
    y=.8*abs(S(2*PI*t));R=rz(.12*S(2*PI*t))@rx(.25 if a=='act' else 0);P=lambda *v:V(0,y+1.6,0)+R@V(*v);patas(e,((2.2,0,2),(-2.2,0,2)),t,'pu2',1.,2.);e.grupo();e.caja(P(0,.8,0),(5.,.6,5.),'nar',.5,0,R)
    for i,(h0,h1,m) in enumerate(((1.4,4.4,'nar'),(4.4,7.4,'bl'),(7.4,10.4,'nar'),(10.4,12.2,'bl'),(12.2,14.6,'nar'))):f=lambda h:4.2-h*.235;e.grupo();e.cil(P(0,(h0+h1)/2,0),f(h0),f(h1),(h1-h0)/2,m,0,R)
    ojos(e,P(0,7.6,2.4),1.4,1.35,enf=1.);e.grupo();e.cap(P(-1.3,4.4,3.4),P(1.3,4.4,3.4),.5,.5,'pu')
@b('contenedor')
def _(e,a,t):
    ab=.25+.15*S(2*PI*t)+(.75 if a in('avi','act') else 0);y=.5*abs(S(2*PI*t))
    for x in(-5.,5.):
        for z in(-2.6,2.6):e.grupo();e.cil((x,1.1,z),1.1,1.1,.6,'pu2',0,rz(PI/2),.2)
    e.grupo();e.caja((0,6.+y,0),(6.8,4.2,4.4),'vo',.8);e.grupo();e.caja((0,10.2+y,0),(7.3,.7,4.9),'ve',.4);[(e.grupo(),e.caja((x,5.6+y,4.5),(.5,3.2,.4),'ve',.2)) for x in(-4.6,4.6)];R=rx(-ab);e.grupo();e.caja(V(0,11.+y,-4.6)+R@V(0,.9,4.8),(7.3,1.,4.9),'ve',.7,0,R)
    if ab>.3:e.grupo();e.caja((0,11.+y,.6),(6.,1.2,3.4),'pu',.3);ojos(e,(0,12.2+y,3.6),2.2,1.4,enf=.9,bl='luz')
    e.grupo();e.caja((0,6.4+y,4.6),(2.4,1.6,.3),'bl',.2);dent(e,(0,10.+y,5.2),4.8,6,'hu')
@b('patinete')
def _(e,a,t):
    k=a=='act';R=rx(-.3 if a=='avi' else 0)@rz(.15*S(2*PI*t));P=lambda *v:V(0,2.,-5.)+R@(V(*v)+V(0,0,5.));
    for z in(-5.4,6.):e.grupo();e.cil(P(0,.2,z),2.1,2.1,.7,'pu2',0,R@rz(PI/2),.4);e.grupo();e.cil(P(0,.2,z),.9,.9,.95,'met',0,R@rz(PI/2))
    e.grupo();e.caja(P(0,.9,-.4),(1.9,.6,4.8),'tu',.4,0,R);e.grupo();e.cap(P(0,1.2,5.2),P(0,13.,3.),.8,.7,'go');e.grupo();e.cap(P(-4.4,13.4,2.8),P(4.4,13.4,2.8),.65,.65,'pu2');e.grupo();e.caja(P(0,11.2,4.2),(2.5,1.8,1.),'tu',.6,0,R);ojos(e,P(0,11.4,5.2),1.35,1.2,enf=1.);e.grupo();e.esf(P(0,8.,4.8),(1.1,1.,.8),'luz')
    if k:[(e.grupo(),e.esf(P((i-1)*1.6,1.+i*.8,-8.-i*1.2-t*2),1.3-.2*i,'fan')) for i in range(3)]
@b('recibo')
def _(e,a,t):
    y=8.+.6*S(2*PI*t);n=7
    for j in range(n):
        yy=y+5.6-j*1.9;z=S(2*PI*t+j*.7)*1.1;e.grupo() if j==0 else None;e.caja((S(2*PI*t+j*.4)*.5,yy,z),(4.6,1.15,.45),'bl2',.3,.4,rx(C(2*PI*t+j*.7)*.35))
        if j in(3,4,5):e.grupo();e.cap((-3.,yy,z+.8),(1.5+j%2,yy,z+.8),.4,.4,'gr');e.grupo()
    for x in(-3.6,-1.2,1.2,3.6):e.grupo();e.cap((x,y-7.,S(2*PI*t+4.6)*1.1),(x,y-8.6,S(2*PI*t+4.6)*1.1),1.,.3,'bl2')
    e.grupo();[e.cap(p,q,.7,.7,'am') for p,q in(((-2.6,y+6.4,1.6),(-3.8,y+4.2,1.6)),((-3.8,y+4.2,1.6),(-2.4,y+4.4,1.6)),((-2.4,y+4.4,1.6),(-3.6,y+2.2,1.6)))];ojos(e,(.8,y+3.6,1.2),1.5,1.3,enf=1.);[(e.grupo(),e.cap((s*4.6,y,0),(s*7.6,y+(3. if a!='mov' else S(2*PI*t)*1.5),2.),.8,.7,'bl2')) for s in(1,-1)]
FO=ficha('sombra',an=.98,gr=.9,pelo='degradado',ram=rh(R('181034 281c50 3c2c70 584498 7c64c8'),'302058','281a4c','201440',pel=R('181034 281c50 3c2c70 584498 7c64c8')))
@b('sombra')
def _(e,a,t):
    q=pose_h(a,t);k=a=='act';q.update(md=(1.,(2. if a=='avi' else -4.),(6.6 if k else 3.4)),mi=(1.,(2. if a=='avi' else -4.),(6.6 if k else 3.4)));p=hum(e,FO,q);A=dict(p.an);cb=A['cab']
    for s in(1,-1):e.grupo();e.esf(cb+V(s*2.2,.4,5.3),(1.4,1.1,.7),'vl');e.grupo();h=A['md' if s>0 else 'mi'];[e.cap(h,h+V((i-1)*1.1,-.8,2.6),.7,.15,'mag') for i in range(3)]
    for i in range(6):f=(t+i/6.)%1;e.grupo();e.esf((S(i*2.4)*4.*(1-f*.4),10.+f*15.,-2.-C(i*2.)*2.),1.5*(1-f)+.2,'osc')
@b('ojo')
def _(e,a,t):
    y=8.4+.6*S(2*PI*t);k=a=='act';e.grupo();e.esf((0,y,0),5.6,'bl2');e.grupo();e.esf((0,y,3.6),(3.2,3.2,2.6),'ir');e.grupo();e.esf((0,y,5.4),(1.6 if not k else .9,1.8,1.2),'pu');e.grupo();e.esf((-1.3,y+1.4,5.9),.75,'bl');ab=.35 if a=='avi' else .75;e.grupo();e.esf((0,y+.5,-.4),(6.1,6.1,6.),'mg2');e.L[-1][3]=0
    e.L.pop();e.grupo();[e.cap((C(b_)*5.7,y+S(b_)*5.7*ab+1.2,2.6),(C(b_+.35)*5.7,y+S(b_+.35)*5.7*ab+1.2,2.6),.95,.95,'mg2',.3) for b_ in np.arange(.1,2.8,.35)];[(e.grupo(),e.cap((x,y+5.4*ab+1.6,2.8),(x*1.4,y+7.6*ab+2.2,3.6),.45,.2,'mg2')) for x in(-3.4,-1.2,1.2,3.4)]
    q=V(0,y-1.,-4.8);e.grupo()
    for i in range(4):n=q+V(S(2*PI*t+i)*1.2,-1.6,-.6);e.cap(q,n,1.4-.3*i,1.1-.3*i,'mg',.5);q=n
@b('grieta')
def _(e,a,t):
    k=a in('avi','act');g=1.+.08*S(2*PI*t)+.2*k;e.grupo();[e.esf((x*g,yy,0),(w*g,h,.8),'mag',1.) for x,yy,w,h in((0,8.,2.6,7.),(-1.6,11.6,1.6,3.6),(1.8,5.,1.7,3.8))];e.grupo();[e.esf((x*g,yy,.7),(w*g*.6,h*.82,.6),'pu',.8) for x,yy,w,h in((0,8.,2.6,7.),(-1.6,11.6,1.6,3.6),(1.8,5.,1.7,3.8))];ojos(e,(0,9.,1.6),1.3 if not k else 1.7,1.2,enf=.9,bl='luz')
    for i in range(7):an=2*PI*(t*.5+i/7.);rr=5.5+S(i*3.)*1.5;e.grupo();e.esf((C(an)*rr,8.+S(an)*6.,S(an*2)),(.9,1.1,.8),'pi')
    for s in(1,-1):e.grupo();p=V(s*1.5,3.,1.);q=p+V(s*3.4,1.5+k*3.,3.+k*2.);e.cap(p,q,1.,.9,'osc');[e.cap(q,q+V((i-1)*1.,.6,1.8),.55,.2,'osc') for i in range(3)]
@b('estrella')
def _(e,a,t):
    y=7.6;R=rz(2*PI/5*t*(2 if a=='act' else 1))
    for i in range(5):an=PI/2+i*2*PI/5;d=R@V(C(an),S(an),0);e.grupo() if i==0 else None;e.cap(V(0,y,0)+d*1.5,V(0,y,0)+d*7.4,2.5,.9,'nar',1.2)
    e.esf((0,y,0),(3.7,3.7,2.4),'nar',1.4);[(e.grupo(),e.esf(V(0,y,1.7)+(R@V(C(PI/2+i*2*PI/5),S(PI/2+i*2*PI/5),0))*4.6,.8,'am')) for i in range(5)];ojos(e,(0,y+.6,2.2),1.6,1.4,enf=1.);e.grupo();e.esf((0,y-2.,2.2),(1.4,.7,.5),'pu')
@b('gremial')
def _(e,a,t):
    k=a in('avi','act');y=.4*S(2*PI*t);e.grupo();e.cil((0,6.+y*.5,0),5.2,2.9,5.6,'mo2',1.2,None,.4);tela(e,3.,'mo2',4.4,t,3);e.esf((0,11.6+y,0),(4.,3.,3.2),'mo2',1.6);e.grupo();e.esf((0,16.+y,.2),(4.6,4.8,4.4),'mo2',1.);e.cap((0,18.+y,-1.),(0,21.6+y,-4.4),2.6,.7,'mo2',1.8);e.grupo();e.esf((0,15.6+y,3.2),(3.2,3.6,1.8),'pu');e.grupo();e.esf((0,15.6+y,4.4),(2.5,3.,1.),'hu')
    for s in(1,-1):
        e.grupo();e.esf((s*1.1,16.+y,5.3),(.7,.9,.4),'pu');h=V(s*(3.4 if k else 4.4),(17. if k else 9.)+y+S(2*PI*t),4.6);e.grupo();e.cap((s*3.6,12.+y,.6),h,1.7,1.9,'mo2',.6);e.grupo();e.esf(h+V(0,.6,1.2),1.2,'pie')
        if k:e.grupo();e.esf(h+V(0,3.,1.),1.6+.3*S(4*PI*t),'mag')
    e.grupo();e.cap((0,11.4+y,3.2),(0,5.,5.),.55,.55,'dor');e.grupo();e.esf((0,10.4+y,3.6),(1.3,1.3,.5),'dor')
@b('ladrillo')
def _(e,a,t):
    k=a=='act';y=1.8+1.*abs(S(2*PI*t))*(a!='avi');patas(e,((3.4,0,2),(-3.4,0,2)),t,'ma',1.2,1.6 if a=='mov' else 0);R=rx(.12 if k else 0);P=lambda *v:V(0,y+6.,0)+R@V(*v);e.grupo();e.caja(P(0,0,0),(7.,5.6,4.),'lad',.7,0,R)
    for yy in(-1.9,1.9):e.grupo();e.caja(P(0,yy,.15),(7.05,.35,4.05),'cr',.05,0,R)
    for x,yy in((-2.4,3.8),(2.6,3.8),(-4.6,0),(4.8,0),(-2.4,-3.8),(2.6,-3.8)):e.grupo();e.caja(P(x,yy,.15),(.32,1.8,4.05),'cr',.05,0,R)
    ojos(e,P(0,1.,4.),2.6,1.8,enf=1.);e.grupo();e.caja(P(0,-2.8,4.1),(3.,.9+k*.5,.5),'pu',.2,0,R);dent(e,P(0,-2.,4.6),2.2,4,'bl')
RA.update(bl2=R('6c7088 a0a8bc d0d8e4 f0f4f8 ffffff ffffff'),vl2=R('b8d820 e8f860 f8ffb0'),mr=r('8c3c28'),mr2=r('6c3c78'),mo2=r('5c3c98'),ala=R('a0d0e8 d0ecf8 f4fcff'),pu2=R('1c1828 2c2638 443c54 645c78'),go2=r('40305c'),mg=r('c05898'),mg2=r('a04888'),te=r('b86040'),ti=r('7c5838'),ne2=R('16121e 241e30 383048 585070 8880a0'),fan=R('8090c0 a8b8e0 d0dcf4 f0f6ff ffffff'),pi=r('8c8890'),pi2=r('6c6878'),cri=R('3868a0 60a0d0 98d8f0 d0f8ff'),lad=r('b85440'),ir=R('1c5c8c 2c98c8 60d8f0'))
for n,d in RH.items():pass
CEL,OX,OY=56,28,48;ESC=dict(rata=1.55,gaviota=1.45,paloma=1.4,gato=1.35,cucaracha=1.45,avispa=1.5,cangrejo=1.4,medusa=1.4,pez=1.5,charco=1.45,erizo=1.45,pulpo=1.35,caracol=1.4,planta=1.4,chumbera=1.4,hoja=1.55,raiz=1.35,murcielago=1.45,farolillo=1.4,fantasma=1.5,sabana=1.45,soldado=.84,artillero=.84,armadura=.88,gargola=1.3,maniqui=.86,espejo=1.25,reloj=1.4,candil=1.5,buzon=1.3,cono=1.45,contenedor=1.45,patinete=1.4,recibo=1.5,sombra=.86,ojo=1.4,grieta=1.45,estrella=1.55,gremial=1.15,ladrillo=1.45);SEQ=[('mov',i/6.) for i in range(6)]+[('avi',0.),('avi',.5)]+[('act',0.),('act',.33),('act',.66)]+[('dol',0.)]
def escala(e,f):
    for l in e.L:
        l[3]*=f
        for i in((4,5,6,16,17,18,19,20,21,22,23,24,25) if l[0]==1 else(4,5,6,16,17,18,19)):l[i]*=f
def ram_de(n):return {**RA,**RH.get(n,{})}
def cuadro(n,a,t,d,cel=CEL,ox=OX,oy=OY,S_=5):
    e=Esc();B[n](e,a,t);escala(e,ESC.get(n,1.));a_,_,_=pixela(e,ram_de(n),cel,cel,ox,oy,-d*PI/4,.45,S_,peso=PE);return a_
def bicho(n):return n,np.vstack([np.hstack([cuadro(n,a,t,d) for a,t in SEQ]) for d in range(5)])
if __name__=='__main__':
    import sys,json;from multiprocessing import Pool
    if len(sys.argv)>1 and sys.argv[1]=='ver':
        N=sys.argv[2].split(',') if len(sys.argv)>2 else list(B);f=lambda n:np.hstack([cuadro(n,'mov',.17,0),cuadro(n,'mov',.17,1),cuadro(n,'act',.33,2)])
        L=[f(n) for n in N];k=8 if len(N)>12 else 4;L+=[L[0]*0]*(-len(L)%k);ver(np.vstack([np.hstack(L[i:i+k]) for i in range(0,len(L),k)]),'/opt/q/ver.png',2 if k==8 else 4)
    else:
        with Pool(4) as p:R_=dict(p.map(bicho,list(B),1))
        K=6;w,h=CEL*len(SEQ),CEL*5;im=np.zeros((h*(-(-len(B)//K)),w*K,4),np.uint8);J={}
        for i,n in enumerate(B):x,y=(i%K)*w,(i//K)*h;im[y:y+h,x:x+w]=R_[n];J[n]=[x,y]
        G=os.path.dirname(os.path.abspath(__file__))+'/../game/gfx/';Image.fromarray(im).save(G+'bichos.png',optimize=True);json.dump(J,open(G+'bichos.json','w'));print(im.shape)
