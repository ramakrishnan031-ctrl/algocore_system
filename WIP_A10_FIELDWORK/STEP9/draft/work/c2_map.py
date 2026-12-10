import sys, re, collections, json
sys.path.insert(0, "/home/claude/a10_fieldwork/STEP9/draft/work")
from lib import *
R = lines("AFR")
s,e = section_range(R, "### A10 findings")
rows = table_rows(R, s, e); hdr=rows[0][1]
afr={c[0]:dict(zip(hdr,c)) for ln,c in rows[1:]}
for ln,c in rows[1:]: afr[c[0]]["_line"]=ln
m={}
for rid,v in afr.items():
    t=v["Agreed treatment (Phase 2 input), or OPEN"]; r=v["Raised with Rama"]
    mt=re.match(r"A10 batch (\d), item (\d+), T3: treatment OPEN \(Open Issues Register (A10-\d\d)\)", t)
    mr=re.search(r"A10 issue discussion batch (\d), item (\d+).*?Open Issues Register (A10-\d\d)", r)
    m[rid]=(mt.groups() if mt else None, mr.groups() if mr else None)
    if mt and mr and mt.groups()!=mr.groups(): print("MISMATCH", rid, mt.groups(), mr.groups())
    if not mt: print(rid, "treat cell:", t[:150])
for rid,(a,b) in m.items():
    if a: print(rid, a, "| raised:", afr[rid]["Raised with Rama"][:260])
json.dump({k:v[0] for k,v in m.items()}, open("afr_map.json","w"))
print()
for rid in ["AE-15","AS-13","AS-14","AL-10","AX-03"]:
    print(rid, "RAISED:", afr[rid]["Raised with Rama"]); print()
for rid in ["AE-16","AE-36"]:
    for col in hdr:
        if "latent" in afr[rid][col]: print(rid, "latent in column:", col, "->", afr[rid][col][:400]); print()
