import sys; sys.path.insert(0,'/home/user/a12_work/m5/tools')
from m5lib import *
for s in ("### 5.2 ","### 6.2 ","### 7.2 ","### 8.2 "):
    for n,l in section("AUDIT",s):
        if s=="### 5.2 " : continue
        if l.strip(): print(n,l)
