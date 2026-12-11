"""Print an outline of an assembled evidence file: per heading, each statement's ID and the start of its final text.
Usage: outline.py <part P1..P7> <first section number> <last section number> <chars>"""
import re, sys
F = {"P1": "A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md",
     "P2": "A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md",
     "P3": "A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md",
     "P4": "A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md",
     "P5": "A11_CNC_GTT_PROTECTION_2026-12-12.md",
     "P6": "A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md",
     "P7": "A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md"}
p, a, b, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
L = open("/home/user/a11_fieldwork/ASSEMBLY/evidence/" + F[p], encoding="utf-8").read().split("\n")
sec = None; cur = None; buf = []
STOP = ("Check (", "Resolution (", "Draft wording", ">", "(corrected at", "(added at check", "Check wording")
def flush():
    global cur, buf
    if cur:
        t = " ".join(x.strip() for x in buf)
        t = re.sub(r"\s+", " ", t)
        print(t[:n])
    cur = None; buf = []
for x in L:
    m = re.match(r"^(#{2,3}) (\d+)(?:\.(\d+))? ", x)
    if m:
        flush()
        sec = int(m.group(2))
        if a <= sec <= b:
            print(x[:110])
        continue
    if sec is None or not (a <= sec <= b):
        continue
    if re.match(r"^- (P\d-[SM]\d+)", x):
        flush(); cur = x; buf = [x[2:]]; continue
    if cur:
        s = x.strip()
        if s.startswith(STOP) or x.startswith("- ") or x.startswith("**") or not s:
            flush(); continue
        buf.append(x)
flush()
