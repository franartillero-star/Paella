"""Los quince jefes. f(e,a,t): mov 6, avi 2, act 4, atu 2 (vendido). Celda 144x136, 3 direcciones y espejo."""
from fauna import *
import fauna
J={}
def j(n):
    def d(f):J[n]=f;return f
    return d
def st(a):return a=='atu'
def ojb(e,c,sep,rr,R=np.eye(3),a='mov',bl='luz',**k):
    if st(a): # mareado: aspas
        for sg in(1,-1):
            o=V(*c)+R@V(sg*sep,0,rr*.4);e.grupo();[e.cap(o+R@V(-rr*.7,s*rr*.7,0),o+R@V(rr*.7,-s*rr*.7,0),rr*.22,rr*.22,'pu') for s in(1,-1)]
    else:ojos(e,c,sep,rr,R,bl=bl,**k)
@j('anguila')
def _(e,a,t):
    k=a=='act';w=S(2*PI*t);P=[V(9,-.5,-7),V(11,5,-6),V(5,10,-8),V(-6,11,-7),V(-9,17,-4),V(-3+w,25,-1),V(0+w,30,3+(5 if k else 0)-(3 if a=='avi' else 0))]
    if st(a):P[-2]=V(-3,20,2);P[-1]=V(2,19,9)
    e.grupo();e.cil((0,.4,-2),15.,14.,.4,'az',0,None,.5);e.grupo();[e.toro((x,.9,z),rr,.8,'agu') for x,z,rr in((9,-7,4.+w*.6),(0,-1,11.+w))]
    e.grupo();n=22;Q=[]
    for i in range(n+1):f=i/n*(len(P)-1);q=min(int(f),len(P)-2);u=f-q;p0=P[max(0,q-1)];p1=P[q];p2=P[q+1];p3=P[min(len(P)-1,q+2)];Q.append(.5*((2*p1)+(-p0+p2)*u+(2*p0-5*p1+4*p2-p3)*u*u+(-p0+3*p1-3*p2+p3)*u**3))
    for i in range(n):e.cap(Q[i],Q[i+1],3.4+.05*i,3.45+.05*i,'ang',.8)
    e.grupo();[e.cap(Q[i]+V(0,2.4,-1.6),Q[i+1]+V(0,5.6+S(i+2*PI*t)*.8,-3.),.9,.5,'fin',.9) for i in range(3,n-3)];h=P[-1];ab=2.6 if(k or a=='avi') else 1.+.4*w;R=rx(.1)
    e.grupo();e.esf(h+V(0,1.6+ab*.4,1.),(5.2,3.9,6.4),'ang',1.4);e.esf(h+V(0,.6+ab*.4,5.6),(3.9,2.3,3.6),'ang',1.4);e.grupo();e.esf(h+V(0,-2.-ab*.7,3.4),(4.2,1.9,5.6),'ang2',.6,rx(.2+ab*.05));e.grupo();e.esf(h+V(0,-.8,3.2),(3.8,1.5+ab*.6,5.2),'boq');[(e.grupo(),e.cap(h+V(x,.2+ab*.3,8.2-abs(x)*.7),h+V(x,-1.8+ab*.3,8.4-abs(x)*.7),.7,.2,'hu')) for x in(-3.,-1.8,-.6,.6,1.8,3.)];[(e.grupo(),e.cap(h+V(x,-2.6-ab*.7,7.8-abs(x)*.6),h+V(x,-.8-ab*.7,8.-abs(x)*.6),.6,.2,'hu')) for x in(-2.4,-.8,.8,2.4)]
    ojb(e,h+V(0,4.4+ab*.4,3.4),3.2,1.9,a=a,bl='luz',enf=1.)
    for s in(1,-1):e.grupo();p=h+V(s*3.4,1.,7.);q=p+V(s*4.,-1.+w,2.5);e.cap(p,q,.6,.5,'fin',.3);e.cap(q,q+V(s*2.5,-3.-w,1.),.5,.25,'fin',.3);e.grupo();[e.cap(h+V(s*4.4,2.,-1.),h+V(s*8.6,3.+d*3.2,-3.4),1.,.5,'fin',1.) for d in(-1,0,1)]
@j('ficus')
def _(e,a,t):
    w=S(2*PI*t);k=a=='act';al=a=='avi'
    for i in range(7):an=PI*(i/6.)+.0;q=V(C(an)*4.,2.,S(an)*3.);u=V(C(an)*(11+w*.6),.6,S(an)*8.);e.grupo();e.cap(q,(q+u)/2+V(0,1.6,0),2.2,1.6,'tro',.8);e.cap((q+u)/2+V(0,1.6,0),u,1.6,.6,'tro',.8)
    e.grupo();e.cil((0,3.6,0),6.8,8.4,3.4,'te',0,None,.6);e.grupo();e.cil((0,7.2,0),9.2,9.2,1.2,'te',0,None,.5);e.grupo();e.cap((0,6.,0),(0,16.,0),5.8,5.,'tro',1.4);e.cap((0,16.,0),(-2.+w*.4,23.,-1.),5.,3.6,'tro',1.4);e.cap((1.,16.,0),(5.,23.,-1.),3.,2.2,'tro',1.4)
    for s in(1,-1):
        h=V(s*(15. if not k else 13.),(26. if al else(5. if k else 13.+w*1.5*s)),(1. if not k else 10.));c=V(s*11.,17.+(4 if al else 0),1.);e.grupo();e.cap((s*3.6,17.,1.),c,2.6,2.2,'tro',.8);e.cap(c,h,2.2,1.9,'tro',.8);[e.cap(h,h+V(s*(1.4-i*1.4),-2.6 if not al else 2.6,1.6*(i-1)+1.2),1.1,.35,'tro',.7) for i in range(4)]
    r_=np.random.default_rng(4);e.grupo()
    for i in range(30):an=r_.uniform(0,2*PI);h=r_.uniform(-.35,1);R_=np.sqrt(max(0,1-h*h*.8));p=V(C(an)*R_*13.5,29.+h*9.5+S(2*PI*t+i)*.35,S(an)*R_*9.5-1);(e.grupo() if i%4==0 else 0);e.esf(p,r_.uniform(3.4,5.),'hoj1' if i%3 else 'hoj2',1.2)
    for i in range(5):an=i*1.3+.4;e.grupo();e.esf((C(an)*11.,26.+S(an*3)*5,6.+S(an)*3.),1.3,'rs')
    ojb(e,(0,16.2,5.),2.5,2.,a=a,bl='luz',enf=1.);e.grupo();o=2.4 if(k or al) else 1.3;e.esf((0,11.2,5.2),(3.4,o,1.2),'pu');dent(e,(0,11.2+o*.8,6.),2.4,4);e.grupo();e.cap((-3.6,8.6,8.8),(3.6,8.6,8.8),.4,.4,'dor')
