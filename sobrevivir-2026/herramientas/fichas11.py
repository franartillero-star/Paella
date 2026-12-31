"""Los once del Negociado: proporciones, pelo, ropa y colores, con las rampas de Quinto Sello."""
import sys,os;A=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,A+'/../../quinto-sello/tools')
from fichas import *
r=ramp
UNI=dict(cam='84985e',cam2='586c44',cam3='a89a68',pan='84985e',pan2='586c44',pan3='a89a68')
RBO=R('7a5220 a07430 c89a40 e6bc5c f6da8c fff0c0')
CAS=R('30201a 4c2e20 6c4429 8c5c38 ae7c4e cea274') # castano
BLB=R('8a8898 b2b0bc d2d0d6 eae8e8 fbfaf6') # uniforme pixelado: verde, verde oscuro y tierra
def mil(piel,pelo,**k):
    p=PIEL[piel];d=dict(piel=p,nar=p,pel=pelo,bar=pelo,cej=pelo,zap=r('3c3230',7,1.),cin=r('54583c',7,1.),heb=R('4c5038 7c8058 a8ac80'),gua=r('6e4424',7,1.),len=R('0c0a14 14121e 1c1a2a 2c2c44'),mon=R('1c1824 2c2834 484450'),camt=r('7a8450',7,1.05),cor=r('2c3428',7,1.))
    d.update({a:r(b,7,1.05) for a,b in UNI.items()})
    for a,b in k.items():d[a]=r(b,7,1.05) if isinstance(b,str) else b
    return d
CLA=r('b48452',7,1.05);MOR=r('5a3a28',7,1.05)
F=dict(
matarin=dict(an=1.08,gr=1.04,pelo='peinado',ceja=1,cara=(1.02,1.04),bota=0,ex=('corbata','galon','solapa'),ram=mil(0,r('b0b2be',7,1.1),cam='788458',cam2='788458',cam3='788458',pan='66714a',pan2='66714a',pan3='66714a',cor='3a4430',cami='d8cfa8',cej=r('7c7c88',7,1.))),
bernal=dict(an=1.46,gr=1.30,brazo=1.34,musculo=1,pelo='rapado',barba='llena',ceja=1,cara=(1.03,1.),manga='corta',ex=('cinto','camiseta'),ram=mil(3,BLB,cej=r('c4c0c8',7,1.))),
olivero=dict(an=.95,gr=.90,pelo='corto',ceja=1,cara=(.96,1.04),manga='corta',ex=('cinto','uniforme','reloj'),ram=mil(3,MOR,rel='e8502c')),
riano=dict(an=1.24,gr=1.18,panza=.75,pelo='peinado',gafas='claras',ceja=1,cara=(1.08,1.03),ex=('cinto','uniforme'),ram=mil(0,RBO,cej=r('b48838',7,1.),mo2=R('241c30 4c3c50 8c7890 ccc0d0'))),
sergio=dict(an=.88,gr=.82,pelo='corto',canas=1,gafas='claras',ceja=1,cara=(.93,1.06),ex=('jersey',),ram=mil(3,r('3a3644',7,1.05),pel2=r('c8c8d4',7,1.05),pel3=r('8c8c9a',7,1.),cam='5a6c48',cam2='5a6c48',cam3='5a6c48',cami='b4b484',mo2=R('14182c 243050 48608c 98b0d8'),cej=r('5c5866',7,1.))),
pozuelo=dict(an=1.0,gr=.98,pelo='corto',gafas='claras',ceja=1,manga='corta',ex=('cinto','uniforme'),ram=mil(3,CLA,mo2=R('30180c 6c3c1c a8683c e0a878'))),
bustos=dict(an=1.12,gr=1.08,pelo='degradado',tupe=1,ceja=1,cara=(1.06,1.),ex=('camiseta','cinto','abierta'),ram=mil(3,NEG)),
pepe=dict(an=.96,gr=.90,pelo='corto',barba='llena',ceja=1,cara=(.97,1.),manga='corta',ex=('cinto','uniforme','reloj'),ram=mil(3,NEG,rel='38b4e8')),
maria=dict(an=.86,gr=.86,mujer=1,pelo='mono',ceja=1,cara=(.96,.96),ex=('cinto','uniforme'),ram=mil(3,CAS,cej=r('5e3820',7,1.))),
isaac=dict(an=.94,gr=.92,pelo='degradado',ceja=1,cara=(.96,1.),manga='corta',ex=('cinto','camiseta','herramienta'),ram=mil(3,r('6c4028',7,1.05))),
eli=dict(an=.88,gr=.88,mujer=1,pelo='melena',ceja=1,cara=(.97,.97),ex=('collar','blusa'),ram=mil(0,RBO,cam='38acb8',cam2='38acb8',cam3='38acb8',pan='3c4668',pan2='3c4668',pan3='3c4668',zap='6c4030',iri=R('1c4c9c 3c8ce8 98d4ff'),oro=R('8c5c18 d09c30 f8dc78'),cej=r('b88c4c',7,1.))))
