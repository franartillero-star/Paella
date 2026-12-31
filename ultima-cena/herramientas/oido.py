"""Escucha cada toma con Whisper y mide claridad, expresividad y duracion. uso: oido.py parte partes"""
import sys,os,re,json,glob,difflib,unicodedata;S=os.environ.get('VOZ','/tmp/claude-0/s/191856514490/scratchpad/voz/')
import numpy as np,soundfile as sf,pyworld as pw;from scipy.signal import resample_poly
from faster_whisper import WhisperModel
from guion import *
p,n=int(sys.argv[1]),int(sys.argv[2]);w=WhisperModel(S+'whisper',device='cpu',compute_type='int8',cpu_threads=2)
T={k:t for k,_,_,t,_ in L};T.update({f'c{i}':x for i,x in enumerate(NUM)});T['fel']=FEL
def nor(s):s=s.lower().replace('2027','dos mil veintisiete').replace('10','diez');s=''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn');s=re.sub(r'[^a-z ]',' ',s);return re.sub(r'\s+',' ',s).strip()
R={}
for f in sorted(glob.glob(S+'tomas/*.wav'))[p::n]:
    k=os.path.basename(f)[:-4];x,sr=sf.read(f);y=resample_poly(x,160,441);b=k.split('_')[0]
    if b in T:
        s,_=w.transcribe(np.r_[np.zeros(4000),y,np.zeros(4000)].astype(np.float32),language='es',beam_size=2,condition_on_previous_text=False);o=' '.join(a.text.strip() for a in s);sm=difflib.SequenceMatcher(None,nor(T[b]),nor(o)).ratio()
    else:o='';sm=0
    q,_=pw.harvest(y.astype(float),16000,f0_floor=60,f0_ceil=420,frame_period=10);v=q[q>0];e=np.sqrt(np.convolve(y**2,np.ones(400)/400,'same'))[::80];c=e-e.mean();a=np.correlate(c,c,'full')[len(c)-1:];a/=a[0]+1e-9;l=int(np.argmax(a[20:70]))+20 if len(a)>75 else 0
    R[k]=dict(d=round(len(x)/sr,2),s=round(sm,3),o=o,f=[round(float(z)) for z in np.percentile(v,[5,50,95])] if len(v) else [0,0,0],r=round(float(a[l]),2) if l else 0,p=round(l*.005,3),pk=round(float(np.abs(x).max()),2))
json.dump(R,open(S+f'oido{p}.json','w'),ensure_ascii=False)
