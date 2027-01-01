"""Personas con volumen: esqueleto, apoyo de pies y manos por cinematica inversa, ropa y pelo. Todo original."""
from escultor import *
PIEL=[R('7a4038 a8644c cc8a64 e4aa80 f0c09a f8d4b4 fce6d0'),R('54302c 844c38 a86c4c c48a62 d8a078 e6b890 f2d0ae'),R('3a2028 5a3430 784a38 946046 ac7654 c08e6a d4a884'),R('84483e b46e54 d89670 eeb68e f6caa6 fcdcc0 feecdc')]
GRI,CAS,OSC,RUB,NEG,BLN,CAN=ramp('aeb0ba',7,1.1),ramp('74482a',7,1.1),ramp('3a2c34',7,1.),ramp('dcae5c',7,1.05),ramp('2a2230',7,1.),ramp('e4e2e8',7,1.),ramp('9c9098',7,1.05)
def ik(A,B,l1,l2,polo):
    d=B-A;L=np.linalg.norm(d)+1e-6;L2=min(L,(l1+l2)*.999);u=d/L;p=polo-u*(polo@u);p/=np.linalg.norm(p)+1e-6;a=(l1*l1-l2*l2+L2*L2)/(2*L2);h=np.sqrt(max(0,l1*l1-a*a));return A+u*a+p*h,A+u*L2
