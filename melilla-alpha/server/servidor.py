#!/usr/bin/env python3
"""Servidor de ranking mundial de Melilla a Guantazos. Solo biblioteca estandar de Python 3.8+.
Uso: python3 servidor.py [--puerto 8080] [--datos ranking.db]
Un combate solo puntua si los dos jugadores lo anunciaron y cuentan lo mismo (mismo ganador y misma huella de botones)."""
import argparse,hashlib,hmac,json,re,sqlite3,threading,time
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from urllib.parse import urlparse,parse_qs
LOCK=threading.Lock();DB=None;RATE={};ESPERA=180
IDS={'fran','joserra','nacho','jose','joaquin','mimoun','habiba','joni','issa','samuel','vijay','casero'}
def abre(f):
    global DB
    DB=sqlite3.connect(f,check_same_thread=False);DB.row_factory=sqlite3.Row
    DB.executescript("""PRAGMA journal_mode=WAL;
    CREATE TABLE IF NOT EXISTS jugador(uid TEXT PRIMARY KEY,tok TEXT,nombre TEXT,rp INTEGER DEFAULT 1000,w INTEGER DEFAULT 0,l INTEGER DEFAULT 0,main TEXT DEFAULT 'fran',visto INTEGER);
    CREATE TABLE IF NOT EXISTS combate(mid TEXT PRIMARY KEY,a TEXT,b TEXT,ia INTEGER,ib INTEGER,ra TEXT,rb TEXT,estado TEXT DEFAULT 'abierto',t INTEGER,t1 INTEGER,gana TEXT);
    CREATE INDEX IF NOT EXISTS rk ON jugador(rp DESC);CREATE INDEX IF NOT EXISTS ab ON combate(estado,t1);""");DB.commit()
class Mal(Exception):
    def __init__(s,c,t):s.c=c;s.t=t
def hx(v,n):
    v=str(v)
    if not re.fullmatch(r'[0-9a-f]{%d}'%n,v):raise Mal(400,'dato no valido')
    return v
def nombre(v):return (re.sub(r'[^A-ZÑ0-9 ]','',str(v).upper())[:12].strip()) or 'JUGADOR'
def jugador(d): # la primera vez se queda con la clave; despues hay que traer la misma
    u=hx(d.get('uid'),16);t=hashlib.sha256(hx(d.get('tok'),48).encode()).hexdigest();r=DB.execute('SELECT * FROM jugador WHERE uid=?',(u,)).fetchone()
    if r is None:DB.execute('INSERT INTO jugador(uid,tok,nombre,visto) VALUES(?,?,?,?)',(u,t,nombre(d.get('nombre')),int(time.time())))
    elif not hmac.compare_digest(r['tok'],t):raise Mal(403,'clave incorrecta')
    else:DB.execute('UPDATE jugador SET nombre=?,visto=? WHERE uid=?',(nombre(d.get('nombre')),int(time.time()),u))
    return u
def puntua(m,g):
    p=m['b'] if g==m['a'] else m['a'];R={r['uid']:r['rp'] for r in DB.execute('SELECT uid,rp FROM jugador WHERE uid IN(?,?)',(g,p))}
    n=DB.execute("SELECT COUNT(*) FROM combate WHERE estado='cerrado' AND t1>? AND ((a=? AND b=?) OR (a=? AND b=?))",(time.time()-86400,g,p,p,g)).fetchone()[0]
    k=32 if n<5 else(12 if n<12 else 0) # repetir mil veces contra el mismo no sirve para subir
    x=round(k*(1-1/(1+10**((R[p]-R[g])/400))));x=max(x,1) if k else 0
    DB.execute('UPDATE jugador SET rp=rp+?,w=w+1 WHERE uid=?',(x,g));DB.execute('UPDATE jugador SET rp=MAX(0,rp-?),l=l+1 WHERE uid=?',(x,p));DB.execute("UPDATE combate SET estado='cerrado',gana=? WHERE mid=?",(g,m['mid']))
def caducan(): # uno conto el final y el otro desaparecio: si los dos habian empezado, vale lo que dice el que se quedo
    for m in DB.execute("SELECT * FROM combate WHERE estado='medio' AND t1<?",(time.time()-ESPERA,)).fetchall():
        u,r=(m['a'],m['ra']) if m['ra'] else (m['b'],m['rb']);r=json.loads(r)
        if m['ia'] and m['ib'] and r['gana'] and r['por']=='abandono':puntua(m,u)
        elif not r['gana'] and m['ia'] and m['ib']:puntua(m,m['b'] if u==m['a'] else m['a'])
        else:DB.execute("UPDATE combate SET estado='nulo' WHERE mid=?",(m['mid'],))
    DB.execute("DELETE FROM combate WHERE estado='abierto' AND t<?",(time.time()-7200,))
