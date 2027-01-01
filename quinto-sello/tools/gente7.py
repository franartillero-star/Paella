"""Personas de la version 7: cuerpo esculpido en una sola pieza con dedos, pliegues y costuras, y la cabeza de los retratos con boca,
   parpados y cejas que se mueven. uso: gente7.py [nombres]"""
import sys,numpy as np
import figuras;figuras.RE=1
from figuras import *
from fichas import F
from poses import anima,anima_gente,paso
from bustos3 import busto
import piel as K
from piel import Gr,ruido,campo,lin
PI=np.pi;ss=lambda x,a=0.,b=1.:(lambda u:u*u*(3-2*u))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
HE=('fran','jose','joserra','nacho','joaquin');NINO=('karim','nina','nora','dani','yas','ruben');VIEJO=('anselmo','abuela','senor','pescador','sereno','encarni','mimuna','hamed','marga','salomon','pura','rey1')
BIND=dict(md=(6.3,-6.1,.25),mi=(6.3,-6.1,.25),mdp=(.0,-.2,-1.),mip=(.0,-.2,-1.),pd=(1.5,0,0),pi=(-1.5,0,0),arma_d=(0,0,1.))
def uni(v):return v/(np.linalg.norm(v)+1e-9)
def mar(d,p): # eje y contrario a d, z hacia p
    y=-uni(d);z=p-y*(p@y);z=uni(z);return np.stack([np.cross(y,z),y,z],1)
def esq(s,q):
    """huesos de una pose: nombre -> (giro, sitio)"""
    q=real(q);g=lambda k,d=0.:q.get(k,d);an=s.get('an',1.)*.93;gr=s.get('gr',1.)*.86;cz=s.get('cz',1.)*s.get('cab',.50);kp,kb=1.34,1.2;pi_=s.get('pi',1.);mj=s.get('mujer',0)
    CA=10.4*kp*pi_;TO=9.3*1.05*s.get('to',1.);Rv=rz(g('tumba'))@rx(g('vuelta'));pv=V(0,q.get('piv',7.)*1.3,0);tv=pv-Rv@pv+V(g('mx'),g('salto'),0);co=V(g('x'),CA+g('y'),g('z'))
    Rc=ry(g('giro'))@rx(g('incl'))@rz(g('lado'));Rt=Rc@ry(g('tor'))@rx(g('pecho'));Rh=Rt@ry(g('cy'))@rx(g('cx')-g('pecho')*.6-g('incl')*.7)@rz(g('cz'));hb=co+Rt@V(0,TO*.93,0);cb=hb+Rt@V(0,1.2,0)+Rh@V(0,5.6*cz,.5)
    w=2.5*an;ws=(4.6 if not mj else 3.9)*an;B=dict(pel=(Rc,co),pec=(Rt,co),cab=(Rh,cb));D=dict(CA=CA,TO=TO,w=w,ws=ws,gr=gr,an=an,cz=cz,cue=hb)
    for sg,k,n in((1,'pd','D'),(-1,'pi','I')):
        f=V(*q.get(k,(0,0,0)));pie=V(sg*w*1.05,1.1,0)+f;cad=co+Rc@V(sg*w*.92,-.4,0);po=V(*q.get(k+'o',(.12,0,1)))*V(sg,1,1);rod,tob=ik(cad,pie+V(0,1.0,-.2),5.2*kp*pi_,5.0*kp*pi_,po)
        B['mus'+n]=(mar(rod-cad,po),cad);B['esp'+n]=(mar(tob-rod,po),rod);B['pie'+n]=(ry(g('giro')+sg*.12)@rx(q.get(k+'g',0.)),tob);D['rod'+n],D['tob'+n]=rod,tob
    for sg,k,n in((1,'md','D'),(-1,'mi','I')):
        ho=co+Rt@V(sg*(ws+.3),TO*.83,0);m=q.get(k,(0.6,-8.0,.8));mano=ho+Rt@V(sg*m[0],m[1],m[2]);d_=None
        a=q.get('arma');
        if sg==-1:d_=uni(V(*(a[0] if a else q.get('arma_d',(-.25,-.4,.88)))))
        if sg==1 and q.get('agarre'):m2=q['mi'];d_=uni(V(*a[0]));mano=co+Rt@V(-(ws+.3),TO*.83,0)+Rt@V(-m2[0],m2[1],m2[2])+d_*(q['agarre'][0]*1.25)+V(0,-q['agarre'][1],0)
        po=q.get(k+'p',(.5,-.35,-1.));pw=Rt@V(sg*po[0],po[1],po[2]);cod,mu=ik(ho,mano,4.5*kb,4.4*kb,pw);u=uni(mu-cod)
        if d_ is None:d_=uni(np.cross(u,Rt@V(-sg,0,0))*-sg);d_=d_ if np.linalg.norm(d_)>.5 else Rt@V(0,0,1)
        z_=d_-u*(d_@u)
        if np.linalg.norm(z_)<.15:z_=Rt@V(0,0,1)-u*((Rt@V(0,0,1))@u)
        B['bra'+n]=(mar(cod-ho,pw),ho);B['ant'+n]=(mar(mu-cod,pw),cod);B['man'+n]=(mar(u,z_),mu);D['cod'+n],D['mu'+n]=cod,mu
    if 'abrigo' in s.get('ex',()):
        yb=CA+g('y')
        for sg,n in((1,'D'),(-1,'I')):a=co+Rt@V(sg*2.3,1.5,.2);b=V(sg*3.6+g('fx'),3.4,-.6+g('fz'))+co*V(1,0,1);B['abr'+n]=(mar(b-a,Rt@V(0,0,1)),a)
        a=co+Rt@V(0,1.5,-1.3);b=V(g('fx'),3.1,-1.9+g('fz'))+co*V(1,0,1);B['abrB']=(mar(b-a,Rt@V(0,0,1)),a)
    if s.get('falda',0):yb=CA+g('y')-1;B['fal']=(ry(g('giro')*.5)@rx(-g('fz')*.05)@rz(g('fx')*.05),V(0,yb*.52+.6,0)+co*V(1,0,1)+V(g('fx'),0,g('fz'))*.4);D['yb']=yb
    return {k:(Rv@R,Rv@t+tv) for k,(R,t) in B.items()},D
