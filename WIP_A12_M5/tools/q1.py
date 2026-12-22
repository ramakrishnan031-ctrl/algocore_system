import sys; sys.path.insert(0,'/home/user/a12_work/m5/tools')
from m5lib import *
r=records()
print(type(r), len(r))
for k,v in (r.items() if isinstance(r,dict) else enumerate(r)):
    print(k, '|', v['title'] if isinstance(v,dict) else v)
