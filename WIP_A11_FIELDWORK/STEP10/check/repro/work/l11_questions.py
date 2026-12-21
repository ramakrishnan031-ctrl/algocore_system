#!/usr/bin/env python3
"""A11 step 10, drafting helper, l11: the questions and their Open Issues Register entries. The AUDIT's draft
questions (sections 5.8 to 11.8), its contested KNOWN DEFECT readings, and the STUDY's items OPEN FOR RAMA (AUDIT
section 12), each mapped to the OIR A11 entry whose summary row names it. For section 14 of the record.
Reads the AUDIT and the OIR at 10a51ac (pinned). Writes raw/L11_questions.txt only.
Unit: draft-question rows of the n.8 tables (first cell the question's label). Mapping rule: an OIR summary row
(A11-01 to A11-61) names a question when its "AUDIT IDs" cell gives "section n.8" of the question's part and the
question's label, either as the cell's own label (for example "Q-01a", "D-01", "Q1") or after ", question " or
", " (for example "question 3a", "question Q-1", "Q-01"); the label is compared exactly.
"""
import re
import sys

sys.path.insert(0, "/home/user/a11_step10_fieldwork/check/repro/work")
import lib  # noqa: E402
import l07_oir  # noqa: E402


def main():
    A = lib.lines_of("AUDIT")
    O = lib.lines_of("OIR")
    _, _, summary, entries = l07_oir.parse(O)
    out = ["L11 questions: AUDIT n.8 draft questions, contested readings and STUDY items OPEN FOR RAMA, with OIR "
           "entries", "Inputs (10a51ac): AUDIT %s; OIR %s" % (lib.sha_of("AUDIT"), lib.sha_of("OIR")), ""]
    # OIR tokens
    otok = []
    for ln, c in summary:
        eid = c[0].strip()
        cell = c[1].strip()
        m = re.search(r"section (\d+\.8)\b", cell)
        if not m:
            continue
        sec = m.group(1)
        toks = set()
        m2 = re.match(r"^AUDIT [a-z ]*question ([A-Za-z0-9-]+) \(", cell)
        if m2:
            toks.add(m2.group(1))
        for m3 in re.finditer(r"section \d+\.8, (?:question )?([A-Za-z0-9-]+)[;)]", cell):
            toks.add(m3.group(1))
        otok.append((eid, sec, toks, cell.split("; records")[0]))
    rows = []
    unmapped = []
    used = {}
    pointers = []

    def ids_of(text):
        return ", ".join(sorted(set(re.findall(r"\b(?:FP|RQ|SB|XF|GT|SH|LC)-\d\d\b", text)),
                                key=lambda x: (x[:2], x))) or "-"

    def add(au, n, lab, recs_ids, ln):
        hits = [e for e, sec, toks, _ in otok if sec == "%d.8" % n and lab in toks]
        for h in hits:
            used[h] = used.get(h, 0) + 1
        if not hits:
            unmapped.append("%s %s (AUDIT line %d)" % (au, lab, ln))
        rows.append((au, n, lab, recs_ids, ", ".join(hits) or "none", ln))

    for au, n, pre in lib.PARTS:
        a, b = lib.subsection_bounds(A, "%d.8" % n)
        hdr = None
        tab = False
        for i in range(a, b):
            s = A[i]
            if not s.startswith("|") or lib.is_sep_row(s):
                continue
            tab = True
            c = lib.split_row(s)
            if hdr is None:
                hdr = [x.strip() for x in c]
                rc = [k for k, h in enumerate(hdr) if h.startswith("Record")]
                rc = rc[0] if rc else None
                continue
            lab = c[0].strip()
            recs = c[rc].strip() if rc is not None and rc < len(c) else "-"
            if lab == "(pointer)":
                pointers.append("%s (AUDIT line %d): %s" % (au, i + 1, ids_of(recs)))
                continue
            add(au, n, lab, ids_of(recs), i + 1)
        if tab:
            continue
        # list form (sections 7.8 and 10.8): one row per question; a question split into lettered parts gives one
        # row per part (the parent is not counted)
        for i in range(a, b):
            s = A[i]
            m = re.match(r"^- (Q\d) \(([^)]*)\): ?(.*)$", s)
            m2 = re.match(r"^(\d)\. \(((?:SH|SB|FP|RQ|XF|GT|LC)-\d\d[^)]*)\) (.*)$", s)
            if m:
                subs = []
                for sm in re.finditer(r"\b(%s[a-c])\b" % m.group(1), m.group(3)):
                    if sm.group(1) not in subs:
                        subs.append(sm.group(1))
                if subs:
                    for sl in subs:
                        add(au, n, sl, ids_of(m.group(2)), i + 1)
                else:
                    add(au, n, m.group(1), ids_of(m.group(2)), i + 1)
            elif m2:
                subs = []
                j = i + 1
                while j < b and re.match(r"^\s+- %s[a-c]\. " % m2.group(1), A[j]):
                    subs.append((re.match(r"^\s+- (%s[a-c])\. " % m2.group(1), A[j]).group(1), j + 1))
                    j += 1
                if subs:
                    for sl, ln in subs:
                        add(au, n, sl, ids_of(m2.group(2)), ln)
                else:
                    add(au, n, m2.group(1), ids_of(m2.group(2)), i + 1)
    out.append("draft-question rows in sections 5.8 to 11.8: %d" % len(rows))
    per = {}
    for r in rows:
        per[r[0]] = per.get(r[0], 0) + 1
    out.append("by part: " + "; ".join("%s %d" % (k, per[k]) for k in sorted(per)))
    out.append("questions with no OIR entry by the rule: %d: %s" % (len(unmapped), "; ".join(unmapped) or "none"))
    out.append("pointer rows of the n.8 tables (not questions; not counted): %d: %s" % (len(pointers),
                                                                                       "; ".join(pointers) or "none"))
    multi = [e for e, k in used.items() if k > 1]
    out.append("OIR entries mapped to more than one question: %s" % (", ".join(sorted(multi)) or "none"))
    notused = [e for e, sec, toks, _ in otok if e not in used]
    out.append("OIR entries naming a section n.8 but mapped to no question: %s" % (", ".join(notused) or "none"))
    out.append("BEGIN TABLE L11_QUESTIONS")
    out.append("| Part (section) | Question, as labelled in the AUDIT | Record(s) named in its row | OIR entry | AUDIT "
               "line |")
    out.append("|---|---|---|---|---|")
    for au, n, lab, recs, hits, ln in rows:
        out.append("| %s (%d.8) | %s | %s | %s | %d |" % (au, n, lab, recs, hits, ln))
    out.append("END TABLE L11_QUESTIONS")
    out.append("")
    # contested readings and STUDY items
    out.append("BEGIN TABLE L11_OTHER")
    out.append("| Item | As the OIR summary row names it | OIR entry |")
    out.append("|---|---|---|")
    k = 0
    for ln, c in summary:
        cell = c[1].strip()
        if cell.startswith("AUDIT contested KNOWN DEFECT reading") or cell.startswith("STUDY item"):
            item = re.match(r"^(?:AUDIT contested KNOWN DEFECT reading (R-\d)|STUDY item (P7-S\d{3}(?: SQ\d)?))",
                            cell)
            label = item.group(1) or item.group(2)
            out.append("| %s | %s | %s |" % (label, cell.split("; records")[0], c[0].strip()))
            k += 1
    out.append("END TABLE L11_OTHER")
    out.append("rows in L11_OTHER: %d" % k)
    lib.write_raw("L11_questions.txt", out)


if __name__ == "__main__":
    main()
