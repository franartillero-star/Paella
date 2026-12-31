"""Dobla el guion con Supertonic 3 (pesos OpenRAIL-M). Varias tomas por frase; luego oido.py elige. uso: voces.py parte partes tomas"""
import sys,os,re;S=os.environ.get('VOZ','/tmp/claude-0/s/191856514490/scratchpad/voz/');sys.path.insert(0,S)
from prueba import crea,di
import numpy as np,soundfile as sf;from scipy.signal import resample_poly
from guion import *
from fractions import Fraction
O=S+'tomas/';os.makedirs(O,exist_ok=True)
def recorta(x,sr,m=.018):
    e=np.sqrt(np.convolve(x**2,np.ones(441)/441,'same'));i=np.where(e>m*e.max())[0];a=max(0,i[0]-int(.03*sr));b=min(len(x),i[-1]+int(.09*sr));y=x[a:b].copy();n=int(.012*sr);y[:n]*=np.linspace(0,1,n);n=int(.05*sr);y[-n:]*=np.linspace(1,0,n);return y
def dice(t,q,tx,sp,pasos=20):
    s,k=VOZ[q];x,sr=di(t,tx,s,sp/k,pasos);x=recorta(x,sr);f=Fraction(1/k).limit_denominator(60);return resample_poly(x,f.numerator,f.denominator),sr
RIS=['¡Jajajajaja!','<laugh> ¡Jajajajajaja! <laugh>','¡Ja, ja, ja, ja, ja!','¡Jajaja! ¡Ay, jajajaja!','¡Jejejeje!','Hahahahaha! <laugh>','¡Jajajajajajajajaja! <breath>']
if __name__=='__main__':
    p,n,T=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]);t=crea(1);J=[]
    for k,q,_,tx,sp in L:J+=[(f'{k}_{i}',q,tx,sp*(1+.03*(i%3-1))) for i in range(T)]
    for q in QUI:
        J+=[(f'c{i}_{q}_{a}',q,x,1.15) for i,x in enumerate(NUM) for a in range(2)]+[(f'fel_{q}_{a}',q,FEL,1.05) for a in range(2)]+[(f'ris{i}_{q}_{a}',q,x,1.1) for i,x in enumerate(RIS) for a in range(2)]
    J=[j for i,j in enumerate(J) if i%n==p]
    for k,q,tx,sp in J:
        if os.path.exists(O+k+'.wav'):continue
        x,sr=dice(t,q,tx,sp);sf.write(O+k+'.wav',x,sr)
    print('fin',p,len(J))