@j('canon')
def _(e,a,t):
    k=a=='act';re=-3.*(k and t<.3)+(1.5 if a=='avi' else 0);w=S(2*PI*t);y=8.;R=rx(-.12 if a!='avi' else -.35);P=lambda *v:V(0,y,re)+R@V(*v)
    for s in(1,-1):
        e.grupo();c=V(s*7.6,6.4,-2.+re*.5);e.toro(c,5.4,1.2,'mrr',0,rz(PI/2));e.grupo();e.cil(c,1.8,1.8,1.5,'dor',0,rz(PI/2),.4)
        for i in range(6):an=i*PI/3+t*2*PI/6*2;e.grupo();e.cap(c,c+V(0,S(an)*5.2,C(an)*5.2),.8,.7,'ma')
    e.grupo();e.cap(P(-3.,-2.,-3.),V(-3.,1.,-14.),1.6,1.3,'ma',.4);e.cap(P(3.,-2.,-3.),V(3.,1.,-14.),1.6,1.3,'ma',.4);e.cap((-3.,1.,-14.),(3.,1.,-14.),1.3,1.3,'ma',.4)
    e.grupo();e.cil(P(0,0,-5.),6.4,6.,4.,'brz',0,R@rx(PI/2),.8);e.esf(P(0,0,-9.),5.8,'brz',.8);e.esf(P(0,0,-15.),1.8,'brz',.8);e.grupo();e.cil(P(0,0,4.),5.4,4.8,6.,'brz',0,R@rx(PI/2),.5)
    for z in(-1.2,4.,9.6):e.grupo();e.toro(P(0,0,z),5.4 if z<9 else 5.2,1.1 if z<9 else 1.5,'dor',0,R@rx(PI/2))
    e.grupo();e.cil(P(0,0,10.6),4.1,4.1,.8,'pu',0,R@rx(PI/2),.2)
    if k:e.grupo();e.esf(P(0,0,13.+t*6),(4.2*(1-t*.6),4.2*(1-t*.6),4.),'fue',1.);e.esf(P(0,2.,16.+t*8),3.*(1-t*.6),'fan',1.)
    ojb(e,P(0,6.6,5.2),2.7,2.3,a=a,bl='bl',enf=1.);dent(e,P(0,4.4,11.),3.,5);[(e.grupo(),e.cap(P(x,-4.4,11.),P(x,-3.,11.4),.6,.25,'hu')) for x in(-2.,0,2.)]
    e.grupo();[e.cap(P(s*.4,3.,12.),P(s*4.6,1.6-w*.3,12.),1.1,.4,'gr',.6) for s in(1,-1)];e.grupo();e.cil(P(0,12.4,1.),4.8,4.4,3.4,'ne2',0,R,.4);e.grupo();e.caja(P(0,9.4,4.8),(4.6,.5,2.),'pu2',.3,0,R);e.grupo();e.esf(P(0,12.6,5.4),(1.8,2.,.7),'dor');e.grupo();e.cap(P(0,15.,3.),P(0,20.,2.4),1.1,1.7,'ro',.5);f=P(0,5.6,-9.);e.grupo();e.cap(f,f+V(.6,3.4,-.6),.5,.45,'cr');e.grupo();e.esf(f+V(.6,4.4,-.6),1.3+.3*w,'fue')
@j('percebe')
def _(e,a,t):
    w=S(2*PI*t);k=a=='act';al=a=='avi';b_=.5*abs(w);patas(e,((3.4,0,6),(-3.4,0,6)),t,'pu2',2.,2.6 if a=='mov' else 0,1.6);e.grupo();e.cap((0,6.+b_,0),(0,14.+b_,-.4),6.4,5.4,'pct',1.6)
    for i in range(6):yy=6.+i*1.7;e.grupo();e.toro((0,yy+b_,0),5.4-.15*i,.8,'pct2')
    e.grupo();e.cil((0,9.+b_,0),6.9,6.3,3.6,'mar',0,None,.6);[(e.grupo(),e.esf((s*1.9,yy+b_,6.6),.75,'dor')) for s in(1,-1) for yy in(7.2,9.4,11.4)];e.grupo();e.cil((0,6.2+b_,0),7.,7.,.8,'dor',0,None,.2)
    h=V(0,20.+b_,.4);ab=1.8 if k or al else .7+.3*w # uñas del percebe: la cabeza
    e.grupo();e.esf(h+V(0,0,0),(5.6,5.,5.),'pct',1.2);[(e.grupo(),e.cap(h+V(x,-1.6,z),h+V(x*1.35,4.4+abs(z)*.2,z*1.2),2.9,.8,'una',.4)) for x,z in((-3.6,1.),(3.6,1.),(-2.4,-3.2),(2.4,-3.2),(0,-4.2))]
    ojb(e,h+V(0,1.2,4.8),2.2,1.9,a=a,bl='bl',enf=1.);e.grupo();e.esf(h+V(0,-2.6,4.6),(2.6,ab,1.),'pu');e.grupo();[e.cap(h+V(s*.4,-1.2,5.6),h+V(s*4.2,-2.8+w*.3,5.),1.1,.4,'cr',.5) for s in(1,-1)];e.grupo();e.cap(h+V(-6.,5.4,.6),h+V(0,9.,0),1.6,3.,'mar',1.);e.cap(h+V(0,9.,0),h+V(6.,5.4,.6),3.,1.6,'mar',1.);e.cap(h+V(-5.,5.4,3.),h+V(5.,5.4,3.),1.4,1.4,'mar',.8);e.grupo();e.esf(h+V(0,7.6,3.6),(1.7,1.7,.7),'dor')
    for s in(1,-1):
        an=(2.4 if al else(-.5 if k else -.9+.25*w*s));c=V(s*8.4,12.+b_+(2 if al else 0),1.6);m=c+V(s*2.6,S(an)*6.,C(an)*4.+(3 if k else 0));e.grupo();e.cap((s*5.2,14.+b_,0),c,2.2,2.,'mar',.7);e.cap(c,m,2.,1.8,'mar',.7);e.grupo();e.esf(m,2.1,'dor')
        if s>0:e.grupo();q=[m+V(0,0,1.5),m+V(0,-1.,4.5),m+V(0,1.2,6.4),m+V(0,3.6,5.)];[e.cap(q[i],q[i+1],.9-.2*i,.75-.2*i,'met',.3) for i in range(3)]
        else:e.grupo();[e.cap(m,m+V((i-1)*1.5,-.6,3.2),1.2,.9,'pct',.5) for i in range(3)]
FC=ficha('coronel',an=1.3,gr=1.2,pelo='calvo',ex=('cinto','guantes','bandolera'),bota=4.6,ram=rh('e8e0c8','2c4c90','e8e4d8','1c1828',cin='f0c040'))
def quita_cabeza(e,p,m): # borra lo que quede por encima del cuello
    pass
@j('coronel')
def _(e,a,t):
    q=pose_h('mov' if a=='mov' else a,t) if not st(a) else est(-1.,1.,-3.4,incl=.35,cx=.4,md=(1.4,-6,3),mi=(1.4,-6,3));an={'mov':-2.3+.1*S(2*PI*t),'avi':-2.8,'act':-1.8+t*4.,'atu':-1.}[a];d=V(S(an)*.92,.42 if a!='act' else -.05,C(an)*.92);q.update(mi=(-S(an)*4.2-1.,-2.6 if a!='avi' else 4.,C(an)*4.4+1.5),md=(.6,-3.6 if a!='avi' else -1.,5.4));n0=len(e.L);p=hum(e,FC,q);A=dict(p.an);cb=A['cab']
    e.L=[l for l in e.L[:n0]]+[l for l in e.L[n0:] if e.M[int(l[1])-1] not in('h_pel','h_nar') and not(e.M[int(l[1])-1] in('h_piel','h_bar') and np.linalg.norm((np.array(l[4:7]) if l[0]!=1 else np.array(l[23:26]))-cb)<6.6)] # fuera cabeza
    nk=cb+V(0,-4.6,-.4);e.grupo();e.cil(nk,2.9,3.4,1.,'dor',0,None,.3);e.grupo();e.cil(nk+V(0,.7,0),2.3,2.3,.5,'pu',0,None,.2)
    for i in range(5):f=(t+i/5.)%1;e.grupo();e.esf(nk+V(S(i*2.+f*4)*1.4,1.2+f*7.,C(i*3.)*1.),1.5*(1-f)+.3,'mag')
    for s in(1,-1):e.grupo();e.esf(nk+V(s*7.2,-2.2,0),(2.7,1.,2.5),'dor');[(e.grupo(),e.cap(nk+V(s*7.2+C(i)*2.2,-2.4,S(i)*2.),nk+V(s*7.4+C(i)*2.4,-4.6,S(i)*2.2),.42,.36,'dor')) for i in range(0,6)]
    h=A['mi'];e.grupo();e.cap(h-d*2,h+d*1.6,.8,.8,'ma');e.grupo();e.toro(h+d*.6,1.8,.5,'dor');e.grupo();pr=h+d*2
    for i in range(6):q_=pr+d*2.7+V(0,.12*i,0);e.cap(pr,q_,1.-.1*i,.92-.1*i,'met',.3);pr=q_
    c=A['md']+V(0,3.2,1.);z=.62;e.grupo();e.esf(c+V(0,1.6,0),V(5.,5.,4.8)*z,'hu',1.);e.esf(c+V(0,-1.,.8),V(3.4,2.6,3.2)*z,'hu',1.);crane(e,c+V(0,1.4,0),z);e.grupo();e.cap(c+V(-4.,4.2,0),c+V(0,6.,0),1.1,1.9,'ne2',.8);e.cap(c+V(0,6.,0),c+V(4.,4.2,0),1.9,1.1,'ne2',.8);[(e.grupo(),e.esf(c+V(s*1.25,1.5,3.1),.5,'fue')) for s in(1,-1)];[(e.grupo(),e.esf(nk+V(x,-5.,3.6),(.7,.7,.4),'dor')) for x in(-2.,-3.6,2.4)]
