import re,collections
from src import *
# statement registry
S={}
for n,t in EV.items():
    ms=list(re.finditer(r'\*\*(P0\d-S\d{3})\*\*',t))
    for i,m in enumerate(ms):
        body=t[m.end():m.end()+260]
        mk=re.search(r'\((corrected|added) at check',body)
        S[m.group(1)]=dict(file=n,mark=(mk.group(0) if mk else ''),body=t[m.end():(ms[i+1].start() if i+1<len(ms) else len(t))])
cnt=collections.Counter(k[:3] for k in S); print(len(S),cnt)
print(collections.Counter(v['mark'][:20] for v in S.values()))
# INV-S
inv=set(re.findall(r'\*\*(INV-S\d\d)\*\*',EV['A09_SOURCE_FILE_INVENTORY_2026-12-01.md'])); print('INV',sorted(inv)[:3],len(inv))
# record citations
RL=RECT
cited=set()
probs=[]
# expand ranges "Pnn-Saaa to Pnn-Sbbb"
for m in re.finditer(r'(P0\d-S\d{3})(?: to (P0\d-S\d{3}))?',RL):
    a=m.group(1); b=m.group(2)
    if a not in S: probs.append(('missing',a))
    if b:
        if b not in S: probs.append(('missing',b))
    cited.add(a)
print('cited',len(cited),'problems',probs)
# annotation checks: "Pxx-Sxxx, corrected at check" / "added at check"
for m in re.finditer(r'(P0\d-S\d{3})(?: to P0\d-S\d{3})?, (corrected|added) at check',RL):
    k=m.group(1); kind=m.group(2)
    mk=S[k]['mark']
    if kind not in mk: print('ANNOT mismatch',k,kind,'| evidence mark:',mk or '(none)')
# statements cited bare which are marked corrected/added in evidence (informational)
bare=[k for k in cited if S.get(k,{}).get('mark') and not re.search(re.escape(k)+r'(?: to P0\d-S\d{3})?, (corrected|added) at check',RL)]
print('cited without annotation but marked in evidence:',sorted(bare))
for m in re.finditer(r'INV-S\d\d',RL):
    if m.group(0) not in inv: print('INV missing',m.group(0))