class E7(Esc):
    """volumenes con su hueso y su trozo"""
    def __init__(s):super().__init__();s.bo='pel';s.tr='';s.et=[]
    def en(s,tr,bo):s.tr=tr;s.bo=bo;return s
    def _a(s,*a,**k):super()._a(*a,**k);s.et.append((s.tr,s.bo))
def quieto(s):return dict(BIND,y=1.5*s.get('pi',1.)) # el molde: brazos abiertos y piernas estiradas
def molde(nom,s):
    B,D=esq(s,quieto(s));e=E7();ex=s.get('ex',());co=B['pec'][1];TO,w,ws,gr=D['TO'],D['w'],D['ws'],D['gr'];tw,td=ws*.86,2.9*gr;pz=s.get('panza',0);mj=s.get('mujer',0);fal=s.get('falda',0);bo=s.get('bota',0);corto=s.get('corto',0);ab='abrigo' in ex;cort=s.get('manga','larga')!='larga'
    T=lambda *v:co+V(*v);r=2.15*gr;ra=1.46*gr*(.86 if mj else 1);N=('D','I');SG=dict(D=1,I=-1);MA='man' if 'man' in s['ram'] else 'cam';fl='guantes' in ex
    # pantalon
    if not fal:
        e.en('pan','pel');e.esf(T(0,.35,0),(w*1.5+.5,2.3,td*.95),'pan',1.2);[e.esf(T(x*1.35*D['an'],-.5,-td*.42),(1.75*gr,1.8,1.5),'pan',1.2) for x in(1,-1)]
        for n in N:
            cad,rod,tob=B['mus'+n][1],D['rod'+n],D['tob'+n]
            if corto:fi=cad+(rod-cad)*.92;e.en('pan','mus'+n);e.cap(cad,fi,r*1.10,r*1.16,'pan',1.)
            else:
                e.en('pan','mus'+n);e.cap(cad,rod,r*1.06,r*.80,'pan',1.);e.en('pan','esp'+n);m=rod+(tob-rod)*.32;e.cap(rod,m,r*.78,r*.78,'pan',.8);e.cap(m,tob+(rod-tob)*(.05 if not bo else min(.62,.10*bo)),r*.78,r*(.72 if not bo else .64),'pan',.8);e.esf(rod+V(0,0,r*.30),r*.50,'pan',.7)
                if not bo:e.en('bajo'+n,'esp'+n);e.cil(tob+uni(rod-tob)*.6,r*.84,r*.78,.42,'pan',0,B['esp'+n][0],.1)
        if not corto:
            for x in(1,-1):e.en('bol%d'%x,'pel');e.caja(T(x*1.5*D['an'],-.1,-td*.95-.45*gr),(.95*gr,.95,.22),'pan',.2,.0,rx(.12))
    if corto or fal:
        for n in N:
            cad,rod,tob=B['mus'+n][1],D['rod'+n],D['tob'+n];m=rod+(tob-rod)*.3;
            if fal:
                if bo<3:e.en('pier'+n,'esp'+n);e.cap(rod+(tob-rod)*.62,tob,r*.56,r*.46,'piel',.7)
                continue
            e.en('pier'+n,'mus'+n);e.cap(cad+(rod-cad)*.55,rod,r*.84,r*.66,'piel',.6);e.en('pier'+n,'esp'+n);e.cap(rod,m,r*.64,r*.70,'piel',.7);e.cap(m,tob,r*.70,r*.48,'piel',.7)
            if corto and nom[-1:]=='4':e.en('calc'+n,'esp'+n);e.cap(rod+(tob-rod)*.30,tob,r*.80,r*.62,'cal',.5);e.toro(rod+(tob-rod)*.26,r*.70,.26,'cta',.2)
    # zapatos
    for n in N:
        R,t=B['pie'+n];f=lambda *v:t+R@V(*v);a=gr/.86;e.en('zap'+n,'pie'+n);e.esf(f(0,-.95,-.45),(1.22*a,1.10,1.25),'zap',.6,R);e.cap(f(0,.05,-.1),f(0,-.8,2.1),1.16*a,.92*a,'zap',.9);e.esf(f(0,-1.02,2.75),(1.34*a,.84,1.30),'zap',.9,R)
        if bo:w_=uni(D['rod'+n]-t);e.en('zap'+n,'esp'+n);e.cap(t+w_*bo*.95,t+w_*.1,r*1.0,r*.88,'zap',.9);e.en('cana'+n,'esp'+n);e.cil(t+w_*(bo+.35),r*1.05,r*1.10,.34,'zap',0,B['esp'+n][0],.12)
        e.en('sue'+n,'pie'+n);e.caja(f(0,-1.86,.95),(1.20*a,.27,1.9),'sue',.22,0,R);e.cil(f(0,-1.86,2.75),1.30*a,1.28*a,.20,'sue',.5,R,.07);e.cil(f(0,-1.86,-.55),1.16*a,1.14*a,.20,'sue',.5,R,.07)
        if bo:e.caja(f(0,-1.72,-.75),(1.08*a,.42,.85),'sue',.2,.2,R)
        for i in range(3):z_=.55+i*.62;y_=-.05-.31*z_+.92;e.en('cor'+n,'pie'+n);e.cap(f(-.62*a,y_-.16,z_),f(.62*a,y_-.10,z_+.18),.15,.15,'cal' if not bo else 'cin',.05)
    # camisa y mangas
    tc='cam';e.en(tc,'pec');e.esf(T(0,TO*.30,.1+.5*pz),(tw*.92,TO*.36,td*(1+.35*pz)),'cam',2.);e.esf(T(0,TO*.66,.12),(tw*1.04,TO*.34,td*1.03),'cam',2.2);e.cap(T(-ws*.70,TO*.83,-.1),T(ws*.70,TO*.83,-.1),1.62*gr,1.62*gr,'cam',2.);e.cap(T(0,TO*.80,-.5),T(0,TO*.95,-.25),2.0*gr,1.5*gr,'cam',1.2)
    if mj:e.esf(T(0,TO*.62,1.5),(tw*.74,1.9,1.9),'cam',1.6)
    else:[e.esf(T(x*tw*.43,TO*.67,td*.50),(tw*.46,1.5,1.25),'cam',1.3) for x in(1,-1)]
    if not('cinto' in ex or ab or fal):e.en(tc,'pel');e.esf(T(0,.1,0),(max(tw*1.05,w*1.5+.5)+.45,3.6,td*1.10+.35),'cam',1.6);e.caja(T(0,-4.0,0),(12,2.7,12),'cam',.1,-.15) # el bajo de la camisa, por fuera
    for n in N:
        ho,cod,mu=B['bra'+n][1],D['cod'+n],D['mu'+n];x=SG[n];u=uni(mu-cod);mt=MA
        if not cort:
            e.en(tc,'bra'+n);e.cap(ho,cod,ra*1.13,ra*.96,mt,1.1);e.en(tc,'ant'+n);m=cod+(mu-cod)*.3;e.cap(cod,m,ra*.95,ra*.95,mt,.7);e.cap(m,mu-u*.3,ra*.95,ra*.80,mt,.7);e.en('puno'+n,'ant'+n);e.cap(mu-u*.95,mu-u*.25,ra*.94,ra*.92,mt,.1)
        else:
            e.en(tc,'bra'+n);fi=ho+(cod-ho)*.66;e.cap(ho,fi,ra*1.13,ra*1.26,mt,1.1);e.en('bra'+n,'bra'+n);e.cap(ho+(cod-ho)*.4,cod,ra*.88,ra*.76,'piel',.5);e.esf(ho+(cod-ho)*.62,(ra*.94,)*3,'piel',.8)
            e.en('bra'+n,'ant'+n);m=cod+(mu-cod)*.33;e.cap(cod,m,ra*.76,ra*.84,'piel',.6);e.cap(m,mu,ra*.84,ra*.56,'piel',.6)
        mano(e,B['man'+n],x,'gua' if fl else 'piel',n,.92*(.86 if mj else 1)*(.8 if nom in NINO else 1)*min(1.12,max(.9,gr/.86)),'bra'+n if cort and not fl else 'man'+n)
        if fl:e.en('mgua'+n,'ant'+n);e.cap(mu-u*1.1,mu-u*.3,ra*.80,ra*.78,'gua',.1)
    e.en('cuel','pec');e.toro(T(0,TO*.935,.12),1.78*gr+.15,.30 if cort else .40,'cam',0,rx(.20))
    if not cort and not fal and not 'panuelo' in ex and not 'capucha' in ex:
        for x in(1,-1):e.en('cuel%d'%x,'pec');e.caja(T(x*1.05,TO*.905,td*.66),(.72,.52,.16),'cam',.14,0,rz(x*.55)@rx(-.55)@ry(x*.35))
    if not('chaleco' in ex or ab or 'delantal' in ex or mj or cort or 'panuelo' in ex or 'capucha' in ex):
        for i in range(4):e.en('bot','pec');e.esf(T(0,TO*(.20+.17*i),0)+V(0,0,sobre(e,tc,T(0,TO*(.20+.17*i),0))),.20,'bri')
    def funda(tr,mt,gor,bos): # la misma forma de la camisa, un poco mas gorda: asi la prenda siempre queda por fuera
        for l,t in [(list(l),t) for l,t in zip(e.L,e.et) if t[0]==tc and t[1] in bos]:
            l[1]=e.mat(mt);l[16:19]=[v+gor for v in l[16:19]] if l[0]==0 else [l[16]+gor,l[17]+gor,l[18]]
            e.L.append(l);e.et.append((tr,t[1]))
    # encima
    if fal:
        Rf,tf=B['fal'];yb=D['yb'];e.en('fal','fal');e.cil(tf,4.6*gr*fal,2.7*gr,yb*.46,'fal',0,Rf,.5);e.en('fal','pel');e.esf(T(0,.2,0),(w*1.5+.4,2.,td*.95),'fal',1.6)
    def abre(tr,bo,an_,lar):e.en(tr,bo);e.cap(T(0,TO*1.04,td*.85),T(0,TO*.66,td*1.5),an_*1.25,an_*1.1,'cha' if tr=='cha' else 'abr',-.35);e.cap(T(0,TO*.66,td*1.5),T(0,lar,td*1.55),an_*1.1,an_,None or ('cha' if tr=='cha' else 'abr'),-.35);e.esf(T(0,TO*1.06,.35),(2.05*gr+.2,1.7,2.1),'cha' if tr=='cha' else 'abr',-.3)
    if 'chaleco' in ex:
        funda('cha','cha',.42,('pec','pel'));abre('cha','pec',1.35,-2.)
        [e.cap(T(x*(ws*1.22),TO*.60,0),T(x*(ws*1.30),TO*1.05,0),1.75*gr,1.9*gr,'cha',-.25) for x in(1,-1)];e.caja(T(0,-2.9,0),(12,2.7,12),'cha',.1,-.3)
        for x in(1,-1):
            p=T(x*tw*.56,TO*.34,0);z_=sobre(e,'cha',p);e.en('bolc%d'%x,'pec');e.caja(p+V(0,0,z_+.02),(.92*gr,.80,.24),'cha',.18,0,ry(x*.42));e.en('solc%d'%x,'pec');e.caja(p+V(0,.72,z_+.16),(.98*gr,.26,.22),'cha',.12,0,ry(x*.42));e.en('bot','pec');e.esf(p+V(0,.62,z_+.42),.17,'heb')
    if ab:
        funda('abr','abr',.46,('pec','pel'))
        for n in N:
            ho,cod,mu=B['bra'+n][1],D['cod'+n],D['mu'+n];u=uni(mu-cod);e.en('abr','bra'+n);e.cap(ho,cod,ra*1.45,ra*1.30,'abr',1.1);e.en('abr','ant'+n);e.cap(cod,mu-u*.7,ra*1.30,ra*1.30,'abr',.7)
            a,R=B['abr'+n][1],B['abr'+n][0];L_=np.linalg.norm(a-V(SG[n]*3.6,3.4,-.6));e.en('abr','abr'+n);e.cap(a,a-R[:,1]*L_,2.3*gr,1.85*gr,'abr',1.5)
        a,R=B['abrB'][1],B['abrB'][0];L_=np.linalg.norm(a-V(0,3.1,-1.9));e.en('abr','abrB');e.cap(a,a-R[:,1]*L_,2.6*gr,2.2*gr,'abr',1.5);abre('abr','pec',1.45,-9.)
        for x in(1,-1):e.en('sola%d'%x,'pec');z0=sobre(e,'abr',T(x*1.9,TO*.60,0));e.cap(T(x*2.0,TO*.92,td*.42),T(x*2.15,TO*.66,z0-.1),.55,.72,'abr',.3);e.cap(T(x*2.15,TO*.66,z0-.1),T(x*1.75,TO*.30,z0+.25),.72,.22,'abr',.3);e.en('bot','pec');e.esf(T(x*1.95,TO*.22,z0+.28),.22,'heb')
    if 'delantal' in ex:z_=sobre(e,tc,T(0,TO*.3,0));funda('del','del',.26,('pec',));e.en('del','pec');[e.caja(T(x,y,z),h,'del',.12,-.1) for x,y,z,h in((tw*.66+5,TO*.4,0,(5,14,12)),(-tw*.66-5,TO*.4,0,(5,14,12)),(0,TO*.80+6,0,(12,6,12)),(0,-6.5,0,(12,6,12)),(0,TO*.4,-5.6,(12,14,6)))];e.en('dell','fal' if fal else 'pel');zb=sobre(e,'fal' if fal else 'pan',T(0,-3.4,0));e.caja(T(0,-3.0,max(z_,zb)+.05),(tw*.76,3.3,.34),'del',.3,0,rx(.04 if not fal else -.10));e.en('bolc','pel');e.caja(T(0,-1.6,max(z_,zb)+.32),(tw*.42,1.,.24),'del',.2)
    if 'tirantes' in ex:
        for x in(1,-1):
            funda('tir%d'%x,'tir',.20,('pec','pel'));e.en('tir%d'%x,'pec');[e.caja(T(x*2.1+a*5.45,TO*.4,0),(5,16,12),'tir',.05,-.08) for a in(1,-1)];e.caja(T(0,-6.2,0),(12,6,12),'tir',.05,-.08)
    if 'corbata' in ex:a,b=(T(0,TO*.84,0),T(0,TO*.34,0));a=a+V(0,0,sobre(e,tc,a));b=b+V(0,0,sobre(e,tc,b)+.1);e.en('cor','pec');e.cap(a,b,.42,.80,'cor');e.cap(b,b+V(0,-1.,.0),.80,.15,'cor',.2);e.esf(a+V(0,.25,.12),.55,'cor',.2)
    if 'pajarita' in ex:e.en('paj','pec');a=T(0,TO*.90,td*.78);[(e.cap(a,a+V(x*1.15,0,-.12),.26,.72,'cor',.2)) for x in(1,-1)];e.esf(a+V(0,0,.12),.40,'cor',.1)
    if 'cinto' in ex or(not fal and not ab and tc=='cam' and 'cinto' in ex):
        M=np.diag([1.,1.,tw/(td*1.06)]);e.en('cin','pel');e.cil(T(0,1.05,0),tw*.95,tw*.95,.52,'cin',0,M,.16);e.en('heb','pel');z_=td*1.04;[e.caja(T(x,1.05+y,z_+.18),h,'heb',.1,.05) for x,y,h in((0,.66,(.95,.16,.2)),(0,-.66,(.95,.16,.2)),(.86,0,(.16,.7,.2)),(-.86,0,(.16,.7,.2)))];e.en('heb2','pel');e.cap(T(-.3,1.05,z_+.25),T(.8,1.05,z_+.25),.14,.14,'heb')
    if 'bandolera' in ex:
        an=D['an'];e.en('ban','pec');[e.cap(T(a*an,b*TO,c*td),T(a2*an,b2*TO,c2*td),.56,.56,'cin',.2) for a,b,c,a2,b2,c2 in((-3.3,.95,.45,-1.6,.75,1.12),(-1.6,.75,1.12,0,.56,1.24),(0,.56,1.24,2.,.34,1.16),(2.,.34,1.16,3.6,.16,.72),(-3.3,.95,.45,-3.,.97,-.5),(-3.,.97,-.5,0,.56,-1.2),(0,.56,-1.2,3.6,.16,-.6))];p=T(4.1*an,.3,.7);e.en('bol','pel');e.caja(p,(1.25,1.45,1.35),'cin',.35,0,ry(.3));e.en('bols','pel');e.caja(p+V(.15,.65,.25),(1.32,.55,1.42),'cin',.25,0,ry(.3));e.en('heb3','pel');e.esf(p+V(.55,.1,1.55),.28,'heb')
    if 'panuelo' in ex:
        e.en('pau','pec');e.toro(T(0,TO*.965,.25),2.25,.78,'pau',.4,rx(.18));e.toro(T(0,TO*.915,.45),2.55,.55,'pau',.5,rx(.30)@rz(.06));e.esf(T(.5,TO*.86,2.9),(.8,.72,.6),'pau',.5);p0=T(.3,TO*.84,3.1);e.cap(p0,p0+V(-1.0,-2.0,.35),.55,.95,'pau',.4);e.cap(p0+V(-1.0,-2.0,.35),p0+V(-1.35,-3.2,.3),.95,.18,'pau',.3);e.cap(p0+V(.2,0,0),p0+V(1.2,-1.7,.2),.5,.72,'pau',.4);e.cap(p0+V(1.2,-1.7,.2),p0+V(1.6,-2.6,.1),.72,.15,'pau',.3)
    if 'capucha' in ex:
        e.en('capu','pec');e.toro(T(0,TO*.94,-.45),2.55,1.0,'cam',.7,rx(-.22));e.esf(T(0,TO*.86,-2.9),(2.5,2.1,1.5),'cam',1.2)
        for x in(1,-1):e.en('cord','pec');a=T(x*.85,TO*.84,0);b=T(x*.95,TO*.50,0);q_=[a+(b-a)*i/4 for i in range(5)];q_=[v+V(0,0,sobre(e,tc,v)+.24) for v in q_];[e.cap(c,d,.15,.15,'bri',.05) for c,d in zip(q_,q_[1:])];e.cap(q_[-1],q_[-1]+V(0,-.45,0),.22,.22,'bri')
    if 'cadena' in ex:e.en('cade','pec');e.toro(T(0,TO*.80,1.15),2.1,.22,'heb' if 'cor' not in s['ram'] else 'cor_',0,rx(.95));p=T(0,TO*.62,0);e.cil(p+V(0,0,sobre(e,tc,p)+.1),.62,.62,.14,'cor_',0,rx(PI/2),.08)
    if 'capa' in ex:
        e.en('cap','pec');N_=7
        for i in range(N_):x=(i/(N_-1)-.5)*2;a=T(x*ws*.80,TO*.90,-1.2-.5*(1-x*x));b=T(x*ws*1.15,TO*.1,-3.6-.8*(1-x*x));c=V(co[0]+x*ws*1.5,3.0,-5.0-1.2*(1-x*x)+co[2]);e.cap(a,b,.95,1.0,'cap',1.2);e.cap(b,c,1.0,.85,'cap',1.2)
        e.en('cap2','pec');e.toro(T(0,TO*.93,.1),2.3*gr,.62,'cap',.3,rx(.2))
    if 'hombrera' in ex:
        ho=B['braD'][1]
        for i in range(3):e.en('hom%d'%i,'braD');e.esf(ho+V(.55+.35*i,.75-.85*i,0),((2.05-.12*i)*gr+.2,1.15,(2.15-.1*i)*gr+.2),'cin',0,rz(-.35-.2*i))
        for x in(1,-1):e.en('bot','braD');e.esf(ho+V(1.3,1.35,x*1.2),.2,'heb')
    e.en('cue','pec');cb=B['cab'][1];e.cap(T(0,TO*.84,-.1),cb+V(0,-4.8*D['cz'],-1.1*D['cz']),1.32*gr+.1,1.12*gr+.05,'piel',.4);e.en('cue','cab');e.esf(cb+V(0,-3.9*D['cz'],-1.5*D['cz']-max(0,gr-.86)*2.2),(1.22*gr,1.1,1.05*gr),'piel',.5)
    return e,B,D
