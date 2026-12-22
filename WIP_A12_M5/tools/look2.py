import sys; sys.path.insert(0,'/home/user/a12_work/m5/tools')
from tables import *
for s in ("### 4.1","### 4.2","### 4.3","### 4.4","### 4.5","### 4.6"):
    ls=section("AUDIT",s)
    for n,l in ls:
        if not l.startswith('|'): print(n,l[:900])
    k=Counter()
    for n,l in ls:
        if re.match(r"^\| \d+",l):
            c=cells(l); w=re.split(r"[ ,;(]",c[-1])[0]
            has=tuple(x for x in("ISSUE","UNKNOWN","MATCH","no A12-side") if re.search(r"\b"+x,c[-1]))
            k[has]+=1
            if not has or w not in("ISSUE","MATCH","no","UNKNOWN"): print("   OTHER",n,c[0],c[1],'=>',c[-1][:300])
    print(s,dict(k))
