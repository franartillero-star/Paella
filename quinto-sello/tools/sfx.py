"""Efectos de sonido de consola de 16 bits, sintetizados desde cero (numpy). uso: sfx.py"""
import numpy as np,subprocess,os
from scipy.signal import butter,sosfilt,fftconvolve
SR=32000;O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../game/audio');R=np.random.default_rng(7)
T=lambda d:np.arange(int(d*SR))/SR
nz=lambda d:R.standard_normal(int(d*SR))
def bp(x,a,b):return sosfilt(butter(2,[max(a,15)/(SR/2),min(b,15000)/(SR/2)],'band',output='sos'),x)
def lp(x,f):return sosfilt(butter(2,min(f,15000)/(SR/2),'low',output='sos'),x)
E=lambda d,k,a=.002:(1-np.exp(-T(d)/a))*np.exp(-T(d)*k)
def sw(d,a,b,k=1.):t=T(d)/d;return np.sin(2*np.pi*np.cumsum(a*(b/a)**(t**k))/SR)
def sq(d,a,b=None,w=.5):b=b or a;t=T(d)/d;return np.where((np.cumsum(a*(b/a)**t)/SR)%1<w,1.,-1.)*.6 # onda cuadrada de toda la vida
def mix(*a):
    o=np.zeros(max(map(len,a)));[o.__setitem__(slice(0,len(x)),o[:len(x)]+x) for x in a];return o
def at(x,t):return np.r_[np.zeros(int(t*SR)),x]
def eco(x,ms=95,w=.35,n=4):
    d=int(ms/1000*SR);o=np.r_[x,np.zeros(d*n)]
    for i in range(1,n+1):o[i*d:i*d+len(x)]+=lp(x,3600)*w**i
    return o
def nota(f,d,k=6,w=.25):return lp(sq(d,f,w=w),6000)*E(d,k)*.6+np.sin(2*np.pi*f*T(d))*E(d,k)*.6
def camp(f,d=.9,k=5.):return sum(a*np.sin(2*np.pi*f*m*T(d))*E(d,k*(1+.3*i)) for i,(m,a) in enumerate(((1,1),(2.01,.5),(3.02,.3),(5.4,.15))))
def arp(N,dt,d=.4,k=7,g=nota):return mix(*[at(g(f,d,k),i*dt) for i,f in enumerate(N)])
def golpe(d=.2,f=150,k=22,cr=1.):return mix(sw(d,f*2.2,f*.42,.5)*E(d,k),bp(nz(d),700,3800)*E(d,60)*cr*.8,bp(nz(.03),2500,9000)*E(.03,140)*.6)
def aire(d,a,b,p=2.2):return bp(nz(d),a,b)*np.sin(np.pi*T(d)/d)**p
def boom(d=.8,f=110,k=5):return np.tanh(2.8*mix(sw(d,f,28,.4)*E(d,k)*1.8,bp(nz(d),80,1900)*E(d,k*1.4),at(bp(nz(.3),1200,8000)*E(.3,14)*.5,.01)))
def gru(d,a,b):
    t=T(d);f=np.interp(t,[0,d*.15,d],[a*.8,a*1.25,b])*(1+.3*lp(nz(d),18));ph=2*np.pi*np.cumsum(f)/SR;s=sum(np.sin(ph*k+k)/k**.6 for k in range(1,18))*(1+.8*np.sin(ph*.5))*.4+bp(nz(d),200,2600);return np.tanh(bp(s,180,2600)*np.interp(t,[0,.07,d*.6,d],[0,1,.85,0])*2.5)
