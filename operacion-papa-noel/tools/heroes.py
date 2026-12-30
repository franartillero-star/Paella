"""Los cinco amigos (basados en la foto de referencia)."""
import numpy as np, sys
import chargen as cg, paint as pt
from chargen import *
ex='expression/units/caucasian/'
W='f2ece0';R='b5161f';G='14503a';DG='0f3b30'
def sleeve(end):
    def f(V,F):  # pega el borde de la manga al plano de corte
        pass
    return f
def dress_hero(c,top,sleeve_end,pants,shoe_h,strap=None,belt=True,baggy=.010,shorts=None,hem=.45):
    fore=cg.AT;y=C[:,1]
    torso=(y>hem)&(y<6.05)&(FOOT<.1)&~((ARM>.5)&(fore>sleeve_end))&~((np.abs(C[:,0])<1.0)&(y>5.86))&(LEG<.9)
    topo=lambda P:.014+.006*smooth_step(1.6,.4,P[:,1])+.004*np.sin(np.clip(cg.armt(P),0,2)*9)*(np.abs(P[:,0])>1.9)+.008*(cg.armt(P)>1.05)*(np.abs(P[:,0])>2.2)*smooth_step(sleeve_end,sleeve_end-.12,cg.armt(P))-.006*smooth_step(1.0,.5,P[:,1])
    c.shell(torso,topo,smooth=5,paint='top',noise_amp=.0045,seed=c.sp.get('seed',1));tv=c.lastV;c.lastArm_t=c.lastArm
    lo=-7.75 if shorts is None else shorts
    legs=(y<1.55)&(y>lo)&(ARM<.3)
    c.shell(legs,lambda P:.007+baggy*smooth_step(-1.5,-5.5,P[:,1])+.002*(P[:,1]>-1),smooth=3,paint='pants',noise_amp=.004,seed=5)
    k=~torso&(((ARM>.5)&(fore>1))|((y>5.3)&(ARM<.5)))
    if shorts is not None:k|=(y<shorts+.3)
    c.skin(k);c.eyes();c.shoes(h=shoe_h);c.table(tv[c.lastArm_t<.3])
    if belt:
        pass
    if strap:
        n=26;t=np.linspace(0,1,n);sd=strap.get('side',1);J=c.J
        th=np.interp(t,[0,.5,1],[sd*2.75,sd*.0+0.0,-sd*2.6]) if False else None
        a=np.linspace(0,2*np.pi,40,endpoint=False);ytop=J['armL'][1]+.02;ybot=J['hips'][1]+.05;P=[]
        # bandolera: elipse inclinada alrededor del torso
        for q in a:
            th=q;yy=(ytop+ybot)/2+(ytop-ybot)/2*np.sin(q)*sd;P.append(c.pt(np.array([th]),np.array([yy]),.004)[0])
        P=np.array(P+P[:1]);w=np.zeros((41,NB));k2=smooth_step(J['spine'][1],J['chest'][1]+.1,P[:,1]);w[:,BI['chest']]=k2;w[:,BI['spine']]=1-k2;c.strip(P,.016,.006,R_STRAP,w,'strap',atlas='B',rep=1,kind='body')
        bagp=c.pt(np.array([-sd*1.35]),np.array([ybot+.03]),.045)[0];c.ball(bagp,.085,R_BAG,{'hips':.5,'spine':.5},'strap',atlas='B',sq=(.55,.8,1.05),kind='body',amp=.05)
