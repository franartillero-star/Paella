"""Voces originales: sintesis neuronal libre (Piper, voz 'carlfm' de dominio publico) y SVOX Pico para mujeres y crios; cada personaje con su timbre (WORLD).
uso: voces.py [quien...]   crea audio/v/*.ogg, audio/g_*.ogg y mapa/voces.json"""
import os;os.environ.setdefault('OMP_NUM_THREADS','1');os.environ.setdefault('OPENBLAS_NUM_THREADS','1') # si no, los hilos se pelean entre procesos y no acaba nunca
import sys,subprocess,hashlib,tempfile,json,re,warnings,numpy as np,pyworld as pw
warnings.filterwarnings('ignore')
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
A=os.path.dirname(os.path.abspath(__file__));OUT=A+'/../game/audio';MOD=os.environ.get('PIPER','/opt/voz/carlfm-x-low/es-carlfm-x-low.onnx')
# base, tono, formantes (<1 mas grande), velocidad, entonacion, aspereza, aire
P=dict(fran=('c',.96,.94,1.06,1.3,.45,0),jose=('c',.76,.84,.93,1.15,.25,0),joserra=('c',1.10,1.05,1.10,1.25,.05,.12),nacho=('c',.86,.92,.98,.95,.12,0),joaquin=('c',1.32,1.08,1.30,1.55,.08,.03),N=('c',.82,.90,.97,1.1,0,.02),
mohamed=('c',1.02,.99,.94,.9,0,.22),anselmo=('c',.90,.98,.86,1.15,.7,.1),karim=('c',1.20,1.03,1.12,1.35,.1,0),senor=('c',.80,.95,.90,1.2,.8,.05),pescador=('c',.72,.88,.95,1.1,.7,0),abdel=('c',.98,.96,1.05,1.35,.2,0),taxista=('c',.90,.90,1.18,1.3,.4,0),legion=('c',.74,.86,1.02,1.2,.5,0),vijay=('c',1.12,1.0,1.1,1.45,.05,0),samuel=('c',.94,1.0,.96,1.05,.1,.05),sereno=('c',.70,.87,.88,1.,.5,.15),torero=('c',.88,.92,.95,1.4,.2,0),aguador=('c',.78,.9,.9,1.,.5,.1),colono=('c',.84,.93,.95,1.,.4,.05),
chaval=('p',.92,1.02,1.18,1.5,.05,0),chavala=('p',1.05,1.05,1.12,1.4,0,.05),abuela=('p',.86,.96,.86,1.3,.8,.1),raquel=('p',.96,1.0,1.02,1.2,0,0),enfermera=('p',1.0,1.02,1.08,1.2,0,.05),yamina=('p',.88,.98,.94,1.3,.2,0),panadera=('p',.90,.98,.98,1.2,.2,0),nina=('p',1.30,1.16,1.05,1.4,0,.05))
G=dict(fran=dict(ata=['¡Toma!','¡Hala!'],car=['¡Ahí va el giro!','¡Barra libre!'],don=['¡Mazazo!','¡Aparta, piedra!'],dol=['¡Ay, coño!','¡Uf!'],rel=['¡Voy yo!','¡Dejadme a mí!']),
jose=dict(ata=['¡Hum!','¡Venga!'],car=['¡Con todo el cuerpo!','¡Ahí te va!'],don=['¡Que empujo!','¡Paso al coloso!'],dol=['¡Ay, mi barriga!','¡Uy!'],rel=['Ya voy, ya voy.','¿Hay que correr?']),
joserra=dict(ata=['¡Hop!','¡Zas!'],car=['¡Vueltecita!','¡Mira qué arte!'],don=['¡No me ves!','¡Me escaqueo!'],dol=['¡Oye!','¡Que duele!'],rel=['Total, ya que estoy.','¡Ahora sí!']),
nacho=dict(ata=['¡Fuera!','¡Toma obra!'],car=['¡A nivel!','¡Cuidado, andamio!'],don=['¡Parapeto!','De aquí no pasa.'],dol=['¡Uf!','¡Me agrieto!'],rel=['Detrás de mí.','Yo me encargo.']),
joaquin=dict(ata=['¡Ya!','¡Zas, zas!'],car=['¡A mil por hora!','¡Rayo!'],don=['¡Corre, corre!','¡Que llego!'],dol=['¡Ay, ay!','¡Au!'],rel=['¡Por fin, tío!','¡Venga, venga, venga!']))
for _h,_g in dict(fran=dict(ris=['¡Ja, ja, ja, ja, ja!','¡Ja, ja! ¡Qué bueno!'],sal=['¡Eh, buenas!','¡Qué pasa, máquina!'],que=['¡Pero bueno!','¡Esto es un cachondeo!'],bai=['¡Dale caña!','¡Sube eso!'],chc=['¡Choca esos cinco!','¡Ahí está!'],vic=['¡Otra ronda!','¡Y a cobrar!'],ind=['¡Mira, mira!','¡Por ahí!']),
jose=dict(ris=['Jo, jo, jo.','Je, je. Muy bueno.'],sal=['Buenas.','Circulen. Hola.'],que=['Así no se puede.','Yo ya lo dije.'],bai=['Uno, dos. Ya está.','Que conste que no quería.'],chc=['Venga, choca.','Sin correr.'],vic=['Caso cerrado.','Y ahora, a sentarse.'],ind=['Allí. Creo.','Eso de ahí.']),
joserra=dict(ris=['¡Ja, ja, ja! ¡Ay!','¡Ji, ji, ji, ji!'],sal=['¡Hola, hola!','¡Aquí estamos!'],que=['¡Venga ya!','¿Otra vez?'],bai=['¡Arsa!','¡Y otra vuelta!'],chc=['¡Dame esa!','¡Toma ya!'],vic=['¡Arte puro!','¡Ni me han tocado!'],ind=['¡Allí, allí!','¡Eso!']),
nacho=dict(ris=['Ja, ja, ja.','Je. Tiene gracia.'],sal=['Buenos días.','Muy buenas.'],que=['Esto no está a nivel.','¿Y quién firma esto?'],bai=['Con cabeza, ¿eh?','Uno, dos, tres.'],chc=['Bien hecho.','Choca, compañero.'],vic=['Obra terminada.','Y recogido.'],ind=['Ahí lo tienes.','Mira eso.']),
joaquin=dict(ris=['¡Ja, ja, ja, ja, ja, ja!','¡Que me meo, tío!'],sal=['¡Ey, ey, ey!','¡Hola, hola, hola!'],que=['¡Jo, tío!','¡Qué rollo!'],bai=['¡Vamos, vamos, vamos!','¡Temazo!'],chc=['¡Choca, choca!','¡Más fuerte!'],vic=['¡Toma, toma, toma!','¡Otra, otra!'],ind=['¡Ahí, ahí, ahí!','¡Mira, tío!'])).items():G[_h].update(_g)
V=None
def tts(t,b):
    global V
    t=t.replace('…',', ').replace('«','').replace('»','').replace('COA','coa').replace('IBI','ibi').replace('3:17','tres y diecisiete').replace('Vijay','Viyei').replace('Weio','Uéio').replace('weio','uéio').replace('Iwa','Íua').replace('iwa','íua').replace('Kie','Kíe').replace('Bg','Be ge')
    if b=='c':
        if V is None:
            from piper import PiperVoice;V=PiperVoice.load(MOD)
        x=np.concatenate([np.r_[c.audio_float_array,np.zeros(1600)] for c in V.synthesize(t)]).astype(float)
    else:
        f=tempfile.mktemp(suffix='.wav',dir='/dev/shm');subprocess.run(['pico2wave','-l','es-ES','-w',f,t],check=True);_,x=wavfile.read(f);os.unlink(f);x=x.astype(float)/32768
    e=np.where(np.abs(x)>.02*np.abs(x).max())[0];return x[max(0,e[0]-300):e[-1]+700]