hz=lambda n:440*2**((n-69)/12)
S={}
S['tajo1']=lambda:aire(.17,1600,8000)+sq(.17,900,300)*E(.17,24)*.12;S['tajo2']=lambda:aire(.17,2000,9500)+sq(.17,1100,380)*E(.17,24)*.12
S['tajo3']=lambda:mix(aire(.26,1100,8000),sq(.26,700,180)*E(.26,14)*.2);S['cargado']=lambda:eco(arp([hz(76),hz(83)],.05,.3,9),80,.3)
S['giro']=lambda:mix(aire(.42,700,6000,1.2),sq(.42,300,900)*E(.42,7)*.2,at(aire(.2,1500,9000),.18));S['alza']=lambda:sq(.22,160,420)*E(.22,6)*.5+aire(.22,400,2400)*.5
S['mazazo']=lambda:eco(boom(.5,130,8),70,.25,2);S['embiste']=lambda:mix(sq(.32,90,60)*E(.32,6)*.5,aire(.32,250,1800,1.4));S['escudo']=lambda:mix(camp(620,.35,12)*.5,golpe(.12,260,34)*.6);S['esprint']=lambda:mix(sq(.3,260,1200,)*E(.3,7)*.35,aire(.3,1200,8000,1.2)*.7)
S['esquiva']=lambda:aire(.22,900,5000)+sw(.22,300,900)*E(.22,12)*.25;S['salto']=lambda:sq(.2,220,620)*E(.2,10)*.5;S['levanta']=lambda:sq(.14,240,480)*E(.14,14)*.5;S['lanza']=lambda:aire(.2,600,4200)
S['golpe1']=lambda:np.tanh(golpe(.16,190,26)*2);S['golpe2']=lambda:np.tanh(golpe(.22,140,18,1.2)*2.6);S['golpe3']=lambda:np.tanh(golpe(.32,100,12,1.3)*3);S['contra']=lambda:eco(mix(camp(1318,.6,7),golpe(.2,130,16)*1.2),70,.35);S['para']=lambda:mix(camp(1050,.3,14)*.7,golpe(.09,300,40)*.7)
S['dolor']=lambda:np.tanh(mix(sq(.24,420,110)*E(.24,9)*.8,golpe(.14,160,24)*.8)*1.6);S['cae_h']=lambda:arp([hz(n) for n in(67,63,60,55,48)],.13,.35,7);S['muere']=lambda:mix(sq(.3,620,90)*E(.3,7)*.6,at(aire(.25,500,5000),.08));S['mata']=S['muere']
S['paso']=lambda:bp(nz(.05),250,1400)*E(.05,70);S['agua']=lambda:mix(bp(nz(.14),600,4200)*E(.14,24)*.6,sw(.1,420,900)*E(.1,26)*.4);S['chapuzon']=lambda:eco(mix(bp(nz(.6),400,6500)*E(.6,8,.02),*[at(sw(.07,500,1300)*E(.07,30)*.3,R.uniform(.1,.5)) for _ in range(9)]),90,.25,2)
S['caida']=lambda:sw(.75,900,90)*E(.75,2.2)*.6+sq(.75,900,90)*E(.75,2.4)*.12;S['cae']=lambda:golpe(.14,120,24,.6);S['no']=lambda:mix(sq(.1,150)*E(.1,8)*.5,at(sq(.16,110)*E(.16,8)*.5,.1))
S['gaviota']=lambda:mix(*[at((np.sin(2*np.pi*np.cumsum(np.interp(T(.2),[0,.05,.2],[1500,2300,1300]))/SR)+.4*np.sin(4*np.pi*np.cumsum(np.interp(T(.2),[0,.05,.2],[1500,2300,1300]))/SR))*np.sin(np.pi*T(.2)/.2)*.5,i*.24) for i in range(3)])
S['puas']=lambda:arp([hz(n) for n in(84,87,91)],.025,.12,22);S['escupe']=lambda:mix(sq(.16,520,160)*E(.16,14)*.5,aire(.12,500,3000)*.5);S['raiz']=lambda:np.tanh(bp(nz(.35),120,900)*E(.35,8)*3)+sq(.35,70,130)*E(.35,7)*.3;S['tac']=lambda:nota(hz(72),.06,50);S['piedra']=lambda:mix(golpe(.14,240,28,1.3),bp(nz(.1),900,4000)*E(.1,34)*.6)
S['alarma']=lambda:mix(*[at(sq(.16,hz(76 if i%2==0 else 71))*E(.16,3)*.5,i*.17) for i in range(4)]);S['bocina']=lambda:mix(bp(sq(.14,392)+sq(.14,494),300,3200),at(bp(sq(.4,392)+sq(.4,494),300,3200),.2))*.6;S['bus']=lambda:mix(S['bocina'](),lp(np.tanh(sq(1.2,62,85)+nz(1.2)*.3),700)*np.sin(np.pi*T(1.2)/1.2))
S['bote']=lambda:sw(.14,300,140)*E(.14,16);S['sombra']=lambda:eco(sq(.35,150,75,w=.2)*E(.35,5)*.4+aire(.35,200,1400)*.6,110,.4);S['magia']=lambda:eco(arp([hz(n) for n in(72,76,80,84)],.035,.2,12),80,.4);S['tin']=lambda:camp(1568,.4,10);S['boom']=lambda:boom()
S['rayo']=lambda:np.tanh(bp(nz(.4),900,9000)*np.repeat(R.random(int(.4*SR)//160+1)>.4,160)[:int(.4*SR)]*E(.4,7)*2+sq(.4,1400,120)*E(.4,9)*.5);S['fiu']=lambda:sw(.22,1500,500)*np.sin(np.pi*T(.22)/.22)*.5+aire(.22,2000,9000)*.4;S['engancha']=lambda:mix(golpe(.08,400,40),at(camp(880,.2,18)*.5,.03));S['refleja']=lambda:eco(mix(camp(1760,.4,9),sq(.2,500,1500)*E(.2,12)*.3),70,.35,3)
S['ruge']=lambda:gru(.9,95,58);S['canon']=lambda:eco(boom(.6,150,7),110,.25,2);S['apagon']=lambda:sq(.7,440,40)*E(.7,3)*.5;S['tiempo']=lambda:mix(*[at(nota(hz(79 if i%2 else 84),.08,40),i*.14) for i in range(5)],sw(.8,1200,140)*E(.8,3)*.3);S['invoca']=lambda:eco(arp([hz(n) for n in(48,54,60,66)],.07,.35,6),120,.4);S['rompe']=lambda:mix(boom(.35,170,10)*.7,*[at(camp(R.uniform(1200,3600),.12,26)*.4,R.uniform(0,.2)) for _ in range(9)])
S['chispazo']=lambda:np.tanh(bp(nz(.18),1500,10000)*np.repeat(R.random(int(.18*SR)//90+1)>.5,90)[:int(.18*SR)]*3)*E(.18,9);S['hielo']=lambda:eco(mix(arp([hz(n) for n in(91,96,103)],.03,.25,12,camp)*.7,bp(nz(.2),3000,11000)*E(.2,18)*.4),70,.3,2);S['cana']=lambda:mix(aire(.2,1500,7000),at(sq(.2,900,1300,.2)*E(.2,9)*.15,.1));S['nervio']=lambda:arp([hz(76),hz(83)],.05,.2,12);S['coge']=lambda:nota(hz(79),.1,26);S['duro']=lambda:mix(nota(hz(83),.07,20),at(nota(hz(88),.25,11),.06))
S['olla']=lambda:mix(golpe(.1,300,30),*[at(camp(R.uniform(700,2400),.1,34)*.4,R.uniform(0,.12)) for _ in range(8)]);S['puerta']=lambda:mix(golpe(.25,90,12,.5),at(sq(.2,120,180)*E(.2,10)*.2,.02));S['cerrojo']=lambda:mix(S['tac'](),at(golpe(.18,160,18),.1),at(camp(980,.3,12)*.5,.14));S['cofre']=lambda:mix(golpe(.2,140,16,.5),at(arp([hz(n) for n in(60,64,67,72)],.06,.3,8),.08))
S['secreto']=lambda:eco(arp([hz(n) for n in(69,74,73,77,76,81,80,86)],.075,.28,9),110,.35);S['resuelto']=lambda:eco(arp([hz(n) for n in(62,69,67,65,69,74)],.09,.35,7),110,.35);S['tesoro']=lambda:eco(mix(arp([hz(n) for n in(62,66,69,74,78)],.10,.3,6),at(mix(*[nota(hz(n),1.1,2.2) for n in(74,78,81,86)])*.6,.52)),130,.35)
S['fuego']=lambda:bp(nz(.4),200,3000)*np.interp(T(.4),[0,.05,.4],[0,1,0])**1.5;S['mecha']=lambda:bp(nz(.35),3000,11000)*np.repeat(R.random(int(.35*SR)//300+1)*.7+.3,300)[:int(.35*SR)]*.6;S['cristal']=lambda:eco(camp(1976,.8,5)*.6+camp(2637,.8,6)*.4,120,.4);S['viento']=lambda:bp(nz(.8),300,1600)*np.sin(np.pi*T(.8)/.8)**1.5+bp(nz(.8),1600,5000)*np.sin(np.pi*T(.8)/.8)**3*.4
S['clic']=lambda:mix(golpe(.05,500,60),at(nota(hz(67),.08,30)*.7,.03));S['desagua']=lambda:mix(lp(nz(1.6),500)*4*np.sin(np.pi*T(1.6)/1.6),*[at(sw(.09,300,900)*E(.09,24)*.4,R.uniform(.1,1.4)) for _ in range(16)]);S['arrastra']=lambda:np.tanh(bp(nz(.32),90,900)*np.sin(np.pi*T(.32)/.32)*2.5);S['descansa']=lambda:eco(arp([hz(n) for n in(74,69,71,66,67,62)],.17,.5,4),150,.35)
S['goma']=lambda:mix(sw(.13,280,900)*E(.13,14)*.7,aire(.1,1500,6000)*.3);S['come']=lambda:mix(*[at(bp(nz(.07),700,4500)*E(.07,45)*.6,i*.12) for i in range(3)],at(arp([hz(76),hz(81)],.06,.3,8),.36));S['menu']=lambda:nota(hz(76),.06,34);S['abre']=lambda:arp([hz(69),hz(76)],.04,.15,16);S['cierra']=lambda:arp([hz(76),hz(69)],.04,.15,16);S['texto']=lambda:nota(hz(64),.028,60)*.7
S['relevo']=lambda:mix(aire(.18,900,5000)*.5,arp([hz(62),hz(69),hz(74)],.04,.2,12));S['dimension']=lambda:eco(mix(sw(1.1,140,1600,.6)*np.sin(np.pi*T(1.1)/1.1)*.4,arp([hz(n) for n in(62,69,68,65,69,65,64,60)],.09,.5,5,camp)*.5,aire(1.1,400,6000,1.5)*.5),140,.45);S['portal']=lambda:eco(sq(.35,300,1800,w=.2)*np.sin(np.pi*T(.35)/.35)*.35+aire(.35,800,6000)*.4,80,.4)
S['pinchos']=lambda:mix(golpe(.06,600,50),aire(.1,2500,9000)*.6);S['victoria_c']=lambda:eco(mix(arp([hz(n) for n in(62,62,62,69)],.11,.3,6),at(mix(*[nota(hz(n),1.4,1.8) for n in(66,69,74,78)])*.6,.46)),130,.35);S['mision']=lambda:eco(arp([hz(n) for n in(74,78,81)],.09,.4,6),110,.35);S['compra']=lambda:mix(S['duro'](),at(S['duro'](),.12));S['capitulo']=lambda:eco(mix(boom(.9,90,4)*.6,at(mix(*[nota(hz(n),1.3,2) for n in(50,57,62,65)])*.6,.1),at(nota(hz(69),1.,2.5)*.6,.55)),150,.4)
S['salta']=S['salto'];S['roba']=lambda:arp([hz(n) for n in(79,76,72,69)],.05,.14,16);S['trueno']=lambda:np.tanh(lp(nz(2.),240)*6*np.interp(T(2.),[0,.04,.5,.7,2.],[0,1,.5,.8,0]))
if __name__=='__main__':
    os.makedirs(O,exist_ok=True)
    for k,f in S.items():
        R=np.random.default_rng(sum(map(ord,k))*31);x=np.asarray(f(),float);x=np.round(x/np.abs(x).max()*.88*1024)/1024;x[-300:]*=np.linspace(1,0,300)
        p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-c:a','libvorbis','-q:a','2',f'{O}/{k}.ogg'],stdin=subprocess.PIPE);p.communicate((x*32767).astype('<i2').tobytes())
    print(len(S))
