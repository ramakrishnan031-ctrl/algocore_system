import sys; sys.path.insert(0,'/home/user/a17/m5/tools')
from m5lib import *
R=records()
for i in R:
    if i[:2] in sys.argv[1:]:
        f=R[i]['f']; print('##',i,R[i]['title'][-60:]); print('A:',f['Actual behaviour and effective value'][1]); print('E:',f['Evidence'][1]); print('X:',f['Cross-reference'][1][:300])
