import re, sys, runpy
audit = sys.argv[1]
L = open(audit, encoding="utf-8").read().splitlines()
keep, on = [], False
for l in L:
    if re.match(r"^## [4-8]\. ", l): on = True
    elif l.startswith("## "): on = False
    if on and not l.startswith("- Method:"): keep.append(l)
open("/tmp/parts_only.md", "w", encoding="utf-8").write("\n".join(keep))
