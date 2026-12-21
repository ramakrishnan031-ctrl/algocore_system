#!/usr/bin/env python3
"""A11 step 10, drafting helper, l07: the Open Issues Register's A11 section (summary table and entries A11-01 to
A11-85), for sections 14, 19, 20, 22 and 24 of the record.
Reads the OIR at 10a51ac (pinned). Writes raw/L07_oir.txt only.
Units: summary-table rows; entries (### A11-nn headings); field rows of an entry's table.
Kind of an entry (A11-01 to A11-61), by the label its heading carries after "Batch Bnn, ": "item n" (batch B00,
routing question); "R-n" (contested reading); a label followed by "recall:" (recall question); any other label
(Q-.., D-.., AUk-Q..) (question). The heading's own words are kept; nothing is classified anew.
Document 05, section 11.2 fields checked per entry: Question or discrepancy, Impact, Evidence, Owner, Next action
(present and not empty); and Status.
"""
import re
import sys

sys.path.insert(0, "/home/user/a11_step10_fieldwork/check/repro/work")
import lib  # noqa: E402

HEAD = re.compile(r"^### (A11-\d\d) — (.*)$")
REC_ID = re.compile(r"\b(?:FP|RQ|SB|XF|GT|SH|LC)-\d\d\b")
FIVE = ["Question or discrepancy", "Impact", "Evidence", "Owner", "Next action"]


def parse(L):
    start = None
    for i, l in enumerate(L):
        if l.startswith("## A11 — "):
            start = i
            break
    end = len(L)
    for i in range(start + 1, len(L)):
        if L[i].startswith("## "):
            end = i
            break
    summary, entries = [], []
    i = start
    while i < end:
        l = L[i]
        if l.startswith("| A11-") and not entries:
            summary.append((i + 1, lib.split_row(l)))
        m = HEAD.match(l)
        if m:
            eid, title = m.group(1), m.group(2)
            j = i + 1
            fields = {}
            while j < end and not L[j].startswith("### ") and not L[j].startswith("## "):
                s = L[j]
                if s.startswith("| ") and not lib.is_sep_row(s):
                    c = lib.split_row(s)
                    if len(c) >= 2 and c[0] not in ("Field",):
                        fields[c[0].strip()] = (j + 1, c[1].strip())
                j += 1
            entries.append({"id": eid, "title": title, "line": i + 1, "fields": fields})
            i = j
            continue
        i += 1
    return start + 1, end, summary, entries


def kind_of(title):
    m = re.match(r"^Batch (B\d\d), (.*?): (.*)$", title)
    if not m:
        return "-", "-", "other", title
    batch, label, subj = m.group(1), m.group(2), m.group(3)
    if label.startswith("item") and batch == "B00":
        k = "routing question (batch B00)"
    elif re.match(r"^R-\d", label):
        k = "contested reading"
    elif subj.startswith("recall:"):
        k = "recall question"
    else:
        k = "question"
    return batch, label, k, subj


def records_map(summary):
    """record ID -> list of OIR entries, from the summary table's "AUDIT IDs" cell (all record IDs named)."""
    rm = {}
    for ln, c in summary:
        eid = c[0].strip()
        for r in REC_ID.findall(c[1]):
            rm.setdefault(r, [])
            if eid not in rm[r]:
                rm[r].append(eid)
    return rm


