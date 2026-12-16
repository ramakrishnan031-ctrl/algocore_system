"""Section D: each RES row's claude_resolution is the opening of its RESOLUTION item (whitespace normalised).
Usage: python3 -I -B res_prefix.py"""
import re
FW = "/home/user/a11_audit_fieldwork"
R = open(FW + "/inputs/assembly/A11_AUDIT_CONSOLIDATED_RESOLUTION_AU1_TO_AU7_REV1_2026-12-16.txt", encoding="utf-8").read()
L = [l.rstrip("\n").split("\t") for l in open(FW + "/ASSEMBLY/ASSEMBLY_LEDGER.tsv", encoding="utf-8")][1:]
N = lambda s: re.sub(r"\s+", " ", s).strip()
lines = R.split("\n")
s10 = next(i for i, l in enumerate(lines) if l.startswith("10. RECORDS OBSERVATIONS"))
s11 = next(i for i, l in enumerate(lines) if l.startswith("11. PROCESS DEVIATION"))
s12 = next(i for i, l in enumerate(lines) if l.startswith("12. WHAT THE ASSEMBLER"))
s13 = next(i for i, l in enumerate(lines) if l.startswith("13. COUNTS"))
for n, r in enumerate(L, 1):
    if r[0] != "RES":
        continue
    it, cr = r[1], r[3]
    start = None
    if it.startswith("6 ("):
        au = it[3:6]
        start = next(i for i, l in enumerate(lines) if l.startswith(au + " (") and i > 200 and i < 260)
        txt = lines[start]
    elif re.match(r"^10\.\d$", it) or re.match(r"^12\.\d$", it):
        a, b = (s10, s11) if it.startswith("10") else (s12, s13)
        k = it.split(".")[1]
        start = next(i for i in range(a, b) if lines[i].startswith(k + ". "))
        txt = lines[start][len(k) + 2:]
    elif it in ("4", "11"):
        start = next(i for i, l in enumerate(lines) if l.startswith(it + ". "))
        txt = lines[start]
    else:
        start = next(i for i, l in enumerate(lines) if l.startswith(it + " "))
        txt = lines[start][len(it) + 1:]
    # gather continuation lines
    j = start + 1
    while j < len(lines) and lines[j].startswith("  ") and not re.match(r"^\s*\d", lines[j]):
        txt += " " + lines[j]
        j += 1
    ok = N(txt).startswith(N(cr)) or N(cr) in N(txt)
    print("LR-%03d RES %-7s L%-4d %s | %s" % (n, it, start + 1, "PREFIX OK" if ok else "DIFFERS", "" if ok else (N(cr)[:90] + " /// " + N(txt)[:90])))