RE=0 # 1: proporciones de persona (version 3, para mallas). 0: cabezones de la version 2
def persona(s,q):
    """s: ficha; q: pose"""
    if RE:q=real(q)
    e=Esc();g=lambda k,d=0.:q.get(k,d);es=s.get('es',1.);an=s.get('an',1.);gr=s.get('gr',1.);ex=s.get('ex',());cz=s.get('cz',1.)*(s.get('cab',.50) if RE else 1);kp,kb=(1.34,1.2) if RE else(1.,1.);gr*=.86 if RE else 1;an*=.93 if RE else 1;mj=s.get('mujer',0);fal=s.get('falda',0)
    CA=10.4*kp*s.get('pi',1.);TO=9.3*(1.05 if RE else 1)*s.get('to',1.);Rv=rz(g('tumba'))@rx(g('vuelta'));pv=V(0,q.get('piv',7.)*(1.3 if RE else 1),0);e.pon(Rv,pv-Rv@pv+V(g('mx'),g('salto'),0));by=g('y');C0=V(g('x'),CA+by,g('z'))
    Rc=ry(g('giro'))@rx(g('incl'))@rz(g('lado')) # cadera
    Rt=Rc@ry(g('tor'))@rx(g('pecho'));Rh=Rt@ry(g('cy'))@rx(g('cx')-g('pecho')*.6-g('incl')*.7)@rz(g('cz'))
    co=C0;pe=C0+Rt@V(0,TO*.55,0);hb=C0+Rt@V(0,TO*.93,0);cb=hb+Rt@V(0,1.2,0)+Rh@V(0,5.6*cz,.5)
    w=2.5*an;ws=(4.6 if not mj else 3.9)*an
    pt=e.pt=getattr(e,'pt',[]);e.ancla('cadera',co);e.ancla('cuello',hb)
    # piernas
    for sg,k in((1,'pd'),(-1,'pi')):
        f=V(*q.get(k,(0,0,0)));pie=V(sg*w*1.05,1.1,0)+f+V(g('x')*0,0,0);cad=co+Rc@V(sg*w*.92,-.4,0);rod,tob=ik(cad,pie+V(0,1.0,-.2),5.2*kp*s.get('pi',1.),5.0*kp*s.get('pi',1.),V(*q.get(k+'o',(.12,0,1)))*V(sg,1,1));fp=q.get(k+'g',0.)
        e.grupo();r=2.15*gr
        if not fal:e.cap(cad,rod,r*1.05,r*.9,'pan',.8);e.cap(rod,tob+V(0,.6,0),r*.9,r*.78,'pan',.8)
        else:e.cap(rod,tob+V(0,.6,0),r*.7,r*.6,'piel',.8)
        e.grupo();Rf=ry(g('giro')+sg*.12)@rx(fp);bo=s.get('bota',0)
        if bo:e.cap(tob+V(0,bo,0),tob,r*.98,r*.95,'zap',.6)
        e.esf(tob+Rf@V(0,-.7,1.3),(1.75*gr,1.35,2.9),'zap',.7,Rf);e.caja(tob+Rf@V(0,-1.7,1.2),(1.7*gr,.42,2.85),'sue',.35,0,Rf)
    # tronco
    pt.append((len(e.L),1))
    e.grupo();tw,td=ws*.86,2.9*gr
    e.esf(co+Rc@V(0,.3,0),(w*1.55+.5,2.3,td*.95),'pan',1.2,Rc)
    e.grupo();e.esf(co+Rt@V(0,TO*.30,.1+.5*s.get('panza',0)),(tw*.92,TO*.36,td*(1+.35*s.get('panza',0))),'cam',2.2,Rt);e.esf(co+Rt@V(0,TO*.68,0),(tw*1.06,TO*.36,td*1.02),'cam',2.2,Rt);e.cap(co+Rt@V(-ws*.72,TO*.84,0),co+Rt@V(ws*.72,TO*.84,0),1.7*gr,1.7*gr,'cam',2.)
    if mj:e.esf(co+Rt@V(0,TO*.62,1.6),(tw*.72,1.9,1.9),'cam',1.6,Rt)
    if fal: # falda o tunica
        e.grupo();mv=V(g('fx'),0,g('fz'));yb=CA+by-1;n=7
        e.cil(V(0,yb*.52+.6,0)+co*V(1,0,1)+mv*.4,4.6*gr*fal,2.7*gr,yb*.46,'fal',0,rx(-g('fz')*.05)@rz(g('fx')*.05),.5)
    # cinturon
    if 'cinto' in ex:e.grupo();e.cil(co+Rt@V(0,1.1,0),tw*.93,tw*.93,.55,'cin',0,Rt@np.diag([1.,1.,tw/(td*1.04)]),.2);e.grupo();e.caja(co+Rt@V(0,1.1,td*.98),(1.,.85,.4),'heb',.2,0,Rt)
    if 'chaleco' in ex:
        for sg in(1,-1):e.grupo();e.esf(co+Rt@V(sg*tw*.55,TO*.52,.15),(tw*.62,TO*.46,td*1.12),'cha',1.,Rt)
    if 'abrigo' in ex:
        e.grupo();yb=CA+by
        for sg in(1,-1):e.esf(co+Rt@V(sg*tw*.52,TO*.5,0),(tw*.66,TO*.52,td*1.16),'abr',1.2,Rt);e.cap(co+Rt@V(sg*2.3,1.5,.2),V(sg*3.6+g('fx'),3.4,-.6+g('fz'))+co*V(1,0,1),2.3*gr,1.9*gr,'abr',1.6)
        e.cap(co+Rt@V(0,1.5,-1.3),V(g('fx'),3.1,-1.9+g('fz'))+co*V(1,0,1),2.6*gr,2.3*gr,'abr',1.6)
    if 'delantal' in ex:e.grupo();e.caja(co+Rt@V(0,TO*.32,td*.92),(tw*.66,TO*.42,.7),'del',.5,0,Rt@rx(-.05));e.caja(V(0,CA+by-3.4,td*1.02+g('fz')*.3)+co*V(1,0,1),(tw*.72,3.2,.6),'del',.5,.6)
    if 'tirantes' in ex:
        for sg in(1,-1):e.grupo();e.cap(co+Rt@V(sg*1.9,1.4,td*1.0),co+Rt@V(sg*2.2,TO*.9,td*.72),.55,.55,'tir')
    if 'corbata' in ex:e.grupo();e.cap(co+Rt@V(0,TO*.84,td*.96),co+Rt@V(0,TO*.36,td*1.08),.6,.95,'cor')
    if 'pajarita' in ex:
        for sg in(1,-1):e.grupo();e.esf(co+Rt@V(sg*1.1,TO*.92,td*.92),(1.2,.95,.6),'cor',0,Rt@rz(sg*.3))
    if 'bandolera' in ex:e.grupo();[e.cap(co+Rt@V(a,b*TO,c*td),co+Rt@V(a2,b2*TO,c2*td),.75,.75,'cin') for a,b,c,a2,b2,c2 in((-3.4*an,.95,.35,0,.56,1.12),(0,.56,1.12,3.4*an,.18,.75),(-3.4*an,.95,-.3,0,.56,-1.1),(0,.56,-1.1,3.4*an,.18,-.6))];e.grupo();e.caja(co+Rt@V(4.0*an,.6,.6),(1.5,1.7,1.5),'cin',.5,0,Rt)
    if 'panuelo' in ex: # al cuello, con punta que vuela
        e.grupo();e.toro(co+Rt@V(0,TO*.95,.2),2.5,1.15,'pau',.5,Rt@rx(.15));k=V(g('cox'),0,g('coz'));p0=co+Rt@V(-1.2,TO*.92,-2.2);p1=p0+V(-1.4,-1.8,-2.2)+k*.6;p2=p1+V(-.8,-2.2,-1.2)+k;e.cap(p0,p1,1.2,1.35,'pau',.8);e.cap(p1,p2,1.35,.6,'pau',.8)
    if 'capa' in ex:
        e.grupo();k=V(g('cox'),0,g('coz'));p0=co+Rt@V(0,TO*.86,-2.0)
        for sx in(-2.6,0,2.6):p1=p0+Rt@V(sx*1.,-5.5,-1.6)+k*.45;p2=V(sx*1.35,4.6,p1[2]-1.)+co*V(1,0,0)+k*1.1;e.cap(p0+Rt@V(sx*.8,0,0),p1,1.3,1.6,'cap',1.6);e.cap(p1,p2,1.6,1.3,'cap',1.6)
    if 'capucha' in ex:e.grupo();e.toro(co+Rt@V(0,TO*.92,-.6),2.7,1.5,'cam',.6,Rt@rx(-.25))
    if 'cadena' in ex:e.grupo();e.toro(co+Rt@V(0,TO*.80,.9),2.4,.5,'cor',0,Rt@rx(.9))
    # brazos
    pt.append((len(e.L),2))
    for sg,k in((1,'md'),(-1,'mi')):
        ho=co+Rt@V(sg*(ws+.3),TO*.83,0);m=q.get(k,(0.6,-8.0,.8));mano=ho+Rt@V(sg*m[0],m[1],m[2]);
        if sg==1 and q.get('agarre'): # la otra mano, en el guardamanos
            m2=q['mi'];d_=V(*q['arma'][0]);d_=d_/np.linalg.norm(d_);mano=co+Rt@V(-(ws+.3),TO*.83,0)+Rt@V(-m2[0],m2[1],m2[2])+d_*(q['agarre'][0]*1.25)+V(0,-q['agarre'][1],0)
        po=q.get(k+'p',(.5,-.35,-1.));cod,mu=ik(ho,mano,4.5*kb,4.4*kb,Rt@V(sg*po[0],po[1],po[2]));r=1.55*gr*(.86 if mj else 1);e.grupo();mg=s.get('manga','larga')
        e.cap(ho,cod,r*1.12,r*.95,'man' if 'man' in s['ram'] else 'cam',.9)
        if mg=='larga':e.cap(cod,mu,r*.95,r*.84,'man' if 'man' in s['ram'] else 'cam',.9)
        else:e.cap(ho+(cod-ho)*.72,mu,r*.80,r*.74,'piel',.3)
        e.grupo();e.esf(mu+(mu-cod)/4.4*1.0,(1.42 if RE else 1.62)*(.9 if mj else 1),'gua' if 'guantes' in ex else 'piel',.5);e.ancla(k,mu+(mu-cod)/4.4*1.2)
        if q.get('arma') and sg==-1 and q['arma'][1]:arma(e,mu+(mu-cod)/4.4*1.1,V(*q['arma'][0]),q['arma'][1],q['arma'][2])
        if q.get('espalda') and sg==-1:
            n_,qn=q['espalda']
            if n_<5:arma(e,co+Rt@V(-3.4*an,TO*1.02,-td*1.05-1.1),Rt@V(.56,-.83,-.03),n_,qn)
            else:arma(e,co+Rt@V(2.6*an,TO*.30,-td*1.05-1.3),Rt@V(-.50,.86,-.02),n_,qn)
        if q.get('escudo') and sg==1:escudo(e,mu+(mu-cod)/4.4*1.2,V(*q['escudo']))
        if 'hombrera' in ex and sg==1:e.grupo();e.esf(ho+Rt@V(sg*.4,.7,0),(2.3*gr,1.8,2.3*gr),'cin',0,Rt)
    # cuello y cabeza
    pt.append((len(e.L),2))
    e.grupo();e.cap(co+Rt@V(0,TO*.86,0),cb+Rh@V(0,-3.2,0),(1.3 if RE else 1.6),(1.3 if RE else 1.6),'piel',.5);pt.append((len(e.L),3))
    e.pon(Rh*1.,cb);z=cz*1.17;e.grupo();cab=s.get('cara',(1.,1.));H=lambda *a:V(*a)*z
    e.esf(H(0,.4,0),H(5.0*cab[0],5.1,4.9),'piel',2.2);e.esf(H(0,-2.2,.9),H(3.7*cab[0],2.9*cab[1],3.4),'piel',2.2)
    for sg in(1,-1):e.esf(H(sg*4.9*cab[0],-.5,-.2),H(.9,1.5,1.1),'piel',.5)
    e.esf(H(0,-1.0,4.7),H(.8,.8,.9),'piel',.5)
    for sg in(1,-1):e.ancla('od' if sg>0 else 'oi',H(sg*2.0*cab[0],.5,4.6))
    e.ancla('na',H(0,-1.0,5.2));e.ancla('bo',H(0,-2.75,4.7))
    if RE and not s.get('sincara'):rostro(e,s,q,H,cab,z)
    b=s.get('barba')
    if b=='corta':
        e.grupo();e.esf(H(0,-3.6,1.5),H(3.7*cab[0],2.1,2.9),'bar',1.);[e.cap(H(sg*4.3*cab[0],-.3,.6),H(sg*2.9*cab[0],-3.4,2.0),.95*z,1.3*z,'bar',1.) for sg in(1,-1)];[e.cap(H(0,-1.95,4.75),H(sg*2.2,-2.5,3.9),.62*z,.5*z,'bar',.6) for sg in(1,-1)]
    elif b=='llena':
        e.grupo();e.esf(H(0,-3.9,1.7),H(4.1*cab[0],2.8,3.3),'bar',1.2);[e.cap(H(sg*4.5*cab[0],.4,.4),H(sg*3.2*cab[0],-3.2,2.0),1.05*z,1.6*z,'bar',1.2) for sg in(1,-1)];[e.cap(H(0,-1.9,4.8),H(sg*2.6,-2.8,3.9),.8*z,.7*z,'bar',.7) for sg in(1,-1)]
    elif b=='larga':
        e.grupo();e.esf(H(0,-4.2,2.0),H(3.9*cab[0],3.0,3.2),'bar',1.2);e.cap(H(0,-5.0,2.6),H(g('cox')*.2,-8.4,2.8),2.4*z,1.0*z,'bar',1.4);[e.cap(H(sg*4.5*cab[0],.4,.4),H(sg*3.0*cab[0],-3.4,2.2),1.05*z,1.6*z,'bar',1.2) for sg in(1,-1)];[e.cap(H(0,-1.9,4.8),H(sg*2.7,-3.0,3.9),.85*z,.7*z,'bar',.7) for sg in(1,-1)]
    elif b=='bigote':e.grupo();[e.cap(H(0,-1.9,4.8),H(sg*2.5,-2.3,4.1),.85*z,.55*z,'bar',.6) for sg in(1,-1)]
    elif b=='perilla':e.grupo();e.esf(H(0,-4.3,3.0),H(1.5,1.4,1.5),'bar',.8);[e.cap(H(0,-1.95,4.75),H(sg*1.9,-2.4,4.1),.5*z,.45*z,'bar',.5) for sg in(1,-1)]
    pelo(e,s,q,H,cab,z);e.fin();e.ancla('cab',cb);return e
