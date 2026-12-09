import sys; sys.path.insert(0,'/home/claude/a10_fieldwork/ASSEMBLY/checkwork')
from ids import *
for k,n in (('P2',144),('P5',92)):
    got={x for x,_ in starts(DR[k])}
    miss=[f'{k}-S{i:03d}' for i in range(1,n+1) if f'{k}-S{i:03d}' not in got]
    print(k,miss)
    for m in miss[:20]:
        for i,l in enumerate(open(DR[k]),1):
            if m in l: print('  ',i,l.rstrip()[:130]); break