@j('marea')
def _(e,a,t):
    w=S(2*PI*t);k=a=='act';al=a=='avi';y=0 if not st(a) else -5.
    e.grupo();e.cil((0,.8,0),17.,15.,.6,'az',1.,None,.6);[e.esf((C(i*PI/4+t*2)*13.,1.6+abs(S(2*PI*t+i))*1.6,S(i*PI/4+t*2)*10.),(3.6,2.4,3.),'az',2.) for i in range(8)];e.cil((0,8.+y,0),8.5,4.6,8.,'az',2.,None,.6);e.esf((0,17.+y,0),(5.6,5.6,4.6),'az',2.4);e.esf((0,26.+y,.4),(5.6,6.,5.2),'az',1.8)
    e.grupo();[e.cap((C(an)*4.6,29.+y,S(an)*3.8),(C(an)*(7.4+w*.5),34.5+y+S(an*3+2*PI*t)*1.6,S(an)*5.),1.7,.5,'agu',1.) for an in np.arange(0,2*PI,PI/4)]
    for s in(1,-1):
        c=V(s*11.,20.+y+(6 if al else 0),1.);h=V(s*(14. if not k else 8.),(30. if al else 12.+w*2*s)+y,(3. if not k else 13.));e.grupo();e.cap((s*4.6,20.+y,0),c,2.6,2.8,'az',1.);e.cap(c,h,2.8,3.4,'az',1.);e.grupo();[e.cap(h,h+V(s*(i-1.5)*1.6,(3. if al else -3.2),1.6),1.6,.6,'agu',.8) for i in range(4)]
    for i in range(12):an=i*PI/6+t*PI/3;e.grupo();e.esf((C(an)*15.4,1.8,S(an)*12.4),(1.5,1.,1.4),'agu')
    ojb(e,(0,26.6+y,5.),2.3,1.9,a=a,bl='bl',enf=.9);e.grupo();e.esf((0,22.8+y,5.),(1.8,1.8 if k else .7,.8),'pu');e.grupo();e.esf((-2.4,30.4+y,3.),(1.6,1.1,1.),'bl')
FR=ficha('reflejo',an=.9,gr=.84,to=1.1,mujer=1,falda=1.35,pelo='largo',ex=(),ram=rh(RA['fan'],R('3868a0 60a0d0 98d8f0 d0f8ff ffffff'),'5c3c98','5c3c98',pel=R('241848 3c2c78 6048a8 9078d0 c0b0f0'),nar=RA['fan'],fal=R('30246c 5848a8 8878d8 b8b0f8 f0f0ff')))
@j('reflejo')
def _(e,a,t):
    w=S(2*PI*t);k=a=='act';q=dict(y=1.4+w*.4,md=(3.4,(5. if a=='avi' else -1.5+w),2.6 if not k else 6.),mi=(3.4,(5. if a=='avi' else -1.5-w),2.6 if not k else 6.),cox=1.5*w,coz=-1.2,cx=-.08)
    if st(a):q.update(incl=.3,cx=.4,md=(1,-7,3),mi=(1,-7,3))
    p=hum(e,FR,q);A=dict(p.an);cb=A['cab']
    for i in range(7):an=PI*(.0+i/6.);d=V(C(an),S(an),0);c=cb+V(0,-1.5,-3.4)+d*(10.5+(i%2)*2.4+w*.4);R=rz(an-PI/2)@ry(.2);e.grupo();e.caja(c,(1.7,3.4,.4),'cri',.2,0,R);e.grupo();e.caja(c-V(0,0,.4),(2.3,4.,.35),'dor',.3,0,R)
    e.grupo();e.esf(cb+V(0,-.4,4.4),(3.7,4.5,1.2),'fan');[(e.grupo(),e.esf(cb+V(s*1.7,.6,5.4),(1.1,.6 if not st(a) else .2,.5),'mag')) for s in(1,-1)];e.grupo();e.cap(cb+V(1.8,-.6,5.4),cb+V(2.,-3.,4.9),.34,.2,'cri');e.grupo();e.cap(cb+V(-.8,-2.8,5.3),cb+V(.8,-2.8,5.3),.36,.36,'ro');e.grupo();[e.cap(cb+V(x,4.8,1.),cb+V(x*1.35,8.4-abs(x)*.5,.8),.8,.25,'dor') for x in(-3.6,-1.8,0,1.8,3.6)]
    for i in range(6):an=2*PI*(t*.5+i/6.);e.grupo();e.caja((C(an)*11.,6.+S(an*2)*2.,S(an)*9.),(1.,1.7,.25),'cri',.1,0,ry(an)@rz(an*2))
FL=ficha('ladron',an=1.02,gr=.86,pi=1.35,to=1.05,pelo='calvo',ex=('abrigo','guantes'),bota=2.,ram=rh(RA['osc'],'4c3c6c','3c3058','201838',abr='74489c',nar=RA['osc'],gua=R('181024 2c2040 443460')))
@j('ladron')
def _(e,a,t):
    q=pose_h(a if a!='atu' else 'dol',t);k=a=='act';an={'mov':-1.3,'avi':-2.8,'act':-1.8+t*3.8,'atu':-1.}[a];d=V(S(an)*.6,.8,C(an)*.3) if a in('mov','atu') else V(S(an)*.95,.3 if not k else 0,C(an)*.95);d/=np.linalg.norm(d);q.update(mi=(-S(an)*4.4-1.,-3. if a!='avi' else 4.,C(an)*4.4+2.),md=(.6,-5.,4.4));p=hum(e,FL,q);A=dict(p.an);cb=A['cab'];h=A['mi']
    [(e.grupo(),e.esf(cb+V(s*2.3,.7,5.3),(1.6,1.3 if not st(a) else .3,.8),'luz')) for s in(1,-1)];e.grupo();[e.cap(cb+V(x,-3.,5.),cb+V(x+1.3,-3.-(.5 if x<0 else -.5),5.),.5,.5,'luz') for x in(-2.2,-.9,.4)];e.grupo();e.cil(cb+V(0,4.4,-.4),7.2,7.2,.5,'ne2',0,rx(-.06),.3);e.grupo();e.cil(cb+V(0,9.4,-.6),4.6,5.2,4.6,'ne2',.4,rx(-.08),.4);e.grupo();e.cil(cb+V(0,5.8,-.4),4.9,4.9,.8,'mag',0,None,.2)
    e.grupo();e.cap(h-d*9.,h+d*12.,.9,.9,'go');e.grupo();c=h+d*14.;[e.cap(h+d*12.,h+d*12.+V(s*2.6,1.4,0),.8,.6,'go') for s in(1,-1)];e.grupo();e.caja(c+V(0,1.,0),(1.9,2.4,1.9),'luz',.6);e.grupo();e.cil(c+V(0,4.,0),2.8,.8,.9,'go',0,None,.2)
    for i in range(6):f=(t+i/6.)%1;e.grupo();e.esf((S(i*2.4)*6.,2.+f*16.,-3.+C(i*2.)*3.),1.8*(1-f)+.2,'osc')
