import re
from src import *
RL=RECT.split('\n')
a=[l for l in AL if l.startswith('| IC-')]
r=[l for l in RL if l.startswith('| IC-')]
print('IC rows audit',len(a),'record',len(r),'equal',a==r)
# AUDIT 13 table
s=next(i for i,l in enumerate(AL) if l.startswith('| Topic | Parts and records named'))
print(AL[s][:300])
order=['PD','PS','RE','FL','LR','GA','XC']
src={}
for l in AL[s+2:]:
    if not l.startswith('| A'): break
    c=[x.strip() for x in re.split(r'(?<!\\)\|',l)[1:-1]]
    ids=sorted(set(re.findall(r'\b(?:PD|PS|RE|FL|LR|GA|XC)-\d+\b',c[1])),key=lambda z:(order.index(z[:2]),int(z[3:])))
    src[c[0]]=ids
    # earlier-topic IDs inside column 2 that look like A09 IDs but belong to other topics?
    for m in re.finditer(r'(A0\d) ((?:PD|PS|RE|FL|LR|GA|XC)-\d+)',c[1]): print('  foreign-prefixed id in col2',c[0],m.group(0))
s2=next(i for i,l in enumerate(RL) if l.startswith('| Receiving topic |'))
for l in RL[s2+2:]:
    if not l.startswith('|'): break
    c=[x.strip() for x in l.split('|')[1:-1]]
    ids=[x.strip() for x in c[1].split(',')]
    if ids!=src[c[0]] or int(c[2])!=len(ids): print('HANDOFF DIFF',c[0])
print('topics',list(src))
