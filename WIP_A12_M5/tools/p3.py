import sys; sys.path.insert(0,'/home/user/a12_work/m5/tools')
from m5lib import *
R=records()
for k,r in R.items():
    print(k, '|', r['title'][-60:], '|| RES:', r['f']['Result and classification'][1][:330])