def main():
    L = lib.lines_of("OIR")
    a, b, summary, entries = parse(L)
    out = ["L07 OIR: Open Issues Register, section A11 (OIR at 10a51ac, SHA-256 %s)" % lib.sha_of("OIR"),
           "section: OIR lines %d to %d" % (a, b), ""]
    sids = [c[0].strip() for _, c in summary]
    eids = [e["id"] for e in entries]
    exp = ["A11-%02d" % n for n in range(1, 86)]
    out.append("summary-table rows: %d; distinct: %d; equal to A11-01..A11-85 in order: %s" % (
        len(sids), len(set(sids)), "yes" if sids == exp else "NO"))
    out.append("entries (### headings): %d; distinct: %d; equal to A11-01..A11-85 in order: %s" % (
        len(eids), len(set(eids)), "yes" if eids == exp else "NO"))
    out.append("summary-table header: %s" % " | ".join(lib.split_row(L[summary[0][0] - 3])))
    out.append("field mapping (entries): rows named Issue ID, Topic, Question or discrepancy, Evidence, Impact, Owner, "
               "Raised with Rama, Next action, Status, Resolution")
    # field check
    miss = []
    for e in entries:
        f = e["fields"]
        for k in FIVE + ["Status"]:
            if k not in f or not f[k][1]:
                miss.append("%s: %s" % (e["id"], k))
        if f.get("Issue ID", (0, ""))[1] != e["id"]:
            miss.append("%s: Issue ID row differs" % e["id"])
    out.append("Document 05 section 11.2 fields (Question or discrepancy, Impact, Evidence, Owner, Next action) and "
               "Status, present and not empty: %s" % ("all %d entries" % len(entries) if not miss else
                                                       "MISSING: " + "; ".join(miss)))
    # summary status vs entry status
    sm = {c[0].strip(): c[3].strip() for _, c in summary}
    differ = []
    for e in entries:
        st = e["fields"]["Status"][1]
        if not st.startswith(sm[e["id"]][:40]):
            differ.append(e["id"])
    out.append("summary Status cell not the opening of the entry's Status row (first 40 characters compared): %s" % (
        ", ".join(differ) if differ else "none"))
    out.append("")
    # status openings
    op = {}
    for e in entries:
        st = e["fields"]["Status"][1]
        key = st.split(";")[0].split(":")[0].strip()
        op.setdefault(key, []).append(e["id"])
    out.append("entries by the opening of the Status row (to the first ';' or ':'):")
    for k in sorted(op):
        out.append("  %s: %d: %s" % (k, len(op[k]), ", ".join(op[k])))
    out.append("")
    # kinds 01-61
    kinds = {}
    kinds2 = {}
    rows = []
    KRX = re.compile(r"^(STUDY item|AUDIT intent question|AUDIT confirmation question|"
                     r"AUDIT contested KNOWN DEFECT reading|AUDIT recall question)")
    for e in entries[:61]:
        batch, label, k, subj = kind_of(e["title"])
        kinds.setdefault(k, []).append(e["id"])
        sc = [c for _, c in summary if c[0].strip() == e["id"]][0]
        m = KRX.match(sc[1].strip())
        k2 = m.group(1) if m else "other: " + sc[1].strip()[:40]
        kinds2.setdefault(k2, []).append(e["id"])
        recs = sorted(set(REC_ID.findall(sc[1])), key=lambda x: (x[:2], x))
        rows.append("| %s | %s | %s, %s | %s | %s | %s | %d |" % (
            e["id"], k2, batch, label, subj, ", ".join(recs) if recs else "-", sc[3].strip(), e["line"]))
    out.append("A11-01 to A11-61 by kind (heading label form, cross-check): " + "; ".join(
        "%s %d" % (k, len(v)) for k, v in sorted(kinds.items())))
    for k, v in sorted(kinds.items()):
        out.append("  %s: %s" % (k, ", ".join(v)))
    out.append("A11-01 to A11-61 by kind (as the summary row's AUDIT IDs cell opens; unit: entries): " + "; ".join(
        "%s %d" % (k, len(v)) for k, v in sorted(kinds2.items())))
    for k, v in sorted(kinds2.items()):
        out.append("  %s: %s" % (k, ", ".join(v)))
    same = all(set(kinds.get(a, [])) == set(kinds2.get(b, [])) for a, b in [
        ("routing question (batch B00)", "STUDY item"), ("contested reading", "AUDIT contested KNOWN DEFECT reading"),
        ("recall question", "AUDIT recall question")]) and set(kinds.get("question", [])) == set(
        kinds2.get("AUDIT intent question", []) + kinds2.get("AUDIT confirmation question", []))
    out.append("the two kind conventions give the same groups (intent and confirmation questions together): %s" % (
        "yes" if same else "NO"))
    ao = [e["id"] for e in entries[:61] if "Rama answered OPEN" in [c for _, c in summary
                                                                       if c[0].strip() == e["id"]][0][3]]
    out.append("A11-01 to A11-61 whose summary Status cell says \"Rama answered OPEN\": %d of 61" % len(ao))
    ao2 = [e["id"] for e in entries[61:83] if "Rama answered OPEN" in [c for _, c in summary
                                                                         if c[0].strip() == e["id"]][0][3]]
    out.append("A11-62 to A11-83 whose summary Status cell says \"Rama answered OPEN\": %d of 22" % len(ao2))
    out.append("BEGIN TABLE L07_OIR_Q")
    out.append("| Entry | Kind (as the summary row names it) | Batch, label (heading) | Subject (heading) | Records named "
               "in the summary row | Status (summary table) | OIR line of the entry |")
    out.append("|---|---|---|---|---|---|---|")
    out.extend(rows)
    out.append("END TABLE L07_OIR_Q")
    out.append("")
    out.append("BEGIN TABLE L07_OIR_B22")
    out.append("| Entry | Heading | Records named in the summary row | Status (the entry's Status row) | OIR line |")
    out.append("|---|---|---|---|---|")
    for e in entries[61:83]:
        c = [c for _, c in summary if c[0].strip() == e["id"]][0]
        out.append("| %s | %s | %s | %s | %d |" % (e["id"], e["title"], c[1].strip(), e["fields"]["Status"][1],
                                                   e["line"]))
    out.append("END TABLE L07_OIR_B22")
    out.append("rows in L07_OIR_B22: %d (A11-62 to A11-83)" % len(entries[61:83]))
    out.append("")
    out.append("BEGIN TABLE L07_OIR_CLOSURE")
    out.append("| Entry | Question or discrepancy (OIR line) | Impact | Evidence | Owner | Next action | Status (the "
               "entry's Status row, to its first sentence) |")
    out.append("|---|---|---|---|---|---|---|")
    for e in entries:
        f = e["fields"]

        def mark(k):
            return "present (L%d)" % f[k][0] if k in f and f[k][1] else "MISSING"
        st = f["Status"][1]
        first = st.split(". ")[0] + ("." if ". " in st else "")
        out.append("| %s | %s | %s | %s | %s | %s | %s |" % (e["id"], mark("Question or discrepancy"),
                                                           mark("Impact"), mark("Evidence"), mark("Owner"),
                                                           mark("Next action"), first))
    out.append("END TABLE L07_OIR_CLOSURE")
    out.append("")
    out.append("deviation entries A11-82, A11-84, A11-85 (summary row 'AUDIT IDs' cell, full):")
    for eid in ("A11-82", "A11-84", "A11-85"):
        c = [c for _, c in summary if c[0].strip() == eid][0]
        out.append("  %s: %s" % (eid, c[1].strip()))
    out.append("")
    rm = records_map(summary)
    out.append("record IDs named in the summary table's AUDIT IDs cells: %d" % len(rm))
    for r in sorted(rm, key=lambda x: (["FP", "RQ", "SB", "XF", "GT", "SH", "LC"].index(x[:2]), x)):
        out.append("  %s: %s" % (r, ", ".join(rm[r])))
    lib.write_raw("L07_oir.txt", out)


if __name__ == "__main__":
    main()