def real(q):
    q=dict(q)
    for k in('pd','pi'):
        if k in q:a=q[k];q[k]=(a[0],a[1]*1.25,a[2]*1.3)
    for k in('md','mi'):
        a=q.get(k,(0.6,-8.0,.8));q[k]=tuple(c*1.2 for c in a)
    for k,f in(('y',1.3),('mx',1.25),('salto',1.15),('cox',1.1),('coz',1.1)):
        if k in q:q[k]*=f
    # de pie, las piernas casi estiradas: sube la cadera lo que den de si, y nada si esta sentado o muy agachado
    y=q.get('y',0.);L=[np.sqrt(max(0.,13.45**2-(f[0]-q.get('x',0.))**2-(f[2]-q.get('z',0.))**2))+f[1]-11.4-y for f in(q.get('pd',(0,0,0)),q.get('pi',(0,0,0)))];u=float(np.clip((y+7.)/4.5,0,1));q['y']=y+float(np.clip(min(L),0.,1.55))*u*u*(3-2*u)
    return q
def rostro(e,s,q,H,cab,z): # ojos, cejas, gafas y boca pensados para verse de lejos: pocos trazos, grandes y con contraste
    gf=s.get('gafas');c0=cab[0];ab=q.get('ojos',1.);bo=max(0.,q.get('boca',0.));en=q.get('enf',0.);ri=q.get('risa',0.) # enf: 1 enfadado, -1 asombrado; risa: sonrisa
    ab=min(ab,1.-.72*ri) if ab>.5 else .18;ab*=1.+.28*max(0.,-en)
    for sg in(1,-1):
        x=sg*2.25*c0;yo=.45+.25*ri
        if gf in('redondas','cuadradas'):
            e.grupo()
            if gf=='redondas':e.cil(H(x,yo,4.75),2.15*z,2.15*z,.40*z,'mon',0,rx(np.pi/2));e.grupo();e.cil(H(x,yo,5.08),1.66*z,1.66*z,.36*z,'len',0,rx(np.pi/2))
            else:e.caja(H(x,yo,4.8),(2.3*z,1.62*z,.44*z),'mon',.2);e.grupo();e.caja(H(x,yo-.05,5.12),(1.82*z,1.16*z,.40*z),'len',.1)
            e.grupo();e.cap(H(x-.9,yo+.75,5.52),H(x+.1,yo+.95,5.52),.34*z,.30*z,'bri') # el brillo del cristal
            e.grupo();e.cap(H(sg*4.2*c0,yo+.2,4.),H(sg*5.1*c0,.5,-.4),.36*z,.36*z,'mon')
        else:
            e.grupo();e.esf(H(x,yo,4.5),H(1.50,1.62*ab,.85),'bla_');e.grupo();e.esf(H(x-sg*.18,yo-.05,5.05),H(.86,1.18*ab,.56),'ojo');e.grupo();e.esf(H(x-sg*.18+.32,yo+.42*ab,5.52),.30*z*min(1.,ab+.1),'bri')
            if gf=='claras':e.grupo();e.toro(H(x,yo,5.15),1.95*z,.34*z,'mon',0,rx(np.pi/2));e.grupo();e.cap(H(sg*4.0*c0,yo+.2,4.4),H(sg*5.1*c0,.5,-.4),.32*z,.32*z,'mon')
        g_=.58 if not s.get('mujer') else .36;yc=3.05-.45*s.get('ceja',0)-.35*max(0.,en)+.8*max(0.,-en)+.25*ri+(.35 if gf else 0)
        e.grupo();e.cap(H(sg*.95*c0,yc-.95*max(0.,en),5.05),H(sg*3.35*c0,yc+.25+.45*max(0.,en)-.25*ri,4.2),g_*z,g_*.82*z,'cej')
    if gf:e.grupo();e.cap(H(-.7,.65,5.2),H(.7,.65,5.2),.34*z,.34*z,'mon')
    # la boca: raya, abierta (con dientes) o sonrisa de oreja a oreja
    an=1.35+.75*ri;al=.34+bo*1.0+.45*ri*(.4+bo);yb=-2.85-.30*bo
    e.grupo();e.esf(H(0,yb,4.45),H(an,al,.72),'boc');e.grupo();e.esf(H(0,yb+al*.52,4.72),H(an*.80,al*.42*max(ri,min(1.,bo*1.2)),.52)+V(1e-3,1e-3,1e-3),'bri')
