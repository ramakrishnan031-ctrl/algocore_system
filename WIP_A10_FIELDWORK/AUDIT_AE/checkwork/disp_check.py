import csv, re, sys
man = "/home/claude/a10_fieldwork/AUDIT_PLAN/A10_AUDIT_ALLOCATION_MANIFEST.tsv"
dr = "/home/claude/a10_fieldwork/AUDIT_AE/A10_AUDIT_AE_DRAFT.md"
rows = [r for r in csv.DictReader(open(man), delimiter="\t") if r["part"] == "AE"]
print("manifest AE rows:", len(rows))
lines = open(dr).read().split("\n")
# section AE.2 table rows
s = next(i for i,l in enumerate(lines) if l.startswith("## AE.2"))
e = next(i for i,l in enumerate(lines) if l.startswith("## AE.3"))
tab = [l for l in lines[s:e] if l.startswith("| ") and not l.startswith("|---") and not l.startswith("| Item") and not l.startswith("| Prior")]
first = []
for l in tab:
    c = l.split("|")[1].strip()
    m = re.match(r"(A10-(?:AP|U)-\d+)", c)
    if m: first.append(m.group(1)); continue
    m = re.match(r"([A-Z]+-\d+) \((A\d\d)\)", c)
    if m: first.append(f"{m.group(2)} {m.group(1)}"); continue
    first.append("??"+c)
print("disposition rows:", len(tab))
want = [r["item"] for r in rows]
from collections import Counter
cnt = Counter(first)
miss = [w for w in want if cnt[w]==0]; dup=[k for k,v in cnt.items() if v>1]; extra=[k for k in cnt if k not in want]
print("missing:", miss); print("duplicates:", dup); print("extra:", extra)
# record column
recs = Counter()
for l, it in zip(tab, first):
    rc = l.rstrip().rstrip("|").split("|")[-1].strip()
    ids = re.findall(r"AE-\d+", rc)
    recs[it] = ids[0] if ids else rc
    print(it, "->", rc[:70])
# records defined
defined = set(re.findall(r"^##### (AE-\d+)", open(dr).read(), re.M)) | set(re.findall(r"^\| (AE-\d+) \|", open(dr).read(), re.M))
print("records defined:", sorted(defined, key=lambda x:int(x[3:])), len(defined))
used = {v for v in recs.values() if v.startswith("AE-")}
print("records cited by dispositions but not defined:", used-defined)
print("defined records not used by any disposition:", sorted(defined-used, key=lambda x:int(x[3:])))
