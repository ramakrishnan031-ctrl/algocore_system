#!/usr/bin/env python3
"""A11 step 10, drafting helper, l16: the UNKNOWN items carried forward (record section 21).
Run: python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l16_carried.py
Inputs (git show at 10a51ac, SHA-256 checked by lib): the AUDIT (section 2.3 and the record blocks), the Audit
Findings Register (A11 findings table) and the Open Issues Register (A11 summary table).
Method: each row "| D-U-nn |" of AUDIT 2.3 gives the STUDY item (A11-U-nn, from its manifest cell) and the records
the part names (cell 5); each record's result is its own (lib.record_result); for each record that is UNKNOWN / NOT
ESTABLISHED, its Audit Findings Register status (cell 15) and the Open Issues Register entries whose summary row names
it (l07_oir.records_map). Every one of the 14 UNKNOWN / NOT ESTABLISHED records is checked for whether some 2.3 row
names it.
Units: 2.3 rows (one per STUDY UNKNOWN item); records.
Output: raw/L16_carried.txt with table L16_U_ITEMS and the checks.
"""
import re
import sys

sys.path.insert(0, "/home/user/a11_step10_fieldwork/check/repro/work")
import lib  # noqa: E402
import l04_afr  # noqa: E402
import l07_oir  # noqa: E402

REC = re.compile(r"\b((?:FP|RQ|SB|XF|GT|SH|LC)-\d\d)\b")
UNK = "UNKNOWN / NOT ESTABLISHED"


def main():
    A = lib.lines_of("AUDIT")
    R = lib.lines_of("AFR")
    O = lib.lines_of("OIR")
    out = ["L16 carried: AUDIT (SHA-256 %s), AFR (SHA-256 %s), OIR (SHA-256 %s) at %s" % (
        lib.sha_of("AUDIT"), lib.sha_of("AFR"), lib.sha_of("OIR"), lib.COMMIT[:7]), ""]
    res = {r["id"]: lib.record_result(r) for r in lib.audit_records(A)}
    unk = [k for k, v in res.items() if v == UNK]
    _, _, frows = l04_afr.afr_rows(R)
    afr = {c[0].strip(): (i, c[14].strip()) for i, c in frows}
    _, _, summary, _ = l07_oir.parse(O)
    rm = l07_oir.records_map(summary)
    a, b = lib.subsection_bounds(A, "2.3")
    rows = [(i + 1, lib.split_row(A[i])) for i in range(a - 1, b) if A[i].startswith("| D-U-")]
    out.append("AUDIT 2.3 rows D-U-nn: %d; UNKNOWN / NOT ESTABLISHED records in the AUDIT: %d" % (len(rows), len(unk)))
    out.append("BEGIN TABLE L16_U_ITEMS")
    out.append("| STUDY item | AUDIT 2.3 key | Part and place | Records the part names, with result | UNKNOWN / NOT "
               "ESTABLISHED records among them: AFR line and status | Open Issues Register entries naming those records |"
               " AUDIT line |")
    out.append("|---|---|---|---|---|---|---|")
    named_unk = set()
    for ln, c in rows:
        m = re.search(r"A11-U-\d\d", c[2])
        item = m.group(0) if m else "NOT FOUND"
        recs = []
        for x in REC.findall(c[4]):
            if x not in recs:
                recs.append(x)
        withres = ", ".join("%s %s" % (x, res.get(x, "(no counted record)")) for x in recs) or "-"
        us = [x for x in recs if res.get(x) == UNK]
        named_unk.update(us)
        ua = "; ".join("%s: AFR line %d, %s" % (x, afr[x][0], afr[x][1]) if x in afr else "%s: not in the AFR" % x
                       for x in us) or "none"
        uo = "; ".join("%s: %s" % (x, ", ".join(rm.get(x, [])) or "none") for x in us) or "-"
        out.append("| %s | %s | %s | %s | %s | %s | %d |" % (item, c[0].strip(), c[1].strip(), withres, ua, uo, ln))
    out.append("END TABLE L16_U_ITEMS")
    out.append("UNKNOWN / NOT ESTABLISHED records named in some 2.3 row: %d of %d" % (len(named_unk), len(unk)))
    out.append("UNKNOWN / NOT ESTABLISHED records named in no 2.3 row: %s" % (sorted(set(unk) - named_unk) or "none"))
    lib.write_raw("L16_carried.txt", out)


if __name__ == "__main__":
    main()
