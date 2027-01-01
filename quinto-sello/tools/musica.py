"""Banda sonora original de Las Cronicas del Quinto Sello. uso: musica.py [temas...]
Las melodias se escriben en grados de la escala: 5 = quinto grado, 5' = octava arriba, 5, = octava abajo, #7 y b2 = alterados, r = silencio; ':' duracion en negras; '|' separa compases.
EL TEMA DE LOS CINCO (1 5 4 3 5 | 4 2 7,) aparece disfrazado en casi todos los temas; el de Mohamed es el mismo motivo al reves."""
import sys,os,re,numpy as np;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from orquesta import *;from orquesta import _env
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../game/audio')
MO=dict(may=[0,2,4,5,7,9,11],men=[0,2,3,5,7,8,10],dor=[0,2,3,5,7,9,10],fri=[0,1,4,5,7,8,10],mix=[0,2,4,5,7,9,10],lid=[0,2,4,6,7,9,11],arm=[0,2,3,5,7,8,11],hij=[0,1,3,5,7,8,10])
Q={'':[0,4,7],'m':[0,3,7],'m7':[0,3,7,10],'7':[0,4,7,10],'M7':[0,4,7,11],'5':[0,7,12],'s':[0,5,7],'d':[0,3,6,9],'6':[0,4,7,9],'m9':[0,3,7,10,14],'+':[0,4,8]}
def ac(t):m=re.match(r'(-?\d+)(.*)',t);return int(m[1]),Q[m[2].strip('_')] # "10_7": raiz 10, septima
K,SN,HH,OH,RD,CR,CL,TB,SH,CGH,CGL,CGM,RIM,TA,BO,TI,TT=36,38,42,46,51,49,39,54,70,63,64,62,37,41,45,81,47
DR=dict(
marcha={K:'X.......X.......',SN:'X..xX.x.X..xX.xx'},heroe={K:'X.....x.X.x.....',SN:'....X.......X..x',HH:'x.x.x.x.x.x.x.x.'},galope={K:'X.xxX.xxX.xxX.xx',SN:'....X.......X...',HH:'x.x.x.x.x.x.x.x.'},
rumba={K:'X.....x.X.....x.',CL:'x..xx..xx..xx.x.',CGH:'..x...x...x...xx',CGL:'X..x..x.X..x..x.'},tangos={CL:'..x.x.x...x.x.xx',K:'X.......X...x...',CGL:'....X..x....X...'},moro={K:'X.....x.X...x...',CGH:'..x.x.xx..x.x.xx',CGL:'X..x..x.X..x..x.',TB:'x.x.x.x.x.x.x.x.'},
paseo={K:'X.....x.X.......',RIM:'....x.......x...',SH:'x.xxx.xxx.xxx.xx'},bossa={K:'X..xX..xX..xX..x',RIM:'x..x..x...x..x..',SH:'xxxxxxxxxxxxxxxx'},bao={K:'X..x..x.X..x..x.',TB:'x.xxx.xxx.xxx.xx',SN:'....x..x....x.x.'},funk={K:'X..x......x..x..',SN:'....X..x.x..X..x',HH:'xxx.xxx.xxx.xxxx'},
misterio={TI:'x...............',CGL:'X.....x.........',SH:'......x.......x.'},pasos={RIM:'x.....x...x.....',CGL:'X.......x.......'},barco={K:'X...........x...',CGL:'........X.......',TB:'....x.......x...'},militar={SN:'X.xxX.x.X.xxXxxx',K:'X...X...X...X...'},tictac={RIM:'X...x...X...x...',HH:'..x...x...x...x.'},
jefe={K:'X.xx..x.X.xx..x.',SN:'....X..x....X.xx',RD:'X.x.X.x.X.x.X.x.'},rapido={K:'X.x.X.x.X.x.X.x.',SN:'..X...X...X...X.',HH:'xxxxxxxxxxxxxxxx'},final={K:'X..X..X.X..X..X.',SN:'....X.......X.xx',RD:'X.x.X.x.X.x.X.x.',TA:'x.....x.........'},half={K:'X.....x...x.....',SN:'........X.......',HH:'x.x.x.x.x.x.x.x.'},
vals={K:'X...........',SN:'....x...x...',TB:'....x...x...'},seis={K:'X.....x.....',CGH:'..x.x...x.x.',CGL:'X..x..X..x..'},seisj={K:'X..x..X..x..',SN:'......X....x',RD:'X.x.x.X.x.x.'},nada={})
PEL={16:{TA:'X..x..X...x.X...',BO:'..x..x....x....x',SN:'......x.......xx',TT:'....x.......x...'},12:{TA:'X..x..X..x..',BO:'..x.....x.x.',SN:'.....x....xx'},20:{TA:'X..x..X...x.X...X...',BO:'..x..x....x....x..x.',SN:'......x.......xx..xx'}}
BA=dict(ocho='0:.5 0:.5 0:.5 0:.5 0:.5 0:.5 0:.5 0:.5',oct='0:.5 12:.5 0:.5 12:.5 0:.5 12:.5 0:.5 12:.5',marcha='0:1 7:1 0:1 7:1',rumba='0:1.5 7:.5 12:1 7:1',larga='0:3.9',paso='0:1 7:1 12:1 7:1',tumba='r:1.5 7:1 12:1 0:.5',gal='0:.5 0:.25 0:.25 0:.5 0:.25 0:.25 0:.5 0:.25 0:.25 7:.5 5:.25 7:.25',funk='0:.5 r:.25 0:.25 12:.25 r:.25 10:.5 0:.25 r:.5 7:.25 10:.25 12:.25 0:.5',moro='0:.75 0:.75 7:.5 0:.75 0:.25 7:.5 12:.5',bossa='0:1.5 7:.5 7:1.5 0:.5',jefe='0:.25 0:.25 12:.25 0:.25 0:.25 10:.25 0:.25 12:.25 0:.25 0:.25 7:.25 0:.25 12:.25 0:.25 10:.25 7:.25',
vals='0:1 7:1 7:1',vlarga='0:2.9',seis='0:1 7:.5 12:1 7:.5',cinco='0:1.5 7:1 12:1.5 7:1',baj='0:1 10:1 8:1 7:1')
CO=dict(pad='X',rasg='x..xx.x.x..xx.x.',off='..x...x...x...x.',arp='a',arp8='b',tres='x..x..x...x..x..',neg='x...x...x...x...',vals='....x...x...',seis='x..x.xx..x.x',trem='t')
def mel(t,mo,bpb):
    o=[];q=0
    for i,c in enumerate(t.split('|')):
        z=0
        for x in c.split():
            n,_,d=x.partition(':');d=float(d or 1)
            if n!='r':
                a=n.count('#')-(1 if n[0]=='b' else 0);g=int(re.search(r'\d',n)[0])-1;o.append((q+z,d,MO[mo][g%7]+12*(g//7)+12*n.count("'")-12*n.count(',')+a))
            z+=d
        assert abs(z-bpb)<1e-6 or i==0 and z==0,(c,z);q+=bpb
    return o,q
class T: # apunta las notas de cada parte; el reparto a la orquesta se hace en mezcla()
    def __init__(s,bpm,ton,modo,bpb=4,sw=0.,**k):s.bpm=bpm;s.ton=ton;s.mo=modo;s.bpb=bpb;s.sw=sw;s.b=0;s.P={};s.R=np.random.default_rng(int(bpm*7+ton));s.d=dict(comp=(24,'rasg',55,64),bajo=(32,'rumba'),bat='paseo',col=(48,46));s.d.update(k);s.AC=[];s.vol={};s.SEC=[];s.LE=[]
    def n(s,tr,t,d,n,v):
        if s.sw and abs(t%1-.5)<.01:t+=s.sw
        s.P.setdefault(tr,[]).append([t,d,n,v])
    def S(s,acs,voz=None,m=None,oc=0,v=100,voz2=None,ter=0,corte=0,**k): # una seccion
        d={**s.d,**k};A=acs.split();b0=s.b*s.bpb;s.SEC.append(dict(b=s.b,n=len(A),d=d,voz=voz,voz2=voz2,corte=corte,v=v))
        for i,a in enumerate(A):s.AC.append(ac(a))
        if m:
            M,_=mel(m,s.mo,s.bpb);esc=[x+12*o for o in range(-3,5) for x in MO[s.mo]]
            for t,du,n in M:
                nn=60+s.ton+n+12*oc;s.LE.append((b0+t,du,nn));s.n(('i',voz,'m'),b0+t,du,nn,v)
                if voz2 is not None:
                    w=esc[min(range(len(esc)),key=lambda i:abs(esc[i]-n))+ter] if ter else n;s.n(('i',voz2,'m2'),b0+t,du,60+s.ton+w+12*oc,v-16)
        s.b+=len(A);return s
    def C(s,voz,m,b,oc=0,v=78):
        for t,du,n in mel(m,s.mo,s.bpb)[0]:s.n(('i',voz,'k'),b*s.bpb+t,du,60+s.ton+n+12*oc,v)
        return s
# ------------------------------------------------------------------ el reparto
# cada voz: [(banco, programa, octava, peso, expresion)]
X=17
LEAD={73:[(X,73,0,1,1)],72:[(X,72,0,1,1)],68:[(X,68,0,1,1)],71:[(X,71,0,1,1)],70:[(X,70,0,1,1)],69:[(X,69,0,1,1)],40:[(X,40,0,1,1),(21,49,0,.4,1)],48:[(21,48,0,1,1),(26,48,0,.7,1),(31,48,-12,.5,1)],49:[(21,49,0,1,1),(31,49,-12,.5,1)],
56:[(X,56,0,1,1),(X,61,0,.45,1),(X,60,-12,.4,1)],57:[(X,57,0,1,1),(X,60,0,.45,1)],58:[(X,58,0,1,1),(X,57,0,.5,1)],60:[(X,60,0,1,1),(X,60,0,.6,1),(X,57,-12,.3,1)],61:[(18,61,0,1,1),(X,60,0,.5,1)],52:[(X,52,0,1,1),(X,53,0,.5,1),(21,49,0,.35,1)],
24:[(0,24,0,1,0),(0,25,0,.28,0)],25:[(0,25,0,1,0),(0,24,0,.5,0)],22:[(X,22,0,1,1)],21:[(18,21,0,1,1),(X,23,0,.45,1)],66:[(X,66,0,1,1)],111:[(X,111,0,1,1),(X,68,0,.35,1)],110:[(X,110,0,1,1)],109:[(0,109,0,1,0)],75:[(X,75,0,1,1)],77:[(X,77,0,1,1)],78:[(X,78,0,1,1)],79:[(X,79,0,1,1)],74:[(X,74,0,1,1)],
11:[(0,11,0,1,0)],12:[(0,12,0,1,0),(0,11,0,.4,0)],13:[(0,13,0,1,0)],9:[(0,9,0,1,0),(0,8,0,.7,0)],10:[(0,10,0,1,0),(0,8,0,.5,0)],107:[(0,107,0,1,0),(0,15,0,.5,0)],15:[(0,15,0,1,0)],6:[(8,6,0,1,0)],14:[(0,14,0,1,0),(8,14,0,.5,0)],19:[(X,19,0,1,1),(18,19,0,.6,1)],47:[(0,47,0,1,0)],
80:[(21,81,0,1,1),(X,80,0,.5,1)],81:[(21,81,0,1,1)],62:[(X,62,0,1,1),(X,61,0,.6,1)],8:[(0,8,0,1,0),(0,9,0,.4,0)]}
RITMO={**{p:[(0,p,0,1,0)] for p in range(128)},24:[(0,24,0,1,0),(0,25,0,.45,0)],25:[(0,25,0,1,0),(0,24,0,.7,0)],21:[(8,21,0,1,0)],48:[(20,48,0,.9,0),(30,48,0,.8,0),(40,48,-12,.5,0)],'trem':[(21,44,0,1,1),(31,44,0,.8,1)],46:[(0,46,0,1,0)],61:[(0,61,0,1,0),(0,60,0,.6,0)],8:[(0,8,0,1,0),(0,11,-12,.5,0)],81:[(20,81,0,1,0)],19:[(0,19,0,1,0)],45:[(20,45,0,1,0),(30,45,0,.8,0),(40,45,-12,.6,0)],108:[(0,108,0,1,0),(0,12,0,.4,0)],0:[(8,0,0,1,0)],55:[(20,48,0,1,0)]}
BAJOS={32:[(0,32,0,1,0)],33:[(0,33,0,1,0)],35:[(0,35,0,1,0)],36:[(0,36,0,1,0)],43:[(50,48,0,1,0),(40,48,12,.8,0),(50,45,0,.5,0)],'larga':[(51,49,0,1,1),(41,49,12,.8,1)],58:[(0,58,0,1,0),(50,45,0,.7,0)],38:[(0,38,0,1,0),(50,48,0,.6,0),(40,48,12,.6,0)],39:[(0,39,0,1,0)]}
COL={48:[(31,49,0,1,1),(41,49,-12,.6,1),(26,49,12,.45,1)],49:[(31,49,0,1,1),(26,49,12,.6,1)],52:[(X,52,0,1,1),(31,49,0,.7,1)],50:[(X,51,0,1,1),(31,49,0,.6,1)],44:[(31,44,0,1,1),(26,44,12,.6,1)],89:[(X,89,0,1,1),(X,52,0,.35,1)],91:[(X,91,0,1,1),(X,89,0,.6,1)]}
OTRO={73:71,71:73,68:60,56:60,60:56,57:56,24:40,25:22,22:73,21:22,66:56,11:73,75:40,40:68,48:56,49:48,111:24,107:73,9:11,10:71,62:56,80:62,58:57,70:71,69:60,77:75,47:48,52:60,79:73,12:71,6:40,14:73,19:56,13:68,109:71,78:73,8:79,74:73}
PLUCK=(24,25,15,107,11,46,9,8,10,13,6,12,45,108,104,105)
def familia(s):
    if getattr(s,'fam',''):return s.fam
    b={x['d']['bat'] for x in s.SEC}
    if b&{'jefe','final','rapido','heroe','galope','seisj'}:return 'epi'
    if b&{'rumba','tangos','moro','paseo','bossa','bao','seis'}:return 'ori'
    return 'fun' if 'funk' in b else 'orq'
def voces(pc,prev,lo,hi,n): # acorde de n voces con el menor movimiento posible
    C=[x for x in range(lo,hi+1) if x%12 in pc]
    if prev is None:
        c=(lo+hi)//2;C.sort(key=lambda x:abs(x-c));o=[];
        for x in C:
            if len(o)<n and all(abs(x-y)>2 for y in o):o.append(x)
        return sorted(o)
    o=[]
    for y in prev:
        L=sorted((abs(x-y)+(3 if any(x==z for z in o) else 0)+(1.2 if o and any(abs(x-z)<3 for z in o) else 0),x) for x in C);o.append(L[0][1])
    fal=[p for p in pc if p not in {x%12 for x in o}] # que no falte ninguna nota del acorde
    for p in fal[:1]:
        i=min(range(len(o)),key=lambda i:(sum(z%12==o[i]%12 for z in o)<2)*9+min(abs(x-o[i]) for x in C if x%12==p));o[i]=min((x for x in C if x%12==p),key=lambda x:abs(x-o[i]))
    return sorted(o)
def reparte(s,dos=0):
    """devuelve {capa: {pista: notas}} para una vuelta. dos=1: segunda vuelta, con otros solistas y mas adornos"""
    P={};R=np.random.default_rng(int(s.bpm*13+s.ton+dos*5));B=s.bpb;NS=len(s.SEC);fam=familia(s);S16=60/s.bpm/4
    def a(tr,t,d,n,v,h=1.):P.setdefault(tr,[]).append((max(0,t+R.normal(0,.0045)*h*s.bpm/60),d,n,float(np.clip(v+R.normal(0,4),12,127))))
    pv=pc=None
    for q,z in enumerate(s.SEC):
        d=z['d'];u=(q+1)/NS;I=.80+.20*u;b0=z['b'];ult=q==NS-1;intimo=dos and q==0;pra=min(1,q)
        for i in range(z['n']):
            r,Q_=s.AC[b0+i];t0=(b0+i)*B;pcs=[(s.ton+r+x)%12 for x in Q_];fi=i==z['n']-1;raiz=s.ton+r
            # percusion
            if d['bat'] and not intimo:
                for n,g in DR[d['bat']].items():
                    g=(g*3)[:4*B]
                    for j,c in enumerate(g):
                        if c=='.' or z['corte'] and fi and j>=4*B-4 and n in(K,SN,CL):continue
                        v={'x':58,'X':100}[c]*I
                        if n in(HH,SH,TB,RD,OH):v=(74 if j%4==0 else(60 if j%2==0 else 46))*I*(1.1 if c=='X' else 1)
                        m=n;tr='kit'
                        if fam=='ori' and n in(K,SN,CL):m={K:200,SN:201,CL:202}[n];tr='mano'
                        a(tr,t0+j*.25+(.012 if j%2 and n in(HH,SH) else 0),.1,m,v)
                if fam=='ori' and d['bat']!='bao' and u>.45: # palmas a contratiempo en las vueltas altas
                    for j in range(4*B):
                        if j%4==2:a('mano',t0+j*.25,.1,202,72*I)
                        elif j%4==3 and R.random()<.35:a('mano',t0+j*.25,.1,202,44)
                if fam=='ori' and i%2 and R.random()<.7:[a('mano',t0+B-1+j*.25,.1,201,40+j*14) for j in range(int(R.integers(2,4)))] # fantasmas
                if fam in('epi',):
                    for j in range(4*B):
                        if (j*3+i)%8==0:a('taiko',t0+j*.25,.3,43 if j%8==0 else 50,(88 if j%8==0 else 64)*I)
                if fam=='orq' and i%2==0:a('timbal',t0,.9,36+(raiz-36)%12+(0 if (raiz-36)%12<8 else 0),70*I)
                if z['corte'] and fi:
                    if fam=='ori':[a('mano',t0+B-1+j*.25/1.,.1,[200,201,201,201][j],70+j*13) for j in range(4)]
                    else:[a('kit',t0+B-1+j*.25,.1,n,80+j*9) for j,n in enumerate((SN,48,45,41))];[a('timbal',t0+B-1+j*.125,.12,36+(s.ton+7)%12,40+j*8) for j in range(8)]
            if i==0 and q and not intimo:
                a('plato',t0,2.,57 if fam=='epi' else CR,(92 if fam!='ori' else 58)*I)
                if fam=='epi':a('mano',t0,1,203,105)
            if fi and (q<NS-1 or fam=='epi') and fam!='ori':[a('plato',t0+B-2+j*.125,.2,59 if j<12 else 57,8+j*4.6) for j in range(16)]
            # bajo
            if d['bajo']:
                pr,pt=d['bajo'];k_='larga' if pr==43 and pt in('larga','vlarga') else pr;lo=28+(raiz-28)%12;q0=0
                for x in BA[pt].split():
                    n,_,du=x.partition(':');du=float(du)
                    if n!='r' and q0<B:a(('b',k_),t0+q0,min(du,B-q0)*(.96 if k_=='larga' else .86),lo+int(n),(104 if q0==0 else 92)*(.82 if intimo else I))
                    q0+=du
            # acompanamiento con las voces bien llevadas
            if d['comp']:
                pr,pt,lo,ve=d['comp'];pcv=voces(pcs,pc,lo-3,lo+14,4 if len(pcs)>3 else 3) if pc is None or len(pc)==(4 if len(pcs)>3 else 3) else voces(pcs,None,lo-3,lo+14,4 if len(pcs)>3 else 3);pc=pcv;N=pcv;g=CO[pt];ve=ve*(.9 if intimo else 1.);kk=('c','trem' if pt=='trem' and pr==48 else pr)
                E=N+[N[0]+12,N[1]+12,N[-1]+12]
                if pt=='pad':[a(kk,t0,B*.99,n,ve) for n in N]
                elif pt=='arp':[a(kk,t0+j*.25,.34,E[[0,1,2,3,2,1,4,2][j%8]%len(E)],ve+(14 if j%4==0 else(4 if j%2==0 else -4))) for j in range(4*B)]
                elif pt=='arp8':
                    f=[0,2,1,3,2,4,3,1] if i%2 else [0,1,2,3,4,3,2,1]
                    for j in range(2*B):a(kk,t0+j*.5,1.1,E[f[j%8]%len(E)],ve+(12 if j%4==0 else 0))
                    if ult or dos:[a(kk,t0+j*.5+.25,.7,E[(f[j%8]+2)%len(E)],ve-14) for j in range(1,2*B,2)]
                elif pt=='trem' and pr==48:[a(kk,t0,B*.99,n,ve+16) for n in N]
                elif pt=='trem':[a(kk,t0+j*.25,.2,n,ve-(16 if j%4 else 0)) for j in range(4*B) for n in N]
                else:
                    for j,c in enumerate((g*3)[:4*B]):
                        if c!='.':
                            ab=(j//2)%2==0;w=N if ab else N[::-1];ras=.010 if pr in(24,25,27) else .002
                            for h,n in enumerate(w):a(kk,t0+j*.25+h*ras*s.bpm/60,.34 if pt!='neg' else .8,n,ve+(13 if j%4==0 else(0 if ab else -9))-h*1.5,.5)
            # colchon
            ca=d['col'] or ((48,40) if ult or (dos and q>0) else None)
            if ca:pv=voces(pcs,pv,53,72,3 if len(pcs)<4 else 3);[a(('p',ca[0]),t0,B*1.02,n,(66+ca[1]*.5)*(1. if not intimo else .8),.3) for n in pv]
            # descante de violines en la vuelta final
            if ult and fam!='fun' and z['n']>=4:
                ap=[x for x in range(76,89) if x%12 in pcs];mm=ap[len(ap)//2] if i%2==0 else ap[-1];a(('k',49),t0,B*1.,mm,62)
        # la melodia, con sus dobles y adornos
        for rol in('m','m2'):
            for (tg,vz,g),N in s.P.items():
                if g!=rol:continue
                W=[x for x in N if b0*B<=x[0]<(b0+z['n'])*B]
                if not W or vz!=z['voz' if rol=='m' else 'voz2']:continue
                vv=OTRO.get(vz,vz) if dos and vz is not None else vz;W.sort()
                for h,(t,du,n,v) in enumerate(W):
                    sig=W[h+1] if h+1<len(W) else None;leg=1.03 if vv not in PLUCK and sig and abs(sig[0]-t-du)<.01 and sig[2]!=n else .93
                    f=1.+.10*np.sin(np.pi*((t/B)%4)/4)+(.05 if t%B==0 else 0);vf=v*f*(.86 if intimo else .9+.1*u)
                    if rol=='m' and du>=1.5 and (dos or h%3==1) and vv not in(56,60,58,57,52): # mordente
                        a((rol,vv),t,.12,n,vf-8,.2);up=1 if (n+1-s.ton)%12 in MO[s.mo] else 2;a((rol,vv),t+.12,.12,n+up,vf-14,.2);a((rol,vv),t+.24,(du-.24)*leg,n,vf,.2);continue
                    if rol=='m' and dos and du==1 and sig and 2<abs(sig[2]-n)<6 and R.random()<.45: # nota de paso
                        e=[x for x in range(min(n,sig[2])+1,max(n,sig[2])) if (x-s.ton)%12 in MO[s.mo]]
                        if e:a((rol,vv),t,.5*leg,n,vf,.5);a((rol,vv),t+.5,.5*leg,e[len(e)//2],vf-10,.5);continue
                    if vv in PLUCK and vv in(24,25) and du>=2 and rol=='m':[a((rol,vv),t+j*.125,.13,n,vf-26+(20 if j==0 else 0)+j*.5,.4) for j in range(int(du*8)-1)];continue # tremolo de guitarra
                    a((rol,vv),t,du*leg,n,vf,.6)
                if rol=='m' and ult and fam!='fun':
                    x2={56:48,60:48,48:73,40:49,73:49,24:73,71:73}.get(vv,49);[a(('m2',x2),t,du*.98,n+(12 if n<79 else 0),v-18) for t,du,n,v in W]
    # respuestas en los huecos de la melodia
    L=sorted(s.LE);res={'ori':24,'epi':48,'fun':27}.get(fam,46);F=(s.b*B)
    for h,(t,du,n) in enumerate(L):
        f=L[h+1][0] if h+1<len(L) else F
        if f-t<1.9:continue
        i0=t+max(1.,np.ceil(du*2)/2-1. if du>=2 else du)
        if f-i0<.9:continue
        r,Q_=s.AC[min(len(s.AC)-1,int(i0//B))];C=[x for x in range(n-7 if n>70 else n-3,n+17) if (x-s.ton-r)%12 in Q_];
        if len(C)<3:continue
        k=int(min(4,(f-i0)*2)) if fam!='fun' else int(min(6,(f-i0)*4));pa=.5 if fam!='fun' else .25;c=R.integers(0,max(1,len(C)-k));ord_=list(range(k)) if h%2==0 else list(range(k))[::-1]
        for j,o in enumerate(ord_):a(('r',res),i0+j*pa,pa*1.6,C[min(len(C)-1,c+o)],62+j*3)
    for (tg,vz,g),N in s.P.items():
        if g=='k':[a(('k',vz),t,du*.98,n,v) for t,du,n,v in N]
    # ninguna voz a un semitono de la melodia: baja de octava o calla
    g=[[] for _ in range(int(F*4)+16)];M=[x for k,N in P.items() if isinstance(k,tuple) and k[0]=='m' for x in N]
    for t,d,n,v in M:
        for j in range(int(t*4+.3),min(len(g),max(int(t*4+.3)+1,int(round((t+d)*4))))):g[j].append(n)
    ch=lambda t,d,n:any(abs(n-x)==1 for j in range(int(t*4+.3),min(len(g),max(int(t*4+.3)+1,int(round((t+d)*4))))) for x in g[j])
    for k in list(P):
        if isinstance(k,tuple) and k[0] in('m2','k','c','p','r'):
            N=[]
            for t,d,n,v in P[k]:
                if ch(t,d,n):
                    n-=12
                    if n<43 or ch(t,d,n):continue
                N.append((t,d,n,v))
            P[k]=N
    return P
NIV=dict(m=-19.,m2=-26.5,k=-29.,b=-22.5,c=-26.5,p=-28.,r=-29.5,kit=-24.5,mano=-23.,taiko=-26.,timbal=-28.,plato=-32.) # LUFS de cada familia
PAN=dict(m=.04,m2=.34,k=-.35,c=-.42,p=.0,r=.46,b=0.)
def mezcla(s,dos=1,nom=''):
    """dos capas ya masterizadas: a = acompanamiento, b = melodia y percusion"""
    fam=familia(s);maz=nom.startswith('d_') or nom in('secreto','alterada');esp='catedral' if maz else('teatro' if fam in('epi','orq') else 'plaza');v1=reparte(s);V=[v1]
    if dos:V.append(reparte(s,1))
    LB=s.b*s.bpb;tot=LB*len(V);n=int(round(tot*60/s.bpm*SR));sec=n/SR+(4.5 if maz else 3.2);P={}
    for i,v in enumerate(V):
        for k,N in v.items():P.setdefault(k,[]).extend((t+i*LB,d,x,w) for t,d,x,w in N)
    ca={'a':0,'b':0};es={'a':0,'b':0}
    for k,N in P.items():
        if k in('kit','plato'):
            if k=='kit':x=toca([y for y in N if fam!='orq' or y[2] not in(K,SN,CR)],128,getattr(s,'kit',{'epi':16,'orq':8,'fun':8,'ori':0}[fam]),s.bpm,sec)+(1.4*toca([(t,d,57 if q==CR else q,w_) for t,d,q,w_ in N if q in(K,SN,CR)],128,48,s.bpm,sec) if fam=='orq' else 0);x=comp(x/max(1e-6,np.abs(x).max())*.8,.22,3.,.006,.10)
            else:x=toca([(t,d,57 if q==CR else q,w_) for t,d,q,w_ in N],128,48,s.bpm,sec) # en el kit orquestal 41-53 son timbales: los platos son 57 y 59
            x=ancho(tono(x,2.5,'alta',7000),1.15);ni=NIV[k]+20*np.log10(s.vol.get('bat',1)+1e-6)*.5;g='b';w=.16 if k=='kit' else .3
        elif k=='mano':x=pega(N,s.bpm,sec);x=comp(x*.6,.25,2.5,.008,.12);ni=NIV[k]+(3 if fam=='epi' else 0);g='b';w=.14
        elif k=='taiko':x=toca(N,0,116,s.bpm,sec)+.6*toca(N,8,116,s.bpm,sec);x=tono(x,3,'baja',90);ni=NIV[k];g='b';w=.26
        elif k=='timbal':x=toca(N,0,47,s.bpm,sec);ni=NIV[k];g='b';w=.34
        else:
            rol,pr=k;M={'m':LEAD,'m2':LEAD,'k':LEAD,'r':RITMO,'c':RITMO,'b':BAJOS,'p':COL}[rol];cs=M.get(pr) or [(0,pr if isinstance(pr,int) else 48,0,1,0)];x=0;pes=0
            for j,(ba,pg,oc,pe,ex) in enumerate(cs):
                y=toca([(t+(.012*j if rol!='b' else 0),d,q+oc,w_) for t,d,q,w_ in N if 12<q+oc<116],ba,pg,s.bpm,sec,ex)
                y=a_nivel(y,-24+20*np.log10(pe));p0=PAN[rol];y=pan(y,np.clip(p0+(0 if len(cs)==1 or rol=='b' else (j-(len(cs)-1)/2)*.42*(1 if rol in('p','c') else .5)),-.85,.85),.9 if rol!='b' else 0);x=x+y
            if rol=='b':
                x=lp(x,5200);su=[(t,min(d,1.5),q if q<41 else q-12,w_) for t,d,q,w_ in N];x=x+a_nivel(toca(su,8,80,s.bpm,sec),-29.5 if fam in('epi','fun') else -33);x=x.mean(1,keepdims=True).repeat(2,1);x=comp(x,.10,3.,.015,.14);w=.05
            elif rol=='m':x=hp(x,140);x=tono(x,2.2,'peak',3000,.8);x=comp(x,.12,2.,.02,.2);w=.24
            elif rol=='p':x=hp(x,190);x=tono(x,-2.5,'peak',420,.8);x=ancho(x,1.35);w=.42
            else:x=hp(x,170);x=tono(x,-1.5,'peak',2800,.7);w=.26
            ni=NIV[rol]+(1. if rol=='m' and pr in(56,61,60) else 0);g='b' if rol in('m','m2','k') else 'a'
        x=a_nivel(x,ni);ca[g]=ca[g]+x*(1-w*.35);es[g]=es[g]+x*w
    for g in ca:
        if isinstance(ca[g],int):ca[g]=np.zeros((int(sec*SR),2));continue
        ca[g]=ca[g]+hp(rev(es[g],esp),180)*(1.15 if maz else .85)
        q=int(60/s.bpm*.75*SR);e=np.zeros_like(ca[g]);e[q:]=es[g][:-q,::-1]*.22;e[2*q:]+=es[g][:-2*q]*.10;ca[g]+=lp(e,4200) # eco a tiempo
    return ca,n,tot
def bandas(x):S_=np.abs(np.fft.rfft(x.mean(1)))**2;fr=np.fft.rfftfreq(len(x),1/SR);b=[10*np.log10(S_[(fr>=p)&(fr<q)].sum()+1e-9) for p,q in((30,120),(120,400),(400,1500),(1500,5000),(5000,14000))];return [z-max(b[1:4]) for z in b]
def ley(T_,fin,b=None): # curva de color comun: graves que caben en el altavoz de un movil, cuerpo y aire
    b=b or [0,0,0,-5,-14];return tono(tono(tono(tono(T_,float(np.clip(-1.5-b[0],-7,1.5)),'baja',105),-1.4,'peak',310,.7),float(np.clip((-4.5-b[3])*.6,0,3)),'peak',2600,.7),float(np.clip((-12.5-b[4])*.7,0,5)),'alta',7000)
def master(ca,n,obj,fin=0):
    a,b=(ca[k] if fin else cierra(ca[k],n) for k in('a','b'));a,b=(hp(np.concatenate([x[-SR:],x]),32)[SR:] for x in(a,b));g_=bandas(a+b);a,b=ley(a,fin,g_),ley(b,fin,g_);x=a+b
    p=np.sqrt((x**2).mean(1)*2);l=lufs(x);g0=10**((obj-l)/20);e=_env(p*g0,.03,.25);gc=np.minimum(1,(np.maximum(e,1e-6)/.20)**(1/1.7-1))
    for _ in range(3):y=(a+b)*(g0*gc)[:,None];g0*=10**((obj-lufs(y))/20)
    G_=g0*gc;G_=G_*limita(x*G_[:,None],.86);return a*G_[:,None],b*G_[:,None]
def peligro(s): # la capa que entra cuando hay enemigos: tambores grandes, cuerdas nerviosas, metal grave
    T_=[];U=[];V=[];W=[];H=[];L=s.bpb*4;R=np.random.default_rng(3)
    for i,(r,q) in enumerate(s.AC):
        t0=i*s.bpb;rz=s.ton+r
        for n,g in PEL[L].items():
            for j,c in enumerate(g):
                if c!='.':(T_ if n!=SN else H).append((t0+j*.25,.3,{TA:43,BO:50,TT:55,SN:SN}[n],{'x':72,'X':112}[c]+R.normal(0,5)))
        for j in range(L):H.append((t0+j*.25,.1,SH if j%2 else HH,62 if j%4==0 else 40))
        lo=40+(rz-40)%12;f=[0,0,q[1],0,0,12,q[2 if len(q)>2 else 1],0]
        for j in range(L):U.append((t0+j*.25,.2,lo+f[(j+(i%2)*3)%8],104 if j%4==0 else 74))
        hi=[x for x in range(74,87) if (x-rz)%12 in q];V.append((t0,s.bpb*1.,hi[i%len(hi)],70))
        if i%2==0:W+=[(t0,s.bpb*.45,lo-12+k,96) for k in(0,7)];W+=[(t0+s.bpb-1,.4,lo-12,84),(t0+s.bpb-.5,.4,lo-12,92)]
    n=int(round(s.b*s.bpb*60/s.bpm*SR));sec=n/SR+3;b=s.bpm;x=a_nivel(toca(T_,0,116,b,sec)+.7*toca(T_,8,116,b,sec),-23)+a_nivel(toca(H,128,16,b,sec),-31)+a_nivel(pan(toca(U,40,48,b,sec)+.8*toca([(t,d,k+12,v) for t,d,k,v in U],30,48,b,sec),.25),-27)+a_nivel(pan(toca(V,21,44,b,sec,1),-.35),-33)+a_nivel(toca(W,17,57,b,sec,1)+toca(W,17,58,b,sec,1),-29)
    x=x+hp(rev(x,'teatro'),160)*.24;x=cierra(x,n);x=hp(x,38);x=ley(x,0,bandas(x));x=x*10**((-20.-lufs(x))/20);return x*limita(x,.7)[:,None]
TE={}
def tema(n,pel=0,fin=0):
    def w(f):TE[n]=(f,pel,fin);return f
    return w
# ============================================================ EL TEMA DE LOS CINCO
A1='1:1.5 5:.5 4:.5 3:.5 5:1 | 4:1.5 2:.5 7,:2 | 3:1.5 1:.5 6,:.5 1:.5 3:1 | 2:3 r:1'
A2="1:1.5 5:.5 4:.5 3:.5 5:1 | 7:1.5 6:.5 5:2 | 6:1 5:.5 4:.5 3:.5 4:.5 #7,:1 | 1:3 r:1"
B1="3:.5 4:.5 5:1 1':1.5 7:.5 | 7:1 6:.5 5:.5 4:2 | 3:.5 4:.5 5:1 7:1.5 6:.5 | 5:3 r:1"
B2="6:.5 5:.5 6:1 1':1.5 6:.5 | 7:.5 6:.5 5:1 3:2 | 4:.5 5:.5 6:1 5:.5 4:.5 #7,:1 | 1:3 r:1"
CA='0m 10 8 7';CB='0m 3 5m_ 0m'
@tema('titulo')
def f():
    s=T(104,2,'men',bat='marcha',bajo=(43,'marcha'),comp=(48,'neg',50,60),col=(52,50))
    s.S('0m 8 10 7',46,'1:.5 3:.5 5:.5 1\':.5 3\':2 | 1:.5 3:.5 6:.5 1\':.5 3\':2 | 2:.5 4:.5 7:.5 2\':.5 4\':2 | 2:.5 5:.5 #7:.5 2\':.5 5\':2',bat=None,bajo=None,comp=None)
    s.S(CA,60,A1,bat=None,comp=(46,'arp8',55,58),bajo=(43,'larga'));s.S('0m 3 8 0m',60,A2,voz2=71,bat=None,comp=(46,'arp8',55,58),bajo=(43,'larga'),corte=1)
    s.S(CA,56,A1,voz2=61,ter=-2);s.S('0m 3 8_ 0m',56,A2,voz2=61,ter=-2)
    s.S('3 10 8 10',73,B1,oc=0,voz2=48);s.S('8 3 5m 0m',68,B2,voz2=48,corte=1)
    s.S(CA,56,A1,voz2=57,ter=-2,v=112,comp=(48,'trem',50,58));s.S('0m 3 8 0m',56,A2,voz2=57,ter=-2,v=114,comp=(48,'trem',50,58));return s
@tema('creditos')
def f():
    s=T(92,0,'may',bat=None,bajo=(43,'larga'),comp=(0,'arp8',52,58),col=(48,44))
    M1="1:1.5 5:.5 4:.5 3:.5 5:1 | 4:1.5 2:.5 7,:2 | 3:1.5 1:.5 6,:.5 1:.5 3:1 | 2:3 r:1";M2="1:1.5 5:.5 4:.5 3:.5 5:1 | 7:1.5 6:.5 5:2 | 6:1 5:.5 4:.5 3:.5 2:.5 7,:1 | 1:3 r:1"
    s.S('0 7 9m 7',73,M1);s.S('0 4m 5 0',73,M2,voz2=71,ter=-2)
    s.S('9m 4m 5 7',68,"3':1 1':.5 7:.5 6:2 | 5:.5 6:.5 7:1 5:2 | 6:1 5:.5 4:.5 3:1 1:1 | 2:3 r:1",bat='paseo',bajo=(32,'bossa'));s.S('9m 4m 5 7',68,"3':1 1':.5 7:.5 6:2 | 5:.5 6:.5 7:1 1':2 | 6:1 7:.5 1':.5 2':1 7:1 | 1':3 r:1",bat='paseo',bajo=(32,'bossa'),corte=1)
    s.S('0 7 9m 7',60,M1,voz2=48,ter=-2,bat='heroe',bajo=(32,'marcha'));s.S('0 4m 5 0',56,M2,voz2=61,ter=-2,bat='heroe',bajo=(32,'marcha'))
    s.S('5 7 4m 9m',22,"6:1 1':1 4':1 3':1 | 2':1.5 1':.5 7:2 | 5:1 7:1 3':1 2':1 | 1':1.5 7:.5 6:2");s.S('5 7 0 0',22,"6:1 1':1 4':1 3':1 | 2':1.5 1':.5 7:1 2':1 | 1':4 | 1':3 r:1",corte=0);return s
@tema('victoria',fin=1)
def f():
    s=T(132,2,'may',bat='marcha',bajo=(43,'marcha'),comp=(61,'neg',50,60));return s.S('0 8 10 0',56,"1:.33 1:.33 1:.34 5:1 4:.5 3:.5 5:1 | b6:1 b6:.5 5:.5 b6:1 1':1 | b7:.5 b7:.5 1':.5 2':.5 2':1 b7:1 | 1':3 r:1",voz2=60,v=114)
@tema('derrota',fin=1)
def f():
    s=T(70,2,'men',bat=None,bajo=(43,'larga'),comp=(46,'arp8',50,50));return s.S('0m 8 5m 7',71,"1:1.5 5:.5 4:.5 3:.5 5:1 | 4:1.5 2:.5 1:2 | 3:1 2:.5 1:.5 6,:2 | 1:1 #7,:3")
# ============================================================ BARRIOS
@tema('casa')
def f():
    s=T(116,5,'may',sw=.12,bat='paseo',bajo=(32,'paso'),comp=(21,'off',55,54),col=None)
    s.S('0 9m 2m 7_7',71,"5,:.5 1:.5 3:.5 5:.5 4:.5 3:.5 5:1 | 4:.5 3:.5 1:1 6,:2 | 2:.5 4:.5 6:.5 5:.5 4:1 2:1 | 3:.5 2:.5 7,:1 5,:1 r:1");s.S('0 9m 2m 7_7',71,"5,:.5 1:.5 3:.5 5:.5 4:.5 3:.5 5:1 | 1':.5 7:.5 6:1 5:2 | 4:.5 6:.5 5:.5 4:.5 3:.5 2:.5 7,:1 | 1:2 r:2",voz2=21)
    return s.S('5 0 7_7 0',22,"6:1.5 5:.5 4:1 6:1 | 5:1.5 3:.5 1:2 | 2:.5 3:.5 4:.5 5:.5 7,:1 2:1 | 1:1 3:1 5:2",corte=1)
@tema('vieja',1)
def f(): # murallas y siglos: frigio, guitarra y dulzaina
    s=T(96,4,'fri',bat='tangos',bajo=(32,'moro'),comp=(24,'rasg',52,60),col=(48,36))
    s.S('0 1 0 1',24,"1:.5 b3:.5 3:.5 4:.5 5:2 | 6:.5 5:.5 4:.5 3:.5 2:2 | 1:.5 3:.5 5:1 7:.5 6:.5 5:1 | 4:.5 3:.5 2:.5 3:.5 1:2",oc=0)
    s.S('5m 3 1 0',68,"1':1.5 7:.5 6:.5 5:.5 4:1 | 5:1.5 4:.5 b3:2 | 4:.5 3:.5 2:.5 4:.5 3:1 2:1 | 1:3 r:1");s.S('5m 3 1 0',68,"1':1.5 7:.5 6:.5 5:.5 4:1 | 5:.5 6:.5 7:1 1':2 | 2':.5 1':.5 7:.5 6:.5 5:.5 4:.5 2:1 | 1:3 r:1",voz2=24,corte=1)
    return s.S('0 1 0 1',73,"1:.5 b3:.5 3:.5 4:.5 5:2 | 6:.5 5:.5 4:.5 3:.5 2:2 | 1:.5 3:.5 5:1 7:.5 6:.5 5:1 | 4:.5 3:.5 2:.5 3:.5 1:2",voz2=24,ter=-2)
@tema('centro',1)
def f(): # modernismo y avenida: pasodoble alegre con el tema de los cinco en mayor
    s=T(120,0,'may',bat='marcha',bajo=(32,'marcha'),comp=(24,'off',55,60),col=(48,36));s.vol['bat']=.6
    s.S('0 0 7_7 7_7',73,"3:.5 5:.5 1':1 7:.5 6:.5 5:1 | 6:.5 5:.5 3:1 1:2 | 2:.5 4:.5 7:1 6:.5 5:.5 4:1 | 5:.5 4:.5 2:1 7,:2");s.S('9m 4m 2m_ 7_7',73,"1':1.5 7:.5 6:1 3:1 | 5:1.5 4:.5 3:2 | 2:.5 3:.5 4:.5 5:.5 6:.5 5:.5 4:1 | 3:1 2:1 5:2",voz2=71,ter=-2)
    s.S('0 0 7_7 7_7',71,"3:.5 5:.5 1':1 7:.5 6:.5 5:1 | 6:.5 5:.5 3:1 1:2 | 2:.5 4:.5 7:1 6:.5 5:.5 4:1 | 5:.5 4:.5 2:1 7,:2",voz2=73);s.S('5 0 7_7 0',71,"6:1 1':.5 7:.5 6:1 4:1 | 5:1 6:.5 5:.5 3:2 | 4:.5 3:.5 2:.5 7,:.5 5,:1 2:1 | 1:2 r:2",voz2=73,ter=2,corte=1)
    s.S('8 10 0 0',56,"b6:1.5 1':.5 b3':1 1':1 | 2':1.5 b7:.5 4:2 | 5:1.5 1':.5 3':.5 2':.5 1':1 | 5:3 r:1",voz2=60,ter=0);return s.S('8 10 0 7_7',56,"b6:1.5 1':.5 b3':1 1':1 | 2':1.5 b7:.5 4':2 | 3':1.5 2':.5 1':1 5:1 | 7:3 r:1",voz2=60,corte=1)
@tema('parque',1)
def f(): # vals del templete
    s=T(138,7,'may',3,bat='vals',bajo=(32,'vals'),comp=(46,'vals',55,54),col=(48,34));s.vol['bat']=.45
    M="5:1 1':1 7:.5 6:.5 | 5:2 3:1 | 4:1 6:1 5:.5 4:.5 | 3:3 | 2:1 5:1 4:.5 3:.5 | 2:2 6,:1 | 7,:1 2:1 4:1 | 3:2 r:1"
    s.S('0 0 5 0 7_7 9m 7_7 0',73,M);s.S('0 0 5 0 7_7 2m 7_7 0',73,"5:1 1':1 7:.5 6:.5 | 5:2 3:1 | 4:1 6:1 1':.5 6:.5 | 5:3 | 2:1 5:1 7:1 | 6:2 4:1 | 3:1 2:1 7,:1 | 1:3",voz2=68,ter=-2)
    s.S('9m 4m 5 0 9m 4m 2 7_7',68,"6:2 1':1 | 7:2 5:1 | 6:1 5:1 4:1 | 3:3 | 6:2 1':1 | 2':2 7:1 | 6:1 7:1 #4:1 | 5:3");return s.S('0 0 5 0 7_7 2m 7_7 0',40,"5:1 1':1 7:.5 6:.5 | 5:2 3:1 | 4:1 6:1 1':.5 6:.5 | 5:3 | 2:1 5:1 7:1 | 6:2 4:1 | 3:1 2:1 7,:1 | 1:3",voz2=73,ter=2)
@tema('puerto',1)
def f(): # habanera del melillero
    s=T(100,9,'men',bat='rumba',bajo=(32,'rumba'),comp=(21,'off',55,52),col=(48,34))
    s.S('0m 0m 5m 7_7',21,"5,:.5 1:.75 2:.25 3:.5 2:.5 1:1.5 | 3:.5 5:.75 4:.25 3:.5 5:2 | 4:.5 6:.75 5:.25 4:.5 3:.5 4:1.5 | 3:.5 2:.75 1:.25 2:.5 #7,:2");s.S('0m 5m 7_7 0m',21,"5,:.5 1:.75 2:.25 3:.5 5:.5 1':1.5 | 7:.5 6:.75 5:.25 4:.5 6:2 | 5:.5 4:.75 3:.25 2:.5 4:.5 #7,:1.5 | 1:3 r:1",voz2=22,ter=-2)
    s.S('8 10 3 3',68,"6:1.5 5:.5 6:.5 1':.5 6:1 | 7:1.5 6:.5 7:.5 2':.5 7:1 | 5:1.5 4:.5 3:.5 4:.5 5:1 | 3':3 r:1");return s.S('8 10 7_7 7_7',68,"6:1.5 5:.5 6:.5 1':.5 6:1 | 7:1.5 6:.5 5:.5 4:.5 2:1 | #3:1.5 4:.5 5:1 #7:1 | 2':3 r:1",voz2=21,corte=1)
@tema('paseo',1)
def f(): # la playa: bossa con vibrafono
    s=T(112,5,'may',bat='bossa',bajo=(33,'bossa'),comp=(24,'tres',55,58),col=(89,34))
    s.S('0_M7 9_m7 2_m7 7_7',11,"5:1.5 3:.5 7:1 5:1 | 6:.5 5:.5 3:1 r:.5 1:.5 2:.5 3:.5 | 4:1.5 6:.5 1':1 6:1 | 5:.5 4:.5 2:1 r:2");s.S('0_M7 9_m7 2_m7 7_7',11,"5:1.5 3:.5 7:1 5:1 | 6:.5 5:.5 1':1 r:.5 7:.5 6:.5 5:.5 | 4:1.5 3:.5 2:.5 3:.5 4:.5 6:.5 | 5:3 r:1",voz2=73)
    s.S('5_M7 5_m7 0_M7 9_7',73,"6:1.5 5:.5 6:.5 1':.5 3':1 | b6:1.5 5:.5 4:2 | 5:1.5 4:.5 3:.5 5:.5 7:1 | 6:1.5 5:.5 #1:2");return s.S('2_m7 7_7 0_M7 7_7',73,"4:.5 6:.5 1':1 7:.5 6:.5 5:.5 4:.5 | 2:.5 4:.5 7:1 6:.5 5:.5 4:1 | 3:3 r:1 | r:4",voz2=11,corte=1)
@tema('real',1)
def f(): # el barrio: rumba con palmas y desparpajo
    s=T(108,2,'men',bat='rumba',bajo=(33,'tumba'),comp=(25,'rasg',52,68),col=None)
    s.S('0m 10 8 7',25,"r:.5 5:.5 5:.5 4:.5 5:1 1':1 | r:.5 4:.5 4:.5 3:.5 4:1 7:1 | r:.5 3:.5 3:.5 2:.5 3:.5 4:.5 6:1 | 5:1.5 #3:.5 2:.5 #3:.5 5:1");s.S('0m 10 8 7',25,"r:.5 5:.5 5:.5 4:.5 5:1 1':1 | r:.5 2':.5 2':.5 1':.5 7:1 4:1 | 6:.5 5:.5 4:.5 3:.5 6:.5 5:.5 4:.5 3:.5 | 2:1.5 #3:.5 5:2",voz2=56,corte=1)
    s.S('5m 10 3 8',56,"4:1 6:.5 1':.5 7:.5 6:.5 4:1 | 4:1 7:.5 2':.5 1':.5 7:.5 4:1 | 5:1 3:.5 5:.5 7:.5 6:.5 5:1 | 6:.5 5:.5 3:1 1:2",v=88);return s.S('5m 0m 7_7 0m',56,"4:1 6:.5 1':.5 7:.5 6:.5 4:1 | 5:1 3:.5 5:.5 1':2 | #7:.5 5:.5 4:.5 2:.5 #7,:1 2:1 | 1:2 r:2",voz2=66,ter=-2,v=90,corte=1)
@tema('rastro',1)
def f(): # mercado: zoco con darbuka
    s=T(118,9,'arm',bat='moro',bajo=(32,'moro'),comp=(15,'tres',55,56),col=(48,34))
    s.S('0m 0m 5m 7_7',111,"1:.5 2:.5 3:.5 #4:.5 5:1 5:.5 6:.5 | 5:.25 6:.25 5:.5 #4:.5 3:.5 5:2 | 6:.5 5:.5 4:.5 3:.5 4:.5 6:.5 1':1 | 7:.5 6:.5 5:.5 6:.25 5:.25 #3:2",v=84);s.S('0m 0m 5m 0m',111,"1:.5 2:.5 3:.5 #4:.5 5:1 5:.5 6:.5 | 7:.5 1':.5 2':.5 1':.25 7:.25 1':2 | 6:.5 5:.5 4:.5 3:.5 4:.5 3:.5 2:.5 7,:.5 | 1:2 r:2",voz2=73,v=84,corte=1)
    s.S('5m 0m 8 7',107,"4:.5 6:.5 1':1 7:.5 6:.5 4:1 | 3:.5 5:.5 1':1 5:.5 3:.5 1:1 | 6:.5 6:.5 5:.5 6:.5 1':1 6:1 | 5:3 r:1");return s.S('5m 0m 7_7 0m',107,"4:.5 6:.5 1':1 7:.5 6:.5 4:1 | 3:.5 5:.5 1':1 2':.5 3':.5 1':1 | 7:.5 6:.5 5:.5 4:.5 3:.5 2:.5 7,:1 | 1:2 r:2",voz2=73,corte=1)
@tema('fuertes',1)
def f(): # marcha orgullosa
    s=T(112,7,'mix',bat='militar',bajo=(58,'marcha'),comp=(61,'neg',50,48),col=(48,38));s.vol['bat']=.55
    s.S('0 0 10 5',60,"1:1 5:1.5 4:.25 3:.25 5:1 | 1':1 7:.5 6:.5 5:2 | 4:1 7:1.5 6:.25 5:.25 4:1 | 6:1 5:.5 4:.5 1:2");s.S('0 0 10 0',56,"1:1 5:1.5 4:.25 3:.25 5:1 | 1':1 2':.5 3':.5 1':2 | 7:1 6:.5 5:.5 4:.5 5:.5 6:.5 7:.5 | 1':3 r:1",voz2=60,ter=-2,corte=1)
    return s.S('8 10 0 0 8 10 7m 7',73,"b6:1 1':1 b3':1.5 2':.5 | 1':1 7:1 4:2 | 5:1 1':1 5':1.5 4':.5 | 3':3 r:1 | b6:1 1':1 b3':1.5 2':.5 | 1':.5 2':.5 4':1 2':1 7:1 | 2':1 b7:1 5:1 b3:1 | #7:3 r:1",voz2=68)
@tema('acantilados',1)
def f(): # viento, altura y nostalgia
    s=T(88,4,'dor',bat=None,bajo=(43,'larga'),comp=(46,'arp8',52,54),col=(48,46))
    s.S('0m 5 0m 10',75,"5:2 1':1 7:.5 6:.5 | 6:3 5:.5 4:.5 | 5:2 3:1 2:.5 1:.5 | 2:4");s.S('0m 5 10 0m',75,"5:2 1':1 7:.5 6:.5 | 1':2 6:1 4:1 | 7:1 6:.5 5:.5 4:1 2:1 | 1:4",voz2=48)
    s.S('3 10 5 0m',73,"3':1.5 2':.5 1':1 7:1 | 2':2 4:2 | 6:1.5 5:.5 4:1 6:1 | 5:3 r:1",bat='misterio');return s.S('3 10 5 7',73,"3':1.5 2':.5 1':1 7:1 | 4':2 2':2 | 1':1.5 7:.5 6:1 4:1 | 5:4",voz2=60,bat='misterio')
@tema('rio',1)
def f(): # cañas, ranas y siesta
    s=T(94,7,'mix',sw=.14,bat='pasos',bajo=(32,'paso'),comp=(105,'arp8',55,52),col=None)
    s.S('0 10 5 0',22,"3:.5 5:.5 6:.5 5:.5 3:1 1:1 | 2:.5 4:.5 7:1 6:.5 4:.5 2:1 | 1:.5 4:.5 6:1 5:.5 4:.5 6,:1 | 1:3 r:1");s.S('0 10 5 0',22,"3:.5 5:.5 6:.5 5:.5 1':1 5:1 | 7:.5 6:.5 4:1 2:2 | 4:.5 3:.5 2:.5 1:.5 6,:.5 1:.5 2:1 | 1:3 r:1",voz2=71,ter=-2)
    return s.S('9m 5 0 7m 9m 5 10 0',71,"6:1 5:.5 3:.5 6:2 | 4:1 5:.5 6:.5 1':2 | 5:1 3:.5 1:.5 3:2 | 2:3 r:1 | 6:1 5:.5 3:.5 6:2 | 1':1 6:.5 4:.5 6:2 | 7:.5 6:.5 4:.5 2:.5 4:1 2:1 | 1:3 r:1",corte=1)
@tema('cabrerizas',1)
def f(): # cuestas y descaro: funk de barrio alto
    s=T(104,4,'dor',bat='funk',bajo=(36,'funk'),comp=(27,'tres',55,58),col=None)
    s.S('0_m7 0_m7 5_7 5_7',66,"r:.5 1:.5 3:.5 4:.5 5:.5 r:.5 7:.5 5:.5 | 4:.5 3:.5 1:1 r:2 | r:.5 1:.5 3:.5 4:.5 6:.5 r:.5 1':.5 6:.5 | 5:.5 4:.5 1:1 r:2");s.S('0_m7 0_m7 5_7 0_m7',66,"r:.5 1:.5 3:.5 4:.5 5:.5 r:.5 7:.5 1':.5 | 3':.5 1':.5 7:.5 5:.5 4:1 3:1 | 6:.5 5:.5 4:.5 3:.5 4:.5 3:.5 1:.5 7,:.5 | 1:2 r:2",voz2=56,corte=1)
    return s.S('3 10 5 0m 3 10 7m 7_7',56,"5:1 3:.5 5:.5 7:1.5 5:.5 | 4:1 2:.5 4:.5 7:2 | 6:1 4:.5 6:.5 1':1.5 6:.5 | 5:3 r:1 | 5:1 3:.5 5:.5 7:1.5 5:.5 | 4:1 2:.5 4:.5 2':2 | 1':.5 7:.5 5:.5 4:.5 3:.5 4:.5 5:1 | #3:1 5:1 7:2",voz2=57,ter=-2,corte=1)
@tema('alterada',1)
def f(): # la otra Melilla: el tema de los cinco en un espejo
    s=T(84,2,'men',bat='misterio',bajo=(39,'larga'),comp=(8,'arp8',62,50),col=(52,50))
    s.S('0m 8 1 0m',79,"5:1 1':2 7:.5 5:.5 | 6:2 3:1 5:1 | b2:1.5 4:.5 6:1 4:1 | 5:4");s.S('0m 8 1 7',79,"5:1 1':2 7:.5 5:.5 | 3':2 1':1 6:1 | 4:1 b2:1 6,:1 b2:1 | #7,:4",voz2=52)
    s.S(CA,11,A1,oc=0);return s.S('0m 3 5m 7',11,"1:1.5 5:.5 4:.5 3:.5 5:1 | 7:1.5 6:.5 5:2 | 6:1 5:.5 4:.5 3:1 2:1 | #7,:3 r:1",voz2=79)
@tema('tormenta',1)
def f():
    s=T(126,2,'men',bat='heroe',bajo=(43,'ocho'),comp=(48,'trem',50,52),col=(52,48))
    s.S('0m 0m 8 7',58,"1:3 5:1 | 4:1 3:1 2:1 1:1 | 6,:3 3:1 | 2:4",bat='marcha');s.S('0m 10 8 7',56,A1,voz2=60);s.S('0m 3 8 7',56,"1:1.5 5:.5 4:.5 3:.5 5:1 | 7:1.5 6:.5 5:2 | 1':1 7:.5 6:.5 5:1 3:1 | #7:3 r:1",voz2=60,ter=-2,corte=1)
    return s.S('5m 0m 1 7',48,"6:1 1':1 4':1 3':.5 1':.5 | 5:2 3:2 | b2:1 4:1 6:1 1':1 | #7:4",oc=0,voz2=61)
@tema('desafio',1)
def f():
    s=T(150,4,'men',bat='rapido',bajo=(38,'ocho'),comp=(81,'arp',55,44),col=None)
    s.S('0m 8 10 7',80,"5:.5 5:.5 r:.5 5:.5 4:.5 3:.5 5:1 | 6:.5 5:.5 r:.5 3:.5 1:2 | 4:.5 4:.5 r:.5 4:.5 5:.5 4:.5 2:1 | #3:1.5 2:.5 5,:2",v=84);s.S('0m 8 10 0m',80,"5:.5 5:.5 r:.5 5:.5 4:.5 3:.5 5:1 | 1':.5 7:.5 r:.5 6:.5 3':2 | 2':.5 7:.5 4:.5 7:.5 2':1 4':1 | 3':2 1':1 r:1",v=84,voz2=80,ter=-2,corte=1)
    return s.S('8 10 0m 0m 8 10 7 7_7',62,"3:1.5 4:.5 6:1 5:1 | 4:1.5 5:.5 7:1 6:1 | 5:1 3:.5 4:.5 5:2 | r:4 | 1':1.5 7:.5 6:1 3:1 | 2':1.5 1':.5 7:1 4:1 | 5:1 #7:1 2':1 #7:1 | 4':3 r:1",corte=1)
# ============================================================ MAZMORRAS
@tema('d_agua',1)
def f():
    s=T(80,0,'men',bat='pasos',bajo=(43,'larga'),comp=(108,'arp8',60,58),col=(52,44))
    s.S('0m 8 5m 7',73,"5:2 r:.5 4:.5 3:.5 2:.5 | 3:2 1:2 | 4:1.5 3:.5 2:1 1:1 | #7,:3 r:1");s.S('0m 8 1 7',73,"5:2 r:.5 1':.5 7:.5 5:.5 | 6:2 3:2 | b2:1 4:1 6:1 5:.5 4:.5 | 5:3 r:1",voz2=8);return s.S('0m 1 0m 1 0m 8 5m 7',12,"1:.5 3:.5 5:.5 3:.5 1':1 5:1 | b2:.5 4:.5 6:.5 4:.5 b2':1 6:1 | 1:.5 3:.5 5:.5 3:.5 1':1 5:1 | 6:2 4:2 | 5:.5 3:.5 1:.5 3:.5 5:2 | 6:.5 3:.5 1:.5 3:.5 6:2 | 4:.5 1:.5 6,:.5 1:.5 4:2 | 5:1 #7:1 2':2")
@tema('d_raices',1)
def f():
    s=T(92,2,'dor',bat='bao',bajo=(32,'moro'),comp=(45,'arp8',50,58),col=(49,38));s.vol['bat']=.7
    s.S('0m 0m 5 5',70,"1:.5 1:.5 5:1 4:.5 3:.5 4:1 | 3:.5 2:.5 1:1 7,:2 | 1:.5 1:.5 6:1 5:.5 4:.5 5:1 | 4:.5 2:.5 1:1 6,:2");s.S('0m 3 5 0m',71,"5:1 6:.5 5:.5 3:1 1:1 | 7:1 6:.5 5:.5 3:2 | 6:1 5:.5 4:.5 2:1 4:1 | 5:3 r:1",voz2=70,ter=-2);return s.S('10 5 10 0m',77,"2':1 1':.5 7:.5 4:2 | 1':1 7:.5 6:.5 4:2 | 7:1 6:.5 5:.5 4:.5 3:.5 2:1 | 1:3 r:1",corte=1)
@tema('d_cueva',1)
def f():
    s=T(76,7,'hij',bat='misterio',bajo=(58,'larga'),comp=(45,'neg',48,48),col=(48,40))
    s.S('0m 1 0m 10m',69,"1:1 r:.5 2:.5 1:.5 7,:.5 1:1 | 2:1 r:.5 4:.5 3:.5 2:.5 1:1 | 5:1 r:.5 6:.5 5:.5 4:.5 3:1 | 2:.5 1:.5 7,:3");s.S('0m 1 8 7m',69,"5:1.5 6:.5 5:1 1':1 | b2':1.5 1':.5 6:2 | 5:.5 6:.5 3:1 6:.5 5:.5 3:1 | 2:4",voz2=70);return s.S('5m 0m 1 0m',47,"1:.5 1:.25 1:.25 5,:1 1:2 | 1:.5 1:.25 1:.25 5,:1 1:2 | 2:.5 2:.25 2:.25 6,:1 2:2 | 1:.5 1:.25 1:.25 5,:1 1:2",oc=-1,voz2=52)
@tema('d_barco',1)
def f():
    s=T(104,9,'men',3,bat='seis',bajo=(32,'seis'),comp=(21,'seis',55,46),col=(48,36));s.vol['bat']=.6
    s.S('0m 0m 5m 0m 8 0m 7 7',22,"1:1 3:.5 5:1 3:.5 | 1':1.5 7:.5 5:1 | 6:1 4:.5 1:1 4:.5 | 5:3 | 6:1 3:.5 6:1 1':.5 | 5:1.5 3:.5 1:1 | 2:1 #3:.5 5:1 4:.5 | #3:2 r:1");s.S('0m 0m 5m 0m 8 3 7 0m',40,"1:1 3:.5 5:1 3:.5 | 1':1.5 2':.5 3':1 | 4':1 1':.5 6:1 1':.5 | 5:3 | 6:1 5:.5 3:1 6:.5 | 5:1 7:.5 5:1 3:.5 | 2:1 4:.5 #7,:1 2:.5 | 1:2 r:1",voz2=22,ter=-2);return s.S('8 10 0m 0m 8 10 7 7',60,"6:3 | 7:3 | 1':2 5:1 | 3:3 | 6:3 | 2':3 | #7:3 | 5:2 r:1",corte=1)
@tema('d_fuerte',1)
def f():
    s=T(100,2,'arm',bat='militar',bajo=(43,'baj'),comp=(45,'neg',50,52),col=(48,40));s.vol['bat']=.45
    s.S('0m 7 0m 7',57,"1:.75 1:.25 1:1 5,:2 | 2:.75 2:.25 2:1 5,:2 | 3:.75 3:.25 3:1 2:.5 1:.5 5,:1 | 7,:3 r:1");s.S('0m 5m 7 0m',56,"5:.75 5:.25 5:1 1':1 5:1 | 6:.75 5:.25 4:1 1:2 | 7,:.75 2:.25 4:1 6:.5 5:.5 4:1 | 3:3 r:1",voz2=57,ter=-2,corte=1);return s.S('8 3 5m 7',71,"3:1 6:1 1':1.5 7:.5 | 5:1.5 4:.5 3:2 | 4:1 6:1 5:.5 4:.5 3:.5 2:.5 | 7,:3 r:1",voz2=68)
@tema('d_hundida',1)
def f():
    s=T(72,4,'lid',bat=None,bajo=(35,'larga'),comp=(8,'arp8',60,50),col=(91,52))
    s.S('0_M7 2 0_M7 2',79,"5:2 3:1 4:1 | #4:3 6:1 | 7:2 5:1 3:1 | 2:4");s.S('9_m7 11m 0_M7 2',79,"1':2 7:1 5:1 | 6:2 2:2 | 3:1 5:1 7:1 2':1 | 1':4",voz2=52);return s.S('5_m7 0_M7 5_m7 7',11,"b6:1 1':1 b3':2 | 7:1 5:1 3:2 | b6:1 5:1 4:1 1:1 | 2:4".replace('b6','6').replace("b3'","3'"),bat='misterio')
@tema('d_espejo',1)
def f(): # vals que cojea: cinco tiempos
    s=T(132,1,'arm',5,bat=None,bajo=(32,'cinco'),comp=(10,'arp8',62,54),col=(44,38))
    s.S('0m 5m 7 0m',10,"1:1.5 5:.5 4:.5 3:.5 5:2 | 6:1.5 5:.5 4:3 | 7,:1.5 4:.5 3:.5 2:.5 4:2 | 3:1.5 1:.5 5,:3");s.S('0m 1 7 0m',71,"5:1.5 1':.5 7:.5 6:.5 5:2 | b2':1.5 1':.5 6:3 | 7:1 5:1 4:1 2:2 | 1:5",voz2=10);return s.S('8 3 1 7',71,"1':2 6:1 3:2 | 5:2 3:1 7,:2 | b2:1 4:1 6:1 5:1 4:1 | 2:5",voz2=11,ter=2)
@tema('d_sello',1)
def f():
    s=T(88,2,'men',bat='half',bajo=(43,'ocho'),comp=(19,'pad',50,54),col=(52,60));s.vol['bat']=.7
    s.S('0m 8 1 7',52,"1:2 5:2 | 4:1 3:1 6:2 | 5:1 4:1 b2:2 | #7,:4");s.S(CA,60,A1,voz2=52);s.S('0m 3 8 7',56,"1:1.5 5:.5 4:.5 3:.5 5:1 | 7:1.5 6:.5 5:2 | 1':1 7:.5 6:.5 5:.5 4:.5 3:1 | #7,:3 r:1",voz2=60,ter=-2);return s.S('5m 0m 1 7',73,"4:1 6:1 1':2 | 5:1 3:1 1:2 | 4:1 b2:1 6,:2 | #7,:4",voz2=8)
@tema('secreto',1)
def f():
    s=T(100,0,'lid',bat='tictac',bajo=(32,'bossa'),comp=(11,'arp8',60,50),col=(49,40));s.vol['bat']=.35
    s.S('0_M7 2 0_M7 2',75,"3:.5 5:.5 7:1 #4:.5 5:.5 3:1 | 6:.5 #4:.5 2:1 r:2 | 3:.5 5:.5 1':1 7:.5 5:.5 3:1 | 2:3 r:1".replace('#4','4'));s.S('9m 2 5 7',9,"1':1 7:.5 6:.5 3:1 6:1 | 4:.5 6:.5 2':1 1':1 6:1 | b7:1 6:.5 5:.5 1':1 5:1 | 2':2 7:1 r:1",voz2=75);return s.S('0_M7 2 0_M7 7',11,"5:1 7:.5 1':.5 3':2 | 2':1 1':.5 7:.5 6:2 | 5:.5 3:.5 7:.5 5:.5 1':1 7:1 | 6:1 5:1 2:2",voz2=75)
# ============================================================ JEFES
def jefe(n,bpm,ton,modo,A,B,ca,cb,v=56,w=61,bat='jefe',comp=(48,'trem',50,58),bajo=(38,'jefe'),col=(52,44),bpb=4,intro=None):
    @tema(n)
    def f():
        s=T(bpm,ton,modo,bpb,bat=bat,bajo=bajo,comp=comp,col=col)
        if intro:s.S(intro[0],58,intro[1],voz2=57,bat='marcha' if bpb==4 else 'seis')
        s.S(ca,v,A,voz2=w,ter=-2,v=108);s.S(cb,60,B,voz2=48);s.S(ca,v,A,voz2=57,ter=2 if v!=56 else -2,v=112,comp=(19,'arp',50,50));s.S(cb,v,B,voz2=61 if v!=61 else 56,v=108,bat=bat,comp=comp);return s.S(ca,60,A,voz2=v,v=110,corte=1)
jefe('j_anguila',148,0,'hij',"1:.5 1:.5 2:.5 1:.5 5:1 4:.5 3:.5 | 2:.5 2:.5 3:.5 2:.5 6:1 5:.5 4:.5 | 5:.5 6:.5 5:.5 4:.5 3:.5 4:.5 3:.5 2:.5 | 1:2 7,:1 2:1","5:1.5 6:.5 5:1 1':1 | 7:1.5 6:.5 5:2 | 6:1 5:.5 4:.5 3:.5 2:.5 4:1 | 5:4",'0m 1 0m 1','0m 10m 8 1')
jefe('j_ficus',132,2,'dor',"1:.75 1:.75 3:.5 4:.75 4:.75 5:.5 | 7:.5 5:.5 4:.5 3:.5 4:1 1:1 | 1:.75 1:.75 3:.5 4:.75 4:.75 5:.5 | 6:1 5:.5 4:.5 1:2","6:1 6:.5 5:.5 4:1 1':1 | 5:1 5:.5 4:.5 3:2 | 7:1 7:.5 6:.5 5:1 2':1 | 1':3 r:1",'0m 0m 0m 5','5 0m 10 0m',v=66,w=70,bat='galope',bajo=(33,'gal'))
jefe('j_canon',140,7,'arm',"5,:.5 1:.75 1:.25 1:.5 2:.5 3:1 r:.5 | 5:.5 4:.75 3:.25 2:.5 1:.5 7,:1 r:.5 | 5,:.5 4:.75 4:.25 4:.5 3:.5 2:1 r:.5 | 3:.5 2:.5 1:.5 7,:.5 1:2","1':1 1':.5 7:.5 1':1 5:1 | 6:1 6:.5 5:.5 6:1 4:1 | 5:1 5:.5 4:.5 5:1 2:1 | 7,:1 2:1 5:2",'0m 7 5m 0m','0m 8 5m 7',bat='militar',bajo=(43,'gal'))
jefe('j_percebe',156,9,'men',"1:1 3:.5 5:.5 1':.5 5:.5 | 4:1 6:.5 5:.5 3:1 | 2:1 4:.5 6:.5 7:.5 6:.5 | 5:1.5 #3:.5 2:1","1':1.5 7:.5 6:1 | 5:1.5 3:.5 1:1 | 4:1 3:.5 2:.5 4:1 | #3:3",'0m 5m 10 7','8 0m 5m 7',v=22,w=68,bat='seisj',bajo=(33,'seis'),bpb=3,comp=(21,'seis',52,56))
jefe('j_coronel',144,4,'arm',"1:.25 1:.25 1:.5 5:1 #4:.5 5:.5 6:1 | 5:.25 5:.25 5:.5 3:1 2:.5 3:.5 1:1 | 4:.25 4:.25 4:.5 1':1 7:.5 6:.5 5:1 | 6:.5 5:.5 4:.5 2:.5 7,:2","3':1 2':.5 1':.5 7:1 5:1 | 1':1 7:.5 6:.5 5:1 3:1 | 6:1 5:.5 4:.5 3:1 6,:1 | 2:1 4:1 7,:2",'0m 0m 5m 7','3 8 5m 7',bat='galope',bajo=(43,'gal'))
jefe('j_marea',126,1,'men',"1:1 3:1 5:1 1':1 | 7:1.5 6:.5 5:1 3:1 | 6:1 5:1 4:1 3:1 | 2:1.5 1:.5 #7,:2","5:.5 6:.5 7:.5 1':.5 2':1 1':1 | 6:.5 7:.5 1':.5 2':.5 3':1 1':1 | 4':1 3':.5 2':.5 1':1 6:1 | #7:2 5:2",'0m 3 8 7','10 8 5m 7',v=60,w=56,bat='final',bajo=(38,'ocho'),comp=(46,'arp',55,56))
jefe('j_reflejo',138,3,'arm',"1:.5 5:.5 4:.5 3:.5 5:.5 3:.5 2:.5 1:.5 | 7,:.5 4:.5 3:.5 2:.5 4:.5 2:.5 1:.5 7,:.5 | 1:.5 6:.5 5:.5 4:.5 6:.5 4:.5 3:.5 1:.5 | 2:1 5:1 7:1 2':1","3':1.5 1':.5 5:2 | 2':1.5 7:.5 4:2 | 1':1.5 6:.5 3:2 | 7:1 6:1 5:1 4:1",'0m 7 8 7','3 7 8 7',v=6,w=68,bat='jefe',bajo=(38,'oct'),comp=(6,'arp',55,50))
MI="1:1 r:.5 1:.5 5:1 4:1 | 3:.5 4:.5 3:.5 2:.5 1:1 5,:1 | 6,:1 r:.5 6,:.5 4:1 3:1 | 2:.5 3:.5 2:.5 1:.5 7,:2"
HM=dict(fran=(136,4,'men',57,"1:.75 1:.25 1:.5 5,:.5 1:1 3:1 | 4:.75 4:.25 4:.5 3:.5 1:2 | 6,:.75 6,:.25 1:.5 3:.5 5:1 4:1 | 3:.5 2:.5 #7,:1 5,:2"),jose=(108,5,'mix',58,"1:1 r:.5 5,:.5 1:1 3:1 | 2:.5 1:.5 7,:.5 1:.5 5,:2 | 4:1 r:.5 1:.5 4:1 6:1 | 5:.5 4:.5 3:.5 2:.5 1:2"),joserra=(148,2,'dor',73,"5:.25 6:.25 7:.5 5:.5 3:.5 1:.5 3:.5 4:.5 5:.5 | r:.5 6:.5 4:.5 6:.5 1':1 r:1 | 7:.25 1':.25 2':.5 7:.5 5:.5 4:.5 5:.5 3:.5 1:.5 | 2:.5 4:.5 1:1 r:2"),nacho=(116,7,'men',60,"1:2 5:1 5:1 | 6:2 5:1 4:1 | 3:2 4:1 5:1 | 2:3 5,:1"),joaquin=(168,9,'men',13,"1:.25 2:.25 3:.25 4:.25 5:.5 5:.5 1':.5 5:.5 3:.5 5:.5 | 4:.25 5:.25 6:.25 7:.25 1':.5 1':.5 6:.5 4:.5 1:1 | 3:.25 4:.25 5:.25 6:.25 7:.5 7:.5 5:.5 3:.5 5:1 | #7:.5 5:.5 2:.5 5:.5 #7:1 5:1"))
HC=dict(fran='0m 5m 8 7',jose='0 7m 5 0',joserra='0m 5 0m 10',nacho='0m 8 3 7',joaquin='0m 5m 3 7')
for h,(b,t,mo,v,m) in HM.items():jefe('j_g_'+h,b,t,mo,m,MI if mo!='mix' else m.replace(',',''),HC[h],'0m 0m 5m 7' if mo!='mix' else HC[h],v=v,w=61 if h!='joserra' else 71,bat=dict(fran='jefe',jose='heroe',joserra='rumba',nacho='militar',joaquin='rapido')[h],bajo=(38,dict(fran='gal',jose='marcha',joserra='moro',nacho='ocho',joaquin='oct')[h]))
@tema('j_mini')
def f():return T(140,2,'men',bat='jefe',bajo=(38,'jefe'),comp=(48,'trem',50,56),col=(52,40)).S('0m 0m 5m 7',57,MI,voz2=61).S('8 10 0m 7',56,"6:1.5 5:.5 3:1 6:1 | 7:1.5 6:.5 4:1 7:1 | 1':1 7:.5 5:.5 3:2 | 2:.5 3:.5 2:.5 1:.5 #7,:2",voz2=60,ter=-2,corte=1)
@tema('j_mohamed')
def f(): # el motivo de los cinco, del reves: el sexto de la foto
    s=T(128,9,'arm',bat='jefe',bajo=(43,'gal'),comp=(48,'trem',50,54),col=(52,50))
    s.S('0m 8 5m 7',68,"5:1 3:.5 4:.5 5:.5 1:1.5 | 7,:2 2:.5 4:1.5 | 3:1 1:.5 6,:.5 1:.5 3:1.5 | 2:4",bat=None,bajo=(43,'larga'),comp=(46,'arp8',55,54))
    s.S('0m 8 5m 7',111,"5:1 3:.5 4:.5 5:.5 1':1.5 | 7:1 6:.5 5:.5 6:2 | 4:1 6:.5 5:.5 4:.5 3:.5 1:1 | 2:1 4:1 7,:2",v=92,voz2=68,corte=1);s.S('0m 5m 7 0m',56,"5:1 3:.5 4:.5 5:.5 1':1.5 | 6:1 5:.5 4:.5 1':2 | 7:1 6:.5 5:.5 4:.5 2:.5 7,:1 | 1:3 r:1",voz2=60,ter=-2)
    return s.S('8 3 5m 7',40,"1':1.5 7:.5 6:1 3:1 | 5:1.5 4:.5 3:2 | 4:1 6:1 1':1 3':1 | 2':2 7:2",voz2=73,corte=1)
@tema('j_relojero')
def f(): # tres y diecisiete: tictac y organo
    s=T(120,0,'arm',bat='tictac',bajo=(43,'ocho'),comp=(19,'arp8',55,50),col=(52,52))
    s.S('0m 0m 7 7',14,"1:1 5:1 1':1 5:1 | 3:1 5:1 1':2 | 7,:1 4:1 7:1 4:1 | 2:1 5:1 7:2",comp=(9,'arp8',72,40));s.S('0m 8 5m 7',19,"1':.5 7:.5 1':.5 5:.5 6:.5 5:.5 4:.5 3:.5 | 6:.5 5:.5 6:.5 3:.5 4:.5 3:.5 2:.5 1:.5 | 4:.5 3:.5 4:.5 1:.5 2:.5 1:.5 7,:.5 6,:.5 | 7,:1 2:1 5:1 4:1",bat='final',voz2=48)
    s.S('0m 3 8 7',56,"1:1.5 5:.5 4:.5 3:.5 5:1 | 5:1.5 4:.5 3:2 | 6:1 5:.5 4:.5 3:.5 1:.5 6,:1 | 7,:3 r:1",bat='final',voz2=61,ter=-2);return s.S('5m 0m 1 7',19,"6:1 4:1 1':1 6:1 | 5:1 3:1 1':1 5:1 | 6:1 4:1 b2':1 6:1 | 7:1 5:1 2':1 4':1",bat='jefe',voz2=56,corte=1)
@tema('j_umbral')
def f(): # el final: el tema de los cinco contra todo
    s=T(146,2,'men',bat='final',bajo=(38,'jefe'),comp=(48,'trem',50,56),col=(52,62))
    s.S('0m 1 0m 1',58,"1:3 b2:1 | 1:2 7,:2 | 1:3 b2:1 | 4:2 b2:2",voz2=57);s.S('0m 8 1 7',52,"5:2 1':2 | 6:2 3:2 | 4:2 b2:2 | #7,:4",voz2=56,ter=0);s.S(CA,56,A1,voz2=61,ter=-2,v=112);s.S('0m 3 8 7',56,"1:1.5 5:.5 4:.5 3:.5 5:1 | 7:1.5 6:.5 5:2 | 1':1 7:.5 6:.5 5:.5 4:.5 3:1 | #7,:3 r:1",voz2=61,ter=-2,v=112,corte=1)
    s.S('3 10 8 10',60,B1,voz2=48,comp=(46,'arp',55,56));return s.S('8 3 5m 7',56,"6:.5 5:.5 6:1 1':1.5 6:.5 | 7:.5 6:.5 5:1 3:2 | 4:.5 5:.5 6:1 1':.5 2':.5 4':1 | #7:3 r:1",voz2=60,ter=-2,v=114,corte=1)
CAL=dict(titulo=0,creditos=0,casa=0) # los que no se repiten en segunda vuelta
def hazlo(n):
    f,pel,fin=TE[n];s=f();dos=0 if fin or n in('titulo','creditos') or n.startswith('j_g_') or s.b*s.bpb*60/s.bpm>58 else 1;ca,N,tot=mezcla(s,dos,n);je=n.startswith('j_') or n in('titulo','desafio','victoria');a,b=master(ca,N,-15.5 if je else -17.5,fin)
    if fin:a,b=(x[:int(N+2.6*SR)] for x in(a,b));w=np.linspace(1,0,int(1.6*SR))[:,None]**1.5;a[-len(w):]*=w;b[-len(w):]*=w
    if pel:
        guarda(f'{OUT}/m_{n}.ogg',a,.6);guarda(f'{OUT}/m_{n}_b.ogg',b,1.4);y=peligro(s);assert abs(len(y)*(1+dos)-len(a))<4,(len(y),len(a));guarda(f'{OUT}/m_{n}_p.ogg',y,-.4)
    else:guarda(f'{OUT}/m_{n}.ogg',a+b,2.)
    x=a+b;ba=bandas(x);m=0;co=np.corrcoef(x[:,0],x[:,1])[0,1]
    return n,round(len(x)/SR),'%-12s %3ds LUFS %.1f pico %.2f cresta %.1f dB  bandas %s  estereo %.2f  a/b %.1f'%(n,len(x)/SR,lufs(x),np.abs(x).max(),20*np.log10(np.abs(x).max()/np.sqrt((x**2).mean())),' '.join('%4.0f'%(q-m) for q in ba),co,lufs(a)-lufs(b))
if __name__=='__main__':
    from multiprocessing import Pool
    import musica,musica2;TE=musica.TE;hazlo=musica.hazlo # la segunda cara se apunta en el modulo importado
    os.makedirs(OUT,exist_ok=True);N=sys.argv[1:] or list(TE)
    with Pool(int(os.environ.get('PROC','2'))) as p:
        t=0
        for n,l,i in p.imap_unordered(hazlo,N):t+=l;print(i,flush=True)
    print('\ntemas',len(N),'segundos',t)
