#!/usr/bin/env python3
"""V82 — part D: the drafting helper's items S9-D01 to S9-D04, S9-P01, S9-P03 and S9-P04 (step9-checker's own script).

Each side is re-read from the committed file at 35a0516 (git show through lib; pins checked): every quotation the
item gives is looked up at the line it cites (exact; else with white space collapsed; else across the next lines;
else where it stands nearby). Counts recomputed here:
- S9-D02: the table rows of every n.2.2 subsection against AUDIT 2.3's "Table rows in that subsection".
- S9-D03 and S9-P01: the 197 points by 14.3's rule (line 12779) and by the opening disposition word, on the 2.2 cells
  and on the parts' own n.2.1 rows (the parsing restated from my work/v06_study_refined.py); words counted outside
  parentheses and quotations, as there.
- S9-P03: the counts of TCR line 208 (records by result, KNOWN DEFECT classes, coverage keys).
- S9-P04: the KNOWN DEFECT classes by 14.2's rule over the 212 blocks, the 208 ISSUE and UNKNOWN blocks, and the
  parts' n.6 lists (my work/v15_denominator.py's kd_class and section_f, imported; v15 writes nothing on import).
The drafter brief in briefs/ is read only for the words that S9-D04 and S9-P01 cite from it.
Output: raw/V82_items.txt. Deterministic; no time of the run is written.
"""
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402
import v15_denominator as v15  # noqa: E402

OUT = []


def w(s=""):
    OUT.append(s)


AUD = lib.lines(lib.AUDIT)
AFRL = lib.lines(lib.AFR)
OIRL = lib.lines(lib.OIR)
TCRL = lib.lines(lib.TCR)
FILES = {"AUDIT": AUD, "AFR": AFRL, "OIR": OIRL, "TCR": TCRL}


def short(s, n=150):
    s = lib.norm(s)
    return s if len(s) <= n else s[:n - 3] + "..."


def look(fname, n, q):
    ls = FILES[fname]
    t = ls[n - 1] if 0 < n <= len(ls) else ""
    if q in t:
        res = "FOUND"
    elif lib.norm(q) in lib.norm(t):
        res = "FOUND (white space collapsed)"
    else:
        res = None
        for span in (2, 3, 4):
            if lib.norm(q) in lib.norm(" ".join(ls[n - 1:n - 1 + span])):
                res = "FOUND across lines %d to %d" % (n, n + span - 1)
                break
        if res is None:
            near = [k for k in range(max(1, n - 6), min(len(ls), n + 6) + 1) if lib.norm(q) in lib.norm(ls[k - 1])]
            if near:
                res = "NOT at line %d; FOUND at line %s" % (n, ", ".join(map(str, near)))
            else:
                hits = [k for k in range(1, len(ls) + 1) if lib.norm(q) in lib.norm(ls[k - 1])]
                res = "NOT FOUND at line %d; in the file at: %s" % (n, ", ".join(map(str, hits[:8])) or "nowhere")
    w("  [quote] %s line %d: \"%s\" -> %s" % (fname, n, short(q, 170), res))
    return res.startswith("FOUND")


def heading_before(ls, n, prefix):
    for k in range(n, 0, -1):
        if ls[k - 1].startswith(prefix):
            return k, ls[k - 1]
    return None, None


# ------------------------------------------------------------------ shared: 2.2 rows and the parts' n.2.1 rows
WORDS4 = ("CONFIRMED", "NARROWED", "EXTENDED", "CORRECTED")
KIND_ORDER = ["disposition in AU", "cited only", "not applicable", "reference only", "stays as recorded",
              "allocation note", "OPEN FOR RAMA", "CORRECTED", "EXTENDED", "NARROWED", "CONFIRMED", "pointer",
              "read in full", "answered"]


def kind_of(entry):
    t2 = re.sub(r"\b[A-Z]{1,3}-\d{2,3}[a-z]?,? cited only", "", entry)
    for k in KIND_ORDER:
        if k in t2:
            return k
    for k in ("ISSUE", "MATCH", "UNKNOWN"):
        if k in t2:
            return "record outcome: " + k
    return "none"


