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
    multi_kd = [r[1] for r in rows if len(re.findall(r"KNOWN DEFECT", r[8])) > 1]
    multi_ph = [r[1] for r in rows if len(set(m.group(1).lower() for m in re.finditer(
        r"(not considered|(?<!not )considered|contested)", r[8]))) > 1]
    both_ = sorted(set(multi_kd) | set(multi_ph), key=lambda x: (lib.PART_ORDER.index(lib.PREFIX_PART[x[:2]]), x))
    w("  blocks whose result field names KNOWN DEFECT more than once: %d; with more than one of the phrases 'not "
      "considered', 'considered', 'contested': %d; either: %d (%s); each is in one class above" % (
          len(multi_kd), len(multi_ph), len(both_), ", ".join(both_)))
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
    section_f(als, rows, cls_of)
    lib.write_raw("V15_denominator.txt", OUT)


REC_ID = r"(?:FP|RQ|SB|XF|GT|SH|LC)-\d{2}"
PH_RX = re.compile(r"(considered and not given|not considered|contested|not applicable|\bgiven\b)", re.I)


def ids_of(t):
    out = []
    for m in re.finditer(r"\b(%s)(?: to (%s))?" % (REC_ID, REC_ID), t):
        a = m.group(1)
        if m.group(2):
            p, n1, n2 = a[:2], int(a[3:]), int(m.group(2)[3:])
            out.extend("%s-%02d" % (p, n) for n in range(n1, n2 + 1))
        else:
            out.append(a)
    return out


def drop_parens(t):
    """Remove parenthetical groups that hold no record ID (innermost first), then the annotation in parentheses that
    follows a record ID (or 'ID, <x> part')."""
    prev = None
    while prev != t:
        prev = t
        t = re.sub(r"\([^()]*\)", lambda m: m.group(0) if re.search(REC_ID, m.group(0)) else "", t)
    prev = None
    while prev != t:
        prev = t
        t = re.sub(r"(\b%s(?:,? [\w-]+ part)?),? \([^()]*\)" % REC_ID, r"\1", t)
    return t


def split_sentences(t):
    out, depth, cur = [], 0, ""
    i = 0
    while i < len(t):
        ch = t[i]
        cur += ch
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        elif ch == "." and depth == 0 and (i + 1 == len(t) or t[i + 1] == " "):
            out.append(cur.strip())
            cur = ""
        i += 1
    if cur.strip():
        out.append(cur.strip())
    return out


def norm_class(s):
    s = s.lower()
    return {"given": "given", "contested": "contested", "considered and not given": "considered, not given",
            "not considered": "not considered", "not applicable": "not applicable"}[s]


