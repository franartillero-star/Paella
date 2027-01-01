"""Bustos con anatomia de persona para los retratos de la version 3. Cabeza de ~24 unidades de alto, mirando a +z."""
import numpy as np
from figuras import *
from fichas import F
PI=np.pi
ALBA={0:'dcaa88',1:'ae7654',2:'7e5038',3:'cf9a74'}
def busto(nom,m,malla=False): # malla: sin ojos ni boca (los pone gente7.py, que se mueven) y con rizos mas gordos
    s=dict(F[nom]);e=Esc();ex=s.get('ex',());muj=s.get('mujer',0);pelo=s.get('pelo','corto');ba=s.get('barba');gf=s.get('gafas');ab=m==1;par=m==2;nino=s.get('pi',1.)<.8;som=nom=='sombra';rg=np.random.default_rng(sum(map(ord,nom)))
    an=s.get('an',1.);gordo=np.clip((an-1.)*1.6,-.25,.75)+(.2 if s.get('panza') else 0);viejo=nom in('anselmo','abuela','senor','pescador','fran','sereno');c0=1.+.10*gordo;q_=1.7 if ab else 0.
    # cuello, hombros y ropa
    hb=(9.4+4.6*(an-.9)/.5)*(.84 if muj else 1)*(.74 if nino else 1);e.grupo();e.cap(V(0,-7,-1.6),V(0,-17,-2.6),(3.9+.9*gordo)*(.8 if muj or nino else 1),(4.6+1.2*gordo)*(.8 if muj or nino else 1),'piel');e.cap(V(-hb*.55,-16.6,-2.6),V(hb*.55,-16.6,-2.6),2.2,2.2,'piel',2.5)
    e.pon(t=(0,3.5,0));ro='abr' if 'abrigo' in ex else('cha' if 'chaleco' in ex else 'cam');e.grupo();e.esf(V(0,-27,-2.4),V(hb*1.06,10.8,7.6),'cam');[e.esf(V(sg*hb*.94,-20.6,-2.8),(4.2,4.2,4.4),'cam' if ro!='abr' else 'abr',2.4) for sg in(1,-1)]
    e.grupo();e.toro(V(0,-16.9,-1.6),5.3+1.1*gordo,1.15,'cam' if 'pau' not in s['ram'] or pelo=='panuelo' else 'pau',0,rx(.30))
    if ro!='cam':
        for sg in(1,-1):e.grupo();e.cap(V(sg*5.4,-16.2,1.6),V(sg*3.8,-30,7.0),2.5,3.4,ro);e.cap(V(sg*6.4,-16.6,-3),V(sg*hb*.9,-20.,-2.6),2.6,3.6,ro,2.)
    if 'panuelo' in ex:e.grupo();e.toro(V(0,-15.6,-1.2),5.1,1.7,'pau',0,rx(.32));e.cap(V(-1.,-17.6,4.6),V(1.5,-22.5,6.2),1.9,.6,'pau',.8)
    if 'capucha' in ex:e.grupo();e.toro(V(0,-17.,-2.6),7.0,2.5,'cam',0,rx(.22));[(e.grupo(),e.cap(V(sg*2.,-18.,5.),V(sg*2.3,-24.5,6.4),.35,.35,'blo')) for sg in(1,-1)]
    if 'corbata' in ex:e.grupo();e.cap(V(0,-18.6,4.5),V(0,-30,7.2),1.1,1.9,'cor');e.esf(V(0,-18.,4.3),1.5,'cor',.5)
    if 'pajarita' in ex:e.grupo();[e.cap(V(0,-17.9,4.7),V(sg*3.,-17.9,4.5),.7,1.5,'cor',.3) for sg in(1,-1)]
    if 'cadena' in ex:e.grupo();e.toro(V(0,-18.4,-.6),6.2,.5,'cor',0,rx(.5))
    if 'hombrera' in ex:e.grupo();e.esf(V(hb*.98,-19.6,-2.6),(4.9,3.9,5.),'cin')
    if 'bandolera' in ex:e.grupo();e.cap(V(-6.4,-17.4,2.4),V(6,-31,6.6),1.3,1.3,'cin')
    if 'tirantes' in ex:[(e.grupo(),e.cap(V(sg*5.6,-17.2,2.),V(sg*4.6,-31,6.9),.9,.9,'tir')) for sg in(1,-1)]
    if 'delantal' in ex:[(e.grupo(),e.cap(V(sg*4.6,-17.2,2.6),V(sg*4.2,-27,6.4),.8,.8,'del')) for sg in(1,-1)];e.grupo();e.caja(V(0,-31,5.6),V(6.4,5.,1.2),'del',.6)
    e.fin();e.ca0=len(e.L)
    # craneo y cara
    z=.93 if muj else 1.;e.grupo();e.esf(V(0,4.2,-1.8),V(7.5*c0*z,7.9,8.8),'piel');e.esf(V(0,-2.,1.6),V((6.1+.9*gordo)*z,8.4,6.3),'piel',2.2)
    e.esf(V(0,-8.9-q_*.5,4.0),V((2.7 if not muj else 2.)+.5*gordo,1.9,2.2),'piel',2.2);[e.esf(V(sg*(4.5+1.1*gordo)*z,-5.9-q_*.3,.6),V(1.9+.6*gordo,3.0,3.2),'piel',2.4) for sg in(1,-1)]
    [e.esf(V(sg*(3.9+.5*gordo),-1.9,4.7),V(1.9+.5*gordo,1.5,1.7),'piel',1.6) for sg in(1,-1)]
    if gordo>.3:e.esf(V(0,-10.4,1.5),V(4.9,2.3,3.9),'piel',2.)
    if not muj and not nino:e.cap(V(-3.9,2.9,5.9),V(3.9,2.9,5.9),.95,.95,'piel',1.5)
    nl=1. if not muj and not nino else .78;e.cap(V(0,2.3,6.5),V(0,-1.9,8.4+.5*nl),.62*nl,.95*nl,'nar',1.1);e.esf(V(0,-2.4,8.7+.5*nl),1.12*nl,'nar',.5);[e.esf(V(sg*1.18*nl,-2.75,7.6+.4*nl),V(.78,.68,1.)*nl,'nar',.45) for sg in(1,-1)]
    for sg in(1,-1):e.grupo();e.esf(V(sg*7.5*c0*z,-.1,-1.2),V(.95,2.6,1.7),'ore',0,ry(sg*.35));e.esf(V(sg*7.5*c0*z,-2.1,-.8),V(.8,1.0,1.),'ore',.6)
    # ojos hundidos con parpados
    for sg in(1,-1):
        x=sg*3.0*z
        if malla:ce=.10 if s.get('ceja') else .22;g_=.66 if not muj else .40;e.grupo();e.cap(V(x-sg*1.7,3.95-ce*1.2,7.2),V(x+sg*.9,4.2,6.9),g_,g_*.95,'cej');e.cap(V(x+sg*.9,4.2,6.9),V(x+sg*2.5,3.3,5.55),g_*.9,g_*.5,'cej',.3);continue
        e.grupo();e.esf(V(x,.55,5.15),V(1.95,1.72,1.85),'blo');e.grupo();e.esf(V(x-.40,.55,5.90),V(1.12,1.18,1.20),'iri');e.grupo();e.esf(V(x-.55,.55,6.44),V(.70,.74,.76),'pup');e.grupo();e.esf(V(x-.85,.98,7.02),.24,'bri')
        e.grupo();e.esf(V(x,2.02 if not par else 1.05,5.25),V(2.25,.98 if not par else 1.45,2.05),'parp');e.grupo();e.esf(V(x,-1.02,5.1),V(2.1,.72,1.85),'parp')
        e.grupo();e.cap(V(x-1.7,1.25 if not par else -.25,6.75),V(x+1.7,1.25 if not par else -.25,6.5),.20 if not muj else .32,.20 if not muj else .32,'pes')
        ce=.10 if s.get('ceja') else .22;g_=.62 if not muj else .36
        e.grupo();e.cap(V(x-sg*1.7,3.55-ce*1.6,7.25),V(x+sg*.9,3.95,6.95),g_,g_*.95,'cej');e.cap(V(x+sg*.9,3.95,6.95),V(x+sg*2.5,3.1,5.6),g_*.9,g_*.5,'cej',.3)
    # boca
    yb=-5.35;e.grupo()
    if malla:pass
    elif ab:e.esf(V(0,yb-.85,6.75),V(2.25,1.45,1.1),'bod');e.grupo();e.caja(V(0,yb+.05,7.2),V(1.55,.42,.5),'blo',.3);e.grupo();e.esf(V(0,yb-1.6,7.25),V(1.2,.5,.6),'len2');e.grupo();e.cap(V(-2.2,yb-.2,6.75),V(0,yb+.62,7.75),.32,.5,'lab');e.cap(V(0,yb+.62,7.75),V(2.2,yb-.2,6.75),.5,.32,'lab',.3);e.grupo();e.cap(V(-1.9,yb-1.6,6.7),V(1.9,yb-1.6,6.7),.42,.42,'lab');e.esf(V(0,yb-2.35,7.1),V(1.6,.55,.7),'lab',.6)
    else:e.cap(V(-2.3,yb+.05,6.45),V(0,yb+.42,7.65),.30,.58,'lab');e.cap(V(0,yb+.42,7.65),V(2.3,yb+.05,6.45),.58,.30,'lab',.3);e.grupo();e.esf(V(0,yb-.72,7.15),V(1.75,.72,.75),'lab');e.grupo();e.cap(V(-2.4,yb-.10,6.75),V(-.9,yb-.12,7.75),.15,.17,'bod');e.cap(V(-.9,yb-.12,7.75),V(.9,yb-.12,7.75),.17,.17,'bod');e.cap(V(.9,yb-.12,7.75),V(2.4,yb+.10,6.75),.17,.15,'bod')
    mech=lambda P,r1,r2,k_,k=.5:[(e.cap(P[i],P[i+1],r1+(r2-r1)*i/(len(P)-1),r1+(r2-r1)*(i+1)/(len(P)-1),k_,k)) for i in range(len(P)-1)]
    # barba y bigote a base de mechones
    if ba:
        if ba!='bigote':
            lar=dict(corta=1.3,llena=2.2,larga=6.2,perilla=1.9)[ba];e.grupo()
            if ba!='perilla':
                e.esf(V(0,-8.6-q_*.5,3.5),V(4.1+.6*gordo,2.5+lar*.35,3.6),'bar');[e.esf(V(sg*(4.9+1.*gordo),-5.6,1.4),V(1.9+.3*gordo,3.9,3.3),'bar',1.6) for sg in(1,-1)]
                [e.cap(V(sg*(6.5+.7*gordo),1.5,-.2),V(sg*(5.9+.9*gordo),-4,1.4),.7,1.3,'bar',1.) for sg in(1,-1)]
            else:e.esf(V(0,-8.9-q_*.5,5.2),V(2.0,1.7,1.5),'bar')
            for i in range(46 if ba!='perilla' else 16):
                a=rg.uniform(-1.25,1.25) if ba!='perilla' else rg.uniform(-.34,.34);h=rg.uniform(-1,1);p0=V(np.sin(a)*(5.4+.9*gordo),-7.0+h*1.5-q_*.5-(1.4 if ba=='perilla' else 0),2.6+np.cos(a)*4.1+(0 if ba!='perilla' else .5));e.cap(p0,p0+V(np.sin(a)*.6,-lar*rg.uniform(.6,1.2)-.5,np.cos(a)*.8),rg.uniform(.35,.62),.14,'bar',.35)
        e.grupo()
        for sg in(1,-1):
            mech([V(sg*.3,-3.75,8.2),V(sg*1.7,-4.2,7.7),V(sg*(3.1 if ba!='larga' else 3.6),-5.3-(.5 if ba=='bigote' else 1.3),6.1)],.82 if ba in('llena','larga','bigote') else .58,.3,'bar')
            if ba!='bigote' and ba!='perilla':e.cap(V(sg*3.1,-5.6,5.9),V(sg*3.0,-8.,5.2),.7,1.,'bar',.6)
    # pelo
    tapa=any(k in ex for k in('gorra','gorro','sombrero','fez'));z_=c0*z
    if pelo=='panuelo':
        e.grupo();e.esf(V(0,4.4,-2.2),V(8.6,8.8,9.6),'pau');[e.cap(V(sg*7.2,5.,-.2),V(sg*6.0,-8.5,1.2),1.9,2.2,'pau',1.6) for sg in(1,-1)];e.cap(V(-5.4,-9.6,2.0),V(5.4,-9.6,2.0),2.2,2.2,'pau',1.5);e.esf(V(0,-15,-.6),V(8.4,5.6,6.6),'pau',2.);e.grupo();[mech([V(-6.3+i*.5,-10-i*1.4,4.2+i*.4),V(0,-12.6-i*1.5,6.3),V(6.2-i*.4,-10.6-i*1.2,4.0)],.55,.55,'pau') for i in range(4)];e.grupo();mech([V(-5.9,7.3,3.5),V(0,9.2,5.2),V(5.9,7.3,3.5)],1.2,1.2,'pau')
    elif pelo!='calvo' or not tapa and nom=='sombra':
        cap_=dict(corto=(.55,.9),degradado=(.25,.9),peinado=(.8,1.2),cano=(.6,.5),rizos=(1.2,1.6),mono=(.6,.8),coleta=(.5,.8),melena=(1.1,1.2),largo=(.9,1.1),liso=(.9,1.),ondas=(1.1,1.3)).get(pelo,(.5,.8))
        if pelo!='cano':
            e.grupo();e.esf(V(0,4.9+cap_[1]*.5,-2.9),V((7.6+cap_[0])*z_,7.7+cap_[1],8.5+cap_[0]),'pel')
            if not tapa and pelo not in('largo','liso','ondas','melena','mono','coleta'):mech([V(-6.6*z_,4.6,2.2),V(-4.4,8.3,4.6),V(0,9.5+cap_[1]*.4,5.0),V(4.4,8.3,4.6),V(6.6*z_,4.6,2.2)],1.25,1.25,'pel',1.)
            [e.cap(V(sg*7.2*z_,4.,-.6),V(sg*7.3*z_,0.5 if not muj else 1.,-.2),1.0,.55,'pel',.6) for sg in(1,-1)]
        else:e.grupo();[e.esf(V(sg*7.2,1.6,-3.2),V(2.0,4.2,4.2),'pel') for sg in(1,-1)];e.esf(V(0,2,-8.6),V(6.6,4.6,2.6),'pel',2.);[e.cap(V(sg*6.8,5.5,-1.),V(sg*3.2,10.6,-2.8),1.1,.6,'pel',.8) for sg in(1,-1)]
        def caida(n,y1,rad,on=0.,gr=.62,del_=1.35):
            for i in range(n):
                a=rg.uniform(del_,PI) * (1 if i%2 else -1);b=rg.uniform(.15,1.);top=V(np.sin(a)*7.9*z_*b,10.6-7.*b**2.4,-2.2+np.cos(a)*-8.4*b*-1) if 0 else V(np.sin(a)*7.9*z_*b,12.4-6.5*b**2.2,-2.4+np.cos(a)*8.3*b);med=V(np.sin(a)*(8.5+rg.uniform(-.2,.6))*z_,rg.uniform(-1.,3.),-1.9+np.cos(a)*8.9);fin=V(np.sin(a)*rad*rg.uniform(.94,1.1),y1+rg.uniform(-2.,2.2),-1.6+np.cos(a)*rad*.92)
                P=[top,med];N=5
                for k in range(1,N+1):t=k/N;P.append(med*(1-t)+fin*t+V(np.sin(t*7+i)*on,0,np.cos(t*6+i*2)*on))
                mech(P,rg.uniform(.75,1.)*gr*1.25,gr*.5,'pel',.45)
        e.grupo()
        if pelo=='largo':caida(74,-17.,10.,.35)
        elif pelo=='liso':caida(82,-15.,10.2,.12)
        elif pelo=='ondas':caida(70,-14.,11.,1.25,.72)
        elif pelo=='melena':caida(70,-9.5,9.4,.35,.66)
        elif pelo=='rizos':
            e.esf(V(0,2.,-5.),V(9.4,9.6,7.4),'pel')
            for i in range(620 if not malla else 330):
                a=rg.uniform(-PI,PI);b=rg.uniform(.0,1.)**.5;ba_=max(0,abs(a)-1.0)
                if b>.86 and abs(a)<1.0:p=V(np.sin(a)*9.3,8.1+rg.uniform(-1.3,1.6),-2.2+np.cos(a)*9.4)
                elif b>.80:p=V(np.sin(a)*(9.9+rg.uniform(0,.9)),9.-rg.uniform(0,1.)*min(22.,6+ba_*26),-2.6+np.cos(a)*9.6)
                else:p=V(np.sin(a)*10.4*b,14.4-6.*b**2.6,-2.4+np.cos(a)*10.2*b)
                e.toro(p,rg.uniform(.8,1.25)*(1. if not malla else 1.28),.50 if not malla else .66,'pel',.18,rx(rg.uniform(0,3))@rz(rg.uniform(0,3)))
        elif pelo in('corto','degradado','peinado') and not tapa:
            for i in range(260):
                a=rg.uniform(-PI,PI);b=rg.uniform(0,1.)**.6;p=V(np.sin(a)*(7.7+cap_[0])*z_*b,12.5+cap_[1]*1.3-6.6*b**2.6,-2.8+np.cos(a)*(8.5+cap_[0])*b);dr=V(rg.normal(0,.5),.55,.9) if pelo=='corto' else(V(.9,.15,-1.5) if pelo=='peinado' else V(rg.normal(0,.5),.35,.3));e.cap(p,p+dr*rg.uniform(.7,1.5),rg.uniform(.5,.8),.24,'pel',.3)
        elif pelo in('mono','coleta'):
            [mech([V(x,9.3-abs(x)*.25,4.7-abs(x)*.28),V(x*.95,12.9-abs(x)*.25,-2.),V(x*.45,9.6,-8.6)],.7,.6,'pel') for x in np.linspace(-6.8,6.8,17)]
            e.grupo();e.esf(V(0,13.4,-7.2) if pelo=='mono' else V(0,10.4,-11.),3.9 if pelo=='mono' else 2.6,'pel');[e.esf(V(0,13.4,-7.2)+V(np.cos(i)*2.6,np.sin(i*1.7)*1.6,np.sin(i)*2.6),1.5,'pel',.4) for i in range(8)] if pelo=='mono' else mech([V(3.,10.6,-11.5),V(6.8,6,-12.),V(8.4,-2.,-10.),V(8.6,-10.,-8)],2.4,.9,'pel')
        if pelo in('largo','liso','ondas','melena') and not tapa: # raya y mechones que enmarcan la cara
            e.grupo()
            for i in range(64):
                x=rg.uniform(-1,1);sg=1 if x>0 else -1;ax=abs(x);zz=5.2-ax*9.;y0=13.6-max(0,zz)*.42;P=[V(-.5+x*.5,y0,zz-.6),V(sg*(3.9),12.2-max(0,zz)*.50+rg.uniform(-.3,.3),zz*.92),V(sg*(6.9+rg.uniform(0,.5)),8.6-max(0,zz)*.3,zz*.70),V(sg*(8.3+rg.uniform(0,.7))*z_,4.2,zz*.48)];y=4.2
                largo_=dict(largo=-13,liso=-13.5,ondas=-12,melena=-8.5)[pelo]
                for k in range(5):y+=(largo_-4.2)/5+rg.uniform(-.25,.25);P.append(V(sg*(8.7+rg.uniform(-.3,.7)+(k%2)*(1.0 if pelo=='ondas' else .1))*z_,y,zz*.42+rg.uniform(-.3,.3)))
                mech(P,.78,.30,'pel',.3)
        if nom in('chavala','enfermera','raquel','nina'):e.grupo();[mech([V(-1.+i*.4,12.9,2.6),V(-3.2+i*1.2,9.9,6.4-abs(i-2)*.3),V(-5.2+i*1.5,6.4-i*.1,6.4-abs(i-2)*.5)],.8,.4,'pel') for i in range(6)]
    # lo que va en la cabeza
    if 'cinta' in ex or 'banda' in ex:e.grupo();e.cil(V(0,7.5,-1.4),(9.5+.75*malla)*z_,(8.9+.75*malla)*z_,1.35,'cta',0,rx(.16)@np.diag([1.,1.,1.02]),.5);e.cap(V(-8.2,5.9,-4.4),V(-11.5,1.5,-5.),1.,.5,'cta') if 'cinta' in ex else None
    if 'gorra' in ex:e.grupo();e.esf(V(0,7.4,-2.6),V(9.1,6.6,9.9),'gor');e.grupo();e.esf(V(0,5.6,7.4),V(6.9,.85,5.4),'vis',0,rx(.20));e.grupo();e.cil(V(0,5.4,-2.4),9.0,9.0,1.0,'gor',0,np.diag([1.,1.,1.07]),.3)
    if 'gorro' in ex:e.grupo();e.esf(V(0,7.,-2.6),V(9.,8.2,9.6),'gor');e.grupo();e.toro(V(0,5.2,-2.2),8.4,1.5,'vis',0,rx(.06));[e.cap(V(np.sin(a)*9.3,3.9,-2.2+np.cos(a)*9.6),V(np.sin(a)*9.3,6.6,-2.2+np.cos(a)*9.6),.55,.55,'vis',.3) for a in np.linspace(0,2*PI,34)]
    if 'sombrero' in ex:e.grupo();e.cil(V(0,6.4,-2.),14.2,14.2,.55,'gor',0,rx(-.03),.4);e.grupo();e.cil(V(0,11.,-2.4),8.7,7.4,4.,'gor',0,None,1.1);e.grupo();e.cil(V(0,8.2,-2.4),8.95,8.8,1.1,'vis',0,None,.3)
    if 'fez' in ex:e.grupo();e.cil(V(0,12.,-2.8),8.1,6.6,5.,'gor',0,rx(-.10),.7);e.grupo();mech([V(0,17.,-3.3),V(6.,16.,-4.),V(8.2,9.6,-4.6)],.4,.8,'vis')
    if gf:
        for sg in(1,-1):
            x=sg*3.35;zf=7.55
            if gf=='cuadradas':e.grupo();e.caja(V(x,.35,zf),V(2.75,1.75,.28),'len',.6);e.grupo();e.cap(V(x-2.7,2.05,zf+.15),V(x+2.7,2.05,zf+.15),.34,.34,'mon')
            else:
                r_=2.55 if gf=='redondas' else 2.45
                if gf!='claras':e.grupo();e.cil(V(x,.25,zf),r_,r_,.28,'len',0,rx(PI/2),.2)
                e.grupo();e.toro(V(x,.25,zf+.1),r_,.26,'mon',0,rx(PI/2))
            e.grupo();e.cap(V(x+sg*2.6,1.0,zf),V(sg*8.2*c0,.9,.2),.26,.26,'mon')
        e.grupo();e.cap(V(-.9,.9,zf+.35),V(.9,.9,zf+.35),.26,.26,'mon')
    ram={**s['ram'],'blo':R('d8ccc4'),'bri':R('ffffff'),'iri':R('5c3820') if nom not in('joaquin','fran','jose','enfermera') else R('5488a0'),'pup':R('0c0810'),'pes':R('241820'),'bod':R('5c2024'),'len2':R('b04850'),'mon':R('8c8c98') if gf=='claras' else R('242430'),'len':R('1a1c28')}
    if som:ram.update(blo=R('a0fff0'),iri=R('ffffff'),pup=R('ffffff'),bod=R('8cfff0'),parp=ram['piel'],lab=ram['piel'],ore=ram['piel'])
    
    return e,ram,F[nom]['ram']['piel']
