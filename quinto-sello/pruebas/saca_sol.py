import sys,json,os
A=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,A+'/../tools')
import salas
json.dump({i:{s:(v[3].get('sol','') if len(v)>3 else '') for s,v in d['salas'].items()} for i,d in salas.D.items()},open(A+'/sol.json','w'),ensure_ascii=False,indent=0)