def section_f(als, rows, cls_of):
    w("")
    w("F. THE PARTS' OWN KNOWN DEFECT LISTS (n.6 Totals) AGAINST 14.2'S CLASSES (section added after reading the")
    w("   drafting helper's C15 section, to check its statements on the n.6 lists)")
    heads = {i: l for i, l in enumerate(als, 1) if re.match(r"^#{3,4} \d+\.\d+(?:\.\d+)? ", l)}

    def head_line(prefix):
        return next(i for i, l in heads.items() if l.split(" ", 1)[1].startswith(prefix + " "))

    def next_head(i0):
        return min(i for i in heads if i > i0)

    regions = {}
    s = head_line("5.6")
    a = next(i for i in range(s, next_head(s)) if als[i - 1].startswith("**KNOWN DEFECT"))
    b = next(i for i in range(a, next_head(s)) if als[i - 1].startswith("- Not applicable"))
    regions["AU1"] = (a, b)
    s = head_line("6.6.2")
    regions["AU2"] = (s + 1, next_head(s) - 1)
    s = head_line("7.6.2")
    b = next(i for i in range(s, next_head(s)) if als[i - 1].startswith("- Severity words"))
    regions["AU3"] = (s + 1, b - 1)
    for p, h, stop in (("AU4", "8.6", "- A prior topic's KNOWN DEFECT"), ("AU5", "9.6", "- Prior topics' KNOWN")):
        s = head_line(h)
        a = next(i for i in range(s, next_head(s)) if als[i - 1].startswith("KNOWN DEFECT:"))
        b = next(i for i in range(a, next_head(s)) if als[i - 1].startswith(stop))
        regions[p] = (a + 1, b - 1)
    for p, h in (("AU6", "10.6"), ("AU7", "11.6")):
        s = head_line(h)
        ks = [i for i in range(s, next_head(s)) if als[i - 1].startswith("| KNOWN DEFECT")]
        regions[p] = (min(ks), max(ks))
    n6 = {}
    left_out = collections.defaultdict(list)
    stated_counts = collections.defaultdict(list)
    for p in lib.PART_ORDER:
        a, b = regions[p]
        units = []
        for i in range(a, b + 1):
            l = als[i - 1]
            if l.startswith("- ") or l.startswith("| "):
                units.append([i, l])
            elif units and l.strip():
                units[-1][1] += " " + l.strip()
        per = collections.defaultdict(list)
        for ln, u in units:
            t = lib.norm(lib.strip_markers(lib.strip_draft(u)))
            if t.startswith("| "):
                cells = lib.split_row(t)
                head, body = cells[0], ". ".join(c for c in cells[1:] if c)
            else:
                mh = re.match(r"^- ([^:]*?:)\s*(.*)$", t)
                head, body = (mh.group(1), mh.group(2)) if mh else ("", t[2:])
            if re.match(r"^(Of these|Severity|A prior|Prior)", head):
                continue
            for sm_ in split_sentences(t):
                if re.search(r"counted in both lists|records by tools/counts\.py", sm_):
                    stated_counts[p].append("sentence (line %d): %s" % (ln, sm_[-110:]))
            hm = PH_RX.search(drop_parens(head) or head)
            if not hm:
                continue
            hclass = norm_class(hm.group(1))
            if re.match(r"^\s*(?:0\s*)?(?:\(none\)|none)\b", body) or re.match(r"^\s*0\s*$", body.split(".")[0]):
                stated_counts[p].append("%s: none (line %d)" % (hclass, ln))
                continue
            mc = re.match(r"^\s*(?:\((\d+)(?: records)?\)\s*)?(\d+)?", head[hm.end():] + " " + body)
            for sent in split_sentences(body):
                whole_paren = False
                if sent.startswith("("):
                    depth = 0
                    for j, ch in enumerate(sent):
                        depth += (ch == "(") - (ch == ")")
                        if depth == 0:
                            whole_paren = sent[j + 1:].strip(" .") == ""
                            break
                if whole_paren or re.match(r"^(Of these|Inherited|Each record says|A prior|Prior)", sent):
                    continue
                for m in re.finditer(r"\b(%s) leaves the list[^;)]*|\b(%s): not applicable[^.]*" % (REC_ID, REC_ID),
                                     sent):
                    left_out[p].append("%s (line %d: %s)" % (m.group(1) or m.group(2), ln, lib.norm(m.group(0))[:90]))
                sent2 = re.sub(r"\b(%s) leaves the list[^;)]*|\b(%s): not applicable[^.]*" % (REC_ID, REC_ID), "",
                               sent)
                sent2 = drop_parens(sent2)
                sm = PH_RX.search(sent2)
                cl = norm_class(sm.group(1)) if sm else hclass
                if re.match(r"^MATCH rows", sent2):
                    continue
                for x in ids_of(sent2):
                    if x not in per[cl]:
                        per[cl].append(x)
            nums = re.findall(r"\((\d+)(?: records)?\)|:\s*(\d+)\s*[:(]|^\s*(\d+)\b", head[hm.end():] + " " + body[:12])
            if nums:
                stated_counts[p].append("%s: %s (line %d)" % (hclass, "/".join(x for tpl in nums for x in tpl if x),
                                                               ln))
        n6[p] = per
    tot_c = tot_n = 0
    id_diffs = []
    for p in lib.PART_ORDER:
        per = n6[p]
        w("  %s (AUDIT lines %d to %d):" % (p, regions[p][0], regions[p][1]))
        for k in ("given", "contested", "considered, not given", "not considered", "not applicable"):
            if per.get(k):
                w("    %s (%d): %s" % (k, len(per[k]), ", ".join(per[k])))
        if left_out.get(p):
            w("    left out of the lists by their own words: %s" % "; ".join(left_out[p]))
        w("    counts stated in the bullets or cells: %s" % ("; ".join(stated_counts[p]) or "-"))
        tot_c += len(per.get("considered, not given", []))
        tot_n += len(per.get("not considered", []))
        mine = {r[1]: r[5] for r in rows if r[2] == p}
        res = {r[1]: r[4] for r in rows if r[2] == p}
        named = collections.defaultdict(set)
        for k, ids in per.items():
            for x in ids:
                named[x].add(k)
        for x in sorted(set(mine) | set(named)):
            got = named.get(x, set())
            if got != {mine.get(x)}:
                d = "%s %s (%s): 14.2's rule %s; the n.6 lists %s" % (p, x, res.get(x, "?"), mine.get(x, "-"),
                                                                      " and ".join(sorted(got)) or "not named")
                id_diffs.append(d)
                w("    ID difference: " + d)
    w("  n.6 entries in all: considered, not given %d; not considered %d" % (tot_c, tot_n))
    w("  ID differences between the n.6 lists and 14.2's rule: %d (%s)" % (
        len(id_diffs), ", ".join(d.split(" ")[1] for d in id_diffs)))
    # ------------------------------------------------------------ G. other places on the KNOWN DEFECT counts
    w("")
    w("G. OTHER PLACES ON THE KNOWN DEFECT COUNTS (section added after reading the drafting helper's C15 section)")
    tcr = lib.lines(lib.TCR)
    for i in range(198, 217):
        for m in re.finditer(r"considered and not given|not considered", tcr[i - 1]):
            w("  TCR line %d: ...%s..." % (i, lib.norm(tcr[i - 1][max(0, m.start() - 140):m.end() + 80])))
    afr = lib.lines(lib.AFR)
    for i in (1905, 2351, 2352, 2353):
        t = afr[i - 1]
        for m in re.finditer(r"KNOWN DEFECT", t):
            w("  AFR line %d: ...%s..." % (i, lib.norm(t[max(0, m.start() - 60):m.end() + 160])))
    oir = lib.lines(lib.OIR)
    for i in range(6572, 7924):
        t = oir[i - 1]
        for m in re.finditer(r"14\.2 counts|not a difference for the ISSUE records|considered and not given|"
                             r"\"not considered\"", t):
            w("  OIR line %d: ...%s..." % (i, lib.norm(t[max(0, m.start() - 120):m.end() + 160])))
    for i in range(1, len(als) + 1):
        t = als[i - 1]
        if re.match(r"^### 14\.7 ", t) or (12820 <= i <= 12840 and "KNOWN DEFECT" in t) or \
                (re.match(r"^\| 16 \|", t) and i > 13300):
            w("  AUDIT line %d: %s" % (i, lib.norm(t)[:300]))


if __name__ == "__main__":
    main()