def words4_in(entry):
    found = []
    for m in re.finditer(r"\b(CONFIRMED|NARROWED|EXTENDED|CORRECTED)\b", entry):
        if m.group(1) not in found:
            found.append(m.group(1))
    return found


def outside(t):
    t = re.sub(r"«[^»]*»", "", t)
    t = re.sub(r'"[^"]*"', "", t)
    t = re.sub(r"`[^`]*`", "", t)
    prev = None
    while prev != t:
        prev = t
        t = re.sub(r"\([^()]*\)", "", t)
    return t


def opening(t):
    m = re.match(r"^\W*(CONFIRMED|NARROWED|EXTENDED|CORRECTED)\b", t)
    return m.group(1) if m else "none"


s22 = next(i for i, l in enumerate(AUD, 1) if l.startswith("### 2.2 "))
e22 = next(i for i, l in enumerate(AUD, 1) if i > s22 and l.startswith("### ")) - 1
rows22 = [(i, lib.split_row(AUD[i - 1])) for i in range(s22, e22 + 1) if AUD[i - 1].startswith("| A-")]
part_rows = {}
for part, sec, _p in lib.PARTS:
    key = "%d.2.1" % sec
    s = next(i for i, l in enumerate(AUD, 1) if l.startswith("#### " + key + " "))
    e = next(i for i, l in enumerate(AUD, 1) if i > s and (l.startswith("#### ") or l.startswith("### "))) - 1
    hdr = None
    for i in range(s, e + 1):
        l = AUD[i - 1]
        if not l.startswith("|") or l.startswith("|---"):
            continue
        if i < len(AUD) and AUD[i].startswith("|---"):
            hdr = lib.split_row(l)
            continue
        c = lib.split_row(l)
        m = re.match(r"^(A-\d{3})\b", c[0])
        if m:
            di = next((k for k, h in enumerate(hdr or []) if h.startswith("Disposition")), 2)
            ri = next((k for k, h in enumerate(hdr or []) if h.startswith("Record")), 3)
            if hdr and len(c) > len(hdr) and ri == len(hdr) - 1 and di == ri - 1:
                c = c[:di] + ["|".join(c[di:len(c) - 1])] + [c[-1]]
            part_rows.setdefault(m.group(1), []).append((part, i, c[di] if di < len(c) else ""))

w("V82 — part D: the drafting helper's items, both sides re-read at 35a0516, counts recomputed (step9-checker)")
w("Inputs (SHA-256, first 8): AUDIT %s; AFR %s; OIR %s; TCR %s" % (
    lib.sha8(lib.show_bytes(lib.AUDIT)), lib.sha8(lib.show_bytes(lib.AFR)), lib.sha8(lib.show_bytes(lib.OIR)),
    lib.sha8(lib.show_bytes(lib.TCR))))
w("")

# ================================================================== S9-D01
w("S9-D01 (C01) XF-36: the finding cell against the title")
look("AUDIT", 7433, "##### XF-36 — ")
hl, ht = heading_before(AUD, 7433, "### ")
w("  section of line 7433: line %d \"%s\"" % (hl, ht))
q1 = ('Draft wording: «`_FillEntry` describes the exit-leg protocol and direction as "not consulted", and the '
      'exit-fill handler reads both» (ISSUE, minor)')
look("AUDIT", 7433, q1)
t7433 = AUD[7432]
w("  text after the last » of the title: \"%s\"" % t7433[t7433.rfind("»") + 1:])
rows, _s, _e = lib.afr_a11_rows(AFRL)
afr_by_id = {c[0]: (ln, c) for ln, c in rows}
ln36, c36 = afr_by_id["XF-36"]
w("  AFR row XF-36 at line %d" % ln36)
q2 = "(corrected at check: AU4 check A, XF-36; RESOLUTION 6 (AU4)) (…)"
fc = [k for k, c in enumerate(c36) if q2 in c]
w("  finding cell: cell %s ends with \"%s\": %s; holds \"(ISSUE, minor)\": %s" % (
    fc, q2, "YES" if fc and c36[fc[0]].endswith(q2) else "NO",
    "YES" if fc and "(ISSUE, minor)" in c36[fc[0]] else "NO"))
