"""afr.py: rows of the Audit Findings Register (15 cells) as dictionaries."""
import re
REG = "/home/user/algocore_system/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/AUDIT_FINDINGS_REGISTER_2026-11-06.md"
KEYS = "id comp flow finding cat rec intended path actual evid cls sev raised treat status".split()
cells = lambda l: [x.strip() for x in re.split(r"(?<!\\)\|", l.rstrip("\n"))[1:-1]]
def rows():
    sec = None; o = []
    for ln, l in enumerate(open(REG, encoding="utf-8"), 1):
        m = re.match(r"## (A\d\d) ", l)
        if m: sec = m.group(1)
        if l.startswith("|") and sec:
            c = cells(l)
            if len(c) == 15 and c[0] not in ("Finding ID",) and not set(c[0]) <= set("-: "): o.append(dict(zip(KEYS, c), topic=sec, line=ln))
    return o
