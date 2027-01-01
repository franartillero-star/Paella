"""Voces originales: sintesis neuronal libre (Kokoro 82M, licencia Apache 2.0) en espanol; el timbre de cada personaje es una mezcla propia de varias voces.
uso: /opt/voz2/venv/bin/python voces.py [quien...]   crea audio/v/*.ogg, audio/g_*.ogg y mapa/voces.json"""
import os;os.environ.setdefault('OMP_NUM_THREADS','1');os.environ.setdefault('OPENBLAS_NUM_THREADS','1') # si no, los hilos se pelean entre procesos y no acaba nunca
import sys,subprocess,hashlib,json,re,warnings,numpy as np
warnings.filterwarnings('ignore')
from scipy.signal import butter,sosfilt,resample_poly
A=os.path.dirname(os.path.abspath(__file__));OUT=A+'/../game/audio';MOD=os.environ.get('KOKORO','/opt/voz2/mod/')
# mezcla de voces, tamano de la garganta (<1 mas grande y grave, >1 mas pequena), ritmo
P=dict(fran=(dict(em_santa=.55,am_onyx=.30,am_santa=.15),.90,1.00),jose=(dict(em_alex=.45,am_santa=.25,am_onyx=.30),.845,.88),joserra=(dict(em_alex=.60,am_puck=.40),.985,1.06),nacho=(dict(em_alex=.45,pm_alex=.30,am_santa=.25),.925,.94),joaquin=(dict(em_santa=.50,am_liam=.35,am_echo=.15),1.06,1.18),
N=(dict(em_santa=.60,bm_lewis=.40),.93,.97),mohamed=(dict(em_alex=.55,im_nicola=.45),1.,.95),anselmo=(dict(em_santa=.50,bm_fable=.50),.985,.90),karim=(dict(em_santa=.50,am_eric=.50),1.07,1.10),senor=(dict(em_santa=.50,pm_santa=.50),.95,.93),pescador=(dict(em_alex=.50,bm_daniel=.50),.90,.96),abdel=(dict(em_alex=.60,hm_omega=.40),.98,1.06),taxista=(dict(em_santa=.55,am_adam=.45),.97,1.16),legion=(dict(em_santa=.50,am_fenrir=.50),.90,1.02),vijay=(dict(em_alex=.50,hm_psi=.50),1.05,1.08),samuel=(dict(em_alex=.50,bm_lewis=.50),.99,.95),sereno=(dict(em_santa=.50,am_onyx=.50),.90,.88),torero=(dict(em_santa=.60,im_nicola=.40),.95,1.),aguador=(dict(em_alex=.50,bm_fable=.50),.93,.92),colono=(dict(em_santa=.50,bm_daniel=.50),.95,.95),
chaval=(dict(em_santa=.45,ef_dora=.30,am_liam=.25),1.16,1.14),chavala=(dict(ef_dora=.60,af_bella=.40),1.06,1.10),abuela=(dict(ef_dora=.60,bf_emma=.40),.96,.88),raquel=(dict(ef_dora=.65,if_sara=.35),1.,1.02),enfermera=(dict(ef_dora=.60,af_sarah=.40),1.02,1.06),yamina=(dict(ef_dora=.60,pf_dora=.40),.95,.96),panadera=(dict(ef_dora=.60,ff_siwis=.40),.98,1.),nina=(dict(ef_dora=.60,af_sky=.40),1.20,1.05))
# los cinco van afinados con la voz de quien encargo el juego (medida en una grabacion suya y con su permiso): tono medio en Hz, cuanto sube y baja, garganta, y cuanto de su color
MIA=dict(fran=(107.,1.22,.95,.60),jose=(89.,.95,.875,.45),joserra=(122.,1.38,1.02,.40),nacho=(99.,.88,.94,.45),joaquin=(146.,1.28,1.09,.30))
COL=[(100,4),(160,1),(200,3),(400,2.5),(500,4),(800,1),(1270,-2),(2000,1),(2540,-6),(3200,-6),(4030,-4),(5080,-7),(6400,-10),(9000,-12)] # su color respecto al de la maquina, en dB
# cuanta cazalla lleva cada uno en la garganta (0 nada, 1 de bar de madrugada). Voces propias: ninguna imita a nadie
CAZ=dict(fran=.72,jose=.85,joserra=.42,nacho=.55,joaquin=.30,N=.55,mohamed=.45,anselmo=.65,karim=.35,senor=.90,pescador=1.,abdel=.55,taxista=.95,legion=1.,vijay=.35,samuel=.45,sereno=.80,torero=.75,aguador=.80,colono=.70,abuela=.25,panadera=.15)
def calle(t): # como se habla en la calle: cansao, pa alla, verda
    t=re.sub(r'(\w{2,})ado(s?)\b',r'\1ao\2',t);t=re.sub(r'\b([Pp])ara\b',r'\1a',t);t=re.sub(r'(\w{2,})dad\b',r'\1dá',t);t=re.sub(r'\b([Uu])sted\b',r'\1sté',t)
    return re.sub(r'\b([Nn])ada(?=[.,!?…])',r'\1á',t)