w("  \"(ISSUE, minor)\" anywhere in the AFR row: %s" % ("YES" if "(ISSUE, minor)" in AFRL[ln36 - 1] else "NO"))
look("AFR", 2260, "minor (basis: a docstring;")
w("  a cell of the row begins \"minor (basis: a docstring;\": %s" % (
    "YES" if any(c.startswith("minor (basis: a docstring;") for c in c36) else "NO"))
look("AFR", 1907, "the finding is the record's title")
look("AFR", 1907, 'the draft wordings that the AUDIT keeps after a correction marker ("Draft wording", "before:") are '
                  'not entered')
s142 = next(i for i, l in enumerate(AUD, 1) if l.startswith("### 14.2 "))
e142 = next(i for i, l in enumerate(AUD, 1) if i > s142 and l.startswith("### ")) - 1
minor_lines = [i for i in range(s142, e142 + 1) if "XF-36" in AUD[i - 1]]
for i in minor_lines:
    t = AUD[i - 1]
    k = t.find("XF-36")
    w("  14.2 line %d names XF-36: ...%s..." % (i, short(t[max(0, k - 160):k + 30], 200)))
heads = [(i, l) for i, l in enumerate(AUD, 1) if lib.BLOCK_RE.match(l) and "Draft wording: «" in l]
w("  record headings holding \"Draft wording: «\": %d" % len(heads))
for i, l in heads:
    rid = lib.BLOCK_RE.match(l).group(1)
    tail = l[l.rfind("»") + 1:]
    ar = afr_by_id.get(rid)
    cell_end = "-"
    if ar:
        fcs = [c for c in ar[1] if "(…)" in c]
        cell_end = "a cell ends with \"(…)\"" if any(c.endswith("(…)") for c in fcs) else (
            "\"(…)\" inside a cell" if fcs else "no \"(…)\"")
    w("    %s (line %d): after the last »: \"%s\"; AFR row %s: %s" % (
        rid, i, tail, ar[0] if ar else "-", cell_end))
w("")

# ================================================================== S9-D02
w("S9-D02 (C05) AUDIT 2.3: \"Table rows in that subsection\" against the rows of each n.2.2")
hl, ht = heading_before(AUD, 432, "### ")
w("  section of line 432: line %d \"%s\"" % (hl, ht))
look("AUDIT", 432, "| Part | Place of the part's UNKNOWN items and H34 list | Table rows in that subsection |")
look("AUDIT", 434, "| AU1 | 5.2.2 UNKNOWN items allocated to AU1 and the part-level H34 list | 15 |")
look("AUDIT", 436, "| AU3 | 7.2.2 UNKNOWN items allocated to AU3 and the part-level H34 list | 2 |")
stated = {}
for i in range(433, 442):
    c = lib.split_row(AUD[i - 1]) if AUD[i - 1].startswith("| AU") else None
    if c:
        stated[c[0]] = (i, int(c[2]))
for part, sec, _p in lib.PARTS:
    key = "%d.2.2" % sec
    s = next(i for i, l in enumerate(AUD, 1) if l.startswith("#### " + key + " "))
    e = next(i for i, l in enumerate(AUD, 1) if i > s and (l.startswith("#### ") or l.startswith("### "))) - 1
    tables, data, firsts = 0, 0, []
    for i in range(s, e + 1):
        l = AUD[i - 1]
        if not l.startswith("|") or l.startswith("|---"):
            continue
        if i < len(AUD) and AUD[i].startswith("|---"):
            tables += 1
            continue
        data += 1
        firsts.append(lib.split_row(l)[0])
    while e > s and not AUD[e - 1].strip():
        e -= 1
    st = stated.get(part)
    w("  %s %s: lines %d to %d; tables %d; data rows %d; 2.3 states %s (line %s): %s" % (
        part, key, s, e, tables, data, st[1] if st else "-", st[0] if st else "-",
        "EQUAL" if st and st[1] == data else "DIFFERENT"))
    if part in ("AU1", "AU3"):
        w("    first cells: %s" % " | ".join(short(f, 40) for f in firsts))
        if part == "AU3":
            du = [f for f in firsts if f.startswith("D-U-")]
            w("    rows that are UNKNOWN items (D-U-nn): %d (%s)" % (len(du), ", ".join(short(f, 30) for f in du)))
        if part == "AU1":
            joined = " ".join(AUD[s - 1:e])
            w("    P1-S158 named in the subsection: %s; items (1) to (14) in the first cells: %s" % (
                "YES" if "P1-S158" in joined else "NO",
                "YES" if all(any(f.startswith("(%d)" % n) or ("(%d)" % n) in f for f in firsts)
                             for n in range(1, 15)) else "NO"))