def sobre(e,tr,p): # a que altura (z) esta la superficie de un trozo en la vertical de p
    L=np.array([l for l,t in zip(e.L,e.et) if t[0]==tr],np.float32);X=np.tile(p.astype(np.float32),(160,1));X[:,2]=p[2]+np.linspace(7.,0.,160);d=campo(L,X);i=np.nonzero(d<0)[0];return float(X[i[0],2]-p[2]) if len(i) else 2.
def mano(e,Bm,sg,m,n,z,tr):
    """medio cerrada, con sus cuatro dedos y el pulgar. Marco: -y hacia los dedos, z hacia donde apunta lo que empuna"""
    R,t=Bm;p=lambda x,y,w:t+R@(V((x+.52*min(1.,max(0.,-y)))*sg,y+.25,w)*z);e.en(tr,'man'+n);e.cap(p(0,.25,0),p(0,-.45,0),.62*z,.66*z,m,.3);e.caja(p(-.02,-1.05,.02),(.40*z,.78*z,.86*z),m,.34*z,.5,R);e.esf(p(-.28,-.75,.62),(.40*z,.62*z,.42*z),m,.3,R)
    for i,w in enumerate((.66,.23,-.20,-.60)):
        l=(1.,1.10,1.04,.86)[i];k0=p(.06,-1.62,w);k1=p(-.18,-2.22*l**.3,w*1.04);k2=p(-.92,-2.30*l**.4,w*1.0);k3=p(-1.20,-1.72,w*.96);e.cap(k0,k1,.30*z,.27*z,m,.16);e.cap(k1,k2,.27*z,.25*z,m,.10);e.cap(k2,k3,.25*z,.20*z,m,.10)
    e.cap(p(-.25,-.55,.78),p(-.80,-1.25,1.10),.33*z,.28*z,m,.25);e.cap(p(-.80,-1.25,1.10),p(-1.28,-1.72,.72),.28*z,.22*z,m,.12)
