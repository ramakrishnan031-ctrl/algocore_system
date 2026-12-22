import sys; sys.path.insert(0,'/home/user/a12_work/m5/tools')
from m5lib import *
for d in ("AUDIT","IS"):
    for n,l in enumerate(L[d],1):
        for m in re.finditer(r"IS-(465|239)\b",l): print(d,n,l[max(0,m.start()-160):m.end()+80])
for n,l in section("AUDIT","### 4.2 "): print(n,l[:260])
