"""Pruebas del servidor: python3 prueba.py (levanta uno temporal)"""
import json,os,subprocess,sys,tempfile,time,urllib.request,urllib.error
D=tempfile.mkdtemp();P=18200;U=f'http://127.0.0.1:{P}';S=subprocess.Popen([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'servidor.py'),'--puerto',str(P),'--escucha','127.0.0.1','--datos',D+'/r.db','--espera','1'],stdout=subprocess.DEVNULL)
def q(r,d=None):
    try:
        x=urllib.request.urlopen(urllib.request.Request(U+r,json.dumps(d).encode() if d is not None else None,{'Content-Type':'application/json'}));return x.status,json.load(x)
    except urllib.error.HTTPError as e:return e.code,json.load(e)
A=dict(uid='a'*16,tok='1'*48,nombre='ana');B=dict(uid='b'*16,tok='2'*48,nombre='<b>beto</b>');ok=0
def t(n,c):
    global ok;ok+=bool(c);print('BIEN' if c else 'MAL ',n)
    if not c:sys.exitcode=1
try:
    for _ in range(40):
        try:q('/salud');break
        except Exception:time.sleep(.1)
    M=lambda c:c*24
    q('/inicio',A|dict(mid=M('1'),rival=B['uid']));q('/inicio',B|dict(mid=M('1'),rival=A['uid']))
    r=q('/resultado',A|dict(mid=M('1'),gana=True,huella='x'));t('con un solo aviso no puntua',r[1]=={'estado':'medio'})
    r=q('/resultado',B|dict(mid=M('1'),gana=False,huella='x'));t('coinciden los dos: puntua',r[1].get('rp')==984)
    r=q('/resultado',B|dict(mid=M('1'),gana=True,huella='x'));t('no se puede cambiar despues',r[1].get('rp')==984)
    q('/inicio',A|dict(mid=M('2'),rival=B['uid']));q('/inicio',B|dict(mid=M('2'),rival=A['uid']));q('/resultado',A|dict(mid=M('2'),gana=True,huella='x'));r=q('/resultado',B|dict(mid=M('2'),gana=True,huella='x'));t('los dos dicen que ganan: disputa',r[1]=={'estado':'disputa'})
    r=q('/resultado',A|dict(mid=M('3'),gana=True));t('combate sin anunciar: rechazado',r[0]==404)
    r=q('/resultado',A|dict(mid=M('1'),tok='9'*48,gana=True));t('clave ajena: rechazada',r[0]==403)
    q('/inicio',A|dict(mid=M('4'),rival=B['uid']));q('/inicio',B|dict(mid=M('4'),rival=A['uid']));q('/resultado',A|dict(mid=M('4'),gana=True,por='abandono'));time.sleep(1.3);r=q('/ranking');t('abandono: gana quien se queda',r[1][0]['nombre']=='ANA' and r[1][0]['w']==2)
    q('/inicio',A|dict(mid=M('5'),rival=B['uid']));q('/resultado',A|dict(mid=M('5'),gana=True,por='abandono'));time.sleep(1.3);t('inventarse un abandono no vale',q('/ranking')[1][0]['w']==2)
    t('nombres limpios',q('/ranking')[1][1]['nombre']=='BBETOB');t('basura: error controlado',q('/inicio',[1])[0]==400);t('limite de peticiones',any(q('/salud') and q('/ranking')[0]==429 for _ in range(70)))
finally:S.terminate()
print(ok,'de 11')
