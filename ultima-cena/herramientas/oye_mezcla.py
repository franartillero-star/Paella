"""Escucha la MEZCLA FINAL con Whisper, frase a frase, y la compara con el guion. uso: oye_mezcla.py parte partes [archivo]"""
import sys,os,re,json,difflib,unicodedata;import numpy as np,soundfile as sf;from scipy.signal import resample_poly
from faster_whisper import WhisperModel
from guion import *
SC='/tmp/claude-0/s/191856514490/scratchpad/';p,n=int(sys.argv[1]),int(sys.argv[2]);F=sys.argv[3] if len(sys.argv)>3 else SC+'cena/mezcla.wav'
x,sr=sf.read(F);x=resample_poly(x.mean(1),16000,sr).astype(np.float32);w=WhisperModel(SC+'voz/whisper',device='cpu',compute_type='int8',cpu_threads=2);TI=json.load(open(SC+'cena/tiempos.json'));T={k:t for k,_,_,t,_ in L}
def nor(s):s=s.lower().replace('2027','dos mil veintisiete').replace('10','diez');s=''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn');return re.sub(r'\s+',' ',re.sub(r'[^a-z ]',' ',s)).strip()
for k,q,s,d,f in TI['frases'][p::n]:
    a=x[int(max(0,s-.25)*16000):int((s+d+.25)*16000)];g,_=w.transcribe(a/np.abs(a).max()*.8,language='es',beam_size=3,condition_on_previous_text=False);o=' '.join(z.text.strip() for z in g);print('%.2f'%difflib.SequenceMatcher(None,nor(T[k]),nor(o)).ratio(),k,q,'|',o,flush=True)
if p==0:
    g,_=w.transcribe(x[int(107.6*16000):int(121*16000)],language='es',beam_size=3,condition_on_previous_text=False);print('CUENTA |',' '.join(z.text.strip() for z in g))