# ---------------------------------------------------------------- la cabeza
def arrugas(edad,muj):
    def fx(X,d,i):
        x=np.abs(X[:,0]);y,z=X[:,1],X[:,2];o=np.zeros(len(X),np.float32);f=z>3.
        for k,yy in enumerate((6.1,7.3,8.5)):o+=.17*edad*np.exp(-((y-yy+.06*x*x-.25*np.sin(X[:,0]*1.3+k*2))/.24)**2)*ss(5.2-x,0,1.4)*(z>2)
        a=np.array([1.75,-2.7,7.6]);b=np.array([3.55,-6.3,6.]);u=b-a;Y=np.stack([x,y,z],1)-a;h=np.clip((Y@u)/(u@u),0,1);o+=(.10+.22*edad)*np.exp(-(((Y-h[:,None]*u)**2).sum(1))/.16)*np.sin(np.clip(h*PI*.9+.25,0,PI))*f
        for dy in(-.6,0.,.6):a=np.array([5.1,.55+dy*.5,4.6]);b=np.array([6.3,.75+dy*2.,2.9]);u=b-a;Y=np.stack([x,y,z],1)-a;h=np.clip((Y@u)/(u@u),0,1);o+=.13*edad*np.exp(-(((Y-h[:,None]*u)**2).sum(1))/.06)
        o+=.16*edad*np.exp(-((np.hypot((x-3.05)/1.0,(y-.5))-2.25)/.2)**2)*ss(-y-.2,0,.8)*f;return d+o
    return fx
