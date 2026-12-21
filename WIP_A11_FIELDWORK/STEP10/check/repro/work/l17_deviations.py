#!/usr/bin/env python3
"""A11 step 10, drafting helper, l17: the process deviations and events (record section 22).
Run: python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l17_deviations.py
Inputs (git show at 10a51ac, SHA-256 checked by lib): the AUDIT (1.11 and 15.4), the Open Issues Register (A11-82,
A11-84, A11-85), the Topic Completion Register (entry A11, Status row) and the Decision Register (D-55).
Method (every text cell is taken from the source as written; a label longer than 200 characters is cut and marked
"(…)"; vertical bars are escaped for the table):
- C-1 to C-7: AUDIT 1.11, the quoted RESOLUTION section 11 (the code block), lines joined; each "C-n (...)" with the
  parenthesis as its label; the round is the last "Round n (" before it (no clock time is recorded there).
- C-8 to C-18: AUDIT 1.11, bullet lines after the code block; each "C-n, <time>: <text>", the time up to its first
  "IST" (with a date after it, if any), the label the text after the next ": " to its first ". ".
- C-19 to C-37 and the three events noted, not numbered: Open Issues Register A11-82, Evidence row; each
  "C-nn <date>, <time>; <where first reported> <command> <effect>"; the noted events from "Noted, not numbered (" to
  " FACT:", split at "; ".
- C-38 and C-39: A11-84, Evidence row; C-40 to C-44: A11-85, Evidence row; each "C-nn, <date>, <time>[,:] <text>".
- The four shell here-document writes: the TCR's A11 Status row, the sentence "Claude's four shell here-document
  writes of 19-Dec-2026 ..."; one row per time it gives, each with the sentence's shared description (not split).
- AUDIT 15.4 rows 10 to 15 and 18: the table rows, as written.
- Status and grouping: D-55 (3) (Decision Register), the Status rows of A11-82, A11-84 and A11-85, the TCR sentence,
  and the Open Issues Register's A11 discussion on section E, each as written.
Units: deviation and event rows (one per C-number, per unnumbered event, per 15.4 row).
Output: raw/L17_deviations.txt with table L17_DEVIATIONS and the counts.
"""
import re
import sys

sys.path.insert(0, "/home/user/a11_step10_fieldwork/check/repro/work")
import lib  # noqa: E402
import l07_oir  # noqa: E402

DATE = r"\d\d-[A-Z][a-z]{2}-\d{4}"


def cut(s, n=200):
    s = s.strip()
    return s if len(s) <= n else s[:n].rstrip() + " (…)"


def esc(s):
    return s.replace("|", "\\|")


