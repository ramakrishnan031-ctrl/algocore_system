"""Print, for part record IDs given as arguments, the draft heading/row and the check verdict row (truncated).
Reads only the twelve named part files. Usage: partrec.py [-n CHARS] ID [ID ...]"""
import sys, re
BASE = "/home/user/a11_audit_fieldwork/"
FILES = {
    "FP": ("AU1/A11_AU1_FIRST_PROTECTION_AUDIT_DRAFT.md", "AU1_CHECK/A11_AU1_AUDIT_CHECK.md"),
    "RQ": ("AU2/A11_AU2_PROTECTION_FAILURE_RETRIES_EMERGENCY_EXIT_AUDIT_DRAFT.md", "AU2_CHECK/A11_AU2_AUDIT_CHECK.md"),
    "SB": ("AU3/A11_AU3_SMART_TARGET_BREAKEVEN_SL_BREACH_AUDIT_DRAFT.md", "AU3_CHECK/A11_AU3_AUDIT_CHECK.md"),
    "XF": ("AU4/A11_AU4_STRUCTURE_EXITS_EXIT_FILLS_POSITION_CLOSE_AUDIT_DRAFT.md", "AU4_CHECK/A11_AU4_AUDIT_CHECK.md"),
    "GT": ("AU5/A11_AU5_CNC_GTT_PROTECTION_AUDIT_DRAFT.md", "AU5_CHECK/A11_AU5_AUDIT_CHECK.md"),
    "SH": ("AU6/A11_AU6_SLIPPAGE_AND_SHADOW_RECORDS_AUDIT_DRAFT.md", "AU6_CHECK/A11_AU6_AUDIT_CHECK.md"),
}
args = sys.argv[1:]
n = 260
if args and args[0] == "-n":
    n = int(args[1]); args = args[2:]
cache = {}
def lines(path):
    if path not in cache:
        with open(BASE + path, encoding="utf-8") as f:
            cache[path] = f.read().splitlines()
    return cache[path]
for rid in args:
    pre = rid.split("-")[0]
    if pre not in FILES:
        print(rid, "unknown prefix"); continue
    d, c = FILES[pre]
    out = []
    for i, l in enumerate(lines(d), 1):
        if re.match(r"^#+ +" + re.escape(rid) + r"\b", l) or re.match(r"^\| *" + re.escape(rid) + r" *\|", l):
            out.append("D L%d: %s" % (i, l[:n]))
    for i, l in enumerate(lines(c), 1):
        if re.match(r"^\| *" + re.escape(rid) + r" *\|", l):
            out.append("C L%d: %s" % (i, l[:n]))
    print("== " + rid); print("\n".join(out) if out else "  (no heading/row found)")