FC2=ficha('camarero',an=.98,gr=.84,pi=1.32,to=1.08,pelo='calvo',ex=('chaleco','pajarita'),bota=2.2,ram=rh(RA['osc'],'e8e8f0','201c34','14101f',cha='2a2444',paj='c02c44',nar=RA['osc']))
def jamon(e,c,d,z=1.): # pata entera: caña, maza y pezuña
    c=V(*c);d=V(*d)/np.linalg.norm(d);e.grupo();e.cap(c-d*3.4*z,c+d*1.2*z,3.0*z,2.3*z,'jam',1.2);e.cap(c+d*1.2*z,c+d*5.4*z,2.0*z,1.05*z,'jam',.8);e.grupo();e.esf(c-d*4.9*z,(2.5*z,2.3*z,1.6*z),'jam2');e.grupo();e.cap(c+d*5.4*z,c+d*7.*z,.95*z,1.0*z,'ne2');e.grupo();e.toro(c+d*4.4*z,1.5*z,.35*z,'hu')
@j('camarero')
def _(e,a,t):
    w=S(2*PI*t);q=pose_h(a if a!='atu' else 'dol',t);k=a=='act'
    md={'mov':(-3.2,1.2+.3*w,4.6),'avi':(-3.6,6.5,-1.),'act':(1.2-t*6.,-1.+t*2.,8.),'atu':(3.,-6.,2.)}[a];q.update(md=md,mi=(2.,-3.4,-3.) if a!='avi' else (-1.,-3.,5.))
    p=hum(e,FC2,q);A=dict(p.an);cb=A['cab'];h=A['md'];g=A['mi']
    [(e.grupo(),e.esf(cb+V(s*2.2,.9,5.2),(1.25,1.5 if not st(a) else .3,.8),'luz')) for s in(1,-1)];e.grupo();[e.cap(cb+V(x,-2.7,5.2),cb+V(x+1.,-2.7-(.35 if x<0 else -.35),5.2),.32,.32,'luz') for x in(-1.6,-.5,.6)]
    e.grupo();[e.cap(cb+V(s*.3,-1.,5.6),cb+V(s*3.1,-.4,5.),.75,.25,'ne2',.4) for s in(1,-1)];e.grupo();e.cap(cb+V(-3.6,5.2,1.),cb+V(3.4,5.4,.6),1.7,1.5,'ne2',.9)
    e.grupo();jamon(e,(g+V(0,1.,-1.)) if a!='act' else g+V(0,2.,0),(.55,.8,-.35) if a!='act' else (.1,.5,.9),1.05)
    if st(a):e.grupo();e.cil((7.,.5,6.),6.4,6.,.6,'met',0,rx(.1),.3);[(e.grupo(),e.esf((7.+x,1.5,6.+z),(1.2,.6,1.2),'hu')) for x,z in((-2.,1.),(2.4,-1.))]
    else:
        R=rx(.1*w) if a=='mov' else(rx(-.2) if a=='avi' else rx(PI/2*.9));c=h+R@V(0,1.5,0) if a!='act' else h+V(0,.6,1.8)
        e.grupo();e.cil(c,7.,6.4,.6,'met',0,R,.3);e.grupo();e.toro(c+R@V(0,.5,0),6.8,.45,'met',0,R)
        if a!='act':
            e.grupo();e.cil(c+R@V(-2.4,2.2,1.),1.25,1.,1.7,'bl',0,R,.2);e.grupo();e.cil(c+R@V(-2.4,3.5,1.),1.1,1.15,.6,'fue',0,R,.2);e.grupo();[e.cil(c+R@V(2.6,1.2+i*.8,-1.),2.5-.15*i,1.9,.35,'hu',0,R,.15) for i in range(3)]
        else:
            for i in range(3):f=(t+i/3.)%1;e.grupo();e.cil(c+V((i-1)*4.,2.+f*3.,3.+f*8.),1.9,1.5,.35,'hu',0,rx(1.2*f+i),.15)
    for i in range(6):f=(t+i/6.)%1;e.grupo();e.esf((S(i*2.4)*5.,1.5+f*12.,-3.+C(i*2.)*3.),1.6*(1-f)+.2,'osc')
@j('perro')
def _(e,a,t):
    w=S(2*PI*t);k=a=='act';al=a=='avi';y=9.5+.6*abs(w)-(2.4 if al else 0)-(4.5 if st(a) else 0);z=3. if k else(-2. if al else 0);patas(e,((4.8,5.,y-1),(-4.8,5.,y-1),(4.6,-7.,y-1),(-4.6,-7.,y-1)),t,'per',2.2,4.4 if a=='mov' else(5. if k else .2),3.)
    e.grupo();e.cap((0,y,-6.+z*.5),(0,y+1.6,4.+z),5.6,6.8,'per',2.);e.esf((0,y+4.,1.+z),(4.6,3.6,5.),'per',2.);e.grupo();[e.cap((0,y+7.6-abs(i-1)*.8,3.+z-i*3.2),(0,y+10.4-i,1.4+z-i*3.2),1.5,.4,'ne2',.8) for i in range(4)];e.grupo();p=V(0,y+2.,-11.5+z*.5)
    for i in range(4):q=p+V(S(2*PI*t*2+i)*1.6,1.9,-1.4);e.cap(p,q,1.3-.2*i,1.1-.2*i,'per',.5);p=q
    for n,(x,yy,zz,ry_) in enumerate(((-7.2,6.6,8.4,-.45),(7.2,6.6,8.4,.45),(0,10.6,9.4,0))):
        R=ry(ry_)@rx((-.3 if al else .1)+.1*S(2*PI*t+n*2)+(.6 if st(a) else 0));c=V(x,y+yy-(4 if st(a) else 0)+.5*S(2*PI*t+n*2),zz+z);H=lambda *v:c+R@V(*v);ab=1.7 if(k or al) else .5+.3*S(2*PI*t+n);e.grupo();e.cap((x*.45,y+3.,4.+z),H(0,-1.,-2.),4.,3.2,'per',1.4);e.grupo();e.toro(H(0,-2.4,-2.6),3.2,.9,'ro',0,R@rx(.9));e.grupo();e.esf(H(0,.6,0),(3.9,3.5,3.7),'per',1.2);e.esf(H(0,.1+ab*.2,3.8),(2.3,1.7,3.),'per',1.2);e.grupo();e.esf(H(0,-1.6-ab,3.2),(2.1,1.,2.9),'per',.4,R);e.grupo();e.esf(H(0,-1.-ab*.3,3.),(1.9,.7+ab*.5,2.7),'boq');e.grupo();e.esf(H(0,1.2+ab*.2,6.6),(1.2,.9,.8),'pu')
        for s in(1,-1):e.grupo();e.cap(H(s*2.6,3.,-.8),H(s*4.,6.,-1.6),1.4,.4,'per',.4);e.grupo();e.cap(H(s*1.4,-.8,5.6),H(s*1.4,-2.8,5.8),.6,.2,'hu')
        ojb(e,H(0,2.4,2.9),1.7,1.25,R,a=a,bl='luz',enf=1.)
