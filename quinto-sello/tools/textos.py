"""Junta los textos en un solo json para el juego (game/mapa/textos.json) y avisa de lineas que no caben."""
import os,json,re
A=os.path.dirname(os.path.abspath(__file__));T=A+'/../textos/'
Q={'fran','jose','joserra','nacho','joaquin','mohamed','karim','anselmo','abuela','yamina','abdel','raquel','vijay','samuel','pescador','legion','chaval','chavala','senor','taxista','enfermera','N','colono','aguador','panadera','nina','sereno','torero','paco','encarni','mimuna','hamed','pepe','toni','marga','salomon','pura','loli','piston','nora','dani','yas','ruben'}
AM=re.compile(r'\b(aghrum|nagna|leshen|leimon|banan|tjfeh|cúcar|qawit|ttubis|agach|ualo|nichan|batata)\b',re.I)
def lee():
    E={};C={};V={};D=[];w=0
    for f in('historia','misiones'):
        k=None
        for l in open(T+f+'.txt',encoding='utf8'):
            l=l.rstrip('\n')
            if not l:continue
            if l.startswith('# '):k=l[2:];assert k not in E,k;E[k]=[];continue
            m=re.match(r'([A-Za-z]+)(/r)?: (.+)$',l);assert m and m[1] in Q,l
            E[k].append([m[1],1 if m[2] else 0,m[3]]);w+=1
            if len(m[3])>205:print('larga',len(m[3]),l[:60])
    k=None
    for l in open(T+'charla.txt',encoding='utf8'):
        l=l.rstrip('\n')
        if not l:continue
        if l[0]=='@':k=l[1:];C[k]=[];continue
        P=[];par=''
        for q in l.split('|'):
            m=re.match(r'([a-z]+)(>[a-z]+)?: (.+)$',q);assert m and m[1] in Q,q
            P.append([m[1],0,m[3]]);w+=1
            if m[2]:par=m[2][1:]
        C[k].append(dict(l=P,q=sorted({p[0] for p in P}|({par} if par else set()))))
    k=None
    for l in open(T+'vecinos.txt',encoding='utf8'):
        l=l.rstrip('\n')
        if not l:continue
        if l[0]=='@':k=l[1:];V[k]=[]
        else:V[k].append(l);w+=1
    for l in open(T+'diccionario.txt',encoding='utf8'):
        if l.strip():D.append(l.rstrip('\n').split('|'))
    return E,C,V,D,w
if __name__=='__main__':
    E,C,V,D,w=lee();json.dump(dict(esc=E,cha=C,vec=V,dic=D),open(A+'/../game/mapa/textos.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    print('escenas',len(E),'charlas',sum(len(v) for v in C.values()),'lineas',w,'palabras del diccionario',len(D))