R_STRAP=(.665,.62,.15,.17);R_BAG=(.83,.62,.16,.17)
def H(**k): return k
def mk(sp,fn): c=Char(sp);fn(c);return c
SPEC={}
# ------------------------------------------------ 1. El Veterano: melena y barba canas, gafas carey redondas, gran sonrisa
def veterano():
    sp=dict(name='veterano',hat=True,tall=1.78,head=1.2,hands=1.18,age=.62,muscle=.8,weight=.56,height=.5,seed=1,skin='c98d68',skin_red='b0563e',redness=.6,lips='a65b4d',wrinkles=.9,
     face={'torso/torso-vshape-incr':.35,'torso/torso-scale-horiz-incr':.25,'head/head-oval':.5,'nose/nose-scale-vert-incr':.35,'nose/nose-width2-incr':.25,'cheek/*-cheek-bones-incr':.5,'chin/chin-width-decr':.15,'head/head-age-incr':.25,'mouth/mouth-scale-horiz-incr':.45,'eyes/*-eye-bag-incr':.4},
     expr={'mouth-corner-puller':.75,'mouth-retraction':.35,'mouth-part-later':.55,'mouth-upward-retraction':.18,'eye-*-slit':.35},
     beard=dict(col='85827e',col2='c9c6c0',den=.95,w=.02,mixk=1.),beardhair=('7c7873','a8a49d','d6d3cc'),brow=dict(col='5b534b',thick=1.),haircol='6e6a66',hair=('4a4744','8b8782','cfccc6'),iris='5a4027',
     shoes=dict(col='4a3020',lace='c9a26a',sole='2a2320',shaft='3e281b'),scarf=['b0141c','b0141c','155a3c'],scarf_bands=9,gloves=dict(col='23211f'),
     paint=dict(top=lambda x:pt.sweater(x,[('line',R,R),('small',G,W),('line',W,W),('star',W,R),('line',R,R),('zig',G,W),('small',R,W),('line',G,G),('star',W,R),('line',G,G),('tree',R,G),('dots',R,W)],R,1.72),pants=lambda x:pt.denim(x,'26344a',.5)))
    c=Char(sp);dress_hero(c,None,1.72,None,.13)
    c.scarf(2,.030,2,.34,1);c.longhair(.27,.018,1.7,.034,120,.92,.026,.09,seed=11,curl=.010,frizz=.002);c.tufts(cg.beardmask(C)*(1-M_LIP)*(C[:,1]<6.75),300,.017,.0058,seed=2);c.tufts(cg.beardmask(C)*(1-M_LIP)*(C[:,1]>6.72)*(np.abs(C[:,0])<.3),90,.014,.005,dirv=lambda P,N:np.c_[np.sign(P[:,0])*.8,-.8*np.ones(len(P)),0*P[:,0]],nmix=.35,seed=4)
    c.brows(1.);c.santahat(-1,y0=.100);c.glasses('round',.0245,('0d0a08',.05,0),('7a4218',.25,0.,'tort'),.0024);return c
# ------------------------------------------------ 2. El Rockero: melena castana rizada, cara redonda, cejas gruesas, media sonrisa, cuernos
def rockero():
    sp=dict(name='rockero',hat=True,tall=1.77,head=1.21,hands=1.18,age=.38,muscle=.75,weight=.68,height=.5,seed=2,skin='dba183',skin_red='c4604a',redness=.95,lips='b4605a',wrinkles=.45,
     face={'torso/torso-vshape-incr':.35,'torso/torso-scale-horiz-incr':.25,'head/head-round':.55,'head/head-fat-incr':.25,'cheek/*-cheek-volume-incr':.5,'chin/chin-width-incr':.25,'nose/nose-scale-horiz-incr':.2,'nose/nose-point-width-incr':.4,'eyebrows/eyebrows-trans-down':.2,'eyes/*-eye-scale-incr':.25,'chin/chin-height-decr':.2},
     expr={'mouth-corner-puller':.6,'eyebrows-*-inner-up':.35,'mouth-compression':.25},
     beard=dict(col='4a3426',col2='8b8178',den=.78,w=-.02,mixk=.55),beardhair=('3a281c','5b4130','9a8f84'),brow=dict(col='2d1d13',thick=1.5,strand=('24170f','3b2719','5a3d28')),haircol='4a3220',hair=('3a2415','6d472a','a8794c'),iris='54361f',
     shoes=dict(col='1a1a1c',lace='e8e4da',sole='d8d2c6',toe='e8e4da',shaft='1a1a1c',rough=.7),gloves=dict(col='1b1b1d'),scarf=['b0141c','3a3a3c','d8d2c6','3a3a3c'],scarf_bands=12,
     paint=dict(top=lambda x:pt.sweater(x,[('dots',R,W),('zig',R,W),('line',W,W),('small',R,W),('gap',R,R),('deer',R,W),('gap',R,R),('line',W,W),('dia',R,W),('line',W,W),('zig',R,W)],'a3121b',1.9),pants=lambda x:pt.denim(x,'1c1c20',.35)))
    c=Char(sp);dress_hero(c,None,1.9,None,.085)
    c.scarf(2,.027,0);c.longhair(.27,.026,2.1,.044,130,.80,.026,.10,seed=21,curl=.020,frizz=.003);c.tufts(cg.beardmask(C)*(1-M_LIP),260,.008,.0042,seed=2)
    c.brows(1.5,n=18,L=.015);c.santahat(1,y0=.100);return c