@j('toro')
def _(e,a,t):
    w=S(2*PI*t);k=a=='act';al=a=='avi';y=11.+.6*abs(w)-(4.5 if st(a) else 0);z=3. if k else(-2.5 if al else 0);patas(e,((4.6,7.,y-2),(-4.6,7.,y-2),(4.2,-9.,y-2),(-4.2,-9.,y-2)),t if not al else t*.0,'tor',2.1,4.8 if a!='avi' else 0,3.2);e.grupo();e.cap((0,y,-9.+z*.4),(0,y+1.,0+z),6.2,7.2,'tor',2.4);e.cap((0,y+1.,0+z),(0,y+3.4,6.+z),7.2,7.,'tor',2.4);e.esf((0,y+8.,5.+z),(4.4,4.,5.6),'tor',2.6);R=rx(.55 if(k or al) else .15+.08*w);c=V(0,y+(1. if k or al else 4.)-(3 if st(a) else 0),13.+z);H=lambda *v:c+R@V(*v);e.cap((0,y+4.,8.+z),H(0,0,-2.),5.6,4.4,'tor',2.)
    e.grupo();e.esf(H(0,.6,0),(4.6,4.2,4.4),'tor',1.4);e.esf(H(0,-2.4,3.4),(3.2,2.8,3.4),'tor',1.4);e.grupo();e.esf(H(0,-3.2,5.8),(2.7,1.9,1.4),'rs');[(e.grupo(),e.esf(H(s*1.1,-3.,7.),(.6,.5,.4),'pu')) for s in(1,-1)];e.grupo();e.toro(H(0,-4.6,6.8),1.5,.42,'dor')
    for s in(1,-1):e.grupo();q=[H(s*4.,2.8,-.4),H(s*8.4,3.6,0),H(s*10.6,6.8,2.),H(s*10.2,10.4,4.4)];[e.cap(q[i],q[i+1],(1.9,1.6,1.1)[i],(1.6,1.1,.3)[i],'hu',.5) for i in range(3)];e.grupo();e.esf(H(s*5.4,.8,-.8),(2.4,1.1,1.2),'tor',0,rz(-s*.4))
    ojb(e,H(0,1.6,3.6),2.4,1.6,R,a=a,bl='luz',enf=1.);e.grupo();p=V(0,y+2.,-15.+z*.4)
    for i in range(4):q=p+V(S(2*PI*t+i)*1.8,-2.4+(i<1)*2.6,-1.2);e.cap(p,q,.8,.7,'tor',.4);p=q
    e.esf(p,(1.6,2.4,1.6),'tor',.5)
    for i,(x,m) in enumerate(((-3.,'ro'),(-1.4,'am'),(1.4,'az'),(3.,'ve'))):e.grupo();o=V(x,y+11.,3.+z-(i%2));e.cap(o,o+V(x*.6,5.,-2.4),.55,.55,m);e.grupo();e.cap(o,o+V(0,-1.6,.4),.4,.2,'met')
    if al or k:[(e.grupo(),e.esf(H(s*(2.+t*5),-4.,8.+t*4),1.8*(1-t)+.4,'fan')) for s in(1,-1)]
FF=ficha('farero',an=1.3,gr=1.24,to=1.12,pelo='calvo',barba='larga',bota=4.6,ex=('abrigo',),ram=rh(RA['pie'],'d8a828','3c5068','2c5c44',abr='e0b030',bar=RA['bl2'],pel=RA['bl2']))
@j('farero')
def _(e,a,t):
    w=S(2*PI*t);k=a=='act';al=a=='avi';q=dict(reposo(t*4,4),md=(1.6,(6. if al else -3.4),4.4 if not k else 6.4),mi=(1.8,-6.+w*.3,2.4))
    if st(a):q.update(incl=.3,cx=.5)
    p=hum(e,FF,q);A=dict(p.an);cb=A['cab'];h=A['md'];g=A['mi'];e.grupo();e.cil(cb+V(0,3.4,-.6),7.6,6.2,.6,'am',0,rx(-.12),.4);e.grupo();e.esf(cb+V(0,4.6,-.6),(5.6,4.4,5.4),'am',.4);ojb(e,cb+V(0,.6,5.),2.2,1.5,a=a,bl='luz',enf=.4);[(e.grupo(),e.cap(cb+V(s*.8,-1.2,4.9),cb+V(s*3.2,-1.4,4.6),.4,.35,'pie')) for s in(1,-1)];e.grupo();o=h+V(0,-3.,1.4);e.cap(h,h+V(0,-1.4,.8),.4,.4,'go');e.cil(o,2.6,2.6,.6,'go',0,None,.2);e.cil(o+V(0,-5.4,0),2.9,2.9,.6,'go',0,None,.2);e.grupo();e.cil(o+V(0,-2.7,0),2.2,2.2,2.1,'luz',0,None,.3);[(e.grupo(),e.cap(o+V(C(i)*2.4,0,S(i)*2.4),o+V(C(i)*2.5,-5.4,S(i)*2.5),.3,.3,'go')) for i in(0.,1.6,3.1,4.7)]
    e.grupo();e.cap(g+V(0,-6.,1.),g+V(0,13.,1.),.8,.8,'ma');e.grupo();e.toro(g+V(0,14.6,1.),2.4,.7,'met',0,rx(PI/2));[(e.grupo(),e.cap(g+V(C(i*PI/4)*2.4,14.6+S(i*PI/4)*2.4,1.),g+V(C(i*PI/4)*4.,14.6+S(i*PI/4)*4.,1.),.6,.5,'met')) for i in range(8)]
    for i in range(3):an=2*PI*(t+i/3.);e.grupo();e.cap((C(an)*9.,18.+S(an*2)*1.5,S(an)*8.),(C(an)*10.2,19.6+S(an*2)*1.5,S(an)*9.),1.1,.4,'fue')
FP=ficha('prisa',an=1.,gr=.92,pelo='ondas',ex=('panuelo',),bota=2.,ram=rh(R('1c0c40 34186c 5830a0 8850d8 b888ff'),'5830a0','34186c','9040e0',pel=R('4c1c90 7c34d0 b060ff d8a0ff f4d8ff'),nar=R('1c0c40 34186c 5830a0 8850d8 b888ff'),pau='e040c0'))
@j('prisa')
def _(e,a,t):
    k=a=='act';q=ciclo(t*8,8,6.4,4.8,0,.5 if not k else .8,.6,2.) if not st(a) else est(-1.,1.,-4.,incl=.6,cx=.5,md=(1,-6,4),mi=(1,-6,4));(q.update(md=(1.2,-1.,-7.),mi=(1.2,-1.,-7.)) if k else None);q['coz']=-5.;p=hum(e,FP,q);A=dict(p.an);cb=A['cab'];[(e.grupo(),e.esf(cb+V(s*2.3,.5,5.2),(1.7,1.3 if not st(a) else .3,.8),'luz')) for s in(1,-1)];e.grupo();e.cap(cb+V(-1.8,-3.,5.1),cb+V(1.8,-3.,5.1),.6,.6,'luz')
    for i in range(9):f=(t*2+i/9.)%1;an=i*2.4;e.grupo();o=V(S(an)*7.,3.+(i*4.7)%22,-5.-f*8.);e.cap(o,o+V(0,0,-7.*(1-f)-1),.7*(1-f)+.15,.15,'mag')
    for s in(1,-1):f=A['pd'] if 'pd' in A else None
FM2=dict(fichas_mo=1)
import fichas
FZ={k:v for k,v in fichas.F['mohamed'].items()};FZ=ficha('mohamed',**{**{k:v for k,v in FZ.items() if k!='ram'},'sincara':0,'ex':('abrigo','capa','cinto'),'ram':{**fichas.F['mohamed']['ram'],'cap':r('9038c8'),'abr':r('4450a0'),'cam':r('2c4468')}})
@j('mohamed')
def _(e,a,t):
    w=S(2*PI*t);k=a=='act';al=a=='avi';q=dict(reposo(t*4,4),y=1.6+w*.5,pdg=.5,pig=.6,md=(1.8,(6.5 if al else -4.),(2. if al else(7. if k else 2.6))),mi=(1.8,(6.5 if al else(-6. if k else -4.4)),2.),cox=1.6*w,coz=-3.)
    if st(a):q.update(y=-3.6,incl=.35,cx=.45,md=(1.2,-6.,4.),mi=(1.2,-6.,4.))
    p=hum(e,FZ,q);A=dict(p.an);cb=A['cab']
    for i,m in enumerate(('az','am','ro','tu','mag')):an=2*PI*(i/5.+t/5.);rr=12. if not k else 9.+t*8;o=V(C(an)*rr,14.+S(an*2)*2.+(6 if al else 0),S(an)*rr*.8);e.grupo();e.cil(o,2.2,2.2,.6,'dor',0,rx(PI/2),.2);e.grupo();e.cil(o+V(0,0,.6),1.4,1.4,.3,m,0,rx(PI/2),.2)
    h=A['md'];e.grupo();e.esf(h+V(0,1.6,1.4),(1.6+.4*w)*(1.8 if al or k else 1.),'mag');
    for s in(1,-1):e.grupo();e.esf(cb+V(s*2.2,.4,5.3),(1.1,1.4 if not st(a) else .3,.7),'vl')
