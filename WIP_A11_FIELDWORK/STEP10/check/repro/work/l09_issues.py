#!/usr/bin/env python3
"""A11 step 10, drafting helper, l09: the AUDIT's ISSUE records by part, with their AFR treatment group and the OIR
entries that name them. For section 11 of the record.
Reads the AUDIT, the AFR and the OIR at 10a51ac (pinned). Writes raw/L09_issues.txt only.
Unit: records (blocks in n.3 whose "Result and classification" field's first word is ISSUE).
"Result, as headed": the last parenthesised group of the record's "##### <ID> — " heading; "Finding": the heading
before that group; assembly markers removed first (lib.strip_markers). Treatment group: from the AFR row's cell 14
("Agreed treatment (Phase 2 input), or OPEN"). OIR entries: the OIR A11 summary table rows whose "AUDIT IDs" cell
names the record (l07_oir.records_map); compared with the entries the AFR row names in cells 13 to 15.
"""
import re
import sys

sys.path.insert(0, "/home/user/a11_step10_fieldwork/check/repro/work")
import lib  # noqa: E402
import l07_oir  # noqa: E402

OIRID = re.compile(r"\bA11-\d\d\b")
GRX = re.compile(r"group (B\d\d-TG\d+), (T\d(?: \([^)]*\))?)")


def main():
    A = lib.lines_of("AUDIT")
    R = lib.lines_of("AFR")
    O = lib.lines_of("OIR")
    recs = lib.audit_records(A)
    afr = {}
    for i in range(2137, 2345):
        l = R[i]
        if re.match(r"^\| (FP|RQ|SB|XF|GT|SH|LC)-\d\d \|", l):
            c = lib.split_row(l)
            afr[c[0].strip()] = (i + 1, c)
    _, _, summary, entries = l07_oir.parse(O)
    rm = l07_oir.records_map(summary)
    out = ["L09 issues: the AUDIT's ISSUE records by part, AFR treatment group, OIR entries",
           "Inputs (10a51ac): AUDIT %s; AFR %s; OIR %s" % (lib.sha_of("AUDIT"), lib.sha_of("AFR"), lib.sha_of("OIR")),
           ""]
    total = 0
    diffs = []
    nomark = []
    for au, n, pre in lib.PARTS:
        iss = [r for r in recs if r["part"] == au and r["kind"] == "block" and lib.record_result(r) == "ISSUE"]
        total += len(iss)
        out.append("%s: ISSUE records %d" % (au, len(iss)))
        out.append("BEGIN TABLE L09_ISSUES_%s" % au)
        out.append("| Record | Result, as headed in the AUDIT | Finding (the record's title, as headed) | Treatment group "
                   "(AFR) | OIR entries |")
        out.append("|---|---|---|---|---|")
        for r in iss:
            h = lib.strip_markers(r["heading"]).strip()
            if h != r["heading"].strip():
                nomark.append(r["id"])
            subj, note = lib.last_paren_group(h)
            fl, fc = afr.get(r["id"], (0, None))
            g = GRX.search(fc[13]) if fc else None
            grp = "%s, %s" % (g.group(1), g.group(2)) if g else ("NOT FOUND" if fc else "NOT IN AFR")
            o1 = rm.get(r["id"], [])
            o2 = sorted(set(OIRID.findall(" ".join(fc[12:15])))) if fc else []
            if sorted(o1) != o2:
                diffs.append("%s: OIR summary %s; AFR cells 13-15 %s" % (r["id"], ", ".join(o1) or "-",
                                                                        ", ".join(o2) or "-"))
            out.append("| %s | %s | %s | %s | %s |" % (r["id"], note if note is not None else "NO RESULT NOTE", subj,
                                                      grp, ", ".join(o1) or "-"))
        out.append("END TABLE L09_ISSUES_%s" % au)
        out.append("")
    out.append("ISSUE records in all: %d" % total)
    out.append("headings with assembly markers removed before the split: %d: %s" % (len(nomark), ", ".join(nomark)
                                                                                     or "none"))
    out.append("records whose OIR entries are the same in the OIR summary table and the AFR row's cells 13 to 15: %d"
               % (total - len(diffs)))
    out.append("records whose OIR entries differ between the OIR summary table and the AFR row's cells 13 to 15: %d"
               % len(diffs))
    for d in diffs:
        out.append("  " + d)
    lib.write_raw("L09_issues.txt", out)


if __name__ == "__main__":
    main()
