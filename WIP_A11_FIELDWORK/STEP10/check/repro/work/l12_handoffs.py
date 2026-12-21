#!/usr/bin/env python3
"""A11 step 10, drafting helper, l12: cross-topic handoffs. AUDIT 2.4 (the inherited items, with their existing
IDs), 2.5 (the Open Issues Register entries), and 13.1 (handoffs by owner topic). For section 15 of the record.
Reads the AUDIT at 10a51ac (pinned). Writes raw/L12_handoffs.txt only.
Units: rows of 2.4 (one per inherited item or record), rows of 2.5 (one per register entry), rows of 13.1 (one per
part row under each owner topic it names; a row naming two topics is listed under each, AUDIT line 11985).
Existing ID: from the 2.4 manifest cell ("<kind> / <ledger ID> / <part> / also: <parts> / <topic> <ID> ..." for L1,
L2 and M1; "M2 / <topic> / <part> / also: <parts> / <ID> ..." for M2), as written.
"""
import re
import sys

sys.path.insert(0, "/home/user/a11_step10_fieldwork/check/repro/work")
import lib  # noqa: E402

TOPIC_ID = re.compile(r"^(A\d\d) ([A-Z][A-Za-z0-9]*-?[A-Za-z0-9]+)")


REC_RX = re.compile(r"\b((?:FP|RQ|SB|XF|GT|SH|LC)-\d\d)\b")


def results_of(cell, res):
    """A11's side in short: each A11 record ID the cell names, in order of first mention, with its result as the
    record's own result field (or n.4 row) gives it (lib.record_result); an ID with no counted record is marked."""
    seen = []
    for m in REC_RX.finditer(cell):
        if m.group(1) not in seen:
            seen.append(m.group(1))
    if not seen:
        return "-"
    return ", ".join("%s %s" % (r, res.get(r, "(no counted record)")) for r in seen)


