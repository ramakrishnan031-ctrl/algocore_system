#!/usr/bin/env python3
"""A11 step 10, drafting helper, l08: what could not be established. STUDY section 17 (A11-U items) and section 19
(scope questions); AUDIT section 2.3 (the 18 UNKNOWN items and the part-level H34 lists); the AUDIT's 14 UNKNOWN /
NOT ESTABLISHED records with their AFR rows and the OIR entries that name them. For sections 8, 12 and 21.
Reads the STUDY, the AUDIT, the AFR and the OIR at 10a51ac (pinned). Writes raw/L08_unknowns.txt only.
A record's "result, as headed" is the last parenthesised group of its "##### <ID> — " heading; its subject is the
heading before that group (assembly markers removed, lib.strip_markers). A shortened cell ends in "(…)".
"""
import re
import sys

sys.path.insert(0, "/home/user/a11_step10_fieldwork/check/repro/work")
import lib  # noqa: E402
import l07_oir  # noqa: E402

UID = re.compile(r"^- \*\*(A11-U-\d\d)\*\* — (.*)$")
SID = re.compile(r"\bP[1-7]-S\d{3}\b")


def short(s, n):
    s = s.strip()
    return s if len(s) <= n else s[:n].rstrip() + " (…)"


def heading_parts(h):
    h2 = lib.strip_markers(h).strip()
    subj, note = lib.last_paren_group(h2)
    return subj, (note if note is not None else "NO RESULT NOTE")


def main():
    S = lib.lines_of("STUDY")
    A = lib.lines_of("AUDIT")
    R = lib.lines_of("AFR")
    O = lib.lines_of("OIR")
    out = ["L08 unknowns: STUDY 17 and 19; AUDIT 2.3; the AUDIT's UNKNOWN / NOT ESTABLISHED records",
           "Inputs (10a51ac): STUDY %s; AUDIT %s; AFR %s; OIR %s" % (lib.sha_of("STUDY"), lib.sha_of("AUDIT"),
                                                                    lib.sha_of("AFR"), lib.sha_of("OIR")), ""]
    # STUDY 17
    a, b = lib.subsection_bounds(S, "17.") if False else (None, None)
    st = en = None
    for i, l in enumerate(S):
        if l.startswith("## 17. "):
            st = i
        elif st is not None and l.startswith("## ") and i > st:
            en = i
            break
    items = []
    for i in range(st, en):
        m = UID.match(S[i])
        if m:
            items.append((m.group(1), m.group(2), i + 1))
    ids = [x[0] for x in items]
    out.append("STUDY section 17 (STUDY lines %d to %d): A11-U items %d; distinct %d; A11-U-01..A11-U-18 in order: %s"
               % (st + 1, en, len(items), len(set(ids)), "yes" if ids == ["A11-U-%02d" % n for n in range(1, 19)]
                  else "NO"))
    out.append("BEGIN TABLE L08_STUDY_U")
    out.append("| Item | Subject (the item's opening words, to its first \":\" or \" (\") | STUDY line |")
    out.append("|---|---|---|")
    for uid, text, ln in items:
        subj = re.split(r": | \(", text, maxsplit=1)[0]
        out.append("| %s | %s | %d |" % (uid, subj, ln))
    out.append("END TABLE L08_STUDY_U")
    out.append("")
    # STUDY 19
    for lab in ("19.1", "19.2", "19.3"):
        a, b = lib.subsection_bounds(S, lab)
        found = []
        for i in range(a, b):
            m = re.match(r"^- (P7-S\d{3})", S[i])
            if m:
                found.append(m.group(1))
        out.append("STUDY %s (lines %d to %d): statements opening a bullet: %d: %s" % (lab, a, b, len(found),
                                                                                   ", ".join(found)))
    out.append("")
    # AUDIT 2.3
    a, b = lib.subsection_bounds(A, "2.3")
    rows = []
    prow = []
    for i in range(a, b):
        s = A[i]
        if s.startswith("| D-U-"):
            rows.append((i + 1, lib.split_row(s)))
        elif s.startswith("| AU") and i > 0:
            prow.append((i + 1, s))
    out.append("AUDIT 2.3 (lines %d to %d): rows D-U-nn %d; distinct %d; D-U-01..D-U-18 in order: %s" % (
        a, b, len(rows), len(set(c[0].strip() for _, c in rows)),
        "yes" if [c[0].strip() for _, c in rows] == ["D-U-%02d" % n for n in range(1, 19)] else "NO"))
    out.append("field mapping: cell 1 Key; 2 Part and place; 3 Manifest line (shortened); 4 Disposition or outcome, as "
               "the part states it; 5 Record(s)")
    out.append("BEGIN TABLE L08_AUDIT_2_3")
    out.append("| Key | Part and place | STUDY item | Disposition or outcome, as the part states it (shortened where "
               "marked \"(…)\") | Record(s) | AUDIT line |")
    out.append("|---|---|---|---|---|---|")
    for ln, c in rows:
        item = c[2].split(" / ")[0].strip()
        out.append("| %s | %s | %s | %s | %s | %d |" % (c[0].strip(), c[1].strip(), item, short(c[3], 220),
                                                       c[4].strip(), ln))
    out.append("END TABLE L08_AUDIT_2_3")
    out.append("")
    out.append("AUDIT 2.3 part-level table rows, as committed (unchanged lines):")
    out.append("BEGIN TABLE L08_AUDIT_2_3_PARTS")
    out.append(A[prow[0][0] - 3])
    out.append(A[prow[0][0] - 2])
    for ln, s in prow:
        out.append(s)
    out.append("END TABLE L08_AUDIT_2_3_PARTS")
    out.append("part-level rows: %d (AUDIT lines %d to %d)" % (len(prow), prow[0][0], prow[-1][0]))
    out.append("")
    # UNKNOWN records
    recs = lib.audit_records(A)
    unk = [r for r in recs if r["kind"] == "block" and lib.record_result(r) == "UNKNOWN / NOT ESTABLISHED"]
    afr = {}
    for i, l in enumerate(R):
        if l.startswith("| ") and re.match(r"^\| (FP|RQ|SB|XF|GT|SH|LC)-\d\d \|", l) and 2137 <= i + 1 <= 2345:
            c = lib.split_row(l)
            afr[c[0].strip()] = (i + 1, c)
    _, _, summary, entries = l07_oir.parse(O)
    rm = l07_oir.records_map(summary)
    out.append("UNKNOWN / NOT ESTABLISHED records (blocks whose result field's first words are UNKNOWN / NOT "
               "ESTABLISHED): %d: %s" % (len(unk), ", ".join(r["id"] for r in unk)))
    out.append("BEGIN TABLE L08_UNKNOWN_RECORDS")
    out.append("| Record | Part | Result, as headed in the AUDIT | Subject (the heading) | AFR status (cell 15) | OIR "
               "entries naming the record (summary table) | AUDIT line |")
    out.append("|---|---|---|---|---|---|---|")
    for r in unk:
        subj, note = heading_parts(r["heading"])
        fl, fc = afr.get(r["id"], (0, None))
        out.append("| %s | %s | %s | %s | %s | %s | %d |" % (r["id"], r["part"], note, subj,
                                                           fc[14].strip() if fc else "NOT IN AFR",
                                                           ", ".join(rm.get(r["id"], [])) or "-", r["line"]))
    out.append("END TABLE L08_UNKNOWN_RECORDS")
    out.append("rows in L08_UNKNOWN_RECORDS: %d" % len(unk))
    lib.write_raw("L08_unknowns.txt", out)


if __name__ == "__main__":
    main()
