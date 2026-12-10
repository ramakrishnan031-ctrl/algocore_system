import sys, re, collections
sys.path.insert(0, "/home/claude/a10_fieldwork/STEP9/draft/work")
from lib import *
L = lines("AUDIT"); recs = audit_records(L)
R = lines("AFR")
s,e = section_range(R, "### A10 findings")
rows = table_rows(R, s, e)
hdr = rows[0][1]; data=[(ln,c) for ln,c in rows[1:]]
print("AFR A10 rows:", len(data), "columns:", len(hdr)); print(hdr)
afr = {}
for ln,c in data:
    if len(c)!=len(hdr): print("BAD COLS", ln, len(c))
    afr[c[0]] = dict(zip(hdr,c)); afr[c[0]]["_line"]=ln
issue=[r for r,v in recs.items() if v["fields"].get("Result and classification",(0,""))[1].startswith("ISSUE")]
unk=[r for r,v in recs.items() if v["fields"].get("Result and classification",(0,""))[1].startswith("UNKNOWN")]
print("AUDIT ISSUE", len(issue), "UNKNOWN", len(unk))
print("in AFR not in AUDIT ISSUE/UNK:", set(afr)-set(issue)-set(unk))
print("in AUDIT ISSUE/UNK not in AFR:", (set(issue)|set(unk))-set(afr))
print("Status values:", collections.Counter(v["Status"] for v in afr.values()))
for k in unk: print(k, "status:", afr[k]["Status"], "| raised:", afr[k]["Raised with Rama"][:200], "| treat:", afr[k]["Agreed treatment (Phase 2 input), or OPEN"][:120])
# classification cell vs AUDIT result field opening
for rid in issue+unk:
    a=afr[rid]["Classification"]; r=recs[rid]["fields"]["Result and classification"][1]
    head_a=a.split(".")[0]; head_r=r.split(".")[0]
    if head_a!=head_r: print("CLASS DIFF", rid, "| AFR:", head_a, "| AUDIT:", head_r)
    t=afr[rid]["Finding"]; 
    if t!=recs[rid]["title"]: print("TITLE DIFF", rid, "\n  AFR:", t[:300], "\n  AUD:", recs[rid]["title"][:300])
    al = afr[rid]["AUDIT record"]
    print(rid, "| AUDIT record cell:", al, "| comp:", afr[rid]["Component"])
