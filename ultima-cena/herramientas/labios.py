"""Mide el desfase entre la boca de cada personaje y su voz en la mezcla."""
from actuacion import *;import soundfile as sf
x,sr=sf.read('/tmp/claude-0/s/191856514490/scratchpad/cena/mezcla.wav');v=np.load('/tmp/claude-0/s/191856514490/scratchpad/cena/voces_solas.npy').mean(1);sr=44100
O=[]
for k,q,s,d,f in T_['frases'] if 'T_' in globals() else json.load(open('/tmp/claude-0/s/191856514490/scratchpad/cena/tiempos.json'))['frases']:
    a,b=int((s-.3)*FPS),int((s+d+.3)*FPS);bo=np.array([pose(q,i)['boca'] for i in range(a,b)]);en=np.array([np.sqrt((v[int(i/FPS*sr):int((i+1)/FPS*sr)]**2).mean()) for i in range(a-6,b+6)]);en=en**.5
    c=[np.corrcoef(bo,en[6+l:6+l+len(bo)])[0,1] for l in range(-6,7)];j=int(np.argmax(c));O.append((k,j-6,round(max(c),2),round(float(bo.max()),2),round(float(bo[:4].max()),2)))
print([o for o in O]);print('desfase medio %.2f fotogramas'%np.mean([o[1] for o in O]))
