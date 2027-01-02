"""Motor de banda de rock: bateria y bajo FluidR3 (MIT), guitarras con amplificador simulado en numpy."""
import numpy as np, sys, os, subprocess, tempfile, struct, wave
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
SR=44100;SF='/usr/share/sounds/sf2/FluidR3_GM.sf2'
def sos(x,k,f,o=2): return sosfilt(butter(o,np.array(f)/(SR/2),k,output='sos'),x,axis=0)
# ---- MIDI minimo
def vlq(n):
    b=[n&127];n>>=7
    while n: b.append(128|n&127);n>>=7
    return bytes(b[::-1])
def render(notes,prog,bpm,secs,ch=0,cc=(),bend=()):
    """notes: (inicio en negras, duracion, midi, vel)"""
    ev=[]
    if ch!=9: ev.append((0,0,bytes([0xC0|ch,prog])))
    for c,v in cc: ev.append((0,0,bytes([0xB0|ch,c,v])))
    for s,d,n,v in notes: ev+=[(int(s*480),2,bytes([0x90|ch,int(n),int(max(1,min(127,v)))])),(int((s+d)*480)-1,1,bytes([0x80|ch,int(n),0]))]
    for s,v in bend: ev.append((int(s*480),1,bytes([0xE0|ch,v&127,v>>7])))
    ev.sort(key=lambda e:(e[0],e[1]));o=b'\x00\xff\x51\x03'+struct.pack('>I',int(6e7/bpm))[1:];t=0
    for s,_,m in ev: o+=vlq(max(0,s-t))+m;t=max(t,s)
    o+=vlq(960)+b'\xff\x2f\x00'
    with tempfile.TemporaryDirectory() as D:
        open(D+'/a.mid','wb').write(b'MThd'+struct.pack('>IHHH',6,0,1,480)+b'MTrk'+struct.pack('>I',len(o))+o)
        subprocess.run(['fluidsynth','-ni','-g','.6','-R','0','-C','0','-r',str(SR),'-F',D+'/a.wav',SF,D+'/a.mid'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,check=True)
        w=wave.open(D+'/a.wav');x=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2)/32768.
    n=int(secs*SR);y=np.zeros((n,2));y[:min(n,len(x))]=x[:n];return y
def ir_cab(seed):
    r=np.random.default_rng(seed);n=1400;x=r.standard_normal(n)*np.exp(-np.arange(n)/110.);x[0]=6;x=sos(sos(x,'high',85),'low',4600,4);x=x+.9*sos(x,'band',[1700,3300]);return x/np.sqrt((np.abs(np.fft.rfft(x,8192))**2).mean())
def amp(x,gain,seed,tight=130):
    x=x.mean(1);x=x/(np.abs(x).max()+1e-9);env=np.sqrt(sosfilt(butter(1,12/(SR/2),output='sos'),x**2).clip(1e-7));x=x*np.minimum(1/(env*5+.05),6)*.35
    x=sos(x,'high',tight);x=x+.6*sos(x,'band',[600,1500]);u=resample_poly(x,4,1);u=np.tanh(u*gain+.12)-np.tanh(.12);u=np.tanh(u*2.6);x=resample_poly(u,1,4)[:len(x)]
    g=np.clip((env-.004)/.012,0,1);x=x*g;y=fftconvolve(x,ir_cab(seed))[:len(x)];y=sos(y,'high',95);return y/(np.sqrt((y**2).mean())*6+1e-9)
def rev(x,d,w,seed=3):
    r=np.random.default_rng(seed);n=int(d*SR);i=r.standard_normal((n,2))*np.exp(-np.arange(n)/SR*6.9/d)[:,None];i=sos(sos(i,'low',6000),'high',250);i/=np.sqrt((i**2).sum(0));return x+np.stack([fftconvolve(x[:,c],i[:,c])[:len(x)] for c in(0,1)],1)*w