def main():
    A = lib.lines_of("AUDIT")
    res = {r["id"]: lib.record_result(r) for r in lib.audit_records(A)}
    out = ["L12 handoffs: AUDIT 2.4, 2.5 and 13.1 (AUDIT at 10a51ac, SHA-256 %s)" % lib.sha_of("AUDIT"), ""]
    out.append("A11 records read (lib.audit_records): %d" % len(res))
    a, b = lib.subsection_bounds(A, "2.4")
    rows = [(i + 1, lib.split_row(A[i])) for i in range(a, b) if A[i].startswith("| B-")]
    keys = [c[0].strip() for _, c in rows]
    out.append("AUDIT 2.4 (lines %d to %d): rows %d; distinct %d; B-001..B-169 in order: %s" % (
        a, b, len(rows), len(set(keys)), "yes" if keys == ["B-%03d" % n for n in range(1, 170)] else "NO"))
    kinds = {}
    tab = []
    for ln, c in rows:
        parts = [x.strip() for x in c[2].split(" / ")]
        kind = parts[0]
        kinds[kind] = kinds.get(kind, 0) + 1
        if kind == "M2":
            eid = "%s %s" % (parts[1], re.split(r"[ (]", parts[4], maxsplit=1)[0])
            ledger = "-"
        else:
            ledger = parts[1]
            m = TOPIC_ID.match(parts[4]) if len(parts) > 4 else None
            eid = "%s %s" % (m.group(1), m.group(2)) if m else "NOT PARSED: " + (parts[4][:30] if len(parts) > 4
                                                                                 else "")
        also = parts[3].replace("also:", "").strip() if len(parts) > 3 else "-"
        tab.append("| %s | %s | %s | %s | %s | %s | %s | %d |" % (c[0].strip(), kind, ledger, eid, c[1].strip(),
                                                                  also or "-", results_of(c[4], res), ln))
    out.append("2.4 rows by kind (unit: items and records): " + "; ".join("%s %d" % (k, kinds[k])
                                                                          for k in sorted(kinds)))
    out.append("BEGIN TABLE L12_INHERITED")
    out.append("| Key | Kind | Ledger ID | Existing ID (topic and ID, as written) | Part and place | Also | "
               "A11's side: record(s) named, with result | AUDIT line |")
    out.append("|---|---|---|---|---|---|---|---|")
    out.extend(tab)
    out.append("END TABLE L12_INHERITED")
    out.append("not parsed: %d" % sum(1 for t in tab if "NOT PARSED" in t))
    out.append("")
    a, b = lib.subsection_bounds(A, "2.5")
    rows = [(i + 1, lib.split_row(A[i])) for i in range(a, b) if A[i].startswith("| C-")]
    out.append("AUDIT 2.5 (lines %d to %d): rows %d; distinct %d" % (a, b, len(rows), len(set(c[0].strip()
                                                                                             for _, c in rows))))
    tr = {}
    out.append("BEGIN TABLE L12_OIR_ENTRIES")
    out.append("| Key | Register entry | Part and place | Treatment, as the part states it (to its first \"(\" or "
               "\";\") | A11's side: record(s) named, with result | AUDIT line |")
    out.append("|---|---|---|---|---|---|")
    for ln, c in rows:
        entry = c[2].split(" / ")[0].strip()
        disp = re.sub(r"^AU\d: ", "", c[3].strip())
        t = re.split(r" \(|;", disp, maxsplit=1)[0].strip()
        tr[t] = tr.get(t, 0) + 1
        rc = results_of(c[4], res)
        if rc == "-":
            rc = c[4].strip() or "-"
        out.append("| %s | %s | %s | %s | %s | %d |" % (c[0].strip(), entry, c[1].strip(), t, rc, ln))
    out.append("END TABLE L12_OIR_ENTRIES")
    out.append("2.5 rows by treatment (unit: entries): " + "; ".join("%s %d" % (k, v) for k, v in sorted(tr.items())))
    out.append("")
    a, b = lib.subsection_bounds(A, "13.1")
    cur = None
    by = {}
    order = []
    kinds = {"owner": 0, "other": 0}
    for i in range(a, b):
        s = A[i]
        m = re.match(r"^#### (.*)$", s)
        if m:
            cur = m.group(1).strip()
            if cur in by:
                raise SystemExit("13.1 heading twice: " + cur)
            kinds["owner" if cur.startswith("Owner topic ") else "other"] += 1
            order.append(cur)
            by[cur] = []
            continue
        if cur and s.startswith("|") and not lib.is_sep_row(s):
            c = lib.split_row(s)
            if c[0].strip().startswith("Owner topic"):
                continue
            by[cur].append((i + 1, c[1].strip()))
    out.append("AUDIT 13.1 (lines %d to %d): headings %d (\"Owner topic ...\" %d; other headings %d)"
               % (a, b, len(order), kinds["owner"], kinds["other"]))
    out.append("BEGIN TABLE L12_13_1")
    out.append("| 13.1 heading, as written | Rows | Parts and places of the rows (rows each) | AUDIT lines |")
    out.append("|---|---|---|---|")
    tot = {"owner": 0, "other": 0}
    for t in order:
        r = by[t]
        tot["owner" if t.startswith("Owner topic ") else "other"] += len(r)
        cnt = {}
        for x in r:
            cnt.setdefault(x[1], 0)
            cnt[x[1]] += 1
        places = "; ".join("%s (%d)" % (k, cnt[k]) for k in sorted(cnt))
        out.append("| %s | %d | %s | %s |" % (t, len(r), places or "-",
                                             ("%d to %d" % (r[0][0], r[-1][0])) if r else "-"))
    out.append("END TABLE L12_13_1")
    out.append("13.1 rows under \"Owner topic\" headings (a row naming two topics counted under each): %d"
               % tot["owner"])
    out.append("13.1 rows under the other headings (\"Other part of this AUDIT: AUn\"): %d" % tot["other"])
    out.append("13.1 rows in all: %d" % (tot["owner"] + tot["other"]))
    lib.write_raw("L12_handoffs.txt", out)


if __name__ == "__main__":
    main()
