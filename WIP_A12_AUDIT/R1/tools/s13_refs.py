import re,sys
D="/home/user/a12_work/audit/draft/"
for p in ["AM","EQ","AR","EJ"]:
    t=open(D+f"part_{p}.md").read()
    recs=re.split(r"(?m)^##### ",t)
    for r in recs[1:]:
        rid=r.split()[0]
        for m in re.finditer(r"[^.;(]*(section 13|STUDY addition|STUDY does not|not in the STUDY|the STUDY)[^.;)]*",r):
            print(rid,"|",m.group(0).strip()[:260])
    for l in t.split("\n"):
        if l.startswith("| ") and re.search(r"section 13|STUDY addition|STUDY",l): print("ROW",l[:300])
