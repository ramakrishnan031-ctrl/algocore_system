"""Section C: every A11 record ID (FP, RQ, SB, XF, GT, SH, LC) that the AUDIT cites exists as a record of the
assembled AUDIT (block heading in n.3/n.4 or first cell of an n.4 row); FP-41 retired. Prints undefined IDs with
the line numbers and a short context. Usage: python3 -I -B ids_cited.py"""
import re
FW = "/home/user/a11_audit_fieldwork"
A = open(FW + "/ASSEMBLY/A11_AUDIT_2026-12-16.md", encoding="utf-8").read().split("\n")
defined = {}
sec = None
for i, l in enumerate(A, 1):
    m = re.match(r"^## (\d+)\. ", l)
    if m:
        sec = int(m.group(1))
    if sec is None or not 5 <= sec <= 11:
        continue
    m = re.match(r"^##### ((?:FP|RQ|SB|XF|GT|SH|LC)-\d{2}) ", l)
    if m:
        defined.setdefault(m.group(1), []).append(i)
    m = re.match(r"^\| ((?:FP|RQ|SB|XF|GT|SH|LC)-\d{2}) \|", l)
    if m:
        # only rows of n.4 tables count as definitions: find the nearest ### heading
        j = i
        while j > 0 and not A[j - 1].startswith("### "):
            j -= 1
        if j > 0 and re.match(r"^### \d+\.4 ", A[j - 1]):
            defined.setdefault(m.group(1), []).append(i)
cited = {}
for i, l in enumerate(A, 1):
    for m in re.finditer(r"(?<![A-Za-z0-9-])((?:FP|RQ|SB|XF|GT|SH|LC)-(\d{2}))(?![0-9])", l):
        cited.setdefault(m.group(1), []).append(i)
pref = {}
for k in defined:
    pref.setdefault(k[:2], []).append(int(k[3:]))
for p in sorted(pref):
    v = sorted(pref[p])
    gaps = [x for x in range(1, v[-1] + 1) if x not in v]
    print("defined", p, len(v), "from", v[0], "to", v[-1], "gaps", gaps)
dups = {k: v for k, v in defined.items() if len(v) > 1}
print("IDs defined more than once:", {k: v for k, v in dups.items()} or "none")
und = sorted(k for k in cited if k not in defined)
print("cited but not defined:", und)
for k in und:
    for i in sorted(set(cited[k])):
        l = A[i - 1]
        p = l.find(k)
        print("  ", k, "L%d" % i, repr(l[max(0, p - 90):p + 60]))
    print("   total mentions", len(cited[k]))