def warp(M,k):
    n=M.shape[1];s=np.clip(np.arange(n)/k,0,n-1);i=s.astype(int);j=np.minimum(i+1,n-1);w=s-i;return M[:,i]*(1-w)+M[:,j]*w
def voz(q,t,gr=0.):
    b,f,fo,sp,en,ro,ai=P[q];x=tts(t,b);fs=16000;f0,tt=pw.harvest(x,fs,f0_floor=60 if b=='c' else 90,f0_ceil=330 if b=='c' else 420);S=pw.cheaptrick(x,f0,tt,fs);Ap=pw.d4c(x,f0,tt,fs)
    v=f0>0;m=np.exp(np.log(f0[v]).mean()) if v.any() else 120.;g=np.zeros_like(f0);g[v]=m*(f0[v]/m)**(en*(1+.3*gr))*f*(1+.32*gr)
    if gr:S=S*(1+6*gr*np.linspace(0,1,S.shape[1])**.8)[None]
    if ro:g*=1+ro*.035*np.random.default_rng(len(t)).standard_normal(len(g))
    S=np.maximum(warp(S,fo),1e-16);Ap=np.clip(warp(Ap,fo)+ai*.3,1e-5,1-1e-5);C=np.ascontiguousarray;y=pw.synthesize(C(g),C(S),C(Ap),fs,5./(sp*(1+.06*gr)))
    a=sosfilt(butter(2,3000/8000,'high',output='sos'),np.tanh(y/np.abs(y).max()*3));y=y/np.abs(y).max()+a/np.abs(a).max()*.05;y=sosfilt(butter(2,80/8000,'high',output='sos'),y);d=1.2+ro*1.2+gr;y=np.tanh(y/np.abs(y).max()*d)
    e=np.sqrt(sosfilt(butter(1,12/8000,output='sos'),y**2).clip(1e-6));y=y*np.minimum(1.6,.3/(e+.02))**.4;return pule(y/np.abs(y).max())
