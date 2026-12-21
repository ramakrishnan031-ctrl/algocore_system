#!/usr/bin/env python3
"""A11 step 10, drafting helper, l14: the treatments (record section 18).
Run: python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l14_treatments.py
Inputs (git show at 10a51ac, SHA-256 checked by lib): the Audit Findings Register (A11 treatment decisions and the A11
findings table) and the Open Issues Register (A11 entries A11-62 to A11-83).
Method:
- Treatment answers: the list lines ("- **") after each batch paragraph of "### A11 treatment decisions" (as
  l13_decisions.py): a group line names its group and records; a record line names one record and its group. Rama's
  choice: the clause after "Rama's choice: " or "Rama's choice for the group: " up to the first ".", as written.
- Recommendation: on each list line, the parenthesis after "Future-system consideration accepted by Rama (" (its
  label, as written) and the quotation after it, to the end of the line, word for word. For a group with record
  lines, every line of the group must carry the same quotation; the label is shown from the group's first line.
- Treatment and status: cells 14 and 15 of the A11 findings table. The standard treatment form is
  'A11 batch <B>, group <G>, T1: carried forward as a Phase 2 input ("A11 treatment decisions", above)'; any other
  wording is listed as written.
- Batch notes: spans of the batch paragraphs found by fixed patterns (the twelve safeguards of B05; the four
  "accepted recommendation areas" of B06; the clauses ending "not recorded"), as written.
- B22: the Resolution field of each Open Issues Register entry A11-62 to A11-83, from "(4) Phase 2 investigation
  inputs" to the end of the field, as written.
Units: treatment groups; records; list lines; batch paragraphs; Open Issues Register entries.
Output: raw/L14_treatments.txt with tables L14_GROUPS, L14_RECOMMENDATIONS, L14_BATCH_NOTES, L14_UNKNOWN and
L14_B22, and the checks.
"""
import re
import sys

sys.path.insert(0, "/home/user/a11_step10_fieldwork/check/repro/work")
import lib  # noqa: E402
import l04_afr  # noqa: E402
import l07_oir  # noqa: E402

REC = re.compile(r"\b((?:FP|RQ|SB|XF|GT|SH|LC)-\d\d)\b")
CONS = "Future-system consideration accepted by Rama ("


def split_cons(line):
    """Return (label, quotation) of the consideration on a list line, or (None, None)."""
    i = line.find(CONS)
    if i < 0:
        return None, None
    j = i + len(CONS)
    depth = 1
    k = j
    while k < len(line) and depth:
        if line[k] == "(":
            depth += 1
        elif line[k] == ")":
            depth -= 1
        k += 1
    label = line[j:k - 1]
    rest = line[k:].strip()
    if rest.startswith(":"):
        rest = rest[1:].strip()
    return label, rest