def parpado(c,r,e0,e1,ef,az,nu=12,nv=5,cie=1.):
    """casquete sobre el ojo, de la elevacion e0 (borde) a e1. ef: donde queda el borde al cerrar"""
    P=[];Q=[];T=[]
    for j in range(nv+1):
        for i in range(nu+1):
            a=-az+2*az*i/nu;f=j/nv;b0=e0+(1-np.cos(a/az*PI/2))*(-.10 if e0>0 else .10);b=b0+(e1-b0)*f;bc=ef+(e1-ef)*f;R=r*(1.03 if j==0 else 1.);g=lambda b_:V(np.sin(a)*np.cos(b_),np.sin(b_),np.cos(a)*np.cos(b_))*R+c
            P.append(g(b));Q.append(g(bc))
    for j in range(nv):
        for i in range(nu):a=j*(nu+1)+i;T+=[(a,a+1,a+nu+1),(a+1,a+nu+2,a+nu+1)]
    P=np.array(P,np.float32);Q=np.array(Q,np.float32);N=P-c;N/=np.linalg.norm(N,axis=1)[:,None];return P,N,np.array(T,np.int32),(Q-P)*cie
def bola(c,r,nu=14,nv=9,giro=0.):
    import malla;P,N,T=malla.esfera(nu,nv);R=np.array(r,float);P=P*R;N=N/R;N/=np.linalg.norm(N,axis=1)[:,None];return(P+c).astype(np.float32),N.astype(np.float32),T