def pan(m,p): a=(p+1)*np.pi/4;return np.stack([m*np.cos(a),m*np.sin(a)],1)*1.3
N={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def pc(s): n=N[s[0]];return n+(s.count('#')-s[1:].count('b') if len(s)>1 else 0)
def chord(s): # raiz y modo
    m='m' in s;r=pc(s.replace('m',''));return r,m
class Song:
    def __init__(s,bpm,bars,seed=1,swing=0.):
        s.bpm=bpm;s.bars=bars;s.r=np.random.default_rng(seed);s.D=[];s.B=[];s.G=[];s.G2=[];s.L=[];s.P=[];s.C=[];s.S=[];s.O=[];s.sw=swing;s.sec=(bars*4+6)*60/bpm
    def h(s,k=.012): return s.r.uniform(-k,k)
    def drums(s,b,style,fill=False,crash=False):
        q=b*4;v=s.r.integers;D=s.D;K,SN,HH,OH,RD,CR,CR2=36,38,42,46,51,49,57
        def a(t,n,ve): 
            if s.sw and abs(t%1-.5)<.01:t+=s.sw
            D.append((max(0,q+t+s.h(.006)),.12,n,ve+v(-7,7)))
        if crash:a(0,CR if s.r.random()<.6 else CR2,112);a(0,K,118)
        ks={'rock':[0,1.5,2.5],'drive':[0,.5,2,2.5],'gallop':[0,.5,.75,1,1.5,1.75,2,2.5,2.75,3,3.5,3.75],'half':[0,.75,2.5],'punk':[0,1.5,2.5,3],'metal':[i*.25 for i in range(16)],'shuffle':[0,1.5,2,3.5],'tom':[0,.75,1.5,2.5,3.25],'halfm':[0,.25,.5,1.5,2.5,2.75]}[style]
        sn={'half':[2],'halfm':[2],'punk':[.5+i for i in range(4)] if False else [1,3],'tom':[]}.get(style,[1,3])
        if style=='metal':sn=[1,3]
        for t in ks:a(t,K,108 if t==int(t) else 94)
        end=4 if not fill else (2 if s.r.random()<.5 else 3)
        for t in sn:
            if t<end:a(t,SN,116)
        if style not in('half','halfm') and s.r.random()<.35 and 2.25<end:a(2.25,SN,46)
        if style=='tom':
            for i in range(16):
                t=i*.25
                if t<end and i%4!=3:a(t,[45,45,47,41][(i//4+i)%4],98 if i%4==0 else 74)
            a(2,SN,112)
        else:
            cy=RD if style in('drive','gallop') else(HH if style in('rock','shuffle','half') else OH)
            for i in range(8):
                t=i*.5
                if t<end and not(crash and i==0):a(t,cy,92 if i%2==0 else 66)
        if fill:
            n=int((4-end)*4);tm=[38,38,50,50,48,48,47,45,43,41]
            for i in range(n):a(end+i*.25,tm[min(9,int(i*10/n))],96+i*24/n)
            a(4-.25,K,110)
    def bass(s,b,r,pat,o=28,app=None):
        q=b*4;lo=o+((r-4)%12)
        P={'eight':[(i*.5,.45,0) for i in range(8)],'gallop':[(i+j,.22,0) for i in range(4) for j in(0,.5,.75)],'root':[(0,1.4,0),(1.5,.9,0),(2.5,1.4,0)],'long':[(0,3.8,0)],'walk':[(0,.9,0),(1,.9,7),(2,.9,12),(3,.9,7)],'six':[(i*.25,.2,0) for i in range(16)],'oct':[(i*.5,.4,12*(i%2)) for i in range(8)],'groove':[(0,.7,0),(.75,.2,0),(1.5,.4,12),(2,.4,0),(2.75,.2,7),(3.25,.6,10)]}[pat]
        for i,(t,d,n) in enumerate(P):
            if app is not None and t>=3.5:n=app-r;n=(n+6)%12-6
            s.B.append((max(0,q+t+(s.sw if abs(t%1-.5)<.01 else 0)+s.h()),d,lo+n,s.r.integers(98,118)))
    def power(s,b,c,pat,o=40,third=False):
        r,m=chord(c);q=b*4;lo=o+((r-4)%12);nt=[lo,lo+7,lo+12]+([lo+15+(0 if m else 1)] if third else [])
        P={'chug':[(i*.5,.2 if i%4 else .45,1 if i%4 else 0) for i in range(8)],'gallop':[(i+j,.18,1 if j else 0) for i in range(4) for j in(0,.5,.75)],'ring':[(0,3.9,0)],'stab':[(0,.4,0),(.75,.2,0),(1.5,.9,0),(2.5,.4,0),(3,.9,0)],'push':[(0,1.4,0),(1.5,.95,0),(2.5,1.45,0)],'sync':[(0,.4,0),(.5,.2,1),(.75,.2,1),(1,.4,0),(1.75,.2,1),(2,.2,1),(2.25,.6,0),(3,.4,0),(3.5,.2,1),(3.75,.2,1)],'metal':[(i*.25,.13,1 if i%4 else 0) for i in range(16)],'half':[(0,1.9,0),(2,1.9,0)],'skank':[(.5+i,.18,0) for i in range(4)]}[pat]
        for t,d,mu in P:
            for tr in(s.G,s.G2):
                for k,n in enumerate(nt if not mu else nt[:2]):tr.append((max(0,q+t+(s.sw if abs(t%1-.5)<.01 else 0)+s.h(.010)+k*.004),d,n,(s.r.integers(70,86) if mu else s.r.integers(104,122))))
    def riff(s,b,notes,o=40):
        for t,d,n in notes:
            for tr in(s.G,s.G2):
                for k in(0,7):tr.append((max(0,b*4+t+s.h(.008)),d,o+n+k,s.r.integers(100,120)))
    def lead(s,b,notes,o=0,tr=None):
        tr=s.L if tr is None else tr
        for t,d,n in notes:tr.append((max(0,b*4+t+(s.sw if abs(t%1-.5)<.01 else 0)+s.h(.008)),d*.97,n+o,s.r.integers(98,118)))
    def chimes(s,b,c,o=72,v=74): # cascabeles y arpegio de campanas
        r,m=chord(c);A=[0,7,12,15 if m else 16,12,7,16 if not m else 15,12]
        for i in range(8):s.C.append((b*4+i*.5,.9,o+(r%12)+A[i],v+s.r.integers(-8,8)))
    def bells8(s,b,v=58):
        for i in range(8):s.D.append((b*4+i*.5+s.h(.006),.1,82,v+(16 if i%2==0 else 0)))
    def pad(s,b,c,o=52,L=4,v=70):
        r,m=chord(c);lo=o+(r-4)%12
        for n in(0,7,12,15 if m else 16):s.S.append((b*4,L*.98,lo+n,v))
    def mixdown(s,lv=(1,.9,.8,.9,.5,.55),lead_prog=29,gain=9,tight=120):
        J=[]
        def T(n,p,ch=0,**k): return render(n,p,s.bpm,s.sec,ch,**k) if n else np.zeros((int(s.sec*SR),2))
        d=T(s.D,0,9);d=d+.35*np.tanh(sos(d,'low',9000)*5);d=rev(d,.5,.10)
        b=T(s.B,34).mean(1);b=np.tanh(sos(b,'low',2600)*5)*.5+sos(b,'low',220)*1.2;b=np.stack([b,b],1)
        g=pan(amp(T(s.G,27),gain,1,tight),-.82)+pan(amp(T(s.G2,28 if False else 27),gain*1.15,5,tight),.82)
        l=np.zeros_like(d)
        if s.L:
            a=amp(T(s.L,27,cc=((1,0),)),gain*1.4,8,220);vib=T(s.L,30).mean(1);vib/=np.abs(vib).max()+1e-9;a=a*.8+np.tanh(sos(vib,'high',250)*3)*.12;w=pan(a,.08);dl=int(60/s.bpm*.75*SR);w[dl:]+=w[:-dl,::-1]*.26;l=rev(w,1.4,.22)
        p=rev(T(s.P,1),1.,.18);c=rev(T(s.C,14 if False else 9),1.8,.35);st=rev(T(s.S,48),1.6,.25);o=rev(T(s.O,18),1.,.15)
        def nm(x,t): r=np.sqrt((x**2).mean());return x*(t/r) if r>1e-6 else x
        m=nm(d,.115)*lv[0]+nm(b,.085)*lv[1]+(nm(g,.085)*lv[2] if s.G else 0)+(nm(l,.075)*lv[3] if s.L else 0)+(nm(c,.035)*lv[4] if s.C else 0)+(nm(st,.045)*lv[5] if s.S else 0)+(nm(p,.05) if s.P else 0)+(nm(o,.045) if s.O else 0)
        return m
def master(x,loop_len=None):
    if loop_len: # la cola se funde con el principio para un bucle perfecto
        n=int(loop_len*SR);t=x[n:];x=x[:n].copy();k=min(len(t),n);x[:k]+=t[:k]
    x=sos(x,'high',32);e=np.sqrt(sosfilt(butter(1,8/(SR/2),output='sos'),(x**2).mean(1)).clip(1e-9));g=np.minimum(1,(e/.16+1e-9)**-.35);x=x*g[:,None];x=x/(np.sqrt((x**2).mean())+1e-9)*.17;x=np.tanh(x*1.15)/1.05;return x/np.abs(x).max()*.93
def save(n,x,q=3.2):
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','s16le','-ar',str(SR),'-ac','2','-i','-','-c:a','libvorbis','-q:a',str(q),f'{O}/m_{n}.ogg'],stdin=subprocess.PIPE);p.communicate((x*32767).astype('<i2').tobytes())
