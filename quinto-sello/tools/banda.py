"""Mini orquesta de 16 bits: instrumentos FluidR3 (licencia MIT) tratados como en una consola de los noventa (32 kHz, graves redondos, eco corto)."""
import numpy as np,subprocess,tempfile,struct,wave,os
from scipy.signal import butter,sosfilt,resample_poly
SR=32000;SF='/usr/share/sounds/sf2/FluidR3_GM.sf2'
def sos(x,k,f,o=2):return sosfilt(butter(o,np.array(f)/(SR/2),k,output='sos'),x,axis=0)
def vlq(n):
    b=[n&127];n>>=7
    while n:b.append(128|n&127);n>>=7
    return bytes(b[::-1])
def render(notes,prog,bpm,secs,ch=0): # notas: (inicio en negras, duracion, midi, fuerza)
    ev=[] if ch==9 else[(0,0,bytes([0xC0|ch,prog]))]
    for s,d,n,v in notes:ev+=[(int(s*480),2,bytes([0x90|ch,int(n),int(max(1,min(127,v)))])),(int((s+d)*480)-1,1,bytes([0x80|ch,int(n),0]))]
    ev.sort(key=lambda e:(e[0],e[1]));o=b'\x00\xff\x51\x03'+struct.pack('>I',int(6e7/bpm))[1:];t=0
    for s,_,m in ev:o+=vlq(max(0,s-t))+m;t=max(t,s)
    o+=vlq(960)+b'\xff\x2f\x00'
    with tempfile.TemporaryDirectory(dir='/dev/shm') as D:
        open(D+'/a.mid','wb').write(b'MThd'+struct.pack('>IHHH',6,0,1,480)+b'MTrk'+struct.pack('>I',len(o))+o)
        subprocess.run(['fluidsynth','-ni','-g','.6','-R','0','-C','0','-r',str(SR),'-F',D+'/a.wav',SF,D+'/a.mid'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,check=True)
        w=wave.open(D+'/a.wav');x=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2)/32768.
    n=int(secs*SR);y=np.zeros((n,2));y[:min(n,len(x))]=x[:n];return y
def eco(x,ms=126,fb=.42,w=.30):
    d=int(ms/1000*SR);o=np.zeros_like(x);y=x
    for i in range(5):
        z=np.zeros_like(x);z[d:]=y[:-d,::-1];y=sos(z,'low',3800,1)*(fb if i else 1.);o+=y
    return x+o*w
def consola(x):return np.round(sos(x,'low',9500,2)*2048)/2048
def nivel(x,t):r=np.sqrt((x**2).mean());return x*(t/r) if r>1e-6 else x
def acaba(x,bucle=None,g=.15):
    if bucle:
        n=int(round(bucle*SR));t=x[n:];x=x[:n].copy();k=min(len(t),n);x[:k]+=t[:k]
    x=sos(x,'high',35);e=np.sqrt(sosfilt(butter(1,8/(SR/2),output='sos'),(x**2).mean(1)).clip(1e-9));x=x*np.minimum(1,(e/.16+1e-9)**-.35)[:,None];x=x/(np.sqrt((x**2).mean())+1e-9)*g;return np.tanh(x*1.15)/1.05
def guarda(ruta,x,q=2.):
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','s16le','-ar',str(SR),'-ac',str(x.shape[1]),'-i','-','-c:a','libvorbis','-q:a',str(q),ruta],stdin=subprocess.PIPE);p.communicate((np.clip(x,-.98,.98)*32767).astype('<i2').tobytes())