@j('relojero')
def _(e,a,t):
    w=S(2*PI*t);k=a=='act';al=a=='avi';q=dict(reposo(t*4,4),y=2.+w*.5,pdg=.5,pig=.5,md=(2.6,(5. if al else(-1. if k else -3.)),(1. if al else(6.6 if k else 4.))),mi=(2.6,(5. if al else(-1. if k else -3.)),(1. if al else(6.6 if k else 4.))))
    if st(a):q.update(y=-3.4,incl=.4,cx=.5)
    p=hum(e,FN,q);A=dict(p.an);cb=A['cab'];c=V(0,17.+w*.5,-6.);e.grupo();e.cil(c,12.,12.,1.1,'dor',0,rx(PI/2),.4);e.grupo();e.cil(c+V(0,0,.8),10.2,10.2,.8,'cr',0,rx(PI/2),.2)
    for i in range(12):an=i*PI/6;d=V(S(an),C(an),0);e.grupo();e.cap(c+d*8.2+V(0,0,1.8),c+d*(9.4 if i%3 else 7.6)+V(0,0,1.8) if i%3 else c+d*9.6+V(0,0,1.8),.5,.5,'pu');e.grupo();e.caja(c+d*13.,(1.5,1.5,1.),'dor',.3,0,rz(-an))
    for an,L_ in((2*PI*(3+17/60.)/12,5.6),(2*PI*(17/60.)+(2*PI*t if k else 0),8.6)):d=V(S(an),C(an),0);e.grupo();e.cap(c+V(0,0,2.),c+d*L_+V(0,0,2.),.8,.3,'pu')
    for s,m in((1,'md'),(-1,'mi')):h=A[m];d=V(s*.5,.55 if not k else .1,.7);d/=np.linalg.norm(d);e.grupo();e.cap(h,h+d*9.,.7,.6,'met');e.grupo();e.cap(h+d*8.,h+d*13.,1.7,.2,'met')
    ojb(e,cb+V(0,.5,5.1),2.2,1.5,a=a,bl='luz',enf=.7)
FN=ficha('relojero',**{**{k:v for k,v in fichas.F['anselmo'].items() if k!='ram'},'gafas':None,'sincara':1,'ram':fichas.F['anselmo']['ram']})
@j('umbral')
def _(e,a,t):
    w=S(2*PI*t);k=a=='act';al=a=='avi';y=0. if not st(a) else -3.
    for s in(1,-1):e.grupo();e.caja((s*12.,12.+y,0),(3.,13.,3.2),'pi',.6);e.grupo();e.caja((s*12.,1.2,0),(4.2,1.6,4.2),'pi2',.4);e.grupo();e.caja((s*11.6,25.+y,0),(4.,1.2,4.),'dor',.3);[(e.grupo(),e.caja((s*12.,5.+i*5.+y,3.3),(2.,1.7,.3),'mo2',.2)) for i in range(4)]
    for i in range(11):an=-.25+(PI+.5)*i/10.;d=V(C(an),S(an),0);e.grupo();e.caja(V(0,26.+y,0)+d*12.6,(2.1,2.6,3.2),'pi' if i%2 else 'ro',.4,0,rz(an-PI/2))
    e.grupo();e.cil((0,25.+y,-.8),10.2,10.2,1.2,'umb',.6,rx(PI/2),.2);e.caja((0,12.+y,-.8),(9.4,13.,1.2),'umb',.6)
    for i in range(8):f=(t+i/8.)%1;an=i*2.4+f*3;e.grupo();e.toro((0,20.+y,.6),2.+f*8.,.45,'mag',0,rx(PI/2))if i%2==0 else e.esf((C(an)*(9-f*7),20.+y+S(an)*(9-f*7),1.),.8,'mag')
    for i,m in enumerate(('ro','az','ve','am','mag')):an=-PI/2+i*2*PI/5;o=V(C(an)*6.6,20.+y+S(an)*6.6,1.8);e.grupo();e.esf(o,(2.5,2.1 if not st(a) else .7,1.4),'bl2');e.grupo();e.esf(o+V(w*.4,0,1.1),(1.2,1.3 if not st(a) else .4,.7),m);e.grupo();e.esf(o+V(w*.4,0,1.6),(.55,.75 if not st(a) else .2,.4),'pu')
    e.grupo();e.esf((0,20.+y,1.8),(2.4,2.4+(1. if k or al else 0),1.2),'pu');[(e.grupo(),e.cap((C(b_)*2.4,20.+y+S(b_)*2.6,2.8),(C(b_)*1.1,20.+y+S(b_)*1.2,3.2),.6,.2,'hu')) for b_ in np.arange(0,2*PI,PI/4)]
    for s in(1,-1):
        for i in range(3):
            e.grupo();p=V(s*(4.+i*1.6),3.+i*3.,1.)
            for q_ in range(5):n=p+V(s*(1.6+S(2*PI*t+q_+i*2)*1.2),(1.4 if al else -.6)+C(2*PI*t+q_*1.2+i)*1.1,(2.4 if k else 1.2));e.cap(p,n,1.6-.26*q_,1.34-.26*q_,'umb',.6);p=n
