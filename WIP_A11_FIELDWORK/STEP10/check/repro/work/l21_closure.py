#!/usr/bin/env python3
"""A11 step 10, drafting helper, l21: closure checks (record section 24).
Run: python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l21_closure.py
Inputs (git show at 10a51ac, SHA-256 checked by lib): the Topic Completion Register (entry A11, its "Open issues"
row), the Open Issues Register (the A11 section, parsed by l07_oir.parse) and the AUDIT (section 2.5).
Method: the "Open issues" row's A11 entry IDs and ranges ("A11-nn to A11-mm" expanded) against the 85 entries of the
register's A11 section; the earlier topics' entries that the row names ("Owner field names A11" and "mention A11 in
other fields") against the register entries of AUDIT 2.5 (keys C-01 to C-25 and C-b1 to C-b4).
Units: Open Issues Register entries.
Output: raw/L21_closure.txt (lines only, no table).
"""
import re
import sys

sys.path.insert(0, "/home/user/a11_step10_fieldwork/check/repro/work")
import lib  # noqa: E402
import l07_oir  # noqa: E402


def main():
    T = lib.lines_of("TCR")
    O = lib.lines_of("OIR")
    A = lib.lines_of("AUDIT")
    out = ["L21 closure: TCR (SHA-256 %s), OIR (SHA-256 %s), AUDIT (SHA-256 %s) at %s" % (
        lib.sha_of("TCR"), lib.sha_of("OIR"), lib.sha_of("AUDIT"), lib.COMMIT[:7]), ""]
    k = next(i for i, l in enumerate(T, 1) if l.startswith("| Topic ID | A11 |"))
    ln = next(i for i, l in enumerate(T, 1) if i > k and l.startswith("| Open issues |"))
    row = T[ln - 1]
    ids = []
    for m in re.finditer(r"\bA11-(\d\d)(?: to A11-(\d\d))?", row):
        a = int(m.group(1))
        b = int(m.group(2)) if m.group(2) else a
        for n in range(a, b + 1):
            if n not in ids:
                ids.append(n)
    _, _, _, entries = l07_oir.parse(O)
    reg = [int(e["id"].split("-")[1]) for e in entries]
    out.append("TCR entry A11, \"Open issues\" row at TCR line %d: A11 entries named (ranges expanded): %d" % (ln,
                                                                                                         len(ids)))
    out.append("equal to the Open Issues Register's A11 entries (%d): %s" % (len(reg), "yes" if sorted(ids) == sorted(reg)
                                                                          else "NO"))
    own = re.search(r"Owner field names A11 \(([^)]*)\)", row)
    men = re.search(r"mention A11 in other fields \(([^)]*)\)", row)
    own_ids = re.findall(r"A\d\d-\d\d", own.group(1)) if own else []
    men_ids = re.findall(r"A\d\d-\d\d", men.group(1)) if men else []
    a, b = lib.subsection_bounds(A, "2.5")
    c25 = {}
    for i in range(a - 1, b):
        if A[i].startswith("| C-"):
            c = lib.split_row(A[i])
            c25[c[0].strip()] = c[2].split(" / ")[0].split(" ")[0].strip()
    main25 = sorted(v for kk, v in c25.items() if not kk.startswith("C-b"))
    ref4 = {kk: v for kk, v in c25.items() if kk.startswith("C-b")}
    out.append("earlier entries the TCR row names as \"Owner field names A11\": %d; equal to AUDIT 2.5 keys C-01 to C-25 "
               "(%d): %s" % (len(own_ids), len(main25), "yes" if sorted(own_ids) == main25 else "NO"))
    out.append("earlier entries the TCR row names as mentioning A11 in other fields: %d (%s)" % (len(men_ids),
                                                                                             ", ".join(men_ids)))
    out.append("AUDIT 2.5 reference-only keys: %s" % "; ".join("%s %s" % (kk, v) for kk, v in sorted(ref4.items())))
    out.append("reference-only entries not named in the TCR row: %s" % (
        sorted(v for v in ref4.values() if v not in men_ids) or "none"))
    lib.write_raw("L21_closure.txt", out)


if __name__ == "__main__":
    main()
