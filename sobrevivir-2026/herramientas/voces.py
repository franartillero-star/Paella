"""Dobla el guion con Supertonic 3 (pesos OpenRAIL-M). Cada personaje, su voz. uso: voces.py parte partes tomas | voces.py prueba"""
import sys,os;S='/tmp/claude-0/s/191856514490/scratchpad/voz/';Z=os.environ.get('SOB','/tmp/claude-0/s/191856514490/scratchpad/sob/')
import sherpa_onnx as so,numpy as np,soundfile as sf;from scipy.signal import resample_poly;from fractions import Fraction;from guion import *
M=S+'super/';O=Z+'tomas/';os.makedirs(O,exist_ok=True)
def banco():
    b=open(M+'voice.bin','rb').read();h=np.frombuffer(b[:48],np.int64).copy();f=np.frombuffer(b[48:],np.float32);n=h[0]*h[1]*h[2];a=f[:n].reshape(h[:3]);c=f[n:].reshape(h[3:]);w=lambda x:np.stack([sum(x[i]*k for i,k in MEZ[q][0].items()) for q in QUI]).astype(np.float32);h[0]=h[3]=len(QUI);p=Z+f'voces{os.getpid()}.bin';open(p,'wb').write(h.tobytes()+w(a).tobytes()+w(c).tobytes());return p
def crea(h=1):
    v=banco();c=so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=M+'duration_predictor.onnx',text_encoder=M+'text_encoder.onnx',vector_estimator=M+'vector_estimator.onnx',vocoder=M+'vocoder.onnx',tts_json=M+'tts.json',unicode_indexer=M+'unicode_indexer.bin',voice_style=v),num_threads=h,provider='cpu'),max_num_sentences=1);t=so.OfflineTts(c);os.remove(v);return t
def recorta(x,sr,m=.018):
    e=np.sqrt(np.convolve(x**2,np.ones(441)/441,'same'));i=np.where(e>m*e.max())[0];a=max(0,i[0]-int(.03*sr));b=min(len(x),i[-1]+int(.09*sr));y=x[a:b].copy();n=int(.012*sr);y[:n]*=np.linspace(0,1,n);n=int(.05*sr);y[-n:]*=np.linspace(1,0,n);return y
def dice(t,q,tx,sp,pasos=20):
    s,k=VOZ[q];g=so.GenerationConfig();g.sid=s;g.speed=sp/k;g.num_steps=pasos;g.extra={'lang':'es'};a=t.generate(tx,g);x=recorta(np.array(a.samples),a.sample_rate);f=Fraction(1/k).limit_denominator(60);return resample_poly(x,f.numerator,f.denominator),a.sample_rate
RIS=['¡Jajajajaja!','<laugh> ¡Jajajajajaja! <laugh>','¡Ja, ja, ja, ja, ja!','¡Jajaja! ¡Ay, jajajaja!','¡Jejejeje!','¡Jajajajajajajajaja! <breath>']
if __name__=='__main__':
    if sys.argv[1]=='prueba':
        import pyworld as pw;t=crea(3)
        for q in QUI:x,sr=dice(t,q,'Mi teniente coronel, estamos manteniendo la infraestructura moral del equipo.',1.18,12);sf.write(Z+f'pr_{q}.wav',x,sr);y=resample_poly(x,160,441).astype(float);f,_=pw.harvest(y,16000,f0_floor=60,f0_ceil=420);v=f[f>0];X=np.abs(np.fft.rfft(y))**2;fr=np.fft.rfftfreq(len(y),1/16000);print(q,round(len(x)/sr,2),np.percentile(v,[10,50,90]).round(),'centro',round((X*fr).sum()/X.sum()))
        sys.exit()
    p,n,T=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]);t=crea(1);J=[]
    for k,q,_,tx,sp in L:J+=[(f'{k}_{i}',q,tx,sp*(1+.03*(i%3-1))) for i in range(T)]
    for q in QUI:J+=[(f'fel_{q}_{a}',q,FEL,1.05) for a in range(2)]+[(f'ris{i}_{q}_{a}',q,x,1.1) for i,x in enumerate(RIS) for a in range(2 if i<3 else 1)]
    J=[j for i,j in enumerate(J) if i%n==p]
    for k,q,tx,sp in J:
        if os.path.exists(O+k+'.wav'):continue
        x,sr=dice(t,q,tx,sp);sf.write(O+k+'.wav',x,sr)
    print('fin',p,len(J))