def main():
    A = lib.lines_of("AFR")
    O = lib.lines_of("OIR")
    out = ["L14 treatments: AFR (SHA-256 %s) and OIR (SHA-256 %s) at %s" % (lib.sha_of("AFR"), lib.sha_of("OIR"),
                                                                          lib.COMMIT[:7]), ""]
    s = next(i for i, l in enumerate(A, 1) if l.startswith("### A11 treatment decisions"))
    e = next(i for i, l in enumerate(A, 1) if i > s and l.startswith("### A11 findings"))
    groups = {}
    order = []
    paras = []
    batch = None
    for i in range(s + 1, e):
        l = A[i - 1]
        m = re.match(r"^(Batch (B\d\d)|Part AU\d) of A11's issue discussion", l)
        if m:
            paras.append((i, m.group(1), l))
            if m.group(2):
                batch = m.group(2)
            continue
        if not l.startswith("- **"):
            continue
        m = re.match(r"^- \*\*Group (B\d\d-TG\d+) — (.*?) \((\d+) findings?: ([^)]*)\)\.?\*\*", l)
        if m:
            g, title, recs = m.group(1), m.group(2), REC.findall(m.group(4))
        else:
            m = re.match(r"^- \*\*((?:FP|RQ|SB|XF|GT|SH|LC)-\d\d) \(item \d+; group (B\d\d-TG\d+) — (.*?)\)\.\*\*", l)
            if not m:
                out.append("NOT PARSED: AFR line %d" % i)
                continue
            g, title, recs = m.group(2), m.group(3), [m.group(1)]
        c = re.search(r"Rama's choice(?: for the group)?: ([^.]*)\.", l)
        label, quote = split_cons(l)
        if g not in groups:
            order.append(g)
            groups[g] = {"batch": batch, "title": title, "recs": [], "choice": [], "label": label, "quotes": [],
                         "lines": []}
        G = groups[g]
        G["recs"].extend(recs)
        G["choice"].append(c.group(1) if c else "NOT FOUND")
        G["quotes"].append(quote)
        G["lines"].append(i)
        if title != G["title"]:
            out.append("TITLE DIFFERS within %s at AFR line %d" % (g, i))
    out.append("treatment groups: %d; records named: %d; distinct %d" % (
        len(order), sum(len(groups[g]["recs"]) for g in order), len({r for g in order for r in groups[g]["recs"]})))
    same_q = [g for g in order if len(set(groups[g]["quotes"])) == 1 and groups[g]["quotes"][0]]
    out.append("groups whose list lines all carry one and the same quotation: %d of %d" % (len(same_q), len(order)))
    diffq = [g for g in order if g not in same_q]
    out.append("groups with differing or missing quotations: %d %s" % (len(diffq), diffq))
    ch = {}
    for g in order:
        for x in groups[g]["choice"]:
            ch[x] = ch.get(x, 0) + 1
    out.append("Rama's choice clauses (unit: list lines), as written: " +
               "; ".join("\"%s\" %d" % (k, v) for k, v in sorted(ch.items())))
    # findings table
    _, hdr, frows = l04_afr.afr_rows(A)
    tab = {c[0].strip(): (i, c[13].strip(), c[14].strip(), c[10].strip()) for i, c in frows}
    nonstd = []
    stat = {}
    out.append("")
    out.append("BEGIN TABLE L14_GROUPS")
    out.append("| Group | Group title, as written | Records, in the order named | Rama's choice, as written | Treatment "
               "cell (AFR cell 14) | Status (AFR cell 15) |")
    out.append("|---|---|---|---|---|---|")
    for g in order:
        G = groups[g]
        std_ok = []
        sts = []
        for r in G["recs"]:
            i, tr, st, _ = tab.get(r, (0, "MISSING", "MISSING", ""))
            std = "A11 batch %s, group %s, T1: carried forward as a Phase 2 input (\"A11 treatment decisions\", " \
                  "above)" % (G["batch"], g)
            if tr == std:
                std_ok.append(r)
            else:
                nonstd.append((r, i, tr))
            if st not in sts:
                sts.append(st)
            stat[st] = stat.get(st, 0) + 1
        chs = sorted(set(G["choice"]))
        cell = "standard form, all %d" % len(G["recs"]) if len(std_ok) == len(G["recs"]) else \
            "standard form %d of %d (other wording listed below the table)" % (len(std_ok), len(G["recs"]))
        out.append("| %s | %s | %s | %s | %s | %s |" % (g, G["title"], ", ".join(G["recs"]), "; ".join(chs), cell,
                                                         ", ".join(sts)))
    out.append("END TABLE L14_GROUPS")
    out.append("treatment cells in the standard form: %d; other wording: %d" % (
        sum(len(groups[g]["recs"]) for g in order) - len(nonstd), len(nonstd)))
    for r, i, tr in nonstd:
        out.append("other wording: %s (AFR line %d): %s" % (r, i, tr))
    out.append("status of the treated records (unit: records): " + "; ".join("%s %d" % (k, v)
                                                                             for k, v in sorted(stat.items())))
    out.append("")
    out.append("BEGIN TABLE L14_RECOMMENDATIONS")
    out.append("| Group | Label, as written (the group's first list line) | Recommendation, word for word | AFR "
               "line(s) |")
    out.append("|---|---|---|---|")
    for g in order:
        G = groups[g]
        ln = G["lines"]
        where = str(ln[0]) if len(ln) == 1 else "%d to %d (%d lines, the same quotation)" % (ln[0], ln[-1], len(ln))
        out.append("| %s | %s | %s | %s |" % (g, G["label"] or "NOT FOUND", G["quotes"][0] or "NOT FOUND", where))
    out.append("END TABLE L14_RECOMMENDATIONS")
    out.append("")
    pats = [
        r"(The twelve safeguards of the briefing's section 5.*?Claude assigns none to a finding or a group\.)",
        r"(His four \"accepted recommendation areas\".*?\"\.)(?= Each group)",
        r"(ChatGPT's (?:briefing|answer guide)[^;]*?, is kept unchanged as working material outside the repository "
        r"\(D-17\); by Rama's confirmation of the read-back [^;]*? not recorded)",
    ]
    out.append("BEGIN TABLE L14_BATCH_NOTES")
    out.append("| Paragraph | AFR line | Recorded for the batch, beyond the group recommendations, as written |")
    out.append("|---|---|---|")
    nn = 0
    for i, lab, l in paras:
        for p in pats:
            for m in re.finditer(p, l):
                out.append("| %s | %d | %s |" % (lab, i, m.group(1)))
                nn += 1
    out.append("END TABLE L14_BATCH_NOTES")
    out.append("batch notes found: %d" % nn)
    out.append("")
    out.append("BEGIN TABLE L14_UNKNOWN")
    out.append("| Entry | AFR line | Treatment cell (cell 14), as written | Status (cell 15), as written |")
    out.append("|---|---|---|---|")
    treated = {r for g in order for r in groups[g]["recs"]}
    nu = 0
    for i, c in frows:
        k = c[0].strip()
        if k not in treated:
            out.append("| %s | %d | %s | %s |" % (k, i, c[13].strip(), c[14].strip()))
            nu += 1
    out.append("END TABLE L14_UNKNOWN")
    out.append("entries of the findings table not named in a treatment answer: %d" % nu)
    out.append("")
    _, _, _, entries = l07_oir.parse(O)
    out.append("BEGIN TABLE L14_B22")
    out.append("| Entry | Resolution, part (4), as written | OIR line |")
    out.append("|---|---|---|")
    nb = []
    for en in entries:
        n = int(en["id"].split("-")[1])
        if not 62 <= n <= 83:
            continue
        f = en["fields"].get("Resolution")
        if not f:
            continue
        i = f[1].find("(4) Phase 2 investigation inputs")
        if i >= 0:
            out.append("| %s | %s | %d |" % (en["id"], f[1][i:], f[0]))
            nb.append(en["id"])
    out.append("END TABLE L14_B22")
    out.append("B22 entries (A11-62 to A11-83) whose Resolution has a part (4) on Phase 2 investigation inputs: %d %s"
               % (len(nb), nb))
    lib.write_raw("L14_treatments.txt", out)


if __name__ == "__main__":
    main()