def pelo(e,s,q,H,cab,z):
    p=s.get('pelo','corto');g=lambda k,d=0.:q.get(k,d);kx,kz=g('cox')*.5,g('coz')*.5;c0=cab[0]
    if p!='calvo':e.grupo()
    if p in('corto','peinado','degradado'):
        e.esf(H(0,2.0,-.9),H(5.35*c0,4.3,5.2),'pel',1.);e.esf(H(0,-.6,-2.6),H(4.6*c0,3.4,3.0),'pel',1.)
        if p=='peinado':e.cap(H(-3.0,4.6,2.6),H(3.2,5.4,1.6),1.8*z,1.5*z,'pel',1.4);e.cap(H(-2.,5.4,.5),H(3.4,5.6,-1.),1.9*z,1.6*z,'pel',1.4)
        elif p=='corto':[e.esf(H(x,4.6+y,2.5+d),H(1.6,1.4,1.5),'pel',1.) for x,y,d in((-2.6,-.2,.2),(0,.4,.8),(2.6,0,.2),(-1.2,1.2,-1.),(1.6,1.2,-1.2))]
        else:e.esf(H(0,4.2,.4),H(4.4,2.6,4.2),'pel',.8)
    elif p=='largo': # melena lisa hasta los hombros
        e.esf(H(0,1.9,-.8),H(5.6*c0,4.5,5.4),'pel',1.2)
        for sg in(1,-1):e.cap(H(sg*4.6*c0,1.5,.6),H(sg*5.2*c0+kx,-6.2,-.4+kz),1.9*z,1.5*z,'pel',1.3);e.cap(H(sg*3.4,1.,-3.4),H(sg*3.6+kx,-8.0,-3.0+kz),2.6*z,1.7*z,'pel',1.6);e.cap(H(sg*.8,5.6,2.4),H(sg*4.4*c0,2.4,2.4),1.3*z,1.2*z,'pel',1.)
        e.cap(H(0,1,-4.0),H(kx,-8.4,-3.6+kz),2.8*z,2.0*z,'pel',1.6)
    elif p=='rizos':
        r=np.random.default_rng(5)
        for i in range(46):
            a=r.uniform(0,2*np.pi);h=r.uniform(-.55,1.);R=np.sqrt(max(0,1-h*h));d=V(np.cos(a)*R,h,np.sin(a)*R)
            if d[2]>.05 and h<.62:continue
            m=max(0,-h)*1.;e.esf(H(d[0]*5.0*c0+kx*m,1.2+d[1]*4.9-m*4.,-.6+d[2]*4.9+kz*m),r.uniform(1.6,2.3)*z,'pel' if i%5 else 'pel',.55)
        for sg in(1,-1):e.esf(H(sg*4.9*c0+kx,-3.9,-.8+kz),1.9*z,'pel',.6);e.esf(H(sg*3.6+kx,-6.0,-2.0+kz),1.8*z,'pel',.6)
    elif p=='ondas': # melena rubia ondulada con volumen
        e.esf(H(0,2.2,-.9),H(5.9*c0,4.8,5.6),'pel',1.2)
        for sg in(1,-1):
            for i,(x,y,d,r) in enumerate(((5.0,2.0,1.2,2.0),(5.9,-.6,.2,2.1),(5.3,-3.2,-.4,2.1),(6.0,-5.6,-.6,1.8),(5.0,-7.6,-1.,1.4))):e.esf(H(sg*x*c0+kx*i*.35,y,d+kz*i*.35),r*z,'pel',1.2)
            e.cap(H(sg*.9,6.0,2.6),H(sg*4.6*c0,3.0,2.8),1.5*z,1.4*z,'pel',1.)
        for i,(y,r) in enumerate(((0,3.2),(-3,3.3),(-6,2.8),(-8.4,2.))):
            for sg in(1,-1):e.esf(H(sg*2.4+kx*i*.4,y,-3.8+kz*i*.4),r*.8*z,'pel',1.4)
    elif p=='liso': # melena rubia lisa con flequillo
        e.esf(H(0,1.8,-.8),H(5.6*c0,4.6,5.4),'pel',1.2);e.cap(H(-3.6,3.4,3.6),H(3.6,3.4,3.6),1.5*z,1.5*z,'pel',1.)
        for sg in(1,-1):e.cap(H(sg*4.9*c0,2.0,1.2),H(sg*5.0*c0+kx,-7.6,.4+kz),1.8*z,1.6*z,'pel',1.2);e.cap(H(sg*3.0,1.,-3.6),H(sg*3.2+kx,-9.2,-3.2+kz),2.7*z,2.0*z,'pel',1.6)
        e.cap(H(0,1,-4.2),H(kx,-9.4,-3.8+kz),2.8*z,2.2*z,'pel',1.6)
    elif p=='melena':
        e.esf(H(0,2.0,-.8),H(5.6*c0,4.5,5.4),'pel',1.2);e.cap(H(-1.5,5.2,3.0),H(4.2,2.6,3.0),1.4*z,1.2*z,'pel',1.);e.cap(H(-1.5,5.2,3.0),H(-4.4,2.,2.4),1.2*z,1.2*z,'pel',1.)
        for sg in(1,-1):e.cap(H(sg*4.7*c0,1.5,-.2),H(sg*4.9*c0+kx,-4.6,-.8+kz),2.0*z,2.0*z,'pel',1.4)
        e.esf(H(kx*.5,-2.2,-3.2+kz*.5),H(4.8,5.0,3.0),'pel',1.6)
    elif p=='mono':e.esf(H(0,1.9,-.9),H(5.4*c0,4.3,5.2),'pel',1.);e.esf(H(0,5.4,-3.6),2.7*z,'pel',.6);e.esf(H(0,-1.,-2.8),H(4.4,3.2,2.8),'pel',1.)
    elif p=='coleta':e.esf(H(0,1.9,-.8),H(5.4*c0,4.4,5.2),'pel',1.);e.cap(H(-2.6,4.6,3.2),H(3.,3.6,3.2),1.2*z,1.1*z,'pel',.8);e.grupo();e.cap(H(0,3.2,-5.2),H(kx,-1.6,-7.2+kz),1.6*z,2.0*z,'pel',1.);e.cap(H(kx,-1.6,-7.2+kz),H(kx*1.6,-6.0,-6.4+kz*1.4),2.0*z,.9*z,'pel',1.)
    elif p=='calvo':e.grupo();[e.esf(H(sg*4.7*c0,-.4,-1.2),H(1.2,2.4,2.8),'pel',.8) for sg in(1,-1)];e.esf(H(0,-.8,-4.2),H(4.0,2.4,1.4),'pel',.8)
    elif p=='cano':
        for sg in(1,-1):e.esf(H(sg*4.6*c0,.6,-1.),H(1.9,3.0,3.2),'pel',1.);e.cap(H(sg*4.9,1.6,.8),H(sg*6.0,2.6,-.4),1.1*z,.7*z,'pel',.8)
        e.esf(H(0,1.6,-3.2),H(4.4,3.8,2.6),'pel',1.);e.cap(H(-2.4,5.0,.4),H(2.8,5.2,-.6),1.1*z,1.0*z,'pel',.8)
    elif p=='panuelo': # hiyab
        e.esf(H(0,1.2,-.9),H(5.8*c0,5.4,5.5),'pau',1.4);e.cap(H(-4.4,-1.8,1.6),H(-1.2,-5.4,2.4),1.8*z,2.0*z,'pau',1.4);e.cap(H(4.4,-1.8,1.6),H(1.2,-5.4,2.4),1.8*z,2.0*z,'pau',1.4);e.esf(H(0,-5.6,.2),H(4.4,2.4,3.6),'pau',1.6);e.cap(H(-1,-5.8,-2.6),H(-1.5+kx,-10.,-3.6+kz),2.4*z,1.6*z,'pau',1.4)
    ex=s.get('ex',())
    if 'cinta' in ex: # cinta en la frente con dos puntas al viento
        e.grupo();e.cil(H(0,2.7,-.2),5.65*c0*z,5.5*c0*z,.85*z,'cta',0,None,.25*z);e.grupo();p0=H(-1.2,2.4,-5.6);k=V(g('cox')*1.2,0,g('coz')*1.2)
        for d in(-.9,.9):p1=p0+H(d*1.2,-1.4,-2.2)+k*.6;e.cap(p0,p1,.7*z,1.*z,'cta',.4);e.cap(p1,p1+H(d*.8,-2.6,-1.4)+k,1.*z,.5*z,'cta',.4)
    if 'banda' in ex:e.grupo();e.cil(H(0,3.0,-.2),5.95*c0*z,5.75*c0*z,.8*z,'cta',0,None,.25*z)
    if 'gorra' in ex:e.grupo();e.esf(H(0,2.9,-.5),H(5.7*c0,3.9,5.6),'gor',.6);e.grupo();e.esf(H(0,2.9,5.0),H(3.9,.7,2.9),'vis',0,rx(.18))
    if 'gorro' in ex:e.grupo();e.esf(H(0,2.8,-.6),H(5.7*c0,4.6,5.5),'gor',.6);e.grupo();e.toro(H(0,2.2,-.5),5.0*c0*z,1.1*z,'vis')
    if 'sombrero' in ex:e.grupo();e.cil(H(0,3.4,-.4),7.6*z,7.6*z,.45*z,'gor',0,rx(-.05),.3*z);e.grupo();e.cil(H(0,5.8,-.4),4.8*z,4.2*z,2.*z,'gor',.4,None,.6*z);e.grupo();e.cil(H(0,4.4,-.4),4.95*z,4.9*z,.55*z,'vis',0,None,.2*z)
    from math import pi as PI,cos as C,sin as S
    if 'corona' in ex:
        e.grupo();e.cil(H(0,5.4,-.3),4.9*z,5.3*z,1.5*z,'gor',0,rx(-.04),.3*z)
        for i_ in range(7):a_=i_*2*PI/7;e.grupo();e.cap(H(C(a_)*4.9,6.4,-.3+S(a_)*4.9),H(C(a_)*5.3,9.2,-.3+S(a_)*5.3),.95*z,.35*z,'gor');e.grupo();e.esf(H(C(a_)*5.3,9.4,-.3+S(a_)*5.3),.7*z,'vis')
    if 'capirote' in ex:e.grupo();e.cap(H(0,3.0,-.2),H(0,22.,-2.2),5.6*z,.5*z,'gor',.6);e.grupo();e.cap(H(0,1.5,1.6),H(0,-7.6,3.0),4.7*z,3.3*z,'gor',.8);[(e.grupo(),e.esf(H(s_*1.9,1.6,6.1),(1.05*z,.7*z,.5*z),'osc_')) for s_ in(1,-1)]
    if 'fez' in ex:e.grupo();e.cil(H(0,6.0,-.6),4.3*z,3.6*z,2.3*z,'gor',0,rx(-.08),.4*z);e.grupo();e.cap(H(0,8.4,-.8),H(3.6,5.4,-1.6),.45*z,.6*z,'vis')

