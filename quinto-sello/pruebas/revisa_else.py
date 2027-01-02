"""Busca 'else'/'elif' que GDScript engancha al 'if' en linea de la linea anterior y no al que parece. uso: revisa_else.py"""
import re,glob,os,sys
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../game/scripts');n=0;mal=0
def limpia(l): # fuera textos y comentarios
    l=re.sub(r'"(\\.|[^"\\])*"','""',l);return l.split('#')[0].rstrip()
def corta(l): # instrucciones de una linea: parte por ':' y ';' fuera de parentesis
    P=[];a='';d=0
    for i,c in enumerate(l):
        if c in '([{':d+=1
        elif c in ')]}':d-=1
        if d==0 and c in ':;' and l[i+1:i+2]!='=':P.append(a);a=''
        else:a+=c
    return P+[a]
for f in sorted(glob.glob(D+'/*.gd')):
    L=open(f).read().split('\n')
    for i in range(1,len(L)):
        m=re.match(r'(\t*)(else|elif)\b',L[i])
        if not m:continue
        k=i-1
        while k>0 and not limpia(L[k]).strip():k-=1
        g=re.match(r'\t*',L[k]).group(0)
        if g!=m[1]:continue
        P=[x.strip() for x in corta(limpia(L[k]).strip())]
        if re.match(r'(if|elif)\b',P[0]) and any(re.match(r'if\b',x) for x in P[1:]):mal+=1;print(f'MAL {os.path.basename(f)}:{i+1}: {L[k].strip()[:110]}  >>  {L[i].strip()[:60]}');continue
        if '-v' in sys.argv and any(re.match(r'(if|for|while)\b',x) for x in P[1:]):n+=1;print(f'{os.path.basename(f)}:{i+1}: {L[k].strip()[:110]}  >>  {L[i].strip()[:60]}')
print('else enganchados donde no toca:',mal);sys.exit(mal>0)
