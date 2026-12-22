import sys; sys.path.insert(0,'/home/user/a12_work/m5/tools')
from m5lib import *
r=records()
fs=sys.argv[1].split(',')
for i in sys.argv[2:]:
    print('##',i,r[i]['title'][:160])
    for f in fs:
        for k,(n,t) in r[i]['f'].items():
            if k.startswith(f): print('  -',k,n,':',t)
