"""Voces originales en espanol: sintesis de voz libre (SVOX Pico, es-ES) y timbre propio por personaje con WORLD.
uso: voces.py [ids...]   genera gritos (v_*), locutor (n_*) y los dialogos leidos de story.gd (t_*)"""
import sys,os,re,subprocess,hashlib,tempfile,numpy as np,pyworld as pw
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,resample_poly
A=os.path.dirname(os.path.abspath(__file__));OUT=A+'/../game/audio'
# tono, formantes (<1 mas grande), velocidad, entonacion, aspereza, aire
P=dict(fran=(.50,.82,1.0,1.35,.55,.0),joserra=(.60,.90,1.05,1.2,.12,.15),nacho=(.45,.79,.92,1.05,.25,.0),jose=(.42,.76,.88,1.1,.35,.0),joaquin=(.72,.93,1.28,1.6,.15,.05),mimoun=(.54,.86,1.02,1.4,.2,.05),habiba=(.84,.95,.96,1.25,.2,.05),joni=(.68,.91,1.16,1.55,.4,.0),issa=(.58,.85,1.04,1.25,.1,.05),samuel=(.55,.88,.98,1.1,.05,.1),vijay=(.62,.89,1.08,1.35,.1,.0),casero=(.48,.84,.94,1.45,.3,.1),N=(.47,.83,1.0,1.4,.35,.0))
G=dict(fran=['¡Toma ya!','¡Jaa!','¡Ay, coño!','¿Eso es todo?','¡A volumen máximo!','¡Se acabó el concierto!','¡Aaaah!','¡Otra, otra!'],
joserra=['¡Uy!','¡Hop!','¡Oye!','¡Que no me ves!','¡Ahora sí!','¡Esta va por mí!','¡No puede seeer!','¡Y yo sin despeinarme!'],
nacho=['¡Venga!','¡Uhm!','¡Uf!','Aquí no pasa nadie.','¡Ladrillo a ladrillo!','¡Cuidado con la obra!','¡Me agrieto!','Obra terminada.'],
jose=['¡Hala!','¡Hum!','¡Ay, mi barriga!','¿Hay bocadillo?','¡Documentación!','¡Queda usted detenido!','¡Mi siestaaa!','¡A comer!'],
joaquin=['¡Ya, ya, ya!','¡Zas!','¡Ay, ay!','¡Más rápido!','¡A tope!','¡Me voy de la luz!','¡Cortocircuitooo!','¡Siguiente, siguiente!'],
mimoun=['¡Toma té!','¡Eh!','¡Ay, mi espalda!','¿Cuánto me das?','¡Precio especial!','¡Última oferta, amigo!','¡Me arruinooo!','¡Trato hecho!'],
habiba=['¡Aparta!','¡Ja!','¡Ay, hijo!','Ven, que te cargo.','¡Ahí va el bulto!','¡Aquí mando yo!','¡Ay, mis riñones!','Y ahora, a casa.'],
joni=['¡Toma, primo!','¡Ea!','¡Ay, mi cara!','¿Qué miras?','¡Písale!','¡Qué fantasía!','¡Mi motooo!','¡Pa casa, crack!'],
issa=['¡Va!','¡Hey!','¡Falta!','¡Pásala!','¡Al contraataque!','¡Esta va dentro!','¡Árbitrooo!','¡Goool!'],
samuel=['¡Jaque!','¡Ah!','¡Error de cálculo!','Piénsatelo bien.','Tal como preví.','Fin de la partida.','¡Tablaaas!','Era inevitable.'],
vijay=['¡Fuera!','¡Je!','¡Ay, el mostrador!','¿Se lo envuelvo?','¡Oferta del día!','¡Todo a mitad de precio!','¡Cerramooos!','¡Seis puntos!'],
casero=['¡A pagar!','¡Ja, ja!','¡Mi traje!','Va en el recibo.','¡Con intereses!','¡A la calle!','¡Mis pisooos!','La fianza no se devuelve.'])
KEY=['ataque','golpe','dolor','burla','super','ulti','ko','victoria']
LOC=dict(asalto1='¡Asalto uno!',asalto2='¡Asalto dos!',asalto3='¡Asalto tres!',final='¡Asalto final!',lio='¡Al lío!',ko='¡A dormir!',tiempo='¡Se acabó el tiempo!',perfecto='¡Sin despeinarse!',combo='¡Menuda somanta!',guardia='¡Guardia rota!',titulo='¡Melilla, a guantazos!',elige='¡Elige luchador!',jefe='¡Llega el casero!',rival='¡Rival a la vista!',doble='¡Dos contra uno!',otra='¿Otra ronda?',premio='¡Contenido nuevo!',gana='¡Victoria!',pierde='¡Derrota!',conectado='¡Rival encontrado!')
def tts(t):
    t=t.replace('…',', ').replace('«','').replace('»','').replace('Benarroch','Benarrok').replace('Joni','Yoni').replace('Vijay','Viyei').replace('Issa','Isa').replace('Habiba','Jabiba').replace('Joserra','Joserra')
    f=tempfile.mktemp(suffix='.wav',dir='/dev/shm');subprocess.run(['pico2wave','-l','es-ES','-w',f,t],check=True);sr,x=wavfile.read(f);os.unlink(f);x=x.astype(float)/32768
    e=np.where(np.abs(x)>.012)[0];return x[max(0,e[0]-200):e[-1]+600]
