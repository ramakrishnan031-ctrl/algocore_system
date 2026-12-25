"""mk_recs.py REVIEW OUT : ChatGPT's six recommendations and three suggestions, cut from its reply by script, word for word."""
import re,sys
R=open(sys.argv[1],encoding='utf-8').read().replace('\r','')
CG={m[1]:' '.join(m[3].split()) for m in re.finditer(r'(?ms)^(G\d) - IDs: ([^\n]+)\n\n(.*?)(?=\n\n)',R)}
CQ={m[1]:' '.join(m[2].split()) for m in re.finditer(r'(?ms)^(Q-0\d) \([^\n]*\n\n(.*?)(?=\n\n)',R)}
assert list(CG)==['G%d'%i for i in range(1,7)] and list(CQ)==['Q-01','Q-02','Q-03']
open(sys.argv[2],'w',encoding='utf-8').write(f'CG={CG!r}\nCQ={CQ!r}\n'); print({k:len(v) for k,v in {**CG,**CQ}.items()})