# ------------------------------------------------ 3. El Profe: gafas transparentes, barba oscura con menton cano, cara alargada, sorpresa
def profe():
    sp=dict(name='profe',hat=True,tall=1.9,head=1.18,hands=1.18,age=.42,muscle=.78,weight=.47,height=.5,seed=3,skin='d2a284',skin_red='b8604a',redness=.5,lips='a35a50',wrinkles=.75,
     face={'torso/torso-vshape-incr':.35,'torso/torso-scale-horiz-incr':.25,'head/head-rectangular':.35,'head/head-scale-vert-incr':.35,'nose/nose-scale-vert-incr':.5,'nose/nose-hump-incr':.4,'nose/nose-width2-decr':.2,'cheek/*-cheek-volume-decr':.4,'cheek/*-cheek-bones-incr':.3,'chin/chin-height-incr':.35,'chin/chin-width-decr':.1,'head/head-scale-horiz-decr':.15},
     expr={'eyebrows-left-up':.7,'eyebrows-right-inner-up':.6,'eyebrows-right-up':.3,'mouth-pursing':.35,'mouth-open':.18,'eye-*-opened-up':.35},
     beard=dict(col='2b2320',col2='a9a49d',den=1.,w=.03,mixk=.25),beardhair=('2a211c','4a3f38','b9b4ac'),brow=dict(col='241a15',thick=1.35,strand=('1e1511','32251d','4a372b')),haircol='2f221a',hair=('21170f','412d1f','7a5a3e'),iris='6b7350',
     shoes=dict(col='5a3b22',lace='2a1c12',sole='2a2320',shaft='54371f'),gloves=dict(col='3a2c22'),scarf=['a5121b'],
     paint=dict(top=lambda x:pt.sweater(x,[('zig','2a3640',W),('line',R,R),('dia',G,W),('line',R,R),('small','2a3640','c9c2b2'),('dots',R,W),('flake','2a3640',W),('dots',R,W),('tree','c9c2b2',G),('line',R,R)],'2a3640',1.95),pants=lambda x:pt.cargo(x,'5b4c38')))
    c=Char(sp);dress_hero(c,None,1.95,None,.13)
    c.scarf(3,.031,1,.30,-1);c.longhair(.185,.014,2.0,.026,100,1.0,.023,.09,seed=31,curl=.008)
    m=cg.beardmask(C,.02)*(1-M_LIP);c.tufts(m*(C[:,1]<6.78),360,.016,.0055,seed=2);c.tufts(m*(C[:,1]>6.70)*(np.abs(C[:,0])<.32),120,.014,.005,dirv=lambda P,N:np.c_[np.sign(P[:,0])*.8,-.8*np.ones(len(P)),0*P[:,0]],nmix=.35,seed=4)
    c.brows(1.35,n=18);c.santahat(-1,y0=.100);c.glasses('square',.0255,frame=('8f9598',.10,0.),thick=.0017,clear=True);return c