def warp(M,k): # desplaza formantes
    n=M.shape[1];s=np.clip(np.arange(n)/k,0,n-1);i=s.astype(int);j=np.minimum(i+1,n-1);w=s-i;return M[:,i]*(1-w)+M[:,j]*w
def voz(who,t,grito=0.):
    f,fo,sp,en,ro,ai=P[who];x=tts(t);fs=16000;f0,tt=pw.harvest(x,fs,f0_floor=90,f0_ceil=420);S=pw.cheaptrick(x,f0,tt,fs);Ap=pw.d4c(x,f0,tt,fs)
    v=f0>0;m=np.exp(np.log(f0[v]).mean()) if v.any() else 200.;g=np.zeros_like(f0);g[v]=m*(f0[v]/m)**(en*(1+.35*grito))*f*(1+.38*grito)
    if grito:
        n=len(g);g*=1+.10*np.sin(np.pi*np.linspace(0,1,n));fr=np.linspace(0,1,S.shape[1]);S=S*(1+7*grito*fr**.8)[None]  # mas esfuerzo: espectro mas abierto
    if ro:g*=1+ro*.05*np.random.default_rng(len(t)).standard_normal(len(g))
    S=np.maximum(warp(S,fo),1e-16);Ap=np.clip(warp(Ap,fo)+ai*.35,1e-5,1-1e-5)
    C=np.ascontiguousarray;y=pw.synthesize(C(g),C(S),C(Ap),fs,5./(sp*(1+.06*grito)));y=resample_poly(y,3,2);sr=24000 # brillo
    a=sosfilt(butter(2,3200/(sr/2),'high',output='sos'),np.tanh(y*6));y=y/np.abs(y).max();y=y+a/np.abs(a).max()*(.05+.07*grito)
    y=sosfilt(butter(2,75/(sr/2),'high',output='sos'),y);d=1.3+ro*2.2+grito*1.4;y=np.tanh(y/np.abs(y).max()*d);e=np.sqrt(sosfilt(butter(1,12/(sr/2),output='sos'),y**2).clip(1e-6));y=y*np.minimum(1.6,(.3/(e+.02)))**.4
    r=np.random.default_rng(1).standard_normal(int(.16*sr))*np.exp(-np.arange(int(.16*sr))/sr*26);r=r/np.sqrt((r**2).sum());y=np.r_[y,np.zeros(len(r))];y=y+np.convolve(y,r)[:len(y)]*(.10+.06*grito);n=len(y);y[-300:]*=np.linspace(1,0,300);return sr,y/np.abs(y).max()*.92
def guarda(n,sr,y,q=2):
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','s16le','-ar',str(sr),'-ac','1','-i','-','-c:a','libvorbis','-q:a',str(q),f'{OUT}/{n}.ogg'],stdin=subprocess.PIPE);p.communicate((y*32767).astype('<i2').tobytes())
def alarga(t):return t
def trabajos():
    import json;J=[]
    for i,g in G.items():
        for k,t in zip(KEY,g):J.append((f'v_{i}_{k}',i,t,1. if k not in('burla','victoria') else .45))
        C=json.load(open(f'{A}/../game/chars/{i}.json'));vis=set()
        for m in C['mv']:
            if m['vo'] and m['vo'] not in vis:vis.add(m['vo']);J.append((f"v_{i}_{m['vo']}",i,'¡'+m['nm'].strip('¡!¿?').capitalize()+'!' if '¿' not in m['nm'] else m['nm'].capitalize(),1. if m['vo'][:2]!='sp' else .8))
    for k,t in LOC.items():J.append(('n_'+k,'N',t,.9))
    for i,g in G.items():J.append(('n_'+i,'N','¡'+{'jose':'José Polisia','joni':'El Joni','samuel':'Samuel Benarroch','casero':'Don Evaristo, el Casero','joaquin':'Joaquín'}.get(i,i.capitalize())+'!',.8))
    s=open(A+'/../game/scripts/story.gd').read();T=set()
    h=re.sub(r'"(?=[,\]\)}])','"',s)
    for w,t in re.findall(r'\["(N|[a-z]+)","((?:[^"\\]|\\.)*)"\]',s):T.add((w,t))
    for a,b,q,x,y in re.findall(r'"([a-z]+)-([a-z]+)":\["([a-z]+)","([^"]*)","([^"]*)"\]',s):T.add((q,x));T.add((b if q==a else a,y))
    v=s[s.index('const V:='):s.index('const PER')]
    for i,l in re.findall(r'(\w+)=\[(".*?")\]',v):
        for t in re.findall(r'"([^"]*)"',l):T.add((i,t))
    for w,t in sorted(T):J.append((f"t_{w}_{hashlib.md5(t.encode()).hexdigest()[:8]}",w,t,0.))
    return J
def hazlo(j):
    try:guarda(j[0],*voz(j[1],j[2],j[3]));return j[0]
    except Exception as e:return f'ERROR {j} {e!r}'
if __name__=='__main__':
    from multiprocessing import Pool
    J=[j for j in trabajos() if len(sys.argv)<2 or j[1] in sys.argv[1:]];print(len(J),flush=True);K=0
    with Pool(4) as p:
        for r in p.imap_unordered(hazlo,J,4):
            K+=1
            if r.startswith('ERROR'):print(r,flush=True)
    print('FIN',K)
