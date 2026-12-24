import sys; sys.path.insert(0,'/home/user/a20/m5/tools')
from m5lib import *
I,IC=is_rows()
for k in sys.argv[1:]:
    print(k, "|".join((I.get(k) or IC.get(k))[1][1:])[:1500]); print()