@j('farazo')
def _(e,a,t): # el Faro de Melilla la Vieja, que se ha levantado: la casa de piedra es el cuerpo y la linterna, el ojo que mas le duele
    w=S(2*PI*t);c2=C(2*PI*t);k=a=='act';al=a=='avi';v=st(a);lf=[max(0.,w)*5.,max(0.,-w)*5.];zf=[c2*5.,-c2*5.];y=13.5-abs(w)*.8;R=rz(-.06*w)@rx(.05);rl=.06*w
    if al:lf=[9.+t*2,0.];zf=[3.,-2.];y=14.;R=rz(.10)@rx(-.14)
    if k:f=min(1.,t*2.2);lf=[9.*(1-f),0.];zf=[6.,-3.];y=13.5-1.6*f;R=rz(.10-.20*f)@rx(-.12+.50*f)
    if v:lf=[0,0];zf=[-13.,-13.];y=9.6+.2*w;R=rx(1.50)@rz(.03*w)
    P=lambda *q:V(0,y,0)+R@V(*q)
    for i,s in enumerate((1,-1)):
        h=P(s*5.6,1.,0);f=V(s*7.6,2.2+lf[i],zf[i]);m=(h+f)/2+V(s*(1.4 if not v else 2.6),0 if not v else 1.6,2.6 if not v else 0.);e.grupo();e.cap(h,m,3.5,3.1,'rok',.9);e.grupo();e.cap(m,f+V(0,1.6,-1.),3.3,3.9,'rok',.9);e.grupo();e.esf(m,(3.9,3.5,3.9),'rok2',.9)
        e.grupo();e.caja(f+V(0,-.1,.8),(4.5,2.1,5.6),'rok2',1.3);[(e.grupo(),e.esf(f+V(x*2.9,-.7,6.2),(1.6,1.5,1.7),'rok',.5)) for x in(-1,0,1)];e.grupo();e.toro(f+V(0,3.4,-.6),4.,1.,'alg',.8)
    e.grupo();e.caja(P(0,10.4,0),(9.6,10.6,8.6),'sil',.9,0,R);e.grupo();e.caja(P(0,.6,0),(10.4,1.5,9.4),'sil2',.6,0,R);e.grupo();e.caja(P(0,11.,0),(10.,.55,9.),'bl2',.3,0,R);e.grupo();e.caja(P(0,21.3,0),(10.9,.8,9.9),'bl2',.3,0,R);e.grupo();e.caja(P(0,24.2,0),(10.7,.45,9.7),'bl2',.3,0,R)
    for s in(1,-1):
        for z in(1,-1):e.grupo();e.caja(P(s*9.,10.6,z*8.),(1.3,10.2,1.3),'sil2',.3,0,R)
    for i in range(7):x=-9.+i*3.;[(e.grupo(),e.cap(P(x,21.8,z*9.3),P(x,24.,z*9.3),.62,.62,'bl2')) for z in(1,-1)]
    for i in range(1,5):z=-9.+i*3.6;[(e.grupo(),e.cap(P(x*10.3,21.8,z),P(x*10.3,24.,z),.62,.62,'bl2')) for x in(1,-1)]
    # la torrecilla y la linterna
    e.grupo();e.cil(P(0,28.,-1.),4.9,4.5,6.4,'bl2',0,R,.3);e.grupo();e.cil(P(0,34.8,-1.),5.3,5.3,.7,'bl2',0,R,.2);e.grupo();e.cil(P(0,38.,-1.),3.7,3.4,3.,'bl2',0,R,.3);e.grupo();e.cil(P(0,41.4,-1.),5.,5.,.6,'bl2',0,R,.2)
    for i in range(10):an=i*PI/5;e.grupo();q=P(C(an)*4.6,41.6,-1.+S(an)*4.6);e.cap(q,P(C(an)*4.6,43.8,-1.+S(an)*4.6),.3,.3,'met')
    e.grupo();e.toro(P(0,43.8,-1.),4.6,.34,'met',0,R);e.grupo();e.cil(P(0,45.4,-1.),3.,3.,3.3,'lam' if not v else 'lam2',0,R,.3);e.grupo();e.esf(P(0,45.4,1.9),(1.5,2.3+(.5 if k or al else 0),.8),'pu',0,R)
    for i in range(6):an=i*PI/3+.5;e.grupo();e.cap(P(C(an)*3.1,42.2,-1.+S(an)*3.1),P(C(an)*3.1,48.6,-1.+S(an)*3.1),.34,.34,'met')
    e.grupo();e.cil(P(0,49.,-1.),3.8,3.8,.6,'bl2',0,R,.2);e.grupo();e.esf(P(0,49.4,-1.),(3.3,2.6,3.3),'met',.4,R);e.grupo();e.cap(P(0,51.4,-1.),P(0,56.,-1.),.5,.3,'met')
    # cara: dos ventanas encendidas y el porton, que es la boca
    for s in(1,-1):e.grupo();e.caja(P(s*4.5,15.2,8.7),(3.1,2.9,.5),'bl2',.5,0,R);e.grupo();e.caja(P(s*4.5,15.2,9.2),(2.3,2.1 if not v else .7,.45),'luz',.4,0,R);e.grupo();e.esf(P(s*4.1,14.9,9.7),(.85,1.25 if not v else .4,.4),'pu',0,R);e.grupo();e.cap(P(s*1.5,17.2-(0 if not v else -1.2),10.),P(s*7.6,19.6-(0 if not v else 2.),9.6),1.05,.8,'cej',.3)
    ab=3.4 if(al or k) else(1.7+.5*w if not v else 2.6);e.grupo();e.caja(P(0,6.6,8.7),(5.2,2.1+ab*.5,.6),'sil2',.6,0,R);e.grupo();e.caja(P(0,6.6,9.1),(4.4,1.3+ab*.5,.5),'boq',.6,0,R)
    for i in range(5):x=-3.5+i*1.75;e.grupo();e.cap(P(x,8.1+ab*.5,9.6),P(x,6.9+ab*.42,9.8),.75,.45,'bl');e.grupo();e.cap(P(x,5.1-ab*.5,9.6),P(x,6.1-ab*.42,9.8),.75,.45,'bl')
    for i in range(6):e.grupo();x=-5.+i*2.;e.cap(P(x,3.6-ab*.3,9.),P(x*1.1+w*.6,-2.6-(i%3)*1.3-ab*.3,9.8),.9,.3,'alg',.5)
    # brazos: piedra y, en la punta, un puno de rocas y el ancla de la ensenada
    for i,s in enumerate((1,-1)):
        h=P(s*11.,17.5,0);sw=w*s*4.
        if al:b,m=(P(s*17.,24.,-2.),P(s*17.5,35.,2.)) if s>0 else(P(s*16.,12.,3.),P(s*17.,4.,8.))
        elif k:f=min(1.,t*2.2);b,m=(P(s*17.,22.,0.)*(1-f)+V(s*17.5,19.,15.)*f,P(s*17.,34.,2.)*(1-f)+V(15.,5.6,24.)*f) if s>0 else(P(s*16.,12.,1.),P(s*17.,5.,2.))
        elif v:b,m=V(s*20.5,5.,25.),V(s*19.,5.,38.)
        else:b,m=P(s*16.,11.5,sw*.5),P(s*16.5,2.5,sw+3.)
        e.grupo();e.esf(h,(3.9,3.9,3.9),'sil2',.8);e.grupo();e.cap(h,b,2.8,2.5,'sil',.8);e.grupo();e.esf(b,(3.1,3.1,3.1),'rok2',.8);e.grupo();e.cap(b,m,2.7,3.2,'sil',.8);u=(m-b)/(np.linalg.norm(m-b)+1e-6)
        if s>0:e.grupo();e.esf(m+u*2.2,(4.6,4.2,4.6),'rok',1.1);[(e.grupo(),e.esf(m+u*5.+V(-2.7+j_*1.8,0,1.6*(1 if u[1]<0 else -1)),(1.25,1.6,1.7),'rok2',.4)) for j_ in range(4)]
        else:
            q=m+u*3.;e.grupo();e.cap(m,q+u*6.,1.,1.,'ne2');e.grupo();e.cap(q+V(-3.4,0,0),q+V(3.4,0,0),.8,.8,'ne2');z=q+u*7.
            for d in(1,-1):e.grupo();x1=z+V(0,0,d*3.)-u*.8;e.cap(z,x1,1.1,1.,'ne2');x2=z+V(0,0,d*5.6)-u*3.6;e.cap(x1,x2,1.,.8,'ne2');e.grupo();e.cap(x2+V(0,0,-d*1.2),x2+V(0,0,d*.9)-u*1.4,1.4,.3,'ne2')
