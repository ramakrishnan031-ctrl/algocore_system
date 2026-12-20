#!/usr/bin/env python3
"""C15 The KNOWN DEFECT denominator (step9-checker's own script, written and run before reading the drafting helper's
C15 section; its C13 note on the classes over the 208 blocks and the subject of its S9-P04, "two counting units", are
known from its earlier sections and its list of items).

Sources (35a0516): the AUDIT's 14.1 (records by result, per part) and 14.2 (KNOWN DEFECT classes and severity words,
per part, with the rule at line 12764), the opening of section 14, every "##### <ID> — " block in n.3 and n.4 with its
"Result and classification" field, the n.4 MATCH table rows, the AUDIT's front matter on moved results and adopted
proposals, and the Decision Register's D-56 (the plan's arithmetic).
A. 14.1 and 14.2 per part, as stated.
B. Every block: ID, part, place (n.3 or n.4), result word, KNOWN DEFECT class (14.2's rule, applied by this script),
   and the class counts per part against 14.2.
C. Per part: the 14.2 category occurrences against the ISSUE and UNKNOWN blocks; the blocks behind each difference,
   from each block's own text; any ID counted twice; any MATCH row carrying KNOWN DEFECT wording.
D. The classes over the 208 ISSUE and UNKNOWN blocks and over the other blocks; the unit of each count.
E. D-56 and the other places that state 212 or 208.
Output: raw/V15_denominator.txt.
"""
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

OUT = []


def w(s=""):
    OUT.append(s)


def clean(t):
    return lib.norm(lib.strip_markers(lib.strip_draft(t or "")))


# KNOWN DEFECT class by 14.2's rule (line 12764), as read in my C03 script (v03_severity.py), restated here
NOTCONS = re.compile(r"KNOWN DEFECT[^.;]{0,40}?not considered|not considered[^.;]{0,20}KNOWN DEFECT|"
                     r"\b[Nn]ot considered[:,] \(a\) fails")
CONTESTED_KD = re.compile(r"(?<!not )(?<!Not )\bcontested")
D_CONTESTED = re.compile(r"\(d\)[^;.]{0,30}?(?<!not )contested")
FAIL_OTHER = re.compile(r"\((a|b|c)\)[^;]{0,20}?(fails|not established)")
GIVEN = re.compile(r"KNOWN DEFECT \(provisional\)")
OTHER_TOPIC = re.compile(r"\bA\d\d [A-Z]{2}-\d{2}'s $")
CLASSES = ["given", "contested", "considered, not given", "not considered", "not stated"]


def kd_class(t):
    if NOTCONS.search(t):
        return "not considered"
    if "KNOWN DEFECT" not in t:
        return "not stated"
    k = t[t.find("KNOWN DEFECT"):]
    m = CONTESTED_KD.search(k)
    if m and ("KNOWN DEFECT" in k[max(0, m.start() - 80):m.end() + 60]):
        return "contested"
    if D_CONTESTED.search(k) and not FAIL_OTHER.search(k):
        return "contested"
    for g in GIVEN.finditer(t):
        if not OTHER_TOPIC.search(t[max(0, g.start() - 20):g.start()]):
            return "given"
    return "considered, not given"