def cabeza(nom,s,fu=1.):
    base=nom.split('_')[0];F_=F[nom];import bustos3;e,ram,_=busto(nom,0,True);o=e.ca0;L=[(list(l),e.M[int(l[1])-1]) for l in e.L[o:] if l[1]];muj=s.get('mujer',0);nino=base in NINO;edad=0. if nino else .32 if muj and base not in VIEJO else 1.35 if base in VIEJO else 1.;z=.93 if muj else 1.;gf=s.get('gafas');sin=s.get('sincara')
    cat=lambda m:'piel' if m in('piel','nar','ore') else m
    GP={}
    for l,m in L:
        k=cat(m);k=k+('D' if l[20]+l[4]>0 else 'I') if m in('cej','ore') else k
        if m=='ore':k='piel'
        if m in('mon','len','vis','gor','cta','pau'):k=f'{m}{int(l[2])}' if m in('len',) else m
        GP.setdefault(k,[[],[]]);GP[k][0].append(l);GP[k][1].append(m)
    sk=GP['piel'];yb=-5.42
    def mas(t,m,k,c=(0,0,0),p=(0,0,0,0),a=(0,0,0),b=(0,0,0)):sk[0].append([t,1,0,k,*c,1,0,0,0,1,0,0,0,1,*(tuple(p)+(0,0,0,0))[:4],*a,*(b if t==1 else(1.,0,0))]);sk[1].append(m)
    if not sin:
        ll=1.25 if muj else 1.
        for x in(1,-1):mas(1,'lab',.30,p=(.30,.50*ll),a=(x*2.3,yb+.18,6.45),b=(0,yb+.52,7.62));mas(1,'lab',.30,p=(.26,.62*ll),a=(x*2.1,yb-.22,6.45),b=(0,yb-.68,7.42))
        for x in(1,-1):mas(0,'piel',-.9,(x*3.05*z,.55,7.1),(2.05,1.45,1.7));mas(0,'piel',-.25,(x*.72,-3.0,8.5),(.30,.30,.55)) if not muj else None
        mas(0,'bod',-.12,(0,yb-.10,6.9),(2.35,.17,2.3));mas(0,'bod',-.15,(0,yb-.35,4.5),(2.5,1.35,2.5))
    col=lambda m:ram.get(m) if m in ram else ram['piel']
    TM=dict(piel=(3600 if fu>=.9 else 2600,.23),pel=(3600 if s.get('pelo') not in('rizos',) else 5200,.36),bar=(1300,.27),cejD=(90,.22),cejI=(90,.22),mon=(520,.16));GG=[]
    for k,(l,m) in GP.items():
        t,h=TM.get(k,(420,.30))
        GG.append(Gr(l,m,['cab']*len(m),h=h,tris=t*fu,rel=k in('pel','bar','cejD','cejI','cta','gor','pau'),fx=arrugas(edad,muj) if k=='piel' else None,tag=k,nj=False))
    rojo=dict(fran=1.5,senor=1.3,pescador=1.6,piston=1.3).get(base,.8)
    def pecas(g,P,N,C,i):
        if g.tag!='piel':
            if g.tag in('pel','bar'):v=ss(ruido(P*np.array([.5,.10,.5])+11,2),.3,.7)[:,None];C=C*(.80+.36*v)
            return C
        x=np.abs(P[:,0]);y,zz=P[:,1],P[:,2];ro=np.exp(-(((x-4.1)/1.9)**2+((y+1.9)/1.7)**2))*(zz>2)+1.1*rojo*np.exp(-((x/1.3)**2+((y+2.4)/1.1)**2+((zz-8.6)/1.4)**2))+.7*(x>7.)*np.exp(-((y+.3)/2.4)**2)
        if base=='sombra' or sin:return C
        C=C*np.stack([1+.05*ro,1-.20*ro*.8,1-.22*ro*.8],1);oj=np.exp(-(((x-3.05)/2.3)**2+((y-.4)/1.7)**2))*(zz>3);C=C*(1-oj[:,None]*np.array([.10,.17,.14])*(1 if edad>.1 else .4))
        de=campo(np.array([l for l,m in zip(g.L,g.M) if m=='bod'])*np.array([1,1,1,0,*[1]*22]),P);q=((de<.20)&(zz<7.35))|((x<2.25)&(np.abs(y-yb+.30)<1.5)&(zz<6.1)&(zz>1.5)&(np.abs(y-yb+.1)<.16+.9*ss(6.9-zz,0,.6)));C[q]=lin([92,26,34])*.55
        if not muj and not nino and not F_.get('barba') and base not in('sombra',):b=ss(-y,3.2,6.)*ss(zz,-1.,3.)*(~q);C=C*(1-b[:,None]*np.array([.16,.13,.08]))
        return C
    O=K.piel(GG,col,None,esc=2.1,pecas=pecas,tapa=True)
    if 'cta' in GP and not {'cap','gor'}&set(s.get('ex',())): # el pelo no asoma a traves de la cinta
        c=GP['cta'][0][0];M=np.array(c[7:16]).reshape(3,3)
        for p in O:
            if p['tag']=='pel':
                Y=(p['v']-np.array(c[4:7]))@M;r_=np.hypot(Y[:,0],Y[:,2])+1e-6;k=1-(1-np.minimum(1,(min(c[16:18])-.75)/r_))*ss(2.3-np.abs(Y[:,1]),0,.9);Y[:,0]*=k;Y[:,2]*=k;p['v']=(Y@M.T+np.array(c[4:7])).astype(np.float32)
    # lo que se mueve
    def mand(P): # cuanto sigue a la mandibula
        x=np.abs(P[:,0]);y,zz=P[:,1],P[:,2];bo=ss(np.maximum(x-1.9,0)+np.maximum(5.-zz,0),0.,2.);yl=yb-.10+2.6*ss(5.5-zz,0,6.);so=.10+2.3*bo;return ss((yl-y)/so+.5)*ss(zz,-4.,1.)
    def abre(P):
        a=.27;c,s_=np.cos(a),np.sin(a);y=P[:,1]+1.;zz=P[:,2]+1.5;return np.stack([np.zeros(len(P)),y*c-zz*s_-y,y*s_+zz*c-zz],1)
    def rie(P):
        x=P[:,0];sx=np.sign(x);o=np.zeros_like(P)
        w=np.exp(-((np.abs(x)-2.7)**2+(P[:,1]-yb)**2+(P[:,2]-6.2)**2)/3.6);o+=w[:,None]*np.stack([sx*1.0,np.full(len(x),1.45),np.full(len(x),-.55)],1);w=np.exp(-((np.abs(x)-4.2)**2+(P[:,1]+2.4)**2+(P[:,2]-5.2)**2)/5.);o+=w[:,None]*np.stack([sx*.1,np.full(len(x),.75),np.full(len(x),.35)],1);return o
    for p in O:
        t=p['tag'];P=p['v'].astype(float)
        if t in('piel','bar') and not sin:p['ch']=1;p['d1']=abre(P)*mand(P)[:,None];p['d2']=rie(P)
        if t[:3]=='cej':
            u=np.clip((np.abs(P[:,0])-1.2)/4.3,0,1);sx=np.sign(P[:,0]);p['ch']=3;p['d1']=np.stack([-sx*.45*(1-u),-1.35*(1-u)+.75*u,np.full(len(u),.12)],1);p['d2']=np.stack([0*u,0*u+.55,0*u],1);p['alz']=1.35-.35*u
        if t=='pel' or t=='pau':p['suel']=ss(-P[:,1],-1.,16.)*.95
        if t=='bar':p['suel']=ss(-P[:,1],9.,20.)*.6
        if t=='cta':p['suel']=ss(np.maximum(-P[:,2]-9.5,0)+np.maximum(5.-P[:,1],0)*(P[:,2]<-6),0.,7.)
    def pieza(P,N,T,c,m,**k):n=len(P);O.append(dict(v=P.astype(np.float32),n=N.astype(np.float32),t=K.orienta(P,N,T),c=np.tile(c,(n,1)) if np.ndim(c)==1 else c,a=np.array(['cab']*n,object),b=np.array(['cab']*n,object),w=np.zeros(n),m=np.full(n,m),tag='x',**k))
    if not sin:
        # dientes y lengua
        import malla
        for y0,ch in((yb+.62,0),(yb-.95,1)):
            P,N,T=malla.cubo((.2,.3,.3));P=P*V(1.75,.42,.55)+V(0,y0,6.05);P[:,2]-=P[:,0]**2*.16;k=dict(ch=1,d1=abre(P)) if ch else {};pieza(P,N,T,lin([236,230,214])*.92,8,**k)
        P,N,T=bola(V(0,yb-1.25,5.0),(1.45,.50,1.5),8,6);pieza(P,N,T,lin([190,74,82]),1,ch=1,d1=abre(P))
        if gf not in('redondas','cuadradas') or base=='sombra':
            iri=lin(ram['iri'][0]);esc=1.12 if not nino else 1.3
            for x in(1,-1):
                c=V(x*3.05*z,.55,4.95);r=2.02*esc**.5;P,N,T=bola(c,(r,r*.98,r),16,10);a=np.hypot(P[:,0]-c[0],P[:,1]-c[1]);C=np.tile(lin([244,240,232]) if base!='sombra' else lin([150,255,240]),(len(P),1))*(1-.25*ss(a,1.2,2.)[:,None]);pieza(P,N,T,C,8)
                lz=s.get('ojoluz')
                def disco(rr,pr,co_,dx=0,dy=0,bri=8,nu=14):
                    f=np.linspace(0,1,4);Q=[V(0,0,1.)*(r+pr)];T_=[]
                    for j in(1,2,3):
                        for i in range(nu):t_=2*PI*i/nu;q_=f[j]*rr/(r+pr);Q.append(V(np.sin(q_)*np.cos(t_),np.sin(q_)*np.sin(t_),np.cos(q_))*(r+pr*(1. if j<3 else -.5)))
                    for i in range(nu):T_.append((0,1+i,1+(i+1)%nu));[T_.extend([(1+(j-1)*nu+i,1+j*nu+i,1+(j-1)*nu+(i+1)%nu),(1+(j-1)*nu+(i+1)%nu,1+j*nu+i,1+j*nu+(i+1)%nu)]) for j in(1,2)]
                    Q=np.array(Q);ang=(-x*.10+dx/r,dy/r);M=ry(ang[0])@rx(-ang[1]);Q=Q@M.T;n_=Q/np.linalg.norm(Q,axis=1)[:,None];pieza(Q+c,n_,np.array(T_),co_,bri,ch=4,d1=np.tile([1.,1.,0.],(len(Q),1)))
                disco(1.22*esc,.05,iri if base!='sombra' else lin([255,255,255])) if not lz else disco(1.34*esc,.06,lin(lz),bri=9);disco(1.28*esc,.03,iri*.22);disco(.66*esc,.09,lin([14,10,18]));disco(.26,.14,np.array([2.2,2.2,2.2]),dx=.45,dy=.55)
                pc=lin(ram['piel'][min(len(ram['piel'])-1,int(len(ram['piel'])*.55))])*np.array([.92,.80,.76]);ab_=.62 if not s.get('ceja') else .52
                P,N,T,D_=parpado(c,r*1.075,ab_,1.50,-.42,1.50);ps=lin(ram['pes'][0]) if 'pes' in ram else pc*.3;C=np.tile(pc,(len(P),1));C[:13]=ps if muj else ps*.5+pc*.25;pieza(P,N,T,C,1,ch=2,d1=D_,d2=D_*.28,alz=np.full(len(P),.0)+.35*(1-np.repeat(np.arange(6),13)/5.))
                P,N,T,D_=parpado(c,r*1.06,-.52,-1.45,-.40,1.45);pieza(P,N,T,np.tile(pc*.93,(len(P),1)),1,ch=2,d1=D_,d2=(D_*0+V(0,.45,.05)*(1-np.repeat(np.arange(6),13)/5.)[:,None]))
    return O
