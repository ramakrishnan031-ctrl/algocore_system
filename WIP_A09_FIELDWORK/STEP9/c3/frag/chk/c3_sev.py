import re
from src import *
L15,blk=a15()
res=audit_records()
iss=[k for k,v in res.items() if v['rc'] and v['rc'].startswith('ISSUE')]
unk=[k for k,v in res.items() if v['rc'] and v['rc'].startswith('UNKNOWN')]
a=[k for k,v in L15.items() if v['part']=='a']; b=[k for k,v in L15.items() if v['part']=='b']
print('15a',len(a),set(a)==set(iss),'15b',len(b),set(b)==set(unk))
minor=[k for k in a if re.search(r'\bminor\b',L15[k]['head'])]
print('minor in head',len(minor))
# severity table ids
RL=RECT.split('\n')
s=next(i for i,l in enumerate(RL) if l.startswith('| Part | "minor" only'))
cols={}
for l in RL[s+2:s+9]:
    c=[x.strip() for x in l.split('|')[1:-1]]
    for j,cell in enumerate(c[1:8]):
        ids=re.findall(r'[A-Z]{2}-\d+',cell)
        for x in ids: cols.setdefault(x,[]).append(j)
print('sev ids',len(cols), set(cols)==set(a), [k for k,v in cols.items() if len(v)>1])
m3=[k for k,v in cols.items() if v[0] in (0,1,3)]
print('cols 1,2,4 count',len(m3),'== minor heads', set(m3)==set(minor), set(m3)^set(minor))
# UNKNOWN parts named in headlines
up=[k for k in a if 'UNKNOWN' in L15[k]['head']]
print('ISSUE heads naming UNKNOWN',up)
