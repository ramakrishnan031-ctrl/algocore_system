import sys; sys.path.insert(0,'/home/user/a12_work/m5/tools')
from m5lib import *
summ,ent=oir()
for k in ent:
    f=ent[k]['f']
    print('##',k,ent[k]['title'])
    if k>='A12-06':
        print('Q:',f['Question or discrepancy'][:1800]); print('ST:',f['Status']); 
    if k=='A12-15':
        for a,b in f.items(): print('  ',a,':',b)