def inicio(d):
    u=jugador(d);m=hx(d.get('mid'),24);v=hx(d.get('rival'),16)
    if u==v:raise Mal(400,'contra uno mismo no')
    r=DB.execute('SELECT * FROM combate WHERE mid=?',(m,)).fetchone();n=int(time.time())
    if r is None:DB.execute('INSERT INTO combate(mid,a,b,ia,ib,t,t1) VALUES(?,?,?,1,0,?,?)',(m,u,v,n,n))
    elif r['b']==u and r['a']==v:DB.execute('UPDATE combate SET ib=1 WHERE mid=?',(m,))
    elif r['a']!=u:raise Mal(409,'combate ajeno')
    return {'ok':1}
def resultado(d):
    u=jugador(d);mid=hx(d.get('mid'),24);m=DB.execute('SELECT * FROM combate WHERE mid=?',(mid,)).fetchone()
    if m is None or u not in(m['a'],m['b']):raise Mal(404,'ese combate no se anuncio')
    main=d.get('main');main=main if main in IDS else 'fran';DB.execute('UPDATE jugador SET main=? WHERE uid=?',(main,u))
    c='ra' if u==m['a'] else 'rb'
    if m['estado'] in('abierto','medio') and not m[c]:
        por=str(d.get('por',''));por=por if por in('','abandono','rendicion') else '';DB.execute(f"UPDATE combate SET {c}=?,estado='medio',t1=? WHERE mid=?",(json.dumps(dict(gana=bool(d.get('gana')),por=por,h=str(d.get('huella',''))[:32])),int(time.time()),mid));m=DB.execute('SELECT * FROM combate WHERE mid=?',(mid,)).fetchone()
        if m['ra'] and m['rb']:
            a,b=json.loads(m['ra']),json.loads(m['rb'])
            if a['gana']!=b['gana'] and m['ia'] and m['ib'] and (a['h']==b['h'] or a['por'] or b['por']):puntua(m,m['a'] if a['gana'] else m['b'])
            else:DB.execute("UPDATE combate SET estado='disputa' WHERE mid=?",(mid,))
    m=DB.execute('SELECT estado FROM combate WHERE mid=?',(mid,)).fetchone();r={'estado':m['estado']}
    if m['estado']=='cerrado':r['rp']=DB.execute('SELECT rp FROM jugador WHERE uid=?',(u,)).fetchone()['rp']
    return r
def perfil(d):
    u=jugador(d);r=DB.execute('SELECT nombre,rp,w,l,main FROM jugador WHERE uid=?',(u,)).fetchone();return dict(r)|{'puesto':DB.execute('SELECT COUNT(*) FROM jugador WHERE rp>?',(r['rp'],)).fetchone()[0]+1}
def ranking(q):
    n=min(100,max(1,int(q.get('n',['50'])[0])));return [dict(r) for r in DB.execute('SELECT nombre,rp,w,l,main FROM jugador WHERE w+l>0 ORDER BY rp DESC,w DESC LIMIT ?',(n,))]
class H(BaseHTTPRequestHandler):
    server_version='Guantazos/1';timeout=10
    def log_message(s,*a):pass
    def sal(s,c,o):
        b=json.dumps(o,ensure_ascii=False).encode();s.send_response(c);s.send_header('Content-Type','application/json; charset=utf-8');s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b)
    def limite(s): # 60 peticiones por minuto y direccion
        ip=s.headers.get('X-Real-IP') or s.client_address[0];n=time.time();L=[t for t in RATE.get(ip,[]) if n-t<60];L.append(n);RATE[ip]=L
        if len(RATE)>20000:RATE.clear()
        if len(L)>60:raise Mal(429,'mas despacio')
    def va(s,f):
        try:s.limite();c,o=200,f()
        except Mal as e:c,o=e.c,{'error':e.t}
        except (ValueError,TypeError,KeyError):c,o=400,{'error':'peticion no valida'}
        except Exception as e:print('ERROR',repr(e),flush=True);c,o=500,{'error':'fallo interno'}
        s.sal(c,o)
    def con(s,f,*a):
        with LOCK:
            try:caducan();r=f(*a);DB.commit();return r
            except BaseException:DB.rollback();raise
    def do_GET(s):
        u=urlparse(s.path)
        if u.path=='/ranking':s.va(lambda:s.con(ranking,parse_qs(u.query)))
        elif u.path=='/salud':s.sal(200,{'ok':1})
        else:s.sal(404,{'error':'no existe'})
    def do_POST(s):
        f={'/inicio':inicio,'/resultado':resultado,'/perfil':perfil}.get(urlparse(s.path).path)
        def g():
            if f is None:raise Mal(404,'no existe')
            n=int(s.headers.get('Content-Length','0'))
            if n<2 or n>4000:raise Mal(413,'demasiado grande')
            d=json.loads(s.rfile.read(n))
            if not isinstance(d,dict):raise Mal(400,'peticion no valida')
            return s.con(f,d)
        s.va(g)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--puerto',type=int,default=8080);p.add_argument('--escucha',default='0.0.0.0');p.add_argument('--datos',default='ranking.db');p.add_argument('--espera',type=int,default=180);a=p.parse_args();ESPERA=a.espera;abre(a.datos);print('Ranking en el puerto',a.puerto,flush=True);ThreadingHTTPServer((a.escucha,a.puerto),H).serve_forever()