w("")

# ================================================================== S9-D03 and the 197 points (also S9-P01)
kinds22, kindsP = collections.Counter(), collections.Counter()
open22, openP = collections.Counter(), collections.Counter()
per_part_open = collections.defaultdict(collections.Counter)
per_part_kind = collections.defaultdict(collections.Counter)
multi, combos = 0, collections.Counter()
by_key = {}
for i, c in rows22:
    key, disp = c[0], c[3]
    body = re.sub(r"^AU\d: ", "", disp)
    k22 = kind_of(disp)
    kinds22[k22] += 1
    open22[opening(body)] += 1
    wd = words4_in(outside(body))
    if len(wd) > 1:
        multi += 1
        combos["+".join(wd)] += 1
    pr = part_rows.get(key, [])
    pdisp = pr[0][2] if len(pr) == 1 else ""
    kP = kind_of(pdisp)
    kindsP[kP] += 1
    openP[opening(pdisp)] += 1
    if len(pr) == 1:
        per_part_open[pr[0][0]][opening(pdisp)] += 1
        per_part_kind[pr[0][0]][kP] += 1
    by_key[key] = (i, disp, k22, pr[0][1] if len(pr) == 1 else None, pdisp, kP, len(pr))

w("S9-D03 (C06) AUDIT 2.2, key A-097")
look("AUDIT", 305, "AU4: Resting-exit cancel's result not read; CANCELLED written whatever the broker answered")
i97, d97, k97, pl97, pd97, kp97, n97 = by_key["A-097"]
w("  2.2 line %d disposition cell (cell 4 of the row): \"%s\"" % (i97, d97))
look("AUDIT", 188, 'The disposition cell quotes, shortened where it ends in "…", the cell of the part\'s own row that '
                   'states the disposition or outcome')
look("AUDIT", 12783, "CONFIRMED 130; EXTENDED 48; NARROWED 15; OPEN FOR RAMA, preserved 1; answered 1; allocation note "
                     "1; CORRECTED 1")
look("AUDIT", 12779, "the kind is the first of these words found in the entry, in this order:")
look("AUDIT", 6176, "| A-097 P4 AP-04 | Resting-exit cancel's result not read; CANCELLED written whatever the broker "
                    "answered | CONFIRMED (KNOWN DEFECT considered, not given) | XF-04 |")
look("AUDIT", 6171, "| Item | Subject in brief | Disposition | Record(s) |")
w("  A-097: part row line %s (rows found %d); kind by 14.3's rule on the 2.2 cell: %s; on the part's row: %s; opening "
  "word of the part's Disposition cell: %s; last word of the 2.2 cell: \"%s\"" % (
      pl97, n97, k97, kp97, opening(pd97), d97.split()[-1]))
w("  kinds by 14.3's rule on the 2.2 cells: " + "; ".join("%s %d" % (k, v) for k, v in sorted(kinds22.items())))
w("  kinds by 14.3's rule on the parts' own rows: " + "; ".join("%s %d" % (k, v) for k, v in sorted(kindsP.items())))
look("AUDIT", 6218, "CONFIRMED 37")
look("AUDIT", 7708, "CONFIRMED 37")
w("  AU4 rows by opening word: " + "; ".join("%s %d" % (k, v) for k, v in sorted(per_part_open["AU4"].items())))
r7 = AUD[13356]
look("AUDIT", 13357, "the first cell of the part's row that carries a disposition or outcome word")
w("  15.4 row 7 (line 13357): its last cell \"%s\"; point keys it names: %s" % (
    lib.split_row(r7)[-1], ", ".join(sorted(set(re.findall(r"\bA-\d{3}\b", r7)))) or "none"))
