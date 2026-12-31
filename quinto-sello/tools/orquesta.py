"""Orquesta 2.0: muestras MuseScore General HQ (MIT/CC0) tocadas con expresion (CC2/CC11), cajon y palmas sintetizados aqui, sala por convolucion y masterizado medido en LUFS.
Muestras: /opt/snd/full.sf2 (paquete Ubuntu musescore-general-soundfont-lossless) o la ruta de la variable SF2."""
import ctypes,ctypes.util,os,subprocess,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve,sosfiltfilt,lfilter
SR=44100;SF=os.environ.get('SF2','/opt/snd/full.sf2');_F=None;PI2=2*np.pi
def _syn():
    global _F
    if _F:return _F
    L=ctypes.CDLL(ctypes.util.find_library('fluidsynth') or 'libfluidsynth.so.3')
    for n in('new_fluid_settings','new_fluid_synth'):getattr(L,n).restype=ctypes.c_void_p
    s=ctypes.c_void_p(L.new_fluid_settings());num=lambda k,v:L.fluid_settings_setnum(s,k.encode(),ctypes.c_double(v));it=lambda k,v:L.fluid_settings_setint(s,k.encode(),v)
    num('synth.sample-rate',SR);num('synth.gain',.5);it('synth.reverb.active',0);it('synth.chorus.active',0);it('synth.polyphony',512);it('synth.dynamic-sample-loading',1);it('synth.midi-channels',16)
    y=ctypes.c_void_p(L.new_fluid_synth(s));i=L.fluid_synth_sfload(y,SF.encode(),1);assert i>=0,'no encuentro '+SF;L.fluid_synth_set_interp_method(y,-1,7);_F=(L,y,i,s);return _F