# ------------------------------------------------------------------ cara a mano
def cara(a,mk,e,s,q,yaw,pitch,ox,oy,ram,d):
    """ojos, gafas, cejas y boca pixel a pixel. d: 0 frente 1 tres cuartos 2 perfil"""
    if d>2 or s.get('sincara') or np.cos(q.get('vuelta',0))<.8 or abs(q.get('tumba',0))>.6:return
    A=pantalla(e,yaw,pitch,ox,oy);P=ram['piel'];H,W=a.shape[:2];os_=[]
    def p(x,y,c,so=None):
        if 0<=x<W and 0<=y<H and a[y,x,3] and (so is None or e.M[mk[y,x]-1] in so if mk[y,x] else False):a[y,x,:3]=c
    pie=('piel','nar');ce=q.get('ojos',1.);gf=s.get('gafas');D=ram['ojo'][0];cj=ram['cej'][1];na=A['na']
    yy=int(np.floor((A['od'][1]+A['oi'][1])/2));xs={k:int(np.floor(A[k][0])) for k in('od','oi')}
    if d==0:c=int(round((A['od'][0]+A['oi'][0])/2-.5));xs={'oi':c-2,'od':c+3} if not gf else {'oi':c-2,'od':c+3}
    if d==1:xs={'oi':int(np.floor(A['oi'][0])),'od':int(np.floor(A['od'][0]))};sp=xs['od']-xs['oi'];
    ver_=[k for k in('oi','od') if d<2 or A[k][2]==max(A['od'][2],A['oi'][2])]
    if d==1 and abs(xs['od']-xs['oi'])<4:
        l=min(xs,key=lambda k:A[k][2]);c=max(xs,key=lambda k:A[k][2]);xs[l]=xs[c]+(-4 if xs[l]<xs[c] else 4)
    for k in ver_:
        x=xs[k];izq=k=='oi';lej=d==1 and A[k][2]==min(A['od'][2],A['oi'][2])
        if gf in('redondas','cuadradas'):
            L=ram['len'];w,h=(3,3) if gf=='redondas' else(4,3);w-=1 if lej or d==2 else 0;x0=x-1 if izq or d else x-1
            if gf=='cuadradas' and d==0:x0=x-2 if izq else x-1
            for j in range(h):
                for i in range(w):
                    if gf=='cuadradas' and j==2 and i==(0 if not izq else w-1) and w>3:continue
                    p(x0+i,yy-1+j,L[1] if j else L[0])
            p(x0+(0 if d==0 else w-2 if w>2 else 0),yy-1+(1 if gf=='redondas' else 1),L[5]);p(x0+1,yy,L[3]);
        else:
            esc=P[6] if ram['ojo'][0].sum()<250 else D
            if ce>.5:p(x,yy,D);p(x,yy+1,D);p(x+(-1 if izq else 1) if d==0 else x+(1 if d==1 and not lej else 0) if d<2 else x+1,yy+(0 if d else 0),(250,248,244) if not lej else D,pie)
            else:p(x,yy+1,D);p(x-1,yy+1,D)
            if gf=='claras':
                M=ram['mon'][2]
                for i in(-1,0,1):p(x+i,yy-1,M)
                if d<2:p(x-2 if izq else x+2,yy,M);p(x-2 if izq else x+2,yy+1,M)
                for i in(-1,0,1):p(x+i,yy+2,mez(P[3],M,.45),pie)
            elif s.get('ceja'):
                bj=int(round(-q.get('ceja',0)));[p(x+i,yy-2+(bj if (i==1)==izq and i else 0),cj,pie) for i in((-1,0) if izq else(0,1)) for _ in(0,)];
        if s.get('mujer') and not gf:p(x+(-1 if izq else 1),yy-1,D,pie) if d==0 else None
    if gf and d<2:
        m=(xs['od']+xs['oi'])//2;[p(x,yy-1 if gf=='claras' else yy-1 if gf=='cuadradas' else yy,ram['len'][1] if gf!='claras' else ram['mon'][2]) for x in range(min(xs.values())+1,max(xs.values()))if 0<=yy<H and 0<=x<W and a[yy,x,3]]
    if gf and d in(1,2): # patilla
        k=max(('od','oi'),key=lambda k:A[k][2]);[p(xs[k]+i,yy-1 if gf!='redondas' else yy,ram['mon'][0],pie) for i in range(2,7)]
    if not gf and d==0:pass
    bx,by=A['bo'][:2];bx=int(np.floor(bx));by=int(np.floor(by));bo=q.get('boca',0.);b=s.get('barba')
    if d==0:bx=xs['oi']+2
    nx=int(np.floor(na[0]));ny=int(np.floor(na[1]))
    if d==0:p(xs['oi']+2,ny+0,P[2],pie);p(xs['oi']+3,ny+0,P[3],pie)
    B=ram['boc'][0]
    if b in('llena','larga','bigote'):
        if bo>.3:p(bx,by+1,B);p(bx+1,by+1,B)
        elif b!='bigote':p(bx,by+1,ram['bar'][1]);p(bx+(1 if d<2 else 0),by+1,ram['bar'][1])
    elif d==0:
        p(bx,by,B);p(bx+1,by,B)
        if bo>.3:p(bx,by+1,B);p(bx+1,by+1,(200,90,90))
        if bo<-.3:p(bx-1,by-1,B);p(bx+2,by-1,B)
    else:p(bx-(1 if d==1 else 0),by,B);p(bx,by,B);(p(bx,by+1,B) if bo>.3 else None)