RAMX=dict(bla_=R('d8d4dc f4f2f4 ffffff'),cal=R('a8a8b8 e0e0e8 f8f8fc'),**ARM)
def persona7(nom,f=1.):
    """los trozos de una persona entera, con huesos por nombre"""
    s=dict(F[nom]);
    if nom[-2:] in('_3','_4'):s['corto']=1
    e,B,D=molde(nom,s);ram={**RAMX,**s['ram']};ram['cor_']=ram['cor'] if 'cor' in s['ram'] else ram['heb'];K.MAT.update(cor_=6,cal=3);G={}
    for l,(tr,bo) in zip(e.L,e.et):G.setdefault(tr,[[],[],[]]);a=G[tr];a[0].append(l);a[1].append(e.M[int(l[1])-1]);a[2].append(bo)
    TM=dict(cap=(700,.26),pan=(1500,.24),cam=(1900,.24),cha=(900,.17),abr=(2000,.24),fal=(700,.26),pau=(520,.17),capu=(420,.18),ban=(360,.17),cin=(260,.16),bol=(160,.16));nn=dict(zap=(330,.16),sue=(150,.14),man=(620,.105),bra=(900,.115),pie=(300,.18),hom=(150,.17),sol=(110,.13),cor=(66,.085),cal=(180,.17),puñ=(120,.14));GG=[]
    for tr,(l,m,b) in G.items():
        t,h=TM.get(tr) or nn.get(tr[:3],(130,.12));g=Gr(l,m,b,h=h,tris=t,tag=tr,bl=1.25 if tr in('pan','cam','abr') else 1.7,rel=tr[:3] not in('bot','heb','cad','cor','sue','man','bra'));GG.append(g)
    col=lambda m:ram.get(m) if ram.get(m) is not None else ram['piel'];sucio=D['CA']*.55
    def pecas(g,P,N,C,i):
        if g.tag[:3] in('man','bra') and g.M[0]=='piel':C=C*np.stack([1+0*P[:,0],1-.05+.08*ruido(P*1.3,2),1-.06+.08*ruido(P*1.3,2)],1)
        if g.tag=='pan' and not s.get('corto'):C=C*(1-.22*ss(5.5-P[:,1],0,4.5))[:,None]*(1+.16*np.exp(-((P[:,1]-D['rodD'][1])/1.4)**2)*ss(P[:,2],.3,1.4))[:,None]
        if g.tag[:3] in('zap','sue'):C=C*(1-.25*ss(1.6-P[:,1],0,1.6))[:,None]
        return C
    O=K.piel(GG,col,None,esc=1.,f=f,pecas=pecas);yc=D['CA']
    for p in O:
        y=p['v'][:,1];u=ss((y-yc+1.)/6.5);br=np.isin(p['a'],['braD','braI','antD','antI','manD','manI']);b2=np.isin(p['b'],['braD','braI','antD','antI','manD','manI']);k=np.where(br,1-p['w'],0)+np.where(b2,p['w'],0);pe=.45*(u*(1-k)+k);ca=np.where(p['a']=='cab',1-p['w'],0)+np.where(p['b']=='cab',p['w'],0);p['pe']=pe+ca*.5
        le=np.isin(p['a'],['musD','musI','espD','espI','pieD','pieI','fal','abrD','abrI','abrB']);p['pe'][le]=0 if p['tag']!='abr' else p['pe'][le]*.5
        if p['tag']=='abr':p['suel']=ss(yc-1.-y,0,9.)*.7*(~br)
        if p['tag'] in('fal','dell'):p['suel']=ss(yc-1.-y,0,11.)*.55
        if p['tag']=='cap':p['suel']=ss(B['pec'][1][1]+D['TO']*.8-y,0,16.)*.95
        if p['tag']=='pau':p['suel']=ss(B['pec'][1][1]+D['TO']*.84-y,0,3.5)*.8
    kz=.485*D['cz']*1.17;R,t=B['cab']
    for p in cabeza(nom,s):
        P=p['v']*kz
        p['cab7']=1;p['v']=P+t.astype(np.float32);p['pe']=np.full(len(P),.95)
        for k in('d1','d2'):
            if k in p and np.ndim(p[k])>1:p[k]=p[k]*(kz if not(p.get('ch')==4) else kz*.55)
        if 'alz' in p:p['alz']=p['alz']*kz
        O.append(p)
    return s,O,B,D,ram
