import re
from src import *
def norm(s): return re.sub(r'\s+',' ',s.replace('“','"').replace('”','"').replace('’',"'"))
b=afr_treat_block()
paras={}
cur=None
for l in b:
    m=re.match(r'Batch (\d) of A09',l)
    if m: cur=m.group(1); paras[cur]=l; continue
    if cur and l.startswith('- **Group'): paras[cur]+=' '+l
ents,summ,OLs=oir_entries()
disc=[l for l in OLs if l.startswith('**Discussion:**')][0]
paras['1']=disc
RL=RECT.split('\n')
for l in RL:
    m=re.match(r'  - \*\*Batch (\d)',l)
    if not m: continue
    n=m.group(1)
    P=norm(paras[n])
    for q in re.findall(r'"([^"]+)"',norm(l)):
        for piece in [p.strip(' .') for p in q.split('...') if p.strip(' .')]:
            if piece not in P: print('batch',n,'NOT IN BATCH PARA:',piece[:150])
    for c in re.findall(r'`([0-9a-f]{7})`',l): print('batch',n,'commit',c)
print('B1 disc check', 'I am not confirming' in disc)