def figura(s,q,d,W=48,H=54,ox=24,oy=48,pitch=.45,S=5):
    e=persona(s,q);y=-d*np.pi/4;a,mk,pr=pixela(e,s['ram'],W,H,ox,oy,y,pitch,S,peso=PESO);cara(a,mk,e,s,q,y,pitch,ox,oy,s['ram'],d);return a,e
PESO=dict(heb=2.,cta=1.5,cor=1.3)

ARM=dict(hoj=R('2c3450 4c5c80 7890b4 a8c4dc dcecf4 ffffff'),fil=R('8ca8c8 c4dcec ffffff'),emp=ramp('6e4424',5),gar=R('8c5c18 d09c30 f8dc78'),fle=R('8c8478 c4bcac ece4d0 ffffff'),mad=ramp('b07c44',6),lev=R('0c5c6c 189cb0 50d8dc b0fff0 ffffff'),qui=R('5c2090 9838d8 d070ff ffb8ff ffffff'),oro=R('8c5c18 d09c30 f8dc78 fff8c8'),esm=ramp('9c9cb4',6),esr=ramp('c83c40',6))
def arma(e,p,d,n,quien):e.ar0=len(e.L);arma_(e,p,d,n,quien);e.ar1=len(e.L)
def arma_(e,p,d,n,quien):
    """n nivel 1..4: palo de fregona, sable del desvan, levantina, filo del quinto sello. Cada heroe la lleva a su medida"""
    d=d/np.linalg.norm(d);L,A={'fran':(17,1.5),'jose':(15,2.1),'joserra':(14,1.1),'nacho':(15,1.4),'joaquin':(13,1.)}.get(quien,(15,1.3));u=np.cross(d,V(0,1,0));u=u/(np.linalg.norm(u)+1e-6) if np.linalg.norm(u)>.1 else V(1,0,0);w=np.cross(u,d);e.grupo()
    if n>=5: # 5: escopeta de corchos, 6: garbancera. El puno va en la empunadura; el canon, hacia d
        up=w if w[1]>=0 else -w;up=up/np.linalg.norm(up);M=np.stack([u,up,d],1);ca=p+up*1.5
        e.cap(p-up*.2,ca-d*.3,.8,.9,'emp',.3);e.grupo();e.cap(ca-d*.6,ca-d*6.4-up*1.5,1.05,1.5,'esr',.5);e.grupo();e.caja(ca+d*1.1,(1.05,1.25,2.2),'gar',.4,0,M)
        if n==5:
            for sg in(1,-1):e.grupo();e.cap(ca+d*2.6+u*.62*sg+up*.35,ca+d*14.6+u*.62*sg+up*.35,.78,.86,'hoj');e.grupo();e.cap(ca+d*14.4+u*.62*sg+up*.35,ca+d*15.9+u*.62*sg+up*.35,.72,.62,'mad')
            e.grupo();e.cap(ca+d*5.6-up*.75,ca+d*10.2-up*.75,1.15,1.15,'esr',.4);e.grupo();e.esf(ca+d*1.1+u*1.1,(.35,.75,.75),'fle',0,M)
        else:
            e.grupo();e.cap(ca+d*2.6,ca+d*12.2,.95,.95,'esm');e.grupo();e.cil(ca+d*12.2,1.5,1.5,.8,'gar',0,np.stack([u,d,up],1));e.grupo();e.cil(ca+d*3.1+up*3.1,1.9,1.9,1.7,'esr',0,np.stack([u,d,up],1),.2);e.grupo();e.cil(ca+d*3.1+up*3.1,2.0,2.0,.5,'fle',0,np.stack([u,d,up],1),.1);e.grupo();e.cap(ca+d*6.-up*.8,ca+d*8.8-up*1.6,.9,.9,'emp',.3)
        return
    if n==1:
        e.cap(p-d*4,p+d*L*.95,.75,.75,'mad');e.grupo();b=p+d*L
        e.cap(b-d*.9,b+d*.9,1.25,1.05,'esr',.2)
        for i in range(13): # los flecos, uno a uno
            a=i*2.4;q=1.9*np.sqrt((i+.6)/13.);r_=u*np.cos(a)+w*np.sin(a);m=b+d*(2.3+.5*(i%2))+r_*q*1.05;e.grupo();e.cap(b+d*.6+r_*q*.45,m,.42,.46,'fle',.1);e.cap(m,b+d*(4.6+1.3*((i*7)%5)/4.)+r_*(q*1.15+.25*(i%3)),.46,.34,'fle',.25)
        return
    e.cap(p-d*2.4,p+d*1.2,.85,.85,'emp');e.esf(p-d*3,1.1,'gar');e.grupo();e.cap(p+d*1.6-u*2.6,p+d*1.6+u*2.6,.8,.8,'gar');m={2:'hoj',3:'lev',4:'qui'}[n];L+=(n-2)*1.6
    M=np.stack([u,w,d],1);cu=.9 if n==2 else 0
    for i in range(6):
        f=i/5.;c=p+d*(2.4+L*f*.86)+w*cu*np.sin(f*3.)*1.4;r=A*(1.05-.35*f*f);e.esf(c,(r*.42,r*1.05,L*.14),m,.5,M)
    if n==4:e.grupo();e.esf(p+d*1.7+u*0,1.5,'oro')
def escudo(e,p,d):
    d=d/np.linalg.norm(d);u=np.cross(V(0,1,0),d);u/=np.linalg.norm(u)+1e-6;w=np.cross(d,u);M=np.stack([u,d,w],1);e.grupo();e.cil(p+d*1.3,4.9,4.9,.55,'esm',0,M,.4);e.grupo();e.cil(p+d*1.7,3.5,3.5,.5,'esr',0,M,.3);e.grupo();e.esf(p+d*2.1,1.5,'gar')
