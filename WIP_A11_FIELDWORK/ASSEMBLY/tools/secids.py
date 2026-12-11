"""Print, per heading of an assembled evidence file, the statement IDs it holds (compressed ranges).
Usage: secids.py <part>"""
import re, sys
F = {"P1": "A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md",
     "P2": "A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md",
     "P3": "A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md",
     "P4": "A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md",
     "P5": "A11_CNC_GTT_PROTECTION_2026-12-12.md",
     "P6": "A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md",
     "P7": "A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md"}
p = sys.argv[1]
L = open("/home/user/a11_fieldwork/ASSEMBLY/evidence/" + F[p], encoding="utf-8").read().split("\n")
cur = None; ids = {}; order = []
for x in L:
    m = re.match(r"^(#{2,3}) (\d+(?:\.\d+)?)\.? ", x)
    if m:
        cur = m.group(2); order.append(cur); ids[cur] = []; continue
    m = re.match(r"^- (P\d-[SM]\d+)", x)
    if m and cur:
        ids[cur].append(m.group(1))
def comp(l):
    out = []; i = 0
    while i < len(l):
        j = i
        while j + 1 < len(l) and l[j+1][:4] == l[i][:4] and int(l[j+1][4:]) == int(l[j][4:]) + 1:
            j += 1
        out.append(l[i] if i == j else "%s to %s" % (l[i], l[j])); i = j + 1
    return ", ".join(out)
for s in order:
    if ids[s]:
        print(s, comp(ids[s]))
