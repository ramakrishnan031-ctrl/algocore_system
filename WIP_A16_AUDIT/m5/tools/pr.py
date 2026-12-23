import sys; sys.path.insert(0,'/home/user/a16_work/m5/tools')
from m5lib import *
R=records()
for i in sys.argv[1:]:
    print('#',i,'|',R[i]['f']['Actual behaviour and effective value'][1]); print('   X:',R[i]['f']['Cross-reference'][1][:500])