def main():
    A = lib.lines_of("AUDIT")
    O = lib.lines_of("OIR")
    T = lib.lines_of("TCR")
    D = lib.lines_of("DR")
    out = ["L17 deviations: AUDIT (SHA-256 %s), OIR (SHA-256 %s), TCR (SHA-256 %s), DR (SHA-256 %s) at %s" % (
        lib.sha_of("AUDIT"), lib.sha_of("OIR"), lib.sha_of("TCR"), lib.sha_of("DR"), lib.COMMIT[:7]), ""]
    rows = []
    # status texts, as written
    d55 = next(i for i, l in enumerate(D, 1) if l.startswith("## D-55 "))
    ex = next(i for i, l in enumerate(D, 1) if i > d55 and l.startswith("| Exact decision |"))
    m = re.search(r"(Rama's approval of the commit that records it is his acceptance of the completed deviations, not "
                  r"compliance with the controls)", D[ex - 1])
    st_d55 = "D-55 (3): \"%s\"" % m.group(1) if m else "NOT FOUND"
    _, _, _, entries = l07_oir.parse(O)
    E = {e["id"]: e for e in entries}

    def status_of(eid, upto):
        f = E[eid]["fields"]["Status"]
        s = f[1]
        k = s.find(upto)
        return (s[:k + len(upto)] if k >= 0 else "NOT FOUND"), f[0]
    st82, l82s = status_of("A11-82", "neither accepted nor rejected")
    st84, l84s = status_of("A11-84", "neither accepted nor rejected")
    st85, l85s = status_of("A11-85", "neither accepted nor rejected")
    # (a) C-1 to C-7
    a, b = lib.subsection_bounds(A, "1.11")
    cb = [i for i in range(a - 1, b) if A[i].startswith("```")]
    blk = " ".join(A[i].strip() for i in range(cb[0] + 1, cb[1]))
    for m in re.finditer(r"\bC-(\d+) \(((?:[^()]|\([^()]*\))*)\)", blk):
        rd = [x for x in re.finditer(r"Round (\d+) \(", blk[:m.start()])]
        rnd = "Round %s (AUDIT 1.11, RESOLUTION section 11 as quoted; no clock time recorded)" % (
            rd[-1].group(1) if rd else "?")
        rows.append((int(m.group(1)), "C-%s" % m.group(1), "C-1 to C-18 (D-55 (3))", rnd, cut(m.group(2)), st_d55,
                     "AUDIT 1.11, lines %d to %d; Decision Register D-55 (3), line %d" % (cb[0] + 1, cb[1] + 1, ex)))
    # (b) C-8 to C-18 (bullets after the code block)
    head = ""
    for i in range(cb[1] + 1, b):
        l = A[i]
        if l.startswith("#### "):
            head = l[5:].strip()
            continue
        if not l.startswith("- "):
            continue
        ms = list(re.finditer(r"\bC-(\d+), ", l))
        for j, m in enumerate(ms):
            n = int(m.group(1))
            if not 8 <= n <= 18:
                continue
            seg = l[m.end():ms[j + 1].start()] if j + 1 < len(ms) else l[m.end():]
            t = re.match(r"^(.*?IST(?: " + DATE + r")?)", seg)
            tm = t.group(1) if t else "NOT FOUND"
            rest = seg[len(tm):]
            k = rest.find(": ")
            desc = rest[k + 2:] if k >= 0 else rest
            s = desc.find(". ")
            lab = desc[:s + 1] if s >= 0 else desc
            rows.append((n, "C-%d" % n, "C-1 to C-18 (D-55 (3))", "%s (AUDIT 1.11, \"%s\")" % (tm, head), cut(lab),
                         st_d55, "AUDIT 1.11, line %d; Decision Register D-55 (3), line %d" % (i + 1, ex)))
    # (c) C-19 to C-37 and the noted events: A11-82 Evidence
    l82, ev = E["A11-82"]["fields"]["Evidence"]
    nn = ev.find(" Noted, not numbered")
    part = ev[:nn]
    ms = list(re.finditer(r"\bC-(\d\d) (" + DATE + r"), ", part))
    for j, m in enumerate(ms):
        n = int(m.group(1))
        seg = part[m.end():ms[j + 1].start()] if j + 1 < len(ms) else part[m.end():]
        k = seg.find(";")
        tm = seg[:k]
        rest = seg[k + 1:].strip()
        q = rest.find("`")
        where = rest[:q].strip()
        lab = rest[q:].strip()
        rows.append((n, "C-%d" % n, "C-19 to C-37 (A11-82)", "%s, %s (first reported: %s)" % (m.group(2), tm, where),
                     cut(lab), st82, "Open Issues Register A11-82, Evidence (OIR line %d); Status (OIR line %d)" % (
                         l82, l82s)))
    mm = re.search(r"Noted, not numbered \((.*?)\): (.*?) FACT:", ev)
    noted = mm.group(2).split("; ") if mm else []
    for x in noted:
        rows.append((900 + len([r for r in rows if r[0] >= 900]), "unnumbered", "noted, not numbered (A11-82)",
                     "as in the label", cut(x), "\"Noted, not numbered (%s)\"" % (mm.group(1) if mm else "?"),
                     "Open Issues Register A11-82, Evidence (OIR line %d); A11-84, Evidence" % l82))
    # (e), (f) C-38 to C-44
    for eid, stop, st, sl in (("A11-84", " Both are of the kind", st84, l84s), ("A11-85", " All five break", st85,
                                                                                    l85s)):
        le, ev = E[eid]["fields"]["Evidence"]
        part = ev[:ev.find(stop)]
        ms = list(re.finditer(r"\bC-(\d\d), (" + DATE + r"), (about [0-9:]+ IST)[,:]? ?", part))
        for j, m in enumerate(ms):
            n = int(m.group(1))
            seg = part[m.end():ms[j + 1].start()] if j + 1 < len(ms) else part[m.end():]
            rows.append((n, "C-%d" % n, "C-38 and C-39 (A11-84)" if eid == "A11-84" else "C-40 to C-44 (A11-85)",
                         "%s, %s" % (m.group(2), m.group(3)), cut(seg), st,
                         "Open Issues Register %s, Evidence (OIR line %d); Status (OIR line %d)" % (eid, le, sl)))
    # (g) the four shell here-document writes (TCR)
    k = next(i for i, l in enumerate(T, 1) if l.startswith("| Topic ID | A11 |"))
    st_line = next(i for i, l in enumerate(T, 1) if i > k and l.startswith("| Status |"))
    m = re.search(r"(Claude's four shell here-document writes of 19-Dec-2026 in its own local work folders \(about "
                  r"(.*?) IST: (.*?)\)) are recorded here as (unnumbered events, Claude-reported and not independently "
                  r"verified, with no C-number, no status of their own and no Open Issues Register entry)",
                  T[st_line - 1])
    hd = 0
    if m:
        times = re.split(r", | and ", m.group(2))
        for t in times:
            hd += 1
            rows.append((950 + hd, "unnumbered", "Claude's four shell here-document writes of 19-Dec-2026 (TCR, entry "
                         "A11)", "19-Dec-2026, about %s IST" % t, cut("one of the four writes recorded together: " +
                                                                    m.group(3)), "\"%s\"" % m.group(4),
                         "Topic Completion Register, entry A11, Status row (TCR line %d)" % st_line))
    # (h) AUDIT 15.4 rows 10 to 15 and 18
    a, b = lib.subsection_bounds(A, "15.4")
    disc = E["A11-01"]  # placeholder to keep E used consistently
    del disc
    oir_lines = O
    dl = next(i for i, l in enumerate(oir_lines, 1) if l.startswith("**Discussion:**") and i > 6570)
    m = re.search(r"(section E \(AUDIT 15\.4 rows 10 to 15 and 18\) was shown but required no answer, and its existing "
                  r"treatment under D-55 \(3\) is preserved)", oir_lines[dl - 1])
    st_e = m.group(1) if m else "NOT FOUND"
    for i in range(a - 1, b):
        mm = re.match(r"^\| (\d+) \|", A[i])
        if mm and int(mm.group(1)) in (10, 11, 12, 13, 14, 15, 18):
            c = lib.split_row(A[i])
            rows.append((1000 + int(mm.group(1)), "AUDIT 15.4 row %s" % c[0], "AUDIT 15.4 rows 10 to 15 and 18 "
                         "(section E)", "as in the label (%s)" % c[1], cut(c[2]),
                         "\"%s\" (15.4); \"%s\" (OIR line %d)" % (c[-1], st_e, dl), "AUDIT 15.4, line %d" % (i + 1)))
    rows.sort(key=lambda r: r[0])
    out.append("BEGIN TABLE L17_DEVIATIONS")
    out.append("| ID | Group, as recorded | Date and time, as recorded | Short label, as written | Status, as recorded | "
               "Where the committed files keep the detail |")
    out.append("|---|---|---|---|---|---|")
    for r in rows:
        out.append("| %s |" % " | ".join(esc(x) for x in r[1:]))
    out.append("END TABLE L17_DEVIATIONS")
    nums = [r[0] for r in rows if r[0] < 900]
    out.append("rows: %d" % len(rows))
    out.append("C-numbers found: %d; C-1 to C-44 each once: %s" % (len(nums), "yes" if sorted(nums) == list(
        range(1, 45)) else "NO (%s)" % sorted(nums)))
    groups = {}
    for r in rows:
        groups[r[2]] = groups.get(r[2], 0) + 1
    out.append("rows by group (unit: rows): " + "; ".join("%s %d" % (k, v) for k, v in sorted(groups.items())))
    out.append("noted, not numbered (A11-82): %d; here-document writes (TCR): %d" % (len(noted), hd))
    lib.write_raw("L17_deviations.txt", out)


if __name__ == "__main__":
    main()
