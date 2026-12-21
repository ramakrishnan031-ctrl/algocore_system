#!/usr/bin/env python3
"""A11 step 10, drafting helper: L04, the Audit Findings Register's A11 entries (record sections 11, 12, 18; R2).
Run: python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l04_afr.py
Input: the Audit Findings Register at 10a51ac (git show; SHA-256 checked); the AUDIT (for the record set).
Method: the table under "### A11 findings" (header row "| Finding ID | Component | ..."), one row per entry, cells
split on unescaped vertical bars. Fields: ID = cell 1 (Finding ID); AUDIT record = cell 6; classification = cell 11;
raised with Rama = cell 13; treatment = cell 14 ("Agreed treatment (Phase 2 input), or OPEN"); status = cell 15. The
treatment group is the "group Bnn-TGn" named in cell 13 (raised with Rama) or cell 14; the batch is the first
"batch Bnn" in cell 13. Open Issues Register entries named in cells 13 to 15 are listed as "A11-nn".
Output: raw/L04_afr.txt: one line per entry (source order) with AFR line, uniqueness and completeness against the
AUDIT's 208 ISSUE and UNKNOWN records, the treatment and status values (counted), the groups with their records.
"""
import re
import sys

sys.path.insert(0, "/home/user/a11_step10_fieldwork/check/repro/work")
import lib  # noqa: E402


def afr_rows(A):
    start = None
    for i, l in enumerate(A, 1):
        if l.startswith("### A11 findings"):
            start = i
            break
    hdr = None
    rows = []
    for i in range(start + 1, len(A) + 1):
        l = A[i - 1]
        if l.startswith("| Finding ID"):
            hdr = (i, lib.split_row(l))
            continue
        if hdr and lib.is_sep_row(l):
            continue
        if hdr and l.startswith("|"):
            rows.append((i, lib.split_row(l)))
        elif hdr and rows and not l.startswith("|"):
            break
    return start, hdr, rows


def main():
    A = lib.lines_of("AFR")
    L = lib.lines_of("AUDIT")
    recs = lib.audit_records(L)
    iu = [r["id"] for r in recs if lib.record_result(r) in ("ISSUE", "UNKNOWN / NOT ESTABLISHED")]
    res = {r["id"]: lib.record_result(r) for r in recs}
    start, hdr, rows = afr_rows(A)
    out = ["L04 Audit Findings Register, A11 findings table (AFR at %s, SHA-256 %s; AUDIT SHA-256 %s)" % (
        lib.COMMIT[:7], lib.sha_of("AFR"), lib.sha_of("AUDIT")),
        "section heading at AFR line %d; header row at AFR line %d with %d cells: %s" % (
            start, hdr[0], len(hdr[1]), " | ".join(hdr[1])), "",
        "A. One line per entry: ID | AFR line | cells | AUDIT record (cell 6) | batch | group | treatment (cell 14) | "
        "status (cell 15) | OIR entries named in cells 13-15"]
    ids = []
    groups = {}
    treat_vals = {}
    stat_vals = {}
    bad_cells = []
    for i, c in rows:
        rid = c[0]
        ids.append(rid)
        if len(c) != len(hdr[1]):
            bad_cells.append("%s (line %d: %d cells)" % (rid, i, len(c)))
        raised, treat, stat = (c[12], c[13], c[14]) if len(c) >= 15 else ("", "", "")
        mb = re.search(r"batch (B\d\d)", raised)
        mg = re.search(r"group (B\d\d-TG\d+)", raised) or re.search(r"group (B\d\d-TG\d+)", treat)
        oir = sorted(set(re.findall(r"A11-\d\d", raised + " " + treat + " " + stat)))
        g = mg.group(1) if mg else "-"
        groups.setdefault(g, []).append(rid)
        treat_vals[treat] = treat_vals.get(treat, 0) + 1
        stat_vals[stat] = stat_vals.get(stat, 0) + 1
        out.append("%s | %d | %d | %s | %s | %s | %s | %s | %s" % (
            rid, i, len(c), c[5], mb.group(1) if mb else "-", g, treat, stat, ", ".join(oir) or "-"))
    dup = sorted({x for x in ids if ids.count(x) > 1})
    out += ["", "B. Uniqueness and completeness: %d rows; distinct %d; IDs twice: %s" % (
        len(ids), len(set(ids)), ", ".join(dup) or "none"),
        "AUDIT ISSUE and UNKNOWN records: %d; rows not in that set: %s; records with no row: %s" % (
            len(iu), ", ".join(x for x in ids if x not in iu) or "none",
            ", ".join(x for x in iu if x not in ids) or "none"),
        "rows whose cell count differs from the header (%d): %s" % (len(hdr[1]), ", ".join(bad_cells) or "none"),
        "source order of rows equals the AUDIT's order of the 208 records: %s" % (ids == iu)]
    out += ["", "C. Treatment cell values (cell 14), counted (unit: entries)"]
    for k in sorted(treat_vals):
        out.append("%d | %s" % (treat_vals[k], k))
    out += ["", "D. Status cell values (cell 15), counted (unit: entries)"]
    for k in sorted(stat_vals):
        out.append("%d | %s" % (stat_vals[k], k))
    out += ["", "E. Treatment groups (from cell 13 or 14) with their entries, in source order"]
    for g in sorted(groups):
        rs = groups[g]
        kinds = sorted({res.get(x, "?") for x in rs})
        out.append("%s (%d): %s [results: %s]" % (g, len(rs), ", ".join(rs), "; ".join(kinds)))
    ng = len([g for g in groups if g != "-"])
    out.append("groups: %d (plus '-' for rows naming no group: %d rows)" % (ng, len(groups.get("-", []))))
    lib.write_raw("L04_afr.txt", out)
    print("rows %d distinct %d groups %d no-group %d" % (len(ids), len(set(ids)), ng, len(groups.get("-", []))))


if __name__ == "__main__":
    main()