@j('autobus')
def _(e,a,t): # la Linea 13: un autobus de los de antes que no para desde 1994. Por detras, que es por donde se le persigue, tambien tiene cara
    w=S(2*PI*t);k=a=='act';al=a=='avi';v=st(a);y=3.+abs(S(4*PI*t))*.5;R=rz(.035*w)@rx(.012*C(2*PI*t))
    if al:R=rz(.11+.03*w)@rx(-.03)
    if k:R=rz(.03*w)@rx(.05)
    if v:R=rz(.16+.03*w)@rx(-.05);y=2.2
    tu=v and t>.4 # volcado del todo, con las ruedas al aire
    if tu:R=rz(1.52)@rx(.0);y=8.9
    P=lambda *q:V(0,y,0)+R@V(*q);ab=3.2*t if k and t<1 else(.8+.5*w if not v else 2.8);ab=3.4 if k else ab
    WW=(lambda q:V(0,y,0)+R@q) if tu else(lambda q:q);RW=R if tu else np.eye(3)
    for s in(1,-1):
        for z in(19.,-19.):
            c=V(s*7.6,4.4,z);e.grupo();e.cil(WW(c),4.4,4.4,1.7,'ne2',0,RW@rz(PI/2),.6);e.grupo();e.cil(WW(c+V(s*1.5,0,0)),2.3,2.3,.5,'met',0,RW@rz(PI/2),.2)
            for i in range(3):an=i*2*PI/3+2*PI*t/3;e.grupo();e.cap(WW(c+V(s*2.,0,0)),WW(c+V(s*2.,S(an)*1.9,C(an)*1.9)),.5,.4,'go2')
            e.grupo();e.toro(P(s*8.2,3.2,z),5.,.7,'bur',0,R@rz(PI/2))
    e.grupo();e.caja(P(0,6.6,0),(8.3,5.,31.),'bur',1.2,0,R);e.grupo();e.caja(P(0,14.6,0),(8.1,4.4,30.6),'bcr',1.4,0,R);e.grupo();e.caja(P(0,10.9,0),(8.55,.7,31.2),'dor',.3,0,R);e.grupo();e.caja(P(0,2.2,0),(8.6,.9,31.4),'met',.4,0,R)
    e.grupo();e.caja(P(0,19.,0),(7.7,1.2,30.),'bcr',1.,0,R) # techo
    for z in(-20.,0.,18.):e.grupo();e.caja(P(0,20.5,z),(3.6,.8,4.2),'met',.5,0,R)
    e.grupo();e.caja(P(2.6,20.6,-10.),(.9,.45,3.8),'bur',.1,0,R)
    for d in((1.6,-13.4,2.3,.8),(1.6,-10.,2.3,.8),(1.6,-6.6,2.3,.8),(3.5,-10.,.8,4.2)):e.grupo();e.caja(P(-d[0]-1.2,20.6,d[1]),(d[2],.45,d[3]),'bur',.1,0,R)
    for s in(1,-1):
        for i in range(6):
            z=-24.+i*8.6
            if s<0 and i==5:continue
            e.grupo();e.caja(P(s*8.15,14.7,z),(.35,2.6,3.5),'cris',.4,0,R)
            if(i+int(s))%3==0:e.grupo();e.esf(P(s*8.3,13.8,z),(.5,1.5,1.3),'umb');[(e.grupo(),e.esf(P(s*8.8,14.1,z+q*.5),(.25,.4,.3),'lam')) for q in(-1,1)] # viajeros que llevan dentro desde entonces
    e.grupo();e.caja(P(-8.5,9.4,24.),(.4,7.4,3.2),'cris',.4,0,R) # la puerta
    # por delante: faros, luna y letrero
    e.grupo();e.caja(P(0,14.6,30.7),(7.,3.6,.6),'cris',.6,0,R);e.grupo();e.caja(P(0,20.2,29.4),(5.4,1.5,1.3),'pu',.4,0,R);e.grupo();e.caja(P(0,20.2,30.6),(4.6,.9,.3),'lam',.2,0,R)
    for s in(1,-1):e.grupo();e.esf(P(s*5.6,6.4,31.2),(1.9,1.9,.9),'lam')
    e.grupo();e.caja(P(0,5.6,31.4),(3.,1.5,.5),'met',.3,0,R)
    # por detras: la luna son los ojos y el maletero, la boca
    for s in(1,-1):
        c=P(s*4.,15.2,-30.9);e.grupo();e.esf(c,(3.5,3.4 if not v else 1.5,1.1),'bl');e.grupo();e.esf(c+V(-s*.5+(.9*w if not k else 0),-.3,-1.),(1.3,1.5 if not v else .7,.5),'pu');e.grupo();e.cap(P(s*1.2,17.4-(0 if not v else -1.4),-32.),P(s*7.4,20.-(0 if not v else 2.8),-31.6),1.05,.85,'cej',.3)
        e.grupo();e.caja(P(s*7.,8.8,-31.2),(1.,1.7,.5),'ro',.3,0,R);e.grupo();e.caja(P(s*7.,6.4,-31.2),(1.,.6,.5),'nar',.2,0,R)
    e.grupo();e.caja(P(0,6.9,-31.),(5.4,1.5+ab*.75,.6),'boq',.7,0,R);e.grupo();e.cap(P(0,5.8-ab*.3,-31.3),P(.6*w,4.8-ab*.55,-32.4-(2.6 if k else .6)),1.8,1.3,'ro',.3)
    for i in range(6):x=-4.3+i*1.72;e.grupo();e.cap(P(x,8.5+ab*.72,-31.5),P(x,7.2+ab*.6,-31.8),.72,.4,'bl');e.grupo();e.cap(P(x,5.3-ab*.72,-31.5),P(x,6.3-ab*.6,-31.8),.72,.4,'bl')
    e.grupo();e.caja(P(0,2.,-31.8),(8.,.9,.8),'met',.4,0,R)
    for s in(1,-1):e.grupo();e.cap(P(s*5.6,1.4,-30.),P(s*5.6,1.2,-33.),.8,1.,'go2')
    for i in range(4):x=-5.5+i*3.7;e.grupo();e.cap(P(x,20.6,-27.+i*3),P(x*1.15+w,18.-(i%2)*3.,-32.2),.8,.3,'umb',.4) # lo que lleva dentro se le sale
for n in('reflejo','ladron','camarero','farero','prisa','relojero','coronel','mohamed'):pass
fauna.RA.update(jam=r('b0502c'),jam2=r('f0b898'),ang=r('3c7c6c'),ang2=r('a8c088'),fin=r('e0a040'),boq=R('5c1430 a02848 d85868'),agu=R('80c8e0 c8f0f8 ffffff ffffff'),tro=r('8c6040'),hoj1=r('3c8c40'),hoj2=r('6cb048'),mrr=r('5c3c28'),brz=r('6c7060'),pct=r('70586c'),pct2=r('4c3c50'),una=r('c8c0b0'),mar=r('2c4078'),per=r('6c5048'),tor=r('4c3c50'),umb=R('0c0420 180a34 2c1458 482488'),sil=r('8c6858'),sil2=r('6c4c40'),rok=r('7c7474'),rok2=r('605860'),alg=r('3c8c50'),lam=R('ffc840 ffe890 ffffe0 ffffff'),lam2=R('805820 a88038 c8a860'),bur=r('a83434'),bcr=r('e8dcc0'),cris=R('142430 1c3848 305468 5c8ca0'))
CJ,HJ,OX_,OY_=144,136,72,116;SEQJ=[('mov',i/6.) for i in range(6)]+[('avi',0.),('avi',.5)]+[('act',i/4.) for i in range(4)]+[('atu',0.),('atu',.5)];ESJ=dict(anguila=2.35,ficus=2.05,canon=2.3,percebe=2.35,coronel=1.85,marea=2.05,reflejo=1.9,ladron=1.7,camarero=1.72,perro=2.35,toro=2.25,farero=1.8,prisa=1.85,mohamed=1.7,relojero=1.8,umbral=2.3,farazo=3.56,autobus=2.35)
def cj(n,a,t,d,S_=3):
    e=Esc();J[n](e,a,t);escala(e,ESJ[n]);a_,_,_=pixela(e,{**fauna.RA,**RH.get(n,{})},CJ,HJ,OX_,OY_,-d*PI/4,.45,S_,peso=PE,dz=3.4);return a_
def jefe(n):return n,np.vstack([np.hstack([cj(n,a,t,d) for a,t in SEQJ]) for d in range(3)])
if __name__=='__main__':
    import sys,json;from multiprocessing import Pool
    if len(sys.argv)>1 and sys.argv[1]=='ver':
        N=sys.argv[2].split(',') if len(sys.argv)>2 else list(J)
        L=[np.hstack([cj(n,'mov',.17,0),cj(n,'act',.25,1)]) for n in N];k=4;L+=[L[0]*0]*(-len(L)%k);ver(np.vstack([np.hstack(L[i:i+k]) for i in range(0,len(L),k)]),'/opt/q/ver.png',2)
    else:
        with Pool(4) as p:R_=dict(p.map(jefe,list(J),1))
        G=os.path.dirname(os.path.abspath(__file__))+'/../game/gfx/'
        for n in J:Image.fromarray(R_[n]).save(G+'j_%s.png'%n,optimize=True)