def huesos7(s,Q,B0,nb):
    """una fila por cuadro: cada hueso, del molde a la pose"""
    Z=np.zeros((len(Q),len(nb)+1,3,4));I={n:(np.linalg.inv(B0[n][0]),B0[n][1]) for n in nb}
    for i,q in enumerate(Q):
        B,D=esq(s,q)
        for j,n in enumerate(nb):R,t=B[n];Ri,t0=I[n];M=R@Ri;Z[i,j,:,:3]=M;Z[i,j,:,3]=t-M@t0
        Z[i,-1,0,:3]=B['pel'][1];Z[i,-1,1,:3]=D['cue'] if 'vuelta' not in q and 'tumba' not in q else B['cab'][1]
    return Z
def gente7(n,det=(1.,.34)):
    b_=n.split('_')[0];v=b_ in HE;A=anima(b_) if v else anima_gente(n);Q=[];AN={}
    for k,x in A.items():AN[k]=[len(Q),len(x)];Q+=x
    s,O,B,D,ram=persona7(n,1. if v else .62);nb=sorted({x for p in O for x in(*p['a'],*p['b'])});hu={x:i for i,x in enumerate(nb)};L=[]
    for j,f in enumerate(det if v else(.62,.26)):
        L.append(K.junta([baja(p,f/(1. if v else 1.)) for p in O] if f<1 else O,hu))
    Z=huesos7(s,Q,B,nb);return n,K.guarda7('p_'+n,L,Z,len(nb),dict(an=AN,paso=paso(b_)))
def baja(p,f): # la misma pieza con menos caras
    T=p['t'];n=max(12,int(len(T)*f))
    if len(T)<40 or n>=len(T):return p
    import scipy.spatial as sp
    try:P,T2=K.reduce_(p['v'],T,n)
    except Exception:return p
    if len(T2)<4:return p
    i=sp.cKDTree(p['v']).query(P)[1];u,inv=np.unique(i[T2],return_inverse=True);T3=inv.reshape(T2.shape).astype(np.int32);T3=T3[(T3[:,0]!=T3[:,1])&(T3[:,1]!=T3[:,2])&(T3[:,0]!=T3[:,2])];q=dict(p,t=K.orienta(p['v'][u],p['n'][u],T3))
    for k,x in p.items():
        if k not in('t',) and isinstance(x,np.ndarray) and len(x)==len(p['v']):q[k]=x[u]
    return q
if __name__=='__main__':
    from multiprocessing import Pool
    N=sys.argv[1].split(',') if len(sys.argv)>1 else list(F)
    with Pool(4) as p:
        for r_ in p.imap_unordered(gente7,N):print(*r_,flush=True)
