"""Tiempos de cada escena y donde esta cada uno. Todo cuelga de las frases: si cambia una toma, se recoloca solo."""
import json,os
PI_=3.14159265
DAT=os.environ.get('SOB','/tmp/claude-0/s/191856514490/scratchpad/sob/');J=json.load(open(DAT+'tiempos.json'));FR=J['frases'];RIS=J['risas'];FPS=24;DUR=160.
A0={k:a for k,q,a,d,f in FR};Z0={k:a+d for k,q,a,d,f in FR};T=lambda k,d=0.:A0[k]+d;E=lambda k,d=0.:Z0[k]+d
QUI=['matarin','bernal','olivero','riano','sergio','pozuelo','bustos','pepe','maria','isaac','eli'];TODOS=' '.join(QUI)
fr_=lambda t:round(t*FPS)/FPS
MN=J['feliz'];S_PAS=2.9;S_OFI=5.55;S2=fr_(E('b3',.92));S3=fr_(E('r5',.62));R0=fr_(E('p1',.22));RS=R0+1.15;RP=RS+2.35;RJ=RP+.95 # salida, llega Pepe, llega Jose
S4=fr_(E('m5',.72));S4B=fr_(E('r7',.22));S5=fr_(E('i1',.80));DA=fr_(E('r8',.05));S6=fr_(DA+2.25);GR=fr_(MN-.55);VU=fr_(MN+3.25)
# marcas: x, z, hacia donde mira, 1 de pie
OFI=dict(matarin=(0,-12,0,1),bernal=(-52,-28,.42,0),riano=(33,-28,-.22,0),sergio=(62,-22,-.62,0),maria=(-62,20,.95,0),eli=(64,24,-.95,0),pozuelo=(-14,-50,.15,1),bustos=(1,-51,0,1),olivero=(20,-46,-.7,1),pepe=(-31,-49,.35,1),isaac=(-64,-38,.6,1))
PAS=dict(olivero=(-10.5,-206,.62,1),pepe=(10.5,-206,-.62,1),bernal=(19.5,4,-.9,1),matarin=(-19.5,8,.9,1),isaac=(-19.5,24,1.1,1),eli=(19.5,22,-1.1,1),pozuelo=(19.5,-14,-1.0,1),maria=(-19.5,-9,1.0,1),sergio=(-19.5,-26,1.0,1),riano=(19.5,-31,-1.0,1),bustos=(-19.5,-44,1.0,1))
META=dict(olivero=(-10.6,33,.46,1),pepe=(10.6,34,-.46,1),bernal=(7.6,12,-.1,1),matarin=(-6.8,12,.1,1),isaac=(-20,14,.5,1),eli=(21,14,-.5,1),pozuelo=(0,-4,0,1),maria=(-13.5,-3,.2,1),sergio=(-7,-20,.1,1),riano=(13.8,-4,-.2,1),bustos=(7,-20,-.1,1))
MET2={**META,'bernal':(10.4,30,-.34,1),'matarin':(-9.4,30,.44,1),'olivero':(-20.5,14,.6,1),'pepe':(21,14,-.6,1),'isaac':(-8.5,8,.3,1),'eli':(7.5,8,-.3,1),'pozuelo':(-1,-6,0,1),'maria':(-15,-5,.3,1)}
FIE=dict(bustos=(-37.5,-14.5,.32,1),pozuelo=(-25,-15,.2,1),eli=(-12.6,-15.4,.1,1),matarin=(0,-15.6,0,1),bernal=(14.2,-15.6,-.1,1),olivero=(28,-15,-.2,1),pepe=(40,-14.5,-.34,1),isaac=(-50,-5,.95,1),maria=(-53,8,1.30,1),riano=(51.5,-5,-.95,1),sergio=(53.5,8,-1.30,1))
_f=[('isaac',-46),('olivero',-28.5),('bernal',-10.2),('pepe',9.6),('riano',28.5),('pozuelo',46)];_d=[('bustos',-37),('eli',-18.6),('matarin',0),('maria',18.6),('sergio',37)]
GRU={**{q:(x,19.5+abs(x)*.03,-x*.007,1) for q,x in _f},**{q:(x,34+abs(x)*.06,-x*.008,1) for q,x in _d}}
P_=lambda d,q:d[q]
SEG={q:[(0,S3,OFI[q])] for q in QUI} # (desde, hasta, marca) o (desde, hasta, marca0, marca1)
def pon(q,*s):SEG[q].append(s)
for q in QUI:pon(q,S3,T('p2',-.12),PAS[q]);pon(q,T('p2',-.12),T('b4',-.08),META[q]);pon(q,T('b4',-.08),S4,MET2[q]);pon(q,S4,S5,OFI[q]);pon(q,S5,S6,OFI[q]);pon(q,S6,GR,FIE[q]);pon(q,GR,DUR+1,GRU[q])
# escena 2: Sergio al lado de Antonio, llega el jefe
pon('sergio',S2,S3,(49.5,-30,-.55,1));pon('matarin',S2,T('m4',-.75),(-6,2,.9,1));pon('matarin',T('m4',-.75),T('m4',.15),(2,-20,1.1,1),(15.5,-31,.75,1));pon('matarin',T('m4',.15),S3,(15.5,-31,.75,1))
# escena 3: la carrera
pon('olivero',R0,RS,(-5.8,-200,0,1));pon('pepe',R0,RS,(5.8,-200,0,1));pon('olivero',RS,RP-.55,(-5.8,-200,0,1),(-5.8,-84,0,1));pon('pepe',RS,RP-.55,(5.8,-200,0,1),(5.8,-30,0,1))
pon('pepe',RP-.55,RP+.20,(5.8,-30,0,1),(7.,37,0,1));pon('pepe',RP+.20,T('p2',-.12),(10.4,37,-.46,1));pon('olivero',RP-.55,RJ,(-5.8,-84,0,1),(-7.,33,.0,1));pon('olivero',RJ,T('p2',-.12),(-7.,33,.35,1))
# escena 4: la pausa
pon('pozuelo',S4,S4B,(1,-23,.50,1));pon('eli',S4,S4B,(16.5,-25,-.25,1));pon('matarin',S4,S4B,(-60,60,2.2,1));pon('riano',E('r7',-1.0),S4B,(33,-28,-.22,0),(33,-29,-.3,1));pon('bustos',S4,S4B,(-9,-47,.7,1));pon('isaac',S4,S4B,(-20,-46,.7,1))
W0,W1=S4B,T('m6',.12);G4=dict(pozuelo=(-14.5,0,.10),eli=(-3.6,3.5,.0),riano=(16.4,-1,-.12),bustos=(-19.2,-10,.2),isaac=(19.4,-12,-.24))
for q,(x,z,w) in G4.items():pon(q,W0,W1,(x,-84+z,w,1),(x,-59+z,w,1));pon(q,W1,T('m6',.75),(x,-59+z,w,1));pon(q,T('m6',.75),S5,(x*(1.04 if abs(x)<18 else .94),-59+z*(1. if abs(x)<18 else 1.25),(PI_*.97 if x<10 else -PI_*.97)-x*.012,1))
pon('matarin',S4B,S5,(9.8,-94,-.08,1));[pon(q,S4B,S5,(0,-400-20*i,0,1)) for i,q in enumerate(('bernal','olivero','sergio','pepe','maria'))]
# escena 5: el caos
pon('isaac',T('x1',-.1),S6,(0,16,0,1));pon('olivero',S5,DA,(-19,4,.95,1));pon('pozuelo',T('x1',-.3),S6,(17,0,-.75,1));pon('eli',T('x1',-.3),S6,(20,14,-1.1,1));pon('bustos',T('x1',-.3),S6,(-11,-1,.45,1));pon('matarin',S5,S6,(6,-27,0,1));pon('sergio',S5,S6,(49.5,-30,-.55,1));pon('riano',S5,T('r8',-.35),(33,-28,-.22,0));pon('riano',T('r8',-.35),T('r8',.1),(33,-28,-.22,0),(33,-29,-.22,1));pon('riano',T('r8',.1),S6,(33,-29,-.22,1))
pon('pepe',S5,S5+1.7,(-40,-40,1.45,1),(-4,-37,1.5,1));pon('pepe',DA+.05,DA+1.25,(-80,40,1.45,1),(82,34,1.52,1));pon('olivero',DA,DA+.62,(-60,22,1.2,1));pon('olivero',DA+.62,DA+2.02,(-78,42,1.45,1),(82,36,1.52,1));pon('olivero',DA+2.02,S6,(82,36,1.52,1));pon('pepe',DA+1.25,S6,(82,34,1.52,1))
def set_t(t):return 'cal' if t<S_PAS else 'pas' if t<S_OFI or S3<=t<S4 or S4B<=t<S5 else 'ofi' if t<S6 else 'fie'
CORT=sorted({0,S2,S3,R0,RS,RP-.55,T('p2',-.12),T('b4',-.08),S4,S4B,S5,T('x1',-.3),DA,S6,GR,VU,DUR+1})
