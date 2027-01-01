"""Retratos grandes (96x96) con el mismo escultor: gfx/caras.png, 3 filas (boca cerrada, abierta, parpadeo), y caras.json. uso: retratos.py [nombres]"""
import sys,os,json;from multiprocessing import Pool
from figuras import *
from fichas import F
import objetos;PI=np.pi
G=os.path.dirname(os.path.abspath(__file__))+'/../game/gfx/';C=96;Z=4.7
N=['fran','jose','joserra','nacho','joaquin','mohamed','karim','anselmo','abuela','yamina','abdel','raquel','vijay','samuel','pescador','legion','chaval','chavala','senor','taxista','enfermera','sombra','nina','torero','aguador','panadera','colono','sereno']
def retrato(nom,m,crudo=0):
    s=dict(F[nom]);s['pelo']='calvo' if any(k in s.get('ex',()) for k in('gorra','gorro','sombrero','fez')) else s.get('pelo','corto');q=dict(y=0,cz=.05,md=(1.2,-8.,.6),mi=(1.2,-8.,.6));e=persona(s,q);cb=[p for n,p in e.an if n=='cab'][0];z=s.get('cz',1.)*1.17;cab=s.get('cara',(1.,1.));R_=rz(.05);H=lambda *a:cb+R_@(V(*a)*z);c0=cab[0]
    gf=s.get('gafas');muj=s.get('mujer');ab=m==1;par=m==2;som=nom=='sombra'
    # cejas, parpados y ojos
    for sg in(1,-1):
        x=2.05*c0*sg
        if gf!='redondas' and gf!='cuadradas':
            e.grupo();e.esf(H(x,.45,3.95),V(1.18,1.0 if not par else .3,1.)*z,'blo' if not par else 'piel')
            if not par:e.grupo();e.esf(H(x*1.02+.12,.42,4.62),V(.62,.80,.5)*z,'iri');e.grupo();e.esf(H(x*1.02+.12,.42,4.95),V(.34,.44,.32)*z,'pup');e.grupo();e.esf(H(x*1.02-.16,.82,5.15),.20*z,'blo');e.grupo();e.cap(H(x-1.05,1.05,4.35),H(x+1.05,1.05,4.35),.34*z,.34*z,'piel' if not muj else 'pes',.2)
            else:e.grupo();e.cap(H(x-1.,.2,4.6),H(x+1.,.2,4.6),.22*z,.22*z,'pes')
        a=-.06 if s.get('ceja') else -.14;e.grupo();e.cap(H(x-sg*1.2,2.05-a,4.55),H(x+sg*1.35,2.15+a*1.6,4.0),(.50 if not muj else .32)*z,(.34 if not muj else .22)*z,'cej',.3)
        if gf:
            k='len' if gf!='claras' else None
            if gf=='cuadradas':
                e.grupo();e.caja(H(x,.45,4.75),V(1.95,1.25,.32)*z,'len',.5*z);e.grupo();e.cap(H(x-1.9,1.75,4.8),H(x+1.9,1.75,4.8),.28*z,.28*z,'mon');e.grupo();e.cap(H(x-.9,.1,5.12),H(x+.1,1.1,5.12),.16*z,.16*z,'ref')
            else:
                r_=1.85 if gf=='redondas' else 1.7
                if k:e.grupo();e.cil(H(x,.4,4.75),r_*z,r_*z,.3*z,'len',0,rx(PI/2),.2);e.grupo();e.cap(H(x-.8,.2,5.15),H(x+.1,1.1,5.15),.18*z,.18*z,'ref')
                e.grupo();e.toro(H(x,.4,4.85),r_*z,.24*z,'mon',0,rx(PI/2))
            e.grupo();e.cap(H(x+sg*1.7,.8,4.4),H(sg*4.9*c0,.8,.2),.22*z,.22*z,'mon')
    if gf:e.grupo();e.cap(H(-.6,.7,5.1),H(.6,.7,5.1),.22*z,.22*z,'mon')
    if s.get('pelo') in('largo','liso','melena','ondas'): # mechones sueltos sobre la melena
        for i,(x,w) in enumerate(((-5.9,.62),(-5.0,.7),(-4.1,.6))):
            if s['pelo'] in('largo','liso'):e.grupo();e.cap(H(x*c0*.93,1.6,1.9-i*.1),H(x*c0*1.02,-6.6-i*.7,.9),w*z,w*.55*z,'pel',.4)
        for i,x in enumerate((-3.2,-1.4,.6,2.6)):
            if s['pelo']!='ondas' and 'cinta' not in s.get('ex',()):e.grupo();e.cap(H(x*.5-.4,5.9-abs(x)*.12,1.2),H(x*1.15,3.9-abs(x)*.1,4.15),.66*z,.8*z,'pel',.4)
            else:e.grupo();e.cap(H(x*.4-.3,6.35-abs(x)*.12,-.6),H(x*1.3,4.3-abs(x)*.15,3.4),.55*z,.66*z,'pel',.4)
    # nariz, boca y mofletes
    e.grupo();e.cap(H(0,.7,4.55),H(0,-1.0,5.35),.52*z,.92*z,'nar',.5);[e.esf(H(sg*.72,-1.25,4.95),.55*z,'nar',.4) for sg in(1,-1)]
    if ab:e.grupo();e.esf(H(0,-3.05,4.35),V(1.35,1.0,.75)*z,'bod');e.grupo();e.caja(H(0,-2.55,4.95),V(.95,.26,.3)*z,'blo',.1);e.grupo();e.esf(H(0,-3.6,4.7),V(.8,.38,.5)*z,'len2')
    else:e.grupo();e.cap(H(-1.25,-2.85,4.6),H(.2,-3.0,4.85),.24*z,.26*z,'bod');e.cap(H(.2,-3.0,4.85),H(1.45,-2.6,4.55),.26*z,.2*z,'bod')
    if muj or nom in('nina',):e.grupo();e.cap(H(-.95,-3.35,4.7),H(.95,-3.35,4.7),.34*z,.34*z,'lab')
    ram={**s['ram'],'blo':R('b8a8b8 e8e0e4 ffffff'),'iri':R('3c2418 6c4424 a07038') if nom not in('joaquin','fran','jose') else R('24506c 3c7ca0 78b4d0'),'pup':R('0c0814 0c0814'),'pes':R('2a1a24 3a2430'),'ref':R('8ca0c0 dce8fc'),'bod':R('3c1420 5c2430 8c3c44'),'len2':R('a83c48 d06068'),'lab':R('8c3040 b84c58 dc7c80'),'mon':ram_mon(s)}
    if som:ram.update(blo=R('38d8c8 a0fff0 ffffff'),iri=R('ffffff ffffff'),pup=R('ffffff ffffff'),bod=R('8cfff0 d8fffc'))
    for l in e.L:
        l[4]-=cb[0];l[5]-=cb[1];l[6]-=cb[2]
        if l[0]==1:l[20]-=cb[0];l[21]-=cb[1];l[22]-=cb[2];l[23]-=cb[0];l[24]-=cb[1];l[25]-=cb[2]
    if crudo:objetos.escala(e,crudo*(1. if s.get('pi',1.)>.8 else 1.08));return e,ram
    objetos.escala(e,Z*(1. if s.get('pi',1.)>.8 else 1.08));return pixela(e,ram,C,C,48,50,.42,.06,4,peso={'len':1.3,'mon':1.8,'pup':1.6,'blo':1.3,'ref':1.6,'bod':1.6},dz=5.,sel=.4)[0]
def ram_mon(s):return R('1c1824 3c3a4c 787c94 c8ccd8') if s.get('gafas')=='claras' else R('14101c 24222e 484858 8c8ca0')
def _r(a):return a,retrato(*a)
if __name__=='__main__':
    M=sys.argv[1:] or N
    with Pool(4) as p:D=dict(p.map(_r,[(n,m) for n in M for m in range(3)],2))
    im=np.zeros((C*3,C*len(M),4),np.uint8)
    for (n,m),a in D.items():i=M.index(n);im[m*C:m*C+C,i*C:i*C+C]=a
    if M==N:
        W=np.zeros((C*3*2,C*14,4),np.uint8);W[:C*3]=im[:,:C*14];W[C*3:]=im[:,C*14:];Image.fromarray(W).save(G+'caras.png',optimize=True);json.dump(N,open(G+'caras.json','w'));im=W
    ver(im,'/opt/q/ver.png',1 if M==N else 3)