# ------------------------------------------------ 4. El Tanque: rubio oscuro liso, sin barba, gafas negras cuadradas, serio, corpulento
def tanque():
    sp=dict(name='tanque',hat=True,tall=1.86,head=1.18,hands=1.18,age=.33,muscle=.9,weight=.82,height=.5,seed=4,skin='e3b196',skin_red='cc7059',redness=.75,lips='bd6f63',wrinkles=.1,
     face={'torso/torso-vshape-incr':.35,'torso/torso-scale-horiz-incr':.25,'head/head-square':.75,'head/head-fat-incr':.35,'cheek/*-cheek-volume-incr':.55,'chin/chin-width-incr':.75,'neck/neck-scale-horiz-incr':.8,'nose/nose-scale-vert-incr':.15,'nose/nose-volume-incr':.45,'nose/nose-scale-horiz-incr':.25,'chin/chin-height-incr':.25,'mouth/mouth-scale-horiz-decr':.15,'chin/chin-prominent-incr':.2},
     expr={'mouth-depression':.25,'mouth-compression':.2,'eyebrows-*-down':.55},
     beard=dict(col='b58d6c',den=.34,w=-.02),brow=dict(col='7d5a38',thick=1.5,strand=('5f4226','8a653e','b08a5a')),haircol='7a5a34',hair=('5c3f20','946a38','cda262'),iris='55707f',
     shoes=dict(col='24272b',lace='b5161f',sole='e4ded2',stripe='b5161f',rough=.6),scarf=['b8141d'],
     paint=dict(top=lambda x:pt.sweater(x,[('zig',DG,W),('dots',DG,W),('flake',DG,W),('dots',DG,W),('zig',DG,W),('line',W,W),('gap',DG,DG),('star',DG,W),('gap',DG,DG),('dots',DG,W),('small',DG,W)],DG,1.38),pants=lambda x:pt.cargo(x,'1d2024'),strap=pt.leather('2e1f16')))
    c=Char(sp);dress_hero(c,None,1.38,None,.075,strap=dict(side=1))
    c.scarf(2,.031,2,.40,1);c.longhair(.285,.006,1.4,.024,110,.88,.026,.09,seed=41,curl=.004,frizz=.002)
    c.brows(1.05);c.santahat(-1,y0=.100);c.glasses('square',.0262,('08090b',.05,0),('1c1d20',.35,0.),.0036);return c
# ------------------------------------------------ 5. El Rubio: melena rubia ondulada, gafas redondas finas, barba corta rubia-cana, sonrisa ladeada
def rubio():
    sp=dict(name='rubio',hat=True,tall=1.85,head=1.19,hands=1.18,age=.45,muscle=.88,weight=.5,height=.5,seed=5,skin='d8a07e',skin_red='c0644a',redness=.8,lips='b0665a',wrinkles=.8,
     face={'torso/torso-vshape-incr':.35,'torso/torso-scale-horiz-incr':.25,'head/head-oval':.3,'head/head-scale-vert-incr':.3,'nose/nose-scale-vert-incr':.45,'nose/nose-point-width-incr':.3,'cheek/*-cheek-bones-incr':.45,'chin/chin-height-incr':.3,'chin/chin-width-incr':.15,'chin/chin-prominent-incr':.3,'mouth/mouth-scale-horiz-incr':.3},
     expr={'mouth-corner-puller':.5,'mouth-retraction':.15,'mouth-part-later':.35,'mouth-upward-retraction':.15,'eyebrows-*-down':.2},teeth='e2d9c4',
     beard=dict(col='b08a5e',col2='c9b48e',den=.9,w=-.01,mixk=.5),beardhair=('94703f','b8945e','d6c29c'),brow=dict(col='8a6638',thick=1.,strand=('70502c','a07a48','c8a26a')),haircol='9a7440',hair=('80592a','c08f4c','ecc888'),iris='5f8296',
     shoes=dict(col='6b4a2a',lace='e4d8c0',sole='e4ded2',shaft='5f4125'),gloves=dict(col='4a2f1c'),
     paint=dict(top=lambda x:pt.sweater(x,[('dots',R,W),('small',R,W),('line',G,G),('flake',G,W),('line',G,G),('zig',R,W),('gap',R,R),('deer',R,W),('gap',R,R),('zig',G,W),('dots',R,W)],'a3121b',1.55),pants=lambda x:pt.denim(x,'3b5678',.7),strap=pt.leather('17181b',.6)))
    c=Char(sp);dress_hero(c,None,1.55,None,.12,strap=dict(side=-1))
    c.longhair(.30,.022,2.0,.036,120,.90,.026,.09,seed=51,curl=.012,frizz=.002);m=cg.beardmask(C)*(1-M_LIP);c.tufts(m,300,.011,.0048,seed=2)
    c.brows(1.);c.santahat(1,y0=.100);c.glasses('round',.0262,('0a0a0c',.05,0),('17130f',.3,.4),.0017,wide=1.05);return c
HEROES=dict(veterano=veterano,rockero=rockero,profe=profe,tanque=tanque,rubio=rubio)
if __name__=='__main__':
    import os,time
    out=sys.argv[1];S=int(sys.argv[2]);os.makedirs(out,exist_ok=True)
    for n in(sys.argv[3:] or HEROES): t=time.time();st=HEROES[n]().finish(f'{out}/{n}.glb',S);print(n,st,sum(st.values()),round(time.time()-t,1),flush=True)