FS=32000
def pres(y): # sube solo lo que le falta a cada voz para entenderse por el altavoz de un movil
    S=np.abs(np.fft.rfft(y))**2;f=np.fft.rfftfreq(len(y),1/FS);d=lambda a,b:10*np.log10(S[(f>=a)&(f<b)].sum()+1e-9);m=max(d(80,300),d(300,1000));X=np.fft.rfft(y);g=np.ones(len(f))
    for a,b,o in((1000,3000,-8.5),(3000,7000,-12.5),(7000,14000,-21.)):k=10**(np.clip(o-(d(a,b)-m),0,11)/20)-1;c=np.sqrt(a*b);g+=k*np.exp(-(np.log(np.maximum(f,1)/c)/(np.log(b/a)*.52))**4)
    return np.fft.irfft(X*g,len(y))
def pule(y): # de telefono a estudio: aire por encima de 7 kHz, presencia, cuerpo limpio, un cuarto pequeno y el mismo volumen para todos
    y=resample_poly(np.r_[y,np.zeros(1600)],2,1);B=lambda a,b,x:sosfilt(butter(2,[a/16000,b/16000],'band',output='sos'),x);H=lambda f,x:sosfilt(butter(4,f/16000,'high',output='sos'),x)
    m=B(3400,7400,y);a=H(7300,np.abs(m)*np.sign(resample_poly(np.r_[m[1:],0],1,1))+.6*np.maximum(0,m));q=np.sqrt((m**2).mean()/((a**2).mean()+1e-12));y=y+sosfilt(butter(2,13500/16000,output='sos'),a)*q*.34
    y=y+B(2400,4200,y)*.30-B(260,520,y)*.18+B(110,220,y)*.10;y=pres(y);r=np.random.default_rng(5);n=int(.16*FS);ir=r.standard_normal(n)*np.exp(-np.arange(n)/(.030*FS));ir[:int(.006*FS)]=0;ir=sosfilt(butter(2,[300/16000,5200/16000],'band',output='sos'),ir);ir/=np.sqrt((ir**2).sum());z=np.r_[y,np.zeros(n)];w=fftconvolve(y,ir)[:len(z)];z[:len(w)]+=w*.055
    k=sosfilt(butter(2,[180/16000,7000/16000],'band',output='sos'),z);e=np.convolve(k**2,np.ones(12800)/12800,'same');g=e[e>e.max()*.06].mean()**.5;z=z*(.125/g);p=np.abs(z).max()
    if p>.7:z=np.where(np.abs(z)>.5,np.sign(z)*(.5+.42*np.tanh((np.abs(z)-.5)/.42)),z)
    z[-600:]*=np.linspace(1,0,600);return FS,z
def guarda(r,sr,y,q=.5):
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','s16le','-ar',str(sr),'-ac','1','-i','-','-c:a','libvorbis','-q:a',str(q),r],stdin=subprocess.PIPE);p.communicate((y*32767).astype('<i2').tobytes())
def trabajos():
    J=[];T={};X=json.load(open(A+'/../game/mapa/textos.json'))
    def add(q,t):
        if q in P and t.strip():T[q+'|'+t]=(q,t)
    for e in X['esc'].values():[add(q,x) for q,_,x in e]
    for v in X['cha'].values():[add(q,x) for d in v for q,_,x in d['l']]
    for k,v in X['vec'].items():[add(k.split('+')[0],x) for x in v]
    I={k:q[:3]+hashlib.md5(k.encode()).hexdigest()[:7] for k,(q,t) in T.items()};assert len(set(I.values()))==len(I);json.dump(I,open(A+'/../game/mapa/voces.json','w'),ensure_ascii=False,indent=0)
    for k,(q,t) in T.items():J.append((f'{OUT}/v/{I[k]}.ogg',q,t,.12 if '¡' in t else 0.))
    json.dump({h:g for h,g in G.items()},open(A+'/../game/mapa/gritos.json','w'),ensure_ascii=False)
    for h,g in G.items():
        for k,L in g.items():
            for i,t in enumerate(L):J.append((f'{OUT}/g_{h}_{k}{i}.ogg',h,t,.8 if k!='rel' else .4))
    return J,set(I.values())
def hazlo(j):
    try:r=voz(j[1],j[2],j[3]);guarda(j[0],*r);return len(r[1])/r[0]
    except Exception as e:return f'ERROR {j} {e!r}'
if __name__=='__main__':
    from multiprocessing import Pool
    os.environ['OMP_NUM_THREADS']='1';os.makedirs(OUT+'/v',exist_ok=True);J,I=trabajos()
    for f in os.listdir(OUT+'/v'):
        if f.endswith('.ogg') and f[:-4] not in I:os.unlink(OUT+'/v/'+f)
    J=[j for j in J if (len(sys.argv)<2 and not os.path.exists(j[0])) or 'todo' in sys.argv or j[1] in sys.argv[1:]];print(len(J),flush=True);s=0
    with Pool(int(os.environ.get('PROC','2'))) as p:
        for r in p.imap_unordered(hazlo,J,4):
            if isinstance(r,str):print(r,flush=True)
            else:s+=r
    print('FIN',round(s),'segundos')
