"""mk_recs.py REVIEW OUT : ChatGPT's eight recommendations, two suggestions and two pieces of advice, cut from its reply by script, word for word."""
import re,sys
R=open(sys.argv[1],encoding='utf-8').read().replace('\r','')
j=lambda s:' '.join(s.split())
CG={m[1]:j(m[3]) for m in re.finditer(r'(?ms)^(G\d) - IDs: ([^\n]+)\n\n(.*?)(?=\n\n)',R)}
CQ={m[1]:j(m[2]) for m in re.finditer(r"(?ms)^(Q-0\d) \([^\n]*\n\nRama's answer: OPEN\.\n\nChatGPT's suggestion for the new system:\n(.*?)(?=\n\n)",R)}
CR={m[1]:j(m[2]) for m in re.finditer(r'(?ms)^(R-\d) \([^\n]*\n\n(.*?)(?=\n\nR-2 |\n\n====)',R)}
assert list(CG)==['G%d'%i for i in range(1,9)] and list(CQ)==['Q-01','Q-02'] and list(CR)==['R-1','R-2']
open(sys.argv[2],'w',encoding='utf-8').write(f'CG={CG!r}\nCQ={CQ!r}\nCR={CR!r}\n')
for d in (CQ,CR): 
    for k,v in d.items(): print(k,v,'\n')
print({k:len(v) for k,v in CG.items()})
