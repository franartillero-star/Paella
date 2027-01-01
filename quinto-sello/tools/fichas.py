"""Fichas de cada personaje: proporciones, pelo, ropa y colores."""
from figuras import *
r=ramp
def ram(piel,pelo,cam,pan,zap,**k):
    p=PIEL[piel];d=dict(piel=p,nar=p,pel=pelo,bar=pelo,cej=pelo,cam=r(cam,7,1.1),pan=r(pan,7,1.1),zap=r(zap,7,1.),sue=r('3a3034',7,.8),ojo=R('1c1424 1c1424 2c2034'),bri=R('ffffff ffffff'),len=R('0c0a14 14121e 1c1a2a 2c2c44 5c6484 a8b8d0'),mon=R('1c1824 2c2834 484450'),boc=R('6c2830 8c3c3c a8504c'),cin=r('6e4424',7,1.),heb=R('b88420 f0c040 fff0a0'),fal=r(pan,7,1.1),gua=r('6e4424',7,1.));d['ojo']=R('1c1424 241a30')
    for a,b in k.items():d[a]=r(b,7,1.05) if isinstance(b,str) else b
    return d
F=dict(
fran=dict(an=1.08,gr=1.05,pelo='largo',barba='corta',gafas='redondas',bota=2.6,ex=('cinta','cinto','guantes','chaleco'),manga='corta',ram=ram(3,GRI,'d83c38','4a5f92','5c3a22',cta='e84038',cha='5c3826')),
jose=dict(an=1.42,gr=1.3,es=1.,panza=.5,cz=1.,cara=(1.1,1.05),pelo='liso',gafas='cuadradas',bota=3.0,ex=('bandolera','cinto','hombrera'),manga='corta',ram=ram(3,ramp('c0904c',7,1.05),'2f9464','474656','4a3830')),
joserra=dict(an=.94,gr=.92,pelo='rizos',barba='perilla',ceja=1,bota=2.2,ex=('panuelo','cinto'),ram=ram(3,CAS,'3f84d8','8a7048','7a4c26',pau='f4c030')),
nacho=dict(an=1.1,gr=1.08,pelo='corto',barba='llena',gafas='claras',ceja=1,bota=3.0,ex=('chaleco','cinto','hombrera'),ram=ram(3,OSC,'eaa828','56685c','4a3428',cha='7a4e2a',bar=CAN)),
joaquin=dict(an=.92,gr=.88,pelo='ondas',barba='corta',gafas='redondas',bota=0,ex=('banda','capucha'),ram=ram(3,ramp('e8bc5c',7,1.05),'f47c28','2f8ca0','f0f0f4',cta='f8f8fc',bar=ramp('d8c090',7,1.))),
mohamed=dict(an=.98,gr=.95,pelo='peinado',barba='perilla',ceja=1,ex=('abrigo',),bota=3.,ram=ram(1,NEG,'20303c','282c3c','1c1a24',abr='34406c',cor='40d0b8')),
karim=dict(an=.80,gr=.82,pi=.72,to=.78,cz=.98,pelo='corto',ceja=1,manga='corta',ram=ram(1,NEG,'64a8d8','4a5c90','e04c44')),
nina=dict(an=.76,gr=.78,pi=.68,to=.74,cz=.98,mujer=0,falda=.9,pelo='coleta',manga='corta',ram=ram(1,NEG,'f0c850','e06890','e8e8f0')),
anselmo=dict(an=.94,gr=.95,pelo='cano',barba='bigote',gafas='claras',ceja=1,ex=('chaleco','pajarita'),ram=ram(0,BLN,'efe8dc','5c5458','3c2828',cha='6a5444',cor='b8304c',bar=BLN)),
abuela=dict(an=1.02,gr=1.08,pi=.86,to=.9,mujer=1,falda=1.05,pelo='mono',gafas='claras',ex=(),ram=ram(0,BLN,'9450b4','74489c','4a3838')),
yamina=dict(an=.96,gr=1.02,mujer=1,falda=1.12,pelo='panuelo',ceja=1,ex=('delantal',),ram=ram(1,NEG,'2ca8a0','248078','8a5430',pau='e8708c',**{'del':'f0e4d0'})),
abdel=dict(an=1.2,gr=1.18,panza=.6,pelo='corto',barba='llena',ceja=1,ex=('delantal',),ram=ram(1,NEG,'ece6d8','66748a','604028',**{'del':'3c78b0'})),
raquel=dict(an=.9,gr=.9,mujer=1,pelo='melena',ceja=1,ram=ram(3,CAS,'e04c74','40507c','3c2c3c')),
vijay=dict(an=1.02,gr=1.,pelo='peinado',barba='bigote',ceja=1,ram=ram(2,NEG,'9858cc','74684c','4c3020')),
samuel=dict(an=.96,gr=.95,pelo='corto',barba='corta',gafas='claras',ex=('gorra',),ram=ram(0,OSC,'5478b0','3c3c50','302a34',gor='2c4474',vis='1c2c4c')),
pescador=dict(an=1.12,gr=1.1,pelo='corto',barba='larga',ceja=1,bota=4.,ex=('gorro',),ram=ram(0,GRI,'f0c838','3c6c80','409858',gor='2c5c88',vis='4080b0')),
legion=dict(an=1.24,gr=1.16,pelo='degradado',ceja=1,bota=4.2,ex=('gorra','cinto'),ram=ram(0,OSC,'5c8c68','4c7858','241c1c',gor='4c7858',vis='c03838')),
chaval=dict(an=.94,gr=.9,pelo='degradado',ceja=1,ex=('cadena',),ram=ram(1,NEG,'2c2c3c','9898ac','f4f4f8',cor='f8c840')),
chavala=dict(an=.86,gr=.86,mujer=1,pelo='coleta',ceja=1,ram=ram(0,CAS,'f090b8','4c5c94','f4f4f8')),
senor=dict(an=1.16,gr=1.15,panza=1.,pelo='calvo',barba='bigote',ceja=1,ex=('tirantes',),ram=ram(0,GRI,'dce4ec','745840','4a3428',tir='b83c3c')),
taxista=dict(an=1.12,gr=1.08,panza=.6,pelo='calvo',gafas='cuadradas',ex=('corbata',),ram=ram(0,OSC,'eceef0','404068','3c2c2c',cor='38589c')),
enfermera=dict(an=.92,gr=.9,mujer=1,pelo='melena',ceja=1,ram=ram(3,RUB,'8cd4cc','84c8c0','f4f4f8')),
torero=dict(an=.98,gr=.94,pelo='peinado',ceja=1,ex=('chaleco','corbata'),ram=ram(0,NEG,'f0ece4','c83c60','1c1420',cha='d8a028',cor='c02838')),
aguador=dict(an=1.02,gr=1.,pelo='corto',barba='llena',ex=('fez','chaleco'),ram=ram(1,NEG,'ece4d0','b03838','8a5430',cha='b84038',gor='c03030',vis='f0c040')),
panadera=dict(an=1.06,gr=1.08,mujer=1,falda=1.1,pelo='mono',ceja=1,ex=('delantal',),ram=ram(0,CAS,'d88850','a85c40','4a3428',**{'del':'f8f4ec'})),
colono=dict(an=1.05,gr=1.02,pelo='corto',barba='bigote',ex=('sombrero','chaleco'),ram=ram(0,OSC,'d8ccb0','6c5438','4a3020',cha='5c6c48',gor='c8a058',vis='7c3828')),
sereno=dict(an=1.05,gr=1.02,pelo='corto',barba='bigote',ex=('gorra','abrigo'),ram=ram(0,GRI,'34384c','2c2c40','201c24',abr='3c4870',gor='2c3454',vis='101420')),
paco=dict(an=1.02,gr=1.04,panza=.3,pelo='calvo',barba='bigote',ceja=1,ex=('delantal','pajarita'),ram=ram(0,OSC,'f4f0e8','2c2c38','1c1a24',cor='a82c3c',**{'del':'44586c'})),
encarni=dict(an=1.12,gr=1.14,mujer=1,falda=1.08,pelo='mono',ceja=1,ex=('delantal',),ram=ram(3,CAS,'f0a030','a84c28','6c4030',**{'del':'f8f0e0'})),
mimuna=dict(an=1.,gr=1.05,mujer=1,falda=1.12,pelo='panuelo',gafas='claras',ex=(),ram=ram(1,NEG,'6c9c50','48703c','6c4828',pau='f0e0b0')),
hamed=dict(an=1.06,gr=1.04,pelo='corto',barba='llena',ceja=1,ex=('fez','chaleco'),ram=ram(1,GRI,'f0e8d4','2c6c70','7c5030',cha='2c7c78',gor='b03038',vis='e8c050',bar=GRI)),
pepe=dict(an=.96,gr=.94,pelo='peinado',barba='bigote',ceja=1,manga='corta',ex=('pajarita',),ram=ram(0,NEG,'f8f8fc','383c4c','f0f0f4',cor='3060a0')),
toni=dict(an=.98,gr=.98,mujer=1,pelo='rizos',gafas='redondas',ex=('cadena',),ram=ram(3,ramp('c04878',7,1.05),'3c3060','28283c','e8e8f0',cor='f0c850')),
marga=dict(an=.94,gr=.92,mujer=1,falda=1.,pelo='mono',gafas='redondas',ex=('panuelo',),ram=ram(0,GRI,'5c7ca8','44506c','3c2c34',pau='d8a040')),
salomon=dict(an=1.08,gr=1.06,panza=.5,pelo='cano',barba='corta',gafas='claras',ceja=1,ex=('tirantes',),ram=ram(0,BLN,'dce0ec','5c3c4c','2c2028',tir='944860',bar=BLN)),
pura=dict(an=1.1,gr=1.12,mujer=1,falda=1.1,pelo='mono',gafas='cuadradas',ceja=1,ex=('chaleco',),ram=ram(0,ramp('8c3c30',7,1.),'e8d8e8','6c4870','3c2430',cha='58406c')),
loli=dict(an=.98,gr=1.,mujer=1,pelo='coleta',manga='corta',ceja=1,ex=('delantal',),ram=ram(3,RUB,'38a0c0','f0f0e8','e06848',**{'del':'f0c848'})),
piston=dict(an=1.3,gr=1.24,panza=.4,es=1.06,pelo='corto',barba='larga',ceja=1,bota=3.6,manga='corta',ex=('panuelo','cinto'),ram=ram(0,OSC,'3c5c8c','34507c','241c20',pau='d04030')),
nora=dict(an=.74,gr=.76,pi=.66,to=.72,cz=.98,falda=.9,pelo='rizos',manga='corta',ram=ram(1,NEG,'e05870','4c6ca8','f0f0f4')),
dani=dict(an=.76,gr=.8,pi=.66,to=.72,cz=.98,pelo='corto',gafas='claras',manga='corta',ram=ram(0,CAS,'60b060','48506c','e0a030')),
yas=dict(an=.72,gr=.74,pi=.64,to=.72,cz=.98,falda=.9,pelo='coleta',manga='corta',ram=ram(1,NEG,'f0b0d0','805098','f4f4f8')),
ruben=dict(an=.78,gr=.84,pi=.66,to=.74,cz=.98,pelo='rizos',manga='corta',ram=ram(3,RUB,'f0d040','3c60a0','d04040')),
sombra=dict(an=.98,gr=.95,pelo='largo',ex=(),ram={**ram(1,r('4a3a88'),'443080','382870','241c4c'),'piel':r('5c4aa0',7,1.),'nar':r('5c4aa0',7,1.),'ojo':R('8cfff0 d8fffc'),'boc':r('2c2058',3,1.)}))
for _h in('fran','jose','joserra','nacho','joaquin'):F[_h]['cab']=.60 # la cabeza de los cinco, mas grande: se les reconoce de lejos
