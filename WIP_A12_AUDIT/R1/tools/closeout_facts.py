"""Facts for the close-out note: findings per heading, grades, and the v1 records and rows that no finding names in its location field.
Usage: python3 -I -B closeout_facts.py <findings.txt> <F8_COMPLETE.txt>"""
import re, sys
T = open(sys.argv[1], encoding="utf-8").read()
head = None; per = {}; order = []
locs = {}; full = {}
for l in T.split("\n"):
    if l.startswith("--- "): head = l.strip("- "); order.append(head); per[head] = []; continue
    m = re.match(r"(C-\d{3}) \| (REQUIRED|MINOR) \| (.*?) \| ", l)
    if m: per[head].append((m.group(1), m.group(2))); locs[m.group(1)] = m.group(3); full[m.group(1)] = l
for h in order:
    v = per[h]; print(f"{v[0][0]}..{v[-1][0]} n={len(v)} REQ={sum(g=='REQUIRED' for _,g in v)} MIN={sum(g=='MINOR' for _,g in v)} | {h}")
print("total", sum(len(v) for v in per.values()))
def ids(s):
    out = set()
    for m in re.finditer(r"\b(AM|EQ|AR|EJ)-(\d{2}) to (?:(?:AM|EQ|AR|EJ)-)?(\d{2})\b", s):
        out |= {f"{m.group(1)}-{k:02d}" for k in range(int(m.group(2)), int(m.group(3)) + 1)}
    return out | set(re.findall(r"\b(?:AM|EQ|AR|EJ)-\d{2}\b", s))
rng = {"AM": ((1, 12), (20, 30)), "EQ": ((1, 22), (30, 45)), "AR": ((1, 24), (30, 45)), "EJ": ((1, 13), (30, 40))}
rec = {f"{p}-{k:02d}" for p, (a, b) in rng.items() for k in range(a[0], a[1] + 1)}
mat = {f"{p}-{k:02d}" for p, (a, b) in rng.items() for k in range(b[0], b[1] + 1)}
nl = set().union(*(ids(s) for s in locs.values())); na = set().union(*(ids(s) for s in full.values()))
for name, S in (("records", rec), ("MATCH rows", mat)):
    print(name, len(S), "named in a location field", len(S & nl), "| not in any location field:", len(S - nl), sorted(S - nl), "| of these named nowhere:", sorted(S - na))
f8 = open(sys.argv[2], encoding="utf-8").read()
a = re.findall(r"^C-\d{3} \|.*$", f8, flags=re.M); b = [l for l in T.split("\n") if re.match(r"C-(129|1[34]\d) \|", l)]
print("F8 findings", len(a), "identical to the last part of the file:", a == b)