w("  AUDIT lines naming A-097: %s" % ", ".join(str(i) for i, l in enumerate(AUD, 1) if "A-097" in l))
w("")

# ================================================================== S9-D04
w("S9-D04 (C14) Q3b: recall question (AFR) or intent question (OIR)")
look("AFR", 1907, "UNKNOWN / NOT ESTABLISHED items receive no treatment, and three of them carry a recall question that "
                  "the plan schedules (FP-16 in B20, SB-32 in B08, SH-29 in B16)")
q = ("the AUDIT's recall question Q3b (section 7.8; records SB-04 and SB-32) asked in batch B08 on 18-Dec-2026 and "
     "answered OPEN by Rama")
look("AFR", 2222, q)
ln32, c32 = afr_by_id["SB-32"]
w("  AFR SB-32 row at line %d; the quotation in its \"Raised with Rama\" cell (cell 13): %s; status cell (15): \"%s\"" % (
    ln32, "YES" if q in c32[12] else "NO", short(c32[14], 80)))
look("OIR", 6609, "AUDIT intent question Q3b (section 7.8; batch B08); records: SB-04, SB-32")
look("OIR", 6609, "History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026)")
look("OIR", 7106, "Batch B08, intent question Q3b (the AUDIT's draft question, section 7.8, its wording unchanged)")
look("AFR", 2194, "intent question Q3b (records SB-04, SB-32), answered OPEN: Open Issues Register A11-30")
entries, summary, _b = lib.oir_a11_entries(OIRL)
for eid in ("A11-30", "A11-50", "A11-51", "A11-52", "A11-57"):
    ln, cells = summary[eid]
    lab = re.findall(r"(Recollection|History|Intent|Confirmation|Reading|Records?|Routing)[^:|]{0,20}: OPEN QUESTION",
                     OIRL[ln - 1])
    w("  OIR summary row %s (line %d): status labels %s" % (eid, ln, ", ".join(sorted(set(lab))) or "none"))
for i in (206, 210, 211):
    t = TCRL[i - 1]
    hits = ["...%s..." % short(t[max(0, m.start() - 90):m.end() + 60], 170) for m in re.finditer(r"recall", t)]
    w("  TCR line %d \"recall\": %s" % (i, " | ".join(hits) if hits else "none"))
look("TCR", 211, "the nine questions of part AU3, five of them confirmation questions")
for i in (7108, 7112):
    t = OIRL[i - 1]
    w("  OIR line %d: %s" % (i, short(t, 170)))
look("AUDIT", 5920, "Draft questions about intent for Rama")
look("AUDIT", 5930, "Q3b")
rec = [i for i, l in enumerate(AUD, 1) if re.search(r"(?i)\brecall", l)]
w("  AUDIT lines with \"recall\" (any case): %s" % ", ".join(map(str, rec)))
for i in rec:
    w("    line %d: %s" % (i, short(AUD[i - 1], 130)))
brief = open(os.path.join(lib.F, "briefs", "BRIEF_STEP9_DRAFTER.md"), encoding="utf-8").read().split("\n")
for i, t in enumerate(brief, 1):
    if "Q3b" in t:
        w("  drafter brief line %d: %s" % (i, short(t, 170)))
w("")

# ================================================================== S9-P01
w("S9-P01 (C06) the 197 points: combined dispositions and two counting conventions")
o = AUD[12778]
w("  14.3 order (line 12779) positions: CORRECTED %d, EXTENDED %d, NARROWED %d, CONFIRMED %d" % tuple(
    o.find(x) for x in ("CORRECTED", "EXTENDED", "NARROWED", "CONFIRMED")))
w("  14.3's rule on the text \"CONFIRMED and EXTENDED\": %s" % kind_of("CONFIRMED and EXTENDED"))
look("AUDIT", 7708, "CONFIRMED 37, EXTENDED 6, NARROWED 0, CORRECTED 1")
look("AUDIT", 6218, "CONFIRMED 37, EXTENDED 6, NARROWED 0, CORRECTED 1")
for x in ("CONFIRMED 37", "EXTENDED 6", "NARROWED 0", "CORRECTED 1"):
    w("  line 6218 holds \"%s\": %s" % (x, "YES" if x in AUD[6217] else "NO"))