def toca(notes,ban,pro,bpm,secs,expr=0,ch=0):
    """notas (inicio, duracion, midi, fuerza) en negras. expr: crece y afloja cada nota larga"""
    L,y,sf,_=_syn();ch=9 if ban>=128 else ch;L.fluid_synth_system_reset(y);assert L.fluid_synth_program_select(y,ch,sf,ban,pro)==0,(ban,pro);k=60./bpm*SR;ev=[]
    if expr:
        g=max(1,int(secs*SR/512));c=np.full(g,58.)
        for s,d,n,v in sorted(notes):
            a,b=int(s*k/512),int((s+d)*k/512)+1;m=max(1,b-a);u=np.arange(m)/m;p=v*.86;c[a:b]=(p*(1.-.30*np.exp(-u*9)+.20*np.sin(np.pi*np.minimum(1,u*1.12))*(1 if d>=.9 else .35)-.10*u))[:max(0,min(b,g)-a)]
        c=np.convolve(np.pad(c,4,'edge'),np.hanning(9)/np.hanning(9).sum(),'valid')
    for s,d,n,v in notes:ev+=[(int(s*k),1,int(round(n)),int(np.clip(v,1,127))),(int((s+d)*k),0,int(round(n)),0)]
    ev.sort();N=int(secs*SR);o=np.zeros((N,2),np.float32);t=0;j=0;last=-1;fl=ctypes.POINTER(ctypes.c_float);L.fluid_synth_cc(y,ch,2,100);L.fluid_synth_cc(y,ch,11,127);L.fluid_synth_cc(y,ch,7,110)
    while t<N:
        while j<len(ev) and ev[j][0]<=t:
            _,on,n,v=ev[j];j+=1
            (L.fluid_synth_noteon(y,ch,n,v) if on else L.fluid_synth_noteoff(y,ch,n))
        if expr:
            q=int(np.clip(c[min(len(c)-1,t//512)],10,127))
            if q!=last:L.fluid_synth_cc(y,ch,2,q);last=q
        m=min(N-t,(ev[j][0]-t) if j<len(ev) else N-t)
        if expr:m=min(m,512-t%512)
        m=max(1,m);b=o[t:t+m];p=b.ctypes.data_as(fl);L.fluid_synth_write_float(y,m,p,0,2,p,1,2);t+=m
    return o.astype(float)
# ------------------------------------------------------------ percusion propia
_R=np.random.default_rng(77)
def _lib():
    d=os.path.dirname(os.path.abspath(__file__));o='/tmp/filtros_%d.so'%os.path.getmtime(d+'/filtros.c')
    if not os.path.exists(o):subprocess.run(['gcc','-O3','-march=native','-shared','-fPIC',d+'/filtros.c','-o',o+'.%d'%os.getpid()],check=True);os.replace(o+'.%d'%os.getpid(),o)
    return ctypes.CDLL(o)
_L=_lib();_D=ctypes.POINTER(ctypes.c_double);_p=lambda a:a.ctypes.data_as(_D);_l=ctypes.c_long;_d=ctypes.c_double
def _t(d):return np.arange(int(d*SR))/SR
def _so(o,x):y=np.array(x,float,order='C');o=np.ascontiguousarray(o,float);_L.bic(_p(y),_l(len(y)),1 if y.ndim==1 else y.shape[1],_p(o),len(o));return y
def bp(x,a,b,o=2):return _so(butter(o,[a/(SR/2),min(.98,b/(SR/2))],'band',output='sos'),x)
def hp(x,f,o=2):return _so(butter(o,f/(SR/2),'high',output='sos'),x)
def lp(x,f,o=2):return _so(butter(o,f/(SR/2),'low',output='sos'),x)
def cajon_b(i):t=_t(.42);f=58+48*np.exp(-t*22);x=np.sin(PI2*np.cumsum(f)/SR)*np.exp(-t*10)+.30*bp(_R.normal(size=len(t)),220,900)*np.exp(-t*55)+.18*np.sin(PI2*188*t)*np.exp(-t*30);return x*np.minimum(1,t*900)
def cajon_a(i):t=_t(.26);n=_R.normal(size=len(t));x=.55*bp(n,1700,6500)*np.exp(-t*36)+.25*hp(_R.normal(size=len(t)),3500)*np.exp(-t*19)*(1+.5*np.sin(PI2*92*t))+sum(a*np.sin(PI2*f*t*(1+.004*i))*np.exp(-t*d) for f,a,d in((318,.42,42),(536,.30,50),(905,.16,60)));return x*np.minimum(1,t*2500)
def palma(i):
    t=_t(.22);x=np.zeros((len(t),2))
    for k in range(4):
        d=int(_R.uniform(0,.013)*SR);c=_R.uniform(1050,1750);n=bp(_R.normal(size=len(t)),c*.62,c*1.75)*np.exp(-t*_R.uniform(48,80));n+=.25*hp(_R.normal(size=len(t)),3800)*np.exp(-t*150);z=np.zeros(len(t));z[d:]=n[:len(t)-d];p=_R.uniform(.15,.85);x+=z[:,None]*np.array([np.cos(p*np.pi/2),np.sin(p*np.pi/2)])
    return x*.8
def bum(i):t=_t(1.5);f=33+62*np.exp(-t*9);return np.sin(PI2*np.cumsum(f)/SR)*np.exp(-t*3.1)+.10*lp(_R.normal(size=len(t)),700)*np.exp(-t*22)
def sube(i):t=_t(2.2);u=t/2.2;n=_R.normal(size=(len(t),2));return (hp(n,2500)*(u**3)[:,None]*.55+bp(n,500,2200)*(u**4)[:,None]*.4)*(1-np.maximum(0,(u-.985)/.015))[:,None]
PRO={200:cajon_b,201:cajon_a,202:palma,203:bum,204:sube};_S={}
def pega(notes,bpm,secs):
    N=int(secs*SR);o=np.zeros((N+3*SR,2));k=60./bpm*SR
    for s,d,n,v in notes:
        n=int(n)
        if n not in _S:
            _S[n]=[]
            for i in range(6):x=PRO[n](i);x=x if x.ndim==2 else np.stack([x,x],1);_S[n].append(x/np.abs(x).max())
        x=_S[n][int(_R.integers(6))];a=int(s*k)-(len(x) if n==204 else 0)
        if a<0:x=x[-a:];a=0
        o[a:a+len(x)]+=x*(v/127.)**1.6
    return o[:N]
# ------------------------------------------------------------ sala
def _ir(seg,brillo,pre,s):
    r=np.random.default_rng(s);n=int((seg*1.25+pre)*SR);t=np.arange(n)/SR;o=np.zeros((n,2));w=r.normal(size=(n,2))
    for a,b,k in((60,250,1.12),(250,900,1.05),(900,2800,.86*brillo),(2800,7000,.52*brillo),(7000,14000,.26*brillo)):o+=bp(w,a,b,1)*np.exp(-6.9*np.maximum(0,t-pre)/(seg*k))[:,None]
    o*=(np.clip((t-pre)/.035,0,1)**.7)[:,None]
    for i in range(14):q=int((pre*.5+r.uniform(.004,.075))*SR);o[q,int(r.integers(2))]+=r.choice([-1,1])*r.uniform(1.5,4.)*(1-i/18)
    o=hp(o,120,1);return o/np.sqrt((o**2).sum(0).mean())
SALA={}
def sala(k):
    if k not in SALA:SALA[k]=_ir(*dict(cuarto=(.75,1.,.006,1),teatro=(1.9,.95,.022,2),catedral=(3.6,.8,.034,3),plaza=(1.25,1.05,.014,4))[k])
    return SALA[k]
def rev(x,k):i=sala(k);return np.stack([fftconvolve(x[:,c],i[:,c])[:len(x)] for c in(0,1)],1)
# ------------------------------------------------------------ medidas y mezcla
def _bi(b,a,x):return _so(np.array([[b[0]/a[0],b[1]/a[0],b[2]/a[0],1.,a[1]/a[0],a[2]/a[0]]]),x)
_KS=np.array([[1.5308412300,-2.6509799951,1.1690790799,1.,-1.6636551132,.7125954280],[1.,-2.,1.,1.,-1.9891696736,.9891990357]]) # filtro K de la norma BS.1770 a 44,1 kHz
def lufs(x,act=False):
    x=np.ascontiguousarray(x,float);h=int(.1*SR);k=len(x)//h;q=np.zeros(max(1,k));_L.kw(_p(x),_l(len(x)),_p(_KS),_l(h),_p(q));m=np.convolve(q,np.ones(4),'valid')/(4*h) if k>=4 else q/h
    L=-.691+10*np.log10(m+1e-12);g=L>-70
    if not g.any():return -99.
    r=-.691+10*np.log10(m[g].mean())-(10 if not act else 8);g&=L>r;return -.691+10*np.log10(m[g].mean())
def a_nivel(x,t):l=lufs(x,True);return x*10**((t-l)/20) if l>-90 else x
def pan(x,p,an=1.):
    m=x.mean(1);d=(x[:,0]-x[:,1])*.5*an;a=(p+1)*np.pi/4;return np.stack([(m*1.414)*np.cos(a)+d,(m*1.414)*np.sin(a)-d],1)
def ancho(x,k):m=x.mean(1,keepdims=True);return m+(x-m)*k
def tono(x,g,t='peak',f=1000,q=.9): # ecualizador biquad
    A=10**(g/40);w=PI2*f/SR;al=np.sin(w)/(2*q);c=np.cos(w)
    if t=='peak':b=[1+al*A,-2*c,1-al*A];a=[1+al/A,-2*c,1-al/A]
    else:
        S=2*np.sqrt(A)*al;s_=1 if t=='alta' else -1;b=[A*((A+1)+s_*(A-1)*c+S),-2*s_*A*((A-1)+s_*(A+1)*c),A*((A+1)+s_*(A-1)*c-S)];a=[(A+1)-s_*(A-1)*c+S,2*s_*((A-1)-s_*(A+1)*c),(A+1)-s_*(A-1)*c-S]
    return _bi(b,a,x)
def _env(p,at,re): # envolvente circular por bloques de 64
    n=64;q=p[:len(p)//n*n].reshape(-1,n).max(1);a,r=np.exp(-n/(at*SR)),np.exp(-n/(re*SR));o=np.zeros(len(q));e=q[-200:].max() if len(q) else 0;q=np.ascontiguousarray(q,float);_L.env(_p(q),_l(len(q)),_d(a),_d(r),_d(e),_p(o))
    return np.interp(np.arange(len(p)),np.arange(len(q))*n+n/2,o)
def comp(x,th,ra,at=.012,re=.16,may=0.):
    p=np.sqrt((x**2).mean(1)*2);e=_env(p,at,re);g=np.minimum(1,(np.maximum(e,1e-6)/th)**(1/ra-1));return x*g[:,None]*10**(may/20)
def limita(x,te=.89): # mira 3 ms por delante; devuelve la ganancia
    p=np.abs(x).max(1);n=int(.003*SR);from scipy.ndimage import maximum_filter1d,uniform_filter1d
    g=np.minimum(1,te/np.maximum(maximum_filter1d(p,2*n+1,mode='wrap'),1e-9));r=np.exp(-64/(.09*SR));q=-maximum_filter1d(-g,64,mode='wrap')[::64];e=1.
    for k in range(2):
        for i in range(len(q)):e=min(q[i],1-(1-e)*r);q[i]=e
    g=np.minimum(np.interp(np.arange(len(p)),np.arange(len(q))*64,q),g);return uniform_filter1d(g,n,mode='wrap')
def cierra(x,n): # la cola vuelve al principio para que el bucle no se note
    t=x[n:];x=x[:n].copy();k=min(len(t),n);x[:k]+=t[:k];return x
def guarda(ruta,x,q=2.):
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','f32le','-ar',str(SR),'-ac',str(x.shape[1]),'-i','-','-c:a','libvorbis','-q:a',str(q),ruta],stdin=subprocess.PIPE);p.communicate(np.clip(x,-.99,.99).astype('<f4').tobytes());assert p.returncode==0
