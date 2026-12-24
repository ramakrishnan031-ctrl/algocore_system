"""mk_recs.py REVIEW OUT : ChatGPT's 11 recommendations and 5 suggestions, cut word for word from its review file."""
import re,sys
t=open(sys.argv[1],encoding='utf-8').read()
s5=t[t.index('5. CHATGPT RECOMMENDATIONS'):t.index('6. CHATGPT SUGGESTIONS')]; s6=t[t.index('6. CHATGPT SUGGESTIONS'):t.index('7. REGISTER AND NEXT-STEP')]
j=lambda x:re.sub(r'\n?=+\s*$','',x.strip()).strip()
CG={}; IDS={}
for m in re.finditer(r'^(G\d+) - IDs: ([^\n]+)\n\n(.*?)(?=^G\d+ - IDs|\Z)',s5,re.M|re.S): CG[m[1]]=' '.join(j(m[3]).split()); IDS[m[1]]=m[2].split(', ')
CQ={m[1]:' '.join(j(m[2]).split()) for m in re.finditer(r'^(Q-\d\d) — Legacy answer: OPEN\.\nFuture-system suggestion:\n(.*?)(?=^Q-\d\d —|\Z)',s6,re.M|re.S)}
assert list(CG)==[f'G{i}' for i in range(1,12)] and list(CQ)==[f'Q-0{i}' for i in range(1,6)]
sys.path.insert(0,'/home/user/a17/sheet/tools'); from data import G
for g in G: assert sorted(IDS[g[0]])==sorted(f[0] for f in g[3]),g[0]
flat=' '.join(t.split())
for x in list(CG.values())+list(CQ.values()): assert x in flat and '===' not in x
open(sys.argv[2],'w',encoding='utf-8').write(f'CG={CG!r}\nCQ={CQ!r}\n'); print('ok',[len(x) for x in CG.values()],[len(x) for x in CQ.values()])
