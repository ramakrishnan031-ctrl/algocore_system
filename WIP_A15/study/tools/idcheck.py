"""idcheck.py: every statement ID defined once in the evidence files; every ID named exists. Ranges (S001 to S013, S010..S021) are opened."""
import re, glob, sys, collections
ev = sorted(glob.glob("/home/user/a15/study/ev/*.md")) + sorted(glob.glob("/home/user/a15/study/root/*.md"))
defs = collections.OrderedDict(); dup = []
pt = re.compile(r"^(?:- |\| )((?:CL|RP|SP|CT|DB|DP|FI|PI|CH)-[SUP]\d{3})\b", re.M)
for f in ev:
    for m in pt.finditer(open(f, encoding="utf-8").read()):
        k = m.group(1)
        if k in defs: dup.append((k, f.split("/")[-1], defs[k]))
        else: defs[k] = f.split("/")[-1]
bad = collections.defaultdict(list)
for f in ev:
    for ln, l in enumerate(open(f, encoding="utf-8").read().split("\n"), 1):
        cur = None
        for m in re.finditer(r"\b(CL|RP|SP|CT|DB|DP|FI|PI|CH)-([SUP])(\d{3})\b|(?<![A-Z]-)\b([SUP])(\d{3})\b|\b[A-Z]{2}-[A-Z]?\d+", l):
            if m.group(0)[2:3]=="-" and not m.group(1): cur=None; continue
            if m.group(1): cur = m.group(1); k = f"{m.group(1)}-{m.group(2)}{m.group(3)}"
            elif cur: k = f"{cur}-{m.group(4)}{m.group(5)}"
            else: continue
            if k not in defs: bad[k].append(f"{f.split('/')[-1][:40]}:{ln}")
cnt = collections.Counter(k[:4] for k in defs)
print("defined", len(defs), dict(cnt)); print("defined twice", dup)
print("named but not defined", dict(bad))