def color(y,k): # filtro: acerca el timbre al suyo
    f=np.fft.rfftfreq(2048,1/FS);g=np.interp(np.log(np.maximum(f,50)),[np.log(a) for a,_ in COL],[b for _,b in COL])*k;h=np.fft.irfft(10**(g/20),2048);h=np.roll(h,512)[:1024]*np.hanning(1024);return np.convolve(y,h)[512:512+len(y)]
def psola(y,f,pf,ts=1.): # cambia el tono sin cambiar la garganta. f: tono cada 10 ms (0 sordo), pf: el nuevo, ts: duracion por
    v=f>0;n=len(y);t10=240
    if v.sum()<4:return y
    X=np.arange(len(f))*t10+300;g=np.interp(np.arange(0,n),X[v],f[v]);h=np.interp(np.arange(0,n),X[v],pf[v]);son=np.interp(np.arange(0,n),X,v.astype(float))>.5
    M=[];i=0
    while i<n: # marcas: el pico de cada periodo
        P=int(24000/g[i])
        if son[i]:
            a=max(0,i-P//4);b=min(n,i+P//4+1);k=a+int(np.argmax(y[a:b]));
            if M and k-M[-1]<P*.5:k=M[-1]+P
            M.append(min(k,n-1));i=max(k,i)+P
        else:M.append(i);i+=120
    M=np.array(M);o=np.zeros(int(n*ts)+4000);w=np.zeros_like(o);s=0.
    while s<n*ts:
        q=s/ts;k=int(np.argmin(np.abs(M-q))) if len(M)<50 else min(len(M)-1,max(0,np.searchsorted(M,q)));
        if k>0 and abs(M[k-1]-q)<abs(M[k]-q):k-=1
        c=M[k];vo=son[min(n-1,c)];P=int(24000/g[c]) if vo else 120;a=max(0,c-P);b=min(n,c+P);W=np.hanning(2*P+1)[P-(c-a):P-(c-a)+(b-a)];z=int(s)-(c-a)
        if z>=0 and z+len(W)<len(o):o[z:z+len(W)]+=y[a:b]*W;w[z:z+len(W)]+=W
        s+=24000/h[min(n-1,int(q))] if vo else 120
    return (o/np.maximum(w,.6))[:int(n*ts)]
def tono(y): # f0 cada 10 ms; 0 donde no hay voz
    from scipy.signal import decimate
    z=decimate(y,4,ftype='fir');fs=6000;h=60;w=300;n=max(1,(len(z)-w)//h);f=np.zeros(n);mx=np.abs(z).max()+1e-9
    for i in range(n):
        a=z[i*h:i*h+w]
        if np.sqrt((a*a).mean())<.02*mx:continue
        a=(a-a.mean())*np.hanning(w);c=np.fft.irfft(np.abs(np.fft.rfft(a,1024))**2)[:w];c=c/(c[0]+1e-12)/np.maximum(.25,1-np.arange(w)/w);k=20+int(np.argmax(c[20:100]))
        if c[k]>.45:f[i]=fs/k
    return f
def cazalla(y,d,q): # la voz rota: un periodo fuerte y otro flojo, aire que raspa y un poco de saturacion
    if d<=0:return y
    rs=np.random.default_rng(len(y));f=tono(y)
    if (f>0).sum()<4:return y
    v=f>0;g=np.interp(np.arange(len(f)),np.where(v)[0],f[v]);N_=len(y);t=np.arange(N_)/240.;F=np.interp(t,np.arange(len(f))+1.25,g);V_=np.interp(t,np.arange(len(f))+1.25,v.astype(float))
    lf=lambda hz:np.interp(np.arange(N_),np.arange(0,N_+FS//hz,FS//hz),rs.standard_normal(len(np.arange(0,N_+FS//hz,FS//hz))))
    ph=np.cumsum(2*np.pi*F*(1+.018*d*lf(90))/FS);env=np.sqrt(np.convolve(y*y,np.ones(480)/480,'same'));ca=env/(env.max()+1e-9)
    mo=np.clip(.55+.22*lf(5)+.35*(1-ca)+.25*np.clip(np.linspace(-3,1,N_),0,1),0,1)*d*V_ # raspa mas al final y cuando afloja
    x=y*(1+.62*mo*np.cos(ph/2+.6*lf(3)))*(1+.16*d*lf(140)*V_)
    B=lambda a,b,z_:sosfilt(butter(2,[a/12000,b/12000],'band',output='sos'),z_)
    ai=B(900,5200,rs.standard_normal(N_))*env*(.30+.70*np.clip(np.cos(ph),0,1))*.34*d*(.4+.6*V_);x=x+ai
    p=np.abs(x).max()+1e-9;k=B(260,3400,x)/p;return x+np.tanh(k*3.2)*p*.16*d+B(90,260,x)*.35*d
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
V=None;E_={}
def motor():
    global V
    if V is None:
        import onnxruntime as ort;from kokoro_onnx import Kokoro
        o=ort.SessionOptions();o.intra_op_num_threads=1;o.inter_op_num_threads=1;V=Kokoro.from_session(ort.InferenceSession(MOD+'kokoro-v1.0.onnx',o,providers=['CPUExecutionProvider']),MOD+'voices-v1.0.bin')
    return V
def tts(q,t,ve):
    k=motor()
    if q not in E_:E_[q]=sum(k.get_voice_style(n)*w for n,w in P[q][0].items()).astype(np.float32)
    t=t.replace('…',', ').replace('«','').replace('»','').replace('COA','coa').replace('IBI','ibi').replace('3:17','tres y diecisiete').replace('Vijay','Viyei').replace('Weio','Uéio').replace('weio','uéio').replace('Iwa','Íua').replace('iwa','íua').replace('Kie','Kíe').replace('Bg','Be ge')
    x,fs=k.create(t,voice=E_[q],speed=float(np.clip(ve,.5,2.)),lang='es');assert fs==FS;e=np.where(np.abs(x)>.015*np.abs(x).max())[0];return x[max(0,e[0]-500):e[-1]+1500].astype(float)
FS=24000
def voz(q,t,gr=0.):
    _,r,sp=P[q];d=CAZ.get(q,0.)
    if q not in MIA:r=r*(1+.05*gr);return pule(cazalla(resample_poly(tts(q,calle(t) if d>.5 else t,sp*(1+.05*gr)/r),200,int(round(200*r))),d,q))
    m,ra,r,co=MIA[q];y=tts(q,calle(t),sp*(1+.05*gr));f=tono(y);v=f>0
    if v.sum()>3:
        c=np.exp(np.median(np.log(f[v])));g=np.zeros_like(f);g[v]=np.clip(m*(1+.14*gr)*(f[v]/c)**ra,55,330)/r;y=psola(y,f,g,r)
    return pule(cazalla(color(resample_poly(y,200,int(round(200*r))),co),d,q))
def pule(y): # limpia los graves, un punto de presencia para el altavoz del movil y el mismo volumen para todos
    B=lambda a,b,x:sosfilt(butter(1,[a/12000,b/12000],'band',output='sos'),x);y=sosfilt(butter(2,85/12000,'high',output='sos'),y);z=y+B(2200,5200,y)*.35-B(240,480,y)*.12
    k=sosfilt(butter(2,[180/12000,7000/12000],'band',output='sos'),z);e=np.convolve(k**2,np.ones(9600)/9600,'same');g=e[e>e.max()*.06].mean()**.5;z=z*(.125/g);p=np.abs(z).max()
    if p>.7:z=np.where(np.abs(z)>.5,np.sign(z)*(.5+.42*np.tanh((np.abs(z)-.5)/.42)),z)
    n=min(600,len(z)//4);z[-n:]*=np.linspace(1,0,n);return FS,z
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
