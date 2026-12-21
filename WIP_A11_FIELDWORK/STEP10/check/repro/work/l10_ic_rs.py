#!/usr/bin/env python3
"""A11 step 10, drafting helper, l10: the conflicts between intent sources (IC rows, intent-sources file section 3)
and the records of Rama's recorded intent (RS rows, section 4). For sections 13 and 17 of the record.
Reads the intent-sources file at 10a51ac (pinned). Writes raw/L10_ic_rs.txt only.
Unit: table rows of the file's sections 3 and 4. Long quoted cells are shortened, the cut marked "(…)"; every other
cell is copied unchanged.
"""
import re
import sys

sys.path.insert(0, "/home/user/a11_step10_fieldwork/check/repro/work")
import lib  # noqa: E402


def short(s, n):
    s = s.strip()
    return s if len(s) <= n else s[:n].rstrip() + " (…)"


def sec(L, title):
    a = b = None
    for i, l in enumerate(L):
        if a is None and l.startswith(title):
            a = i
        elif a is not None and l.startswith("## "):
            b = i
            break
    return a, b if b is not None else len(L)


def main():
    L = lib.lines_of("ISF")
    out = ["L10 IC and RS rows: intent-sources file sections 3 and 4 (at 10a51ac, SHA-256 %s)" % lib.sha_of("ISF"),
           ""]
    a, b = sec(L, "## 3. ")
    ic = [(i + 1, lib.split_row(L[i])) for i in range(a, b) if L[i].startswith("| IC-")]
    ids = [c[0].strip() for _, c in ic]
    out.append("section 3 (lines %d to %d): IC rows %d; distinct %d; IC-001..IC-032 in order: %s; cells per row %s" % (
        a + 1, b, len(ic), len(set(ids)), "yes" if ids == ["IC-%03d" % n for n in range(1, 33)] else "NO",
        sorted(set(len(c) for _, c in ic))))
    out.append("field mapping: IC | Record (part) | Result of the record | What conflicts (quoted from the record) | IS "
               "numbers")
    res = {}
    for _, c in ic:
        res[c[2].strip()] = res.get(c[2].strip(), 0) + 1
    out.append("IC rows by the record's result: " + "; ".join("%s %d" % (k, v) for k, v in sorted(res.items())))
    out.append("BEGIN TABLE L10_IC")
    out.append("| IC | Record (part) | Result of the record | What conflicts (quoted from the record; shortened where "
               "marked \"(…)\") | IS numbers | Line of the intent-sources file |")
    out.append("|---|---|---|---|---|---|")
    for ln, c in ic:
        out.append("| %s | %s | %s | %s | %s | %d |" % (c[0].strip(), c[1].strip(), c[2].strip(), short(c[3], 240),
                                                       c[4].strip(), ln))
    out.append("END TABLE L10_IC")
    out.append("")
    a, b = sec(L, "## 4. ")
    rs = [(i + 1, lib.split_row(L[i])) for i in range(a, b) if L[i].startswith("| RS-")]
    ids = [c[0].strip() for _, c in rs]
    out.append("section 4 (lines %d to %d): RS rows %d; distinct %d; RS-01..RS-15 in order: %s; cells per row %s" % (
        a + 1, b, len(rs), len(set(ids)), "yes" if ids == ["RS-%02d" % n for n in range(1, 16)] else "NO",
        sorted(set(len(c) for _, c in rs))))
    out.append("field mapping: RS | IS | kind | source | date | what it records (quoted, cut at about 300 characters) | "
               "label | cited by (parts)")
    out.append("BEGIN TABLE L10_RS")
    out.append("| RS | IS | Kind | Source | Date | What it records (quoted; shortened where marked \"(…)\") | Label | "
               "Cited by (parts) | Line of the intent-sources file |")
    out.append("|---|---|---|---|---|---|---|---|---|")
    for ln, c in rs:
        out.append("| %s | %s | %s | %s | %s | %s | %s | %s | %d |" % (
            c[0].strip(), c[1].strip(), c[2].strip(), c[3].strip(), c[4].strip(), short(c[5], 200), c[6].strip(),
            short(c[7], 120), ln))
    out.append("END TABLE L10_RS")
    lab = {}
    for _, c in rs:
        lab[c[6].strip()[:40]] = lab.get(c[6].strip()[:40], 0) + 1
    out.append("RS rows by label (first 40 characters of the label cell): " + "; ".join(
        "%s %d" % (k, v) for k, v in sorted(lab.items())))
    lib.write_raw("L10_ic_rs.txt", out)


if __name__ == "__main__":
    main()
