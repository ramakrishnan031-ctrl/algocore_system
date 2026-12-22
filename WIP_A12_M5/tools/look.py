import sys; sys.path.insert(0,'/home/user/a12_work/m5/tools')
from tables import *
print(list(R.items())[0]); print(G[0]); print(G[13]); print(list(AF.items())[0] if isinstance(AF,dict) else AF[0])
for k in list(SUMM)[:]: print(k, SUMM[k])
for k in ('A12-01','A12-06','A12-15'): print(k, ENT[k])
print(list(IC.items())[:3] if isinstance(IC,dict) else IC[:3])
for s in ("### 4.2","### 4.4","### 4.5","### 4.6"):
    ls=[l for n,l in section("AUDIT",s) if l.startswith('|')]; print(s,len(ls)); print("\n".join(x[:400] for x in ls[:4]))
print(P.keys())
