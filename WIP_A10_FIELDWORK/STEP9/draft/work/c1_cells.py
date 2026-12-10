import sys, re
sys.path.insert(0, "/home/claude/a10_fieldwork/STEP9/draft/work")
from lib import *
L=lines("AUDIT"); recs=audit_records(L)
R=lines("AFR"); s,e=section_range(R,"### A10 findings"); rows=table_rows(R,s,e); hdr=rows[0][1]
afr={c[0]:dict(zip(hdr,c)) for ln,c in rows[1:]}
colmap={"Area and flow":"Area and flow","Issue category":"Issue category","Intended behaviour and its source":"Intended behaviour and source","Code path":"Actual code path","Actual behaviour and effective value":"Actual behaviour and effective value","Evidence":"Evidence","Classification":"Result and classification","Severity or impact":"Severity or impact where established"}
bad=0; nlines=0
for rid,row in afr.items():
    for col,fld in colmap.items():
        cell=row[col]
        m=re.search(r"\(AUDIT line (\d+)\)\s*$", cell)
        txt=re.sub(r"\s*\(AUDIT line \d+\)\s*$","",cell)
        txt=txt.replace(" (…)","").replace("(…)","")
        f=recs[rid]["fields"].get(fld)
        if not f:
            # code path+behaviour combined
            f=recs[rid]["fields"].get("Actual code path and behaviour") if col in ("Code path","Actual behaviour and effective value") else None
        if not f: print("NOFIELD", rid, col, cell[:80]); bad+=1; continue
        ok = f[1].startswith(txt.rstrip()) or txt.replace("\\|","|") in f[1]
        if m:
            nlines+=1
            if int(m.group(1))!=f[0]: print("LINE DIFF", rid, col, m.group(1), f[0])
        if not ok: print("TEXT DIFF", rid, col, "|", txt[:120]); bad+=1
print("checked; text diffs/nofield:", bad, "; line refs:", nlines)