def main():
    als = lib.lines(lib.AUDIT)
    _secs, _subs, blocks, mrows = lib.audit_structure(als)
    w("V15 — C15 the KNOWN DEFECT denominator (step9-checker, own script, 35a0516)")
    w("")
    # ------------------------------------------------------------ A. 14.1 and 14.2 as stated
    i141 = next(i for i, l in enumerate(als, 1) if l.startswith("### 14.1 "))
    i142 = next(i for i, l in enumerate(als, 1) if l.startswith("### 14.2 "))
    i143 = next(i for i, l in enumerate(als, 1) if l.startswith("### 14.3 "))
    s141, s142 = {}, {}
    for i in range(i141, i142):
        l = als[i - 1]
        m = re.match(r"^\| (AU\d|Total) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|", l)
        if m:
            s141[m.group(1)] = (i, int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5)))
    for i in range(i142, i143):
        l = als[i - 1]
        if re.match(r"^\| (AU\d|Total) \|", l):
            c = lib.split_row(l)
            s142[c[0]] = (i, c[1:])
    w("A. AUDIT 14.1 AND 14.2 AS STATED")
    w("  14.2 rule (line %d): %s" % (i142 + 2, lib.norm(als[i142 + 1])))
    w("  14 opening (counting of records; line %d): %s" % (
        next(i for i in range(i141 - 3, i141) if als[i - 1].startswith("Made by script")),
        lib.norm(next(als[i - 1] for i in range(i141 - 3, i141) if als[i - 1].startswith("Made by script")))[:620]))
    for p in lib.PART_ORDER + ["Total"]:
        ln1, iss, unk, mat, rec = s141[p]
        ln2, c = s142[p]
        nums = []
        for cell in c[:5]:
            mm = re.match(r"^(\d+)", cell)
            nums.append(int(mm.group(1)) if mm else len(re.findall(r"[A-Z]{2}-\d{2}", cell)))
        w("  %s: 14.1 (line %d) ISSUE %d, UNKNOWN %d, MATCH %d, records %d | 14.2 (line %d) given %d, contested %d, "
          "considered not given %d, not considered %d, not stated %d: sum %d against ISSUE + UNKNOWN %d (%+d)" % (
              p, ln1, iss, unk, mat, rec, ln2, nums[0], nums[1], nums[2], nums[3], nums[4], sum(nums), iss + unk,
              sum(nums) - iss - unk))
    # ------------------------------------------------------------ B. every block
    w("")
    w("B. EVERY '##### <ID> — ' BLOCK OF THE PART SECTIONS (n.3 and n.4): ID | part | place | result | class (my reading)")
    rows = []
    cls_of = {}
    seen = collections.Counter()
    for b in blocks:
        if not b.part:
            continue
        ln, txt = b.field("Result and classification")
        if txt is None:
            continue
        t = clean(txt)
        rw = lib.result_word(b)
        cl = kd_class(t)
        place = b.sub
        rows.append((lib.PART_ORDER.index(b.part), b.id, b.part, place, rw, cl, b.line, ln, t))
        cls_of[b.id] = cl
        seen[b.id] += 1
    rows.sort()
    for _o, rid, p, place, rw, cl, bl, ln, t in rows:
        w("  %s | %s | %s | %s | %s | heading line %d, result field line %d" % (rid, p, place, rw, cl, bl, ln))
    w("  blocks: %d; by place: %s; by result: %s; IDs with more than one block: %s" % (
        len(rows), dict(sorted(collections.Counter(r[3].split(".")[1] for r in rows).items())),
        dict(sorted(collections.Counter(r[4] for r in rows).items())),
        ", ".join(x for x, n in seen.items() if n > 1) or "none"))
    # per part against 14.2
    w("")
    w("C. PER PART: 14.2'S CATEGORY OCCURRENCES AGAINST THE ISSUE AND UNKNOWN BLOCKS")
    tot = collections.Counter()
    tot208 = collections.Counter()
    tot_other = collections.Counter()
    extra = []
    for p in lib.PART_ORDER:
        pr = [r for r in rows if r[2] == p]
        iu = [r for r in pr if r[4] in ("ISSUE", "UNKNOWN")]
        ot = [r for r in pr if r[4] not in ("ISSUE", "UNKNOWN")]
        cnt = collections.Counter(r[5] for r in pr)
        ln2, c = s142[p]
        stated = []
        for cell in c[:5]:
            mm = re.match(r"^(\d+)", cell)
            stated.append(int(mm.group(1)) if mm else len(re.findall(r"[A-Z]{2}-\d{2}", cell)))
        mine = [cnt[k] for k in CLASSES]
        w("  %s: blocks %d = ISSUE and UNKNOWN %d + other %d; 14.2 sum %d; my classes %s against 14.2 %s: %s" % (
            p, len(pr), len(iu), len(ot), sum(stated), "/".join(str(x) for x in mine),
            "/".join(str(x) for x in stated), "EQUAL" if mine == stated else "DIFFERENT"))
        for k in CLASSES:
            ids = [r[1] for r in pr if r[5] == k]
            if ids:
                w("    %s (%d): %s" % (k, len(ids), ", ".join(ids)))
        for r in ot:
            extra.append(r)
        for r in pr:
            tot[r[5]] += 1
            (tot208 if r[4] in ("ISSUE", "UNKNOWN") else tot_other)[r[5]] += 1
    w("")
    w("  Blocks counted by 14.2 that are not ISSUE or UNKNOWN blocks (each from its own text):")
    front = [(i, lib.norm(l)) for i, l in enumerate(als[:200], 1) if re.search(r"\b(SB-02|SB-46|XF-20|SH-28)\b", l)]
    for _o, rid, p, place, rw, cl, bl, ln, t in extra:
        w("    %s (%s, %s, heading line %d: %s)" % (rid, p, place, bl, lib.norm(als[bl - 1])[:150]))
        w("      result field (line %d), opening: %s" % (ln, t[:420]))
        k = t.find("KNOWN DEFECT")
        w("      its KNOWN DEFECT wording: %s" % (t[k:k + 300] if k >= 0 else "(none)"))
        w("      class by 14.2's rule: %s" % cl)
    w("    AUDIT front matter naming these IDs (lines 1 to 200):")
    for i, l in front:
        for m in re.finditer(r"\b(SB-02|SB-46|XF-20|SH-28)\b", l):
            w("      line %d (%s): ...%s..." % (i, m.group(1), l[max(0, m.start() - 160):m.end() + 120]))
    # MATCH rows carrying KNOWN DEFECT wording
    w("")
    w("  n.4 MATCH table rows carrying KNOWN DEFECT wording (14.2: 'MATCH rows carry no KNOWN DEFECT field'):")
    nkr = 0
    for rid, ln, cells, sub in mrows:
        if "KNOWN DEFECT" in " ".join(cells):
            nkr += 1
            j = " ".join(cells).find("KNOWN DEFECT")
            w("    %s (line %d, %s): ...%s..." % (rid, ln, sub, lib.norm(" ".join(cells))[max(0, j - 80):j + 160]))
    w("    MATCH rows: %d; with KNOWN DEFECT wording: %d" % (len(mrows), nkr))
    # records with a block and a row
    blk_ids = set(r[1] for r in rows)
    both = sorted(set(x for x, _l, _c, _s in mrows) & blk_ids)
    w("  IDs with both a block and a MATCH row: %s" % (", ".join(both) or "none"))
    # ------------------------------------------------------------ D. totals and units
    w("")
    w("D. TOTALS AND THE UNIT OF EACH COUNT")
    w("  all blocks (%d): %s" % (sum(tot.values()), ", ".join("%s %d" % (k, tot[k]) for k in CLASSES)))
    w("  the ISSUE and UNKNOWN blocks (%d): %s" % (sum(tot208.values()), ", ".join("%s %d" % (k, tot208[k])
                                                                                  for k in CLASSES)))
    w("  the other blocks (%d): %s" % (sum(tot_other.values()), ", ".join("%s %d" % (k, tot_other[k])
                                                                         for k in CLASSES)))
    ln2, c = s142["Total"]
    w("  14.2 Total row (line %d): %s" % (ln2, " | ".join(c)))
    w("  Unit: one class per block, each block once (no ID with two blocks): the 14.2 counts are unique blocks of n.3 "
      "and n.4; 14.1's ISSUE and UNKNOWN columns count the n.3 blocks (all ISSUE or UNKNOWN), its MATCH column the "
      "n.4 blocks and rows.")
    n3 = sum(1 for r in rows if r[3].endswith(".3"))
    n4 = sum(1 for r in rows if r[3].endswith(".4"))
    n3iu = sum(1 for r in rows if r[3].endswith(".3") and r[4] in ("ISSUE", "UNKNOWN"))
    n4m = sum(1 for r in rows if r[3].endswith(".4") and r[4] == "MATCH")
    w("  n.3 blocks %d (ISSUE or UNKNOWN %d); n.4 blocks %d (MATCH %d); n.4 MATCH rows %d; MATCH in 14.1: %d = %d + %d" %
      (n3, n3iu, n4, n4m, len(mrows), s141["Total"][3], n4m, len(mrows)))
    w("  Reconciliation: 212 category occurrences = %d blocks = %d ISSUE and UNKNOWN blocks + %d MATCH blocks (%s)" % (
        len(rows), n3iu, n4m, ", ".join(r[1] for r in extra)))
    # ------------------------------------------------------------ E. places stating 212 or 208
    w("")
    w("E. PLACES THAT STATE 212 OR 208 (DR D-52 to D-56, TCR entry A11, AFR A11 header, OIR A11 Source and Discussion)")
    dr = lib.lines(lib.DR)
    d0 = next(i for i, l in enumerate(dr, 1) if re.match(r"^#{2,3} D-52\b", l) or re.match(r"^\| D-52 \|", l))
    for i in range(d0, len(dr) + 1):
        l = dr[i - 1]
        for m in re.finditer(r"\b(212|208)\b", l):
            w("  DR line %d: ...%s..." % (i, lib.norm(l[max(0, m.start() - 200):m.end() + 200])))
    tcr = lib.lines(lib.TCR)
    t0, t1 = lib.section_bounds(tcr, "## A11 — ")
    for i in range(t0, t1 + 1):
        for m in re.finditer(r"\b(212|208)\b", tcr[i - 1]):
            w("  TCR line %d: ...%s..." % (i, lib.norm(tcr[i - 1][max(0, m.start() - 160):m.end() + 160])))
    afr = lib.lines(lib.AFR)
    a0, a1 = lib.section_bounds(afr, "## A11 — ")
    for i in range(a0, a0 + 8):
        for m in re.finditer(r"\b(212|208)\b", afr[i - 1]):
            w("  AFR line %d: ...%s..." % (i, lib.norm(afr[i - 1][max(0, m.start() - 160):m.end() + 160])))
    for i in range(1, len(als) + 1):
        for m in re.finditer(r"\b212\b", als[i - 1]):
            w("  AUDIT line %d: ...%s..." % (i, lib.norm(als[i - 1][max(0, m.start() - 160):m.end() + 160])))
    lib.write_raw("V15_denominator.txt", OUT)


if __name__ == "__main__":
    main()
