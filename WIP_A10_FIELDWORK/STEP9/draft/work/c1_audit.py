import sys, re, collections
sys.path.insert(0, "/home/claude/a10_fieldwork/STEP9/draft/work")
from lib import *
L = lines("AUDIT")
recs = audit_records(L)
print("record blocks:", len(recs))
res = collections.OrderedDict()
for rid,r in recs.items():
    rf = r["fields"].get("Result and classification")
    rt = rf[1] if rf else "(none)"
    if rt.startswith("ISSUE"): k="ISSUE"
    elif rt.startswith("UNKNOWN"): k="UNKNOWN"
    elif "Records observation" in r["title"] or rt.lower().startswith("records observation"): k="RO"
    else: k="OTHER:"+rt[:60]
    res[rid]=k
    print(rid, r["line"], k, "|", rt[:110].replace("\n"," "))
cnt = collections.Counter((rid[:2],k) for rid,k in res.items())
print(cnt)
# match tables
for part,sec in [("AE","### 5.4"),("AS","### 6.4"),("AL","### 7.4"),("AX","### 8.4")]:
    s,e = section_range(L, sec)
    rows = [ (ln,c) for ln,c in table_rows(L,s,e) if re.match(r"^(AE|AS|AL|AX)-\d+$", c[0])]
    ids=[c[0] for ln,c in rows]
    print(part, sec, s, e, len(rows), ids)
    for ln,c in rows:
        last=c[-1]
        if not last.startswith("MATCH"): print("   non-MATCH-start:", c[0], ln, last[:200])
