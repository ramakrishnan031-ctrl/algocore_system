"""kw.py PATTERN... : statements of the six evidence files (and STUDY) that hold a pattern, with context"""
import sys,re; sys.path.insert(0,'/home/user/a17/m5/tools')
from m5lib import *
W=int(sys.argv[1])
for pat in sys.argv[2:]:
    print("####",pat); k=0
    for d in ("STUDY",)+EV:
        for n,l in enumerate(L[d],1):
            for m in re.finditer(pat,l,re.I):
                i=re.match(r"^(?:- |\| )(\w\w-[SPU]\d+)",l); print(f"  {d}:{n} {i[1] if i else ''}: …{l[max(0,m.start()-W):m.end()+W]}"); k+=1; break
            if k>=7: break
        if k>=7: break
