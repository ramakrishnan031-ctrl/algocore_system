import sys; sys.path.insert(0,'/home/user/a12_work/m5/tools')
from m5lib import *
m=match_rows()
for k,v in (m.items() if isinstance(m,dict) else enumerate(m)):
    print(k,'|',v)