look("AUDIT", 11701, "CONFIRMED 15 (A-003 with an EXTENDED part, LC-13)")
look("AUDIT", 6167, "Disposition words: CONFIRMED (the point holds at 970aabf as the STUDY states it), EXTENDED (it "
                    "holds and the record adds a related fact), NARROWED, CORRECTED.")
look("AUDIT", 5881, "29 (CONFIRMED, CONFIRMED and EXTENDED, or NARROWED; none CORRECTED)")
w("  2.2 rows: %d; keys A-001 to A-197 each once: %s" % (
    len(rows22), "YES" if sorted(c[0] for _, c in rows22) == ["A-%03d" % n for n in range(1, 198)] else "NO"))
w("  parts' own rows: every key has exactly one: %s" % (
    "YES" if all(len(part_rows.get("A-%03d" % n, [])) == 1 for n in range(1, 198)) else "NO"))
w("  2.2 cells naming two or three of the four words (outside parentheses and quotations): %d (%s)" % (
    multi, "; ".join("%s %d" % (k, v) for k, v in sorted(combos.items()))))
for key, q in (("A-019", "CONFIRMED, with an EXTENDED part"), ("A-023", "CONFIRMED; NARROWED for the resolver-None routes"),
               ("A-066", "CONFIRMED and EXTENDED as to the facts; NARROWED as to the result")):
    i, disp, k22, pl, pdisp, kP, n = by_key[key]
    w("  %s: \"%s\" in the 2.2 cell (line %d): %s; in the part's row (line %s): %s; 14.3's rule %s; opening word %s" % (
        key, q, i, "YES" if q in disp else "NO", pl, "YES" if q in pdisp else "NO", k22, opening(pdisp)))
w("  convention 1, 14.3's rule on the 2.2 cells: " + "; ".join("%s %d" % (k, v) for k, v in sorted(kinds22.items())) +
  " (sum %d)" % sum(kinds22.values()))
w("  convention 2, the opening word of the parts' own rows: " + "; ".join(
    "%s %d" % (k, v) for k, v in sorted(openP.items())) + " (sum %d)" % sum(openP.values()))
w("  opening word of the 2.2 cells: " + "; ".join("%s %d" % (k, v) for k, v in sorted(open22.items())))
x22 = collections.Counter()
xP = collections.Counter()
xkeys = collections.defaultdict(list)
for key, (i, disp, k22, pl, pdisp, kP, n) in sorted(by_key.items()):
    x22[(opening(re.sub(r"^AU\d: ", "", disp)), k22)] += 1
    xP[(opening(pdisp), kP)] += 1
    if opening(pdisp) != kP:
        xkeys[(opening(pdisp), kP)].append(key)
w("  2.2 cells, opening word -> 14.3's kind: " + "; ".join("%s -> %s %d" % (a, b, v) for (a, b), v in sorted(x22.items())))
w("  parts' rows, opening word -> 14.3's kind: " + "; ".join("%s -> %s %d" % (a, b, v) for (a, b), v in
                                                            sorted(xP.items())))
for (a, b), ks in sorted(xkeys.items()):
    w("    parts' rows %s -> %s: %s" % (a, b, ", ".join(ks)))
for part in lib.PART_ORDER:
    w("  %s rows %d: opening word %s | 14.3's rule %s" % (
        part, sum(per_part_open[part].values()),
        "; ".join("%s %d" % (k, v) for k, v in sorted(per_part_open[part].items())),
        "; ".join("%s %d" % (k, v) for k, v in sorted(per_part_kind[part].items()))))
w("  stated by the parts: AU4 (lines 6218, 7708) CONFIRMED 37, EXTENDED 6, NARROWED 0, CORRECTED 1; AU7 (line 11701)"
  " CONFIRMED 15, NARROWED 3, CORRECTED 0, EXTENDED alone 0; AU3 (line 5881) CONFIRMED, CONFIRMED and EXTENDED, or "
  "NARROWED, none CORRECTED")
