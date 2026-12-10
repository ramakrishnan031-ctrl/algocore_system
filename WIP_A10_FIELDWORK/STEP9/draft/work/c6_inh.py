import sys,re,collections,json,subprocess
sys.path.insert(0,"/home/claude/a10_fieldwork/STEP9/draft/work")
from lib import *
L=lines("AUDIT")
s,e=section_range(L,"### 2.4")
rows=[(ln,c) for ln,c in table_rows(L,s,e) if re.match(r"^A0\d ", c[0])]
print("2.4 rows:", len(rows), "unique:", len(set(c[0] for ln,c in rows)))
own=collections.Counter(c[1] for ln,c in rows); print(own)
kinds=collections.Counter()
for ln,c in rows:
    d=c[3]
    k="pointer" if d.startswith("pointer") else ("inline" if d.startswith("inline") else "record")
    kinds[(c[2].split()[0],k)]+=1
print(kinds)
tot=collections.Counter(k for (p,k) in kinds.elements()); print(tot)
# existence in owner AUDITs
base="doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
ls=subprocess.run(["git","-C",REPO,"ls-tree","-r","--name-only",COMMIT,base],capture_output=True,text=True).stdout.split("\n")
aud={f.split("/")[-1][:3]:f for f in ls if re.search(r"/A0\d_[A-Z_]+/A0\d_AUDIT_20",f)}
cache={}
miss=[]
for ln,c in rows:
    t,iid=c[0].split(" ",1)
    if t not in cache: cache[t]=show(aud[t])
    if not re.search(r"(?<![A-Za-z0-9-])"+re.escape(iid)+r"(?![0-9])", cache[t]): miss.append(c[0])
print("not found in owner AUDIT:", miss)
json.dump([c for ln,c in rows],open("inherited.json","w"))
# 4.2 table line refs at 0899107
O=lines("OIR")
s,e=section_range(L,"### 4.2")
for ln,c in table_rows(L,s,e):
    m=re.match(r"^(A0\d-\d\d) \(L(\d+)\)", c[0])
    if m:
        l=O[int(m.group(2))-1]
        if not l.startswith("| "+m.group(1)+" |"): print("4.2 line mismatch", m.group(1), m.group(2), l[:60])
print("4.2 rows checked")