w("  stated by 14.3 row A (line 12783): CONFIRMED 130; EXTENDED 48; NARROWED 15; OPEN FOR RAMA, preserved 1; answered"
  " 1; allocation note 1; CORRECTED 1 (sum 197)")
for i, t in enumerate(brief, 1):
    if "exactly one disposition" in t:
        w("  drafter brief line %d: %s" % (i, short(t, 170)))
w("")

# ================================================================== S9-P03
w("S9-P03 (C13) TCR line 208, \"provisional until step 8\"")
look("TCR", 208, "Results: 333 records (ISSUE 194, UNKNOWN / NOT ESTABLISHED 14, MATCH 125); KNOWN DEFECT given 0, "
                 "contested 5 (RQ-06, RQ-26, XF-22, GT-13 and GT-18), considered and not given 119; every one of the "
                 "694 coverage keys has one row; every count is provisional until step 8.")
look("TCR", 206, "answered by Rama")
look("TCR", 206, "recorded")
look("TCR", 206, "B22 items requiring an answer were answered OPEN")
look("TCR", 206, "Next, step 9 (findings reconciled with the supporting evidence), then steps 10 to 13, each on its "
                 "own approval.")
w("  TCR line 206 \"answered by Rama\" occurrences: %d; parts named before them: %s" % (
    TCRL[205].count("answered by Rama"),
    ", ".join(sorted(set(re.findall(r"\bAU[1-7]\b", TCRL[205]))))))
look("TCR", 210, "Rama answered every item requiring an answer OPEN")
look("AFR", 1907, "no ISSUE entry is pending")
look("AFR", 2351, "treatment AGREED for 194 (parts AU1 to AU7, batches B01 to B21, all T1), pending for 0")
_secs, _subs, blocks, mrows = lib.audit_structure(AUD)
res = collections.Counter()
for b in blocks:
    if b.part:
        res[lib.result_word(b)] += 1
res_rows = collections.Counter()
for r in mrows:
    res_rows["MATCH"] += 1
s2 = next(i for i, t in enumerate(AUD, 1) if t.startswith("## 2. "))
s3 = next(i for i, t in enumerate(AUD, 1) if t.startswith("## 3. "))
keyl = []
for i in range(s2, s3):
    t = AUD[i - 1]
    if t.startswith("| "):
        c = lib.split_row(t)
        if re.fullmatch(r"(?:[A-EGH]-(?:U-)?[a-z]?\d{1,3}|FH-\d{2})", c[0]):
            keyl.append(c[0])
kcls = collections.Counter("F" if k.startswith("FH") else k[0] for k in keyl)
w("  recomputed: blocks by result %s; MATCH rows %d; records %d (ISSUE %d, UNKNOWN %d, MATCH %d); coverage-key rows "
  "of section 2 (lines %d to %d, the key rule of my v13_counts.py): %d (%s), distinct %d" % (
      dict(sorted(res.items())), res_rows["MATCH"], sum(res.values()) + res_rows["MATCH"], res["ISSUE"], res["UNKNOWN"],
      res["MATCH"] + res_rows["MATCH"], s2, s3 - 1, len(keyl), ", ".join("%s %d" % (k, kcls[k]) for k in sorted(kcls)),
      len(set(keyl))))
w("")

# ================================================================== S9-P04
w("S9-P04 (C15) KNOWN DEFECT classes: units")
look("AUDIT", 12764, "KNOWN DEFECT class of each block's result field, by script")
tab = {}
for i in range(12766, 12777):
    t = AUD[i - 1]
    if t.startswith("| AU") or t.startswith("| Total"):
        c = lib.split_row(t)
        nums = []
        for cell in c[1:6]:
            mm = re.match(r"^(\d+)", cell)
            nums.append(int(mm.group(1)) if mm else len(re.findall(r"[A-Z]{2}-\d{2}", cell)))
        tab[c[0]] = (i, nums)
for k in ("AU3", "AU4", "AU6", "Total"):
    i, nums = tab[k]
    w("  14.2 line %d %s: given %d, contested %d, considered not given %d, not considered %d, not stated %d" % (
        (i, k) + tuple(nums)))
look("TCR", 208, "considered and not given 119")
look("AUDIT", 5866, "Considered and not given (26 records)")
look("AUDIT", 5866, "SB-04 (token-map part)")
look("AUDIT", 5866, "SB-02 leaves the list: MATCH with a recorded conflict, not applicable")
look("AUDIT", 5866, "SB-46: not applicable to its MATCH reading")
look("AUDIT", 5868, "SB-04 (docstring part)")
look("AUDIT", 7694, "XF-20 leaves the list as MATCH: RESOLUTION 2.3")
look("AUDIT", 10369, "The other 19 ISSUE records")
w("  10.6 lines 10367 to 10369 name SH-28: %s; SH-29: %s" % (
    "YES" if any("SH-28" in AUD[i - 1] for i in range(10367, 10370)) else "NO",
    "YES" if any("SH-29" in AUD[i - 1] for i in range(10367, 10370)) else "NO"))
look("AUDIT", 2471, "13 with FP-17 counted in both lists, 12 records by tools/counts.py")
look("AUDIT", 5809, "KNOWN DEFECT: not applicable to the MATCH")
look("AUDIT", 5810, "under the ISSUE reading")
vrows, cls_of = [], {}
for b in blocks:
    if not b.part:
        continue
    ln, txt = b.field("Result and classification")
    if txt is None:
        continue
    t = v15.clean(txt)
    rw = lib.result_word(b)
    cl = v15.kd_class(t)
    vrows.append((lib.PART_ORDER.index(b.part), b.id, b.part, b.sub, rw, cl, b.line, ln, t))
    cls_of[b.id] = cl
vrows.sort()
allc = collections.Counter(r[5] for r in vrows)
iu = collections.Counter(r[5] for r in vrows if r[4] in ("ISSUE", "UNKNOWN"))
mt = collections.Counter(r[5] for r in vrows if r[4] not in ("ISSUE", "UNKNOWN"))
w("  blocks %d: %s" % (len(vrows), "; ".join("%s %d" % (k, allc[k]) for k in v15.CLASSES)))
w("  the ISSUE and UNKNOWN blocks %d: %s" % (sum(iu.values()), "; ".join("%s %d" % (k, iu[k]) for k in v15.CLASSES)))
w("  the other blocks %d (%s): %s" % (sum(mt.values()), ", ".join(r[1] for r in vrows if r[4] not in ("ISSUE", "UNKNOWN")),
                                       "; ".join("%s %d" % (k, mt[k]) for k in v15.CLASSES)))
w("  SB-46 by the rule: %s" % cls_of.get("SB-46"))
v15.OUT.clear()
v15.section_f(AUD, vrows, cls_of)
for t in v15.OUT:
    if t.startswith("  n.6 entries in all") or t.startswith("  ID differences between"):
        w("  n.6 lists (v15.section_f, run here):" + t[1:])
w("  arithmetic: 117 + 2 (SB-02, SB-46) = %d; 85 + 2 (XF-20, SH-28) = %d; 14.2 totals %d and %d" % (
    iu["considered, not given"] + mt["considered, not given"], iu["not considered"] + mt["not considered"],
    tab["Total"][1][2], tab["Total"][1][3]))
o14 = [i for i in range(6572, 7924) if "14.2" in OIRL[i - 1]]
w("  OIR A11 part lines naming 14.2: %s" % ", ".join(map(str, o14)))
for i in o14:
    t = OIRL[i - 1]
    for m in re.finditer(r"14\.2", t):
        w("    line %d: ...%s..." % (i, short(t[max(0, m.start() - 70):m.end() + 110], 190)))
look("OIR", 7737, "Related (FACT, not a difference for the ISSUE records)")
w("  OIR summary row A11-72: status cell \"%s\"" % short(summary["A11-72"][1][-1], 100))
a14 = [i for i in range(1901, 2354) if "14.2" in AFRL[i - 1]]
t14 = [i for i in range(198, 217) if "14.2" in TCRL[i - 1]]
w("  AFR A11 part lines naming 14.2: %s; TCR A11 entry lines naming 14.2: %s" % (
    ", ".join(map(str, a14)) or "none", ", ".join(map(str, t14)) or "none"))

lib.write_raw("V82_items.txt", OUT)
print("V82: %d lines" % len(OUT))
