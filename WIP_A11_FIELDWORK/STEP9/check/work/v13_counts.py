#!/usr/bin/env python3
"""C13 Counts and the Topic Completion Register entry (step9-checker's own script, written before reading the
drafting helper's C13).

Sources (35a0516): the Topic Completion Register entry A11; the Audit Findings Register A11 header lines (the lines
between the section heading and "### A11 treatment decisions": Source, Entries, How this section is built) and, beyond
them, its "### A11 counts" table (as the drafting helper also read it); the Open Issues Register A11 "Source" and
"Discussion" lines; the Decision Register entries D-52 to D-56.
A. Every number in those lines (digits and number words), with its place and a short context; numbers that belong to
   identifiers, dates, times and section, step, round, revision, item and similar labels are left out by rule.
B. The counted values: from my own C1 to C12 raw files (raw/V01 ... raw/V12, each with the line it is read from), and,
   where no check of C1 to C12 counted the thing, counted here from the committed files (marked "v13").
C. The count table: each stated count found by a pattern in its line, against the counted value.
D. The numbers not in the count table, each with its category.
E. Stale wording: candidates ("pending", "provisional", "until step", "not yet", "none yet", "not started", "to be",
   "will", "proposed", "IN PROGRESS", "when", "next", "later", "before step", "await"), each with my reading; the
   endings of the status-like fields; the Decision Register's status sentences; the PUSH VERIFIED records.
Output: raw/V13_counts.txt.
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


WORDS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve",
         "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen", "twenty", "thirty",
         "forty", "fifty", "sixty", "seventy", "eighty", "ninety", "hundred"]
WVAL = {x: i for i, x in enumerate(WORDS[:20])}
WVAL.update({"twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80,
             "ninety": 90, "hundred": 100})
NUM_RE = re.compile(r"(?<![\w.\-/:`#])(\d{1,3}(?:,\d{3})+|\d+)(?![\w\-:/`]|\.\d)|\b((?:" + "|".join(WORDS) +
                    r")(?:-(?:" + "|".join(WORDS) + r"))?)\b", re.I)
LABEL_WORDS = ("section|sections|step|steps|round|rounds|revision|revisions|document|documents|item|items|line|lines|"
               "run|runs|appendix|rule|rules|option|options|phase|batch|batches|part|event|events|group|version|"
               "chapter|paragraph|paragraphs|row|rows|column|question|questions|point|points|condition|conditions|"
               "entry|decision|decisions|check|checks|commit|layer|annex|note|stage")
LABEL_BEFORE = re.compile(r"(?i)\b(?:" + LABEL_WORDS + r")\s+(?:\d+(?:\.\d+)*\s*(?:,\s*|\s+(?:to|and|or)\s+))*$")
DATE_RANGE_AFTER = re.compile(r"^\s+(?:to|and)\s+\d{1,2}-[A-Z][a-z]{2}-\d{4}")
PARTS = lib.PART_ORDER
PART_BATCHES = {"AU1": ["B01", "B02"], "AU2": ["B03", "B04", "B05"], "AU3": ["B06", "B07", "B08"],
                "AU4": ["B09", "B10", "B11", "B12"], "AU5": ["B13", "B14", "B15"],
                "AU6": ["B16", "B17", "B18", "B19"], "AU7": ["B20", "B21"]}
TOPICS = ["A01", "A02", "A03", "A04", "A05", "A06", "A07", "A08", "A09", "A10"]


def num(tok):
    t = tok.lower().replace(",", "")
    if t.isdigit():
        return int(t)
    if t in ("none", "no"):
        return 0
    if "-" in t:
        a, b = t.split("-")
        return WVAL[a] + WVAL[b]
    return WVAL[t]


# ------------------------------------------------------------------ sources
def segments():
    """List of (register, line, field, text)."""
    segs = []
    ls = lib.lines(lib.TCR)
    s, e = lib.section_bounds(ls, "## A11 — ")
    for i in range(s, e + 1):
        m = re.match(r"^\| ([^|]+?) \| (.*) \|$", ls[i - 1])
        if m and m.group(1) not in ("Field", "---"):
            segs.append(("TCR", i, m.group(1), m.group(2)))
    ls = lib.lines(lib.AFR)
    s, e = lib.section_bounds(ls, "## A11 — ")
    for i in range(s + 1, e + 1):
        t = ls[i - 1]
        if t.startswith("### "):
            break
        m = re.match(r"^\*\*([^*]+?):\*\* (.*)$", t)
        if m:
            segs.append(("AFR", i, m.group(1), m.group(2)))
    # beyond the header lines (as the drafting helper also read them): the "### A11 counts" table
    c0 = next(i for i in range(s, e + 1) if ls[i - 1].startswith("### A11 counts"))
    for i in range(c0 + 1, e + 1):
        m = re.match(r"^\| (ISSUE|UNKNOWN / NOT ESTABLISHED|\*\*Entries\*\*) \| (.*) \|$", ls[i - 1])
        if m:
            segs.append(("AFR", i, "A11 counts " + m.group(1).strip("*"), m.group(2)))
    ls = lib.lines(lib.OIR)
    s, e = lib.section_bounds(ls, "## A11 — ")
    for i in range(s + 1, e + 1):
        m = re.match(r"^\*\*(Source|Discussion):\*\* (.*)$", ls[i - 1])
        if m:
            segs.append(("OIR", i, m.group(1), m.group(2)))
    ls = lib.lines(lib.DR)
    s = next(i for i, t in enumerate(ls, 1) if t.startswith("## D-52 —"))
    cur = None
    for i in range(s, len(ls) + 1):
        t = ls[i - 1]
        h = re.match(r"^## (D-\d+) —", t)
        if h:
            cur = h.group(1)
            segs.append(("DR", i, cur + " heading", t[3:]))
            continue
        if t.startswith("**Related documents:**"):
            break
        m = re.match(r"^\| ([^|]+?) \| (.*) \|$", t)
        if m and m.group(1) not in ("Field", "---"):
            segs.append(("DR", i, cur + " " + m.group(1), m.group(2)))
    return segs


def numbers(text):
    res = []
    for m in NUM_RE.finditer(text):
        a, b = m.span()
        if m.group(1):
            if a > 0 and b < len(text) and text[a - 1] == "(" and text[b] == ")":
                continue
            if LABEL_BEFORE.search(text[max(0, a - 80):a]):
                continue
            if DATE_RANGE_AFTER.match(text[b:b + 30]):
                continue
        res.append((a, b, m.group(0)))
    return res


def ctx(text, a, b, before=48, after=72):
    return lib.norm(text[max(0, a - before):a]) + " [" + text[a:b] + "] " + lib.norm(text[b:b + after])


# ------------------------------------------------------------------ my raw files (C1 to C12)
RAWCACHE = {}


def raw_lines(name):
    if name not in RAWCACHE:
        with open(os.path.join(lib.RAW, name), encoding="utf-8") as fh:
            t = fh.read()
        RAWCACHE[name] = t.split("\n")
    return RAWCACHE[name]


def rawfind(name, rx):
    """(where, match) of the first line of my raw file matching rx."""
    for i, l in enumerate(raw_lines(name), 1):
        m = re.search(rx, l)
        if m:
            return "%s L%d" % (name.split("_")[0], i), m
    raise RuntimeError("not found in %s: %s" % (name, rx))


CNT = {}      # key -> (value, where)


def put(key, value, where):
    CNT[key] = (value, where)


def counted_from_raw():
    # C01
    for p in PARTS + ["Total"]:
        where, m = rawfind("V01_records.txt", r"^%s \| (\d+) \| (\d+) \| (\d+) \(.*?\) \| (\d+) \|" % p)
        if p == "Total":
            put("ISSUE", int(m.group(1)), "C01 " + where)
            put("UNKNOWN", int(m.group(2)), "C01 " + where)
            put("MATCH", int(m.group(3)), "C01 " + where)
            put("records", int(m.group(4)), "C01 " + where)
        else:
            put("pi:" + p, int(m.group(1)), "C01 " + where)
            put("pu:" + p, int(m.group(2)), "C01 " + where)
    where, m = rawfind("V01_records.txt", r"^ISSUE\+UNKNOWN blocks: (\d+); register rows: (\d+)")
    put("afr_rows", int(m.group(2)), "C01 " + where)
    put("iu_blocks", int(m.group(1)), "C01 " + where)
    where, m = rawfind("V01_records.txt", r"^status cells: \{'AGREED': (\d+), 'UNKNOWN / NOT ESTABLISHED \(no treatment\)'"
                                          r": (\d+)\}")
    put("agreed", int(m.group(1)), "C01 " + where)
    put("pending", CNT["ISSUE"][0] - int(m.group(1)), "C01 " + where + " (ISSUE rows not AGREED)")
    put("unk_status", int(m.group(2)), "C01 " + where)
    where, m = rawfind("V01_records.txt", r"^  UNKNOWN IDs stated \[.*?\]; counted \[(.*?)\]")
    put("unknown_ids", sorted(re.findall(r"[A-Z]{2}-\d{2}", m.group(1))), "C01 " + where)
    where, m = rawfind("V01_records.txt", r"^references in a cell whose field the block does not have .*: (\d+)$")
    i0 = int(where.split(" L")[1])
    ids = []
    for l in raw_lines("V01_records.txt")[i0:i0 + int(m.group(1))]:
        mm = re.match(r"^  ([A-Z]{2}-\d{2}) AFR L\d+ col 'Evidence and reasoning'", l)
        if mm:
            ids.append(mm.group(1))
    put("noevid", len(ids), "C01 " + where)
    put("noevid_ids", sorted(ids), "C01 " + where)
    # C02
    where, m = rawfind("V02_treatments.txt", r"^groups: (\d+); per part: \{(.*?)\}; per batch: \{(.*?)\}")
    put("groups", int(m.group(1)), "C02 " + where)
    for p, n in re.findall(r"'(AU\d)': (\d+)", m.group(2)):
        put("pg:" + p, int(n), "C02 " + where)
    for b, n in re.findall(r"'(B\d\d)': (\d+)", m.group(3)):
        put("bg:" + b, int(n), "C02 " + where)
    bf = collections.Counter()
    first = None
    for i, l in enumerate(raw_lines("V02_treatments.txt"), 1):
        mm = re.match(r"^(B\d\d)-TG\d+ \| (AU\d) \| (B\d\d) \| ([^|]+) \| T\d", l)
        if mm:
            first = first or i
            bf[mm.group(3)] += len(re.findall(r"[A-Z]{2}-\d{2}", mm.group(4)))
    for b, n in bf.items():
        put("bf:" + b, n, "C02 V02 group table (from L%d)" % first)
    # C03
    where, m = rawfind("V03_severity.txt", r"^Totals: blocks (\d+); given (\d+); contested (\d+); considered, not given "
                                           r"(\d+); not considered (\d+); not stated (\d+);")
    for k, g in (("kd_blocks", 1), ("kd_given", 2), ("kd_contested", 3), ("kd_considered", 4), ("kd_notconsidered", 5),
                 ("kd_notstated", 6)):
        put(k, int(m.group(g)), "C03 " + where)
    put("kd_occ", sum(int(m.group(g)) for g in (2, 3, 4, 5, 6)), "C03 " + where + " (given + contested + considered "
                                                                     "+ not considered + not stated)")
    cids = []
    for p in PARTS:
        _w, mm = rawfind("V03_severity.txt", r"^%s \(14\.2 line \d+\): .*? contested \[(.*?)\]/" % p)
        cids += re.findall(r"[A-Z]{2}-\d{2}", mm.group(1))
    put("contested_ids", sorted(cids), "C03 V03 per-part lines")
    # C04
    where, m = rawfind("V04_questions.txt", r"^questions per part: (.*); total (\d+)$")
    put("draft_q", int(m.group(2)), "C04 " + where)
    where, m = rawfind("V04_questions.txt", r"^register entries A11-01 to A11-61 read: (\d+); by kind: (.*)$")
    put("q_entries", int(m.group(1)), "C04 " + where)
    for k, n in re.findall(r"(\w+) (\d+)", m.group(2)):
        put("qkind:" + k, int(n), "C04 " + where)
    # C05
    where, m = rawfind("V05_unknown.txt", r"items A11-U-01 to A11-U-18: (\d+)")
    put("u_items", int(m.group(1)), "C05 " + where)
    # C06
    where, m = rawfind("V06_study_refined.txt", r"^keys: (\d+) rows; A-001 to A-197 each once: YES")
    put("points", int(m.group(1)), "C06 " + where)
    # C07
    where, m = rawfind("V07_inherited.txt", r"^C\. items: (\d+) ; forms: L1 (\d+), L2 (\d+), M1 (\d+), M2 (\d+) ;")
    for k, g in (("inh", 1), ("L1", 2), ("L2", 3), ("M1", 4), ("M2", 5)):
        put(k, int(m.group(g)), "C07 " + where)
    put("inh_LL", int(m.group(2)) + int(m.group(3)), "C07 " + where + " (L1 + L2)")
    where, m = rawfind("V07_inherited.txt", r"^B\. rows: (\d+) ; by treatment: reference only (\d+), stays as recorded (\d+)")
    put("oir_inh", int(m.group(1)), "C07 " + where)
    put("oir_ref", int(m.group(2)), "C07 " + where)
    put("oir_stays", int(m.group(3)), "C07 " + where)
    put("oir_ref_other", int(m.group(2)) - 1, "C07 " + where + " (reference only, less the false match A09-10)")
    put("oir_false", 1, "C07 " + where + " (A09-10, the false match)")
    where, m = rawfind("V07_inherited.txt", r"^C\. M1 'not in AFR' and no AFR row: (\d+)")
    put("M1_match", int(m.group(1)), "C07 " + where)
    where, m = rawfind("V07_inherited.txt", r"^C\. M1 AFR line = row line at both: (\d+)")
    put("M1_iu", int(m.group(1)), "C07 " + where)
    per = collections.Counter()
    l2ids = []
    for l in raw_lines("V07_inherited.txt"):
        mm = re.match(r"^  B-\d{3} \(2\.4 line \d+\) (L1|L2|M1|M2) \S+ AU\d \[(A\d\d);[^\]]*\] ([^:]+):", l)
        if mm:
            per[(mm.group(1), mm.group(2))] += 1
            if mm.group(1) == "L2":
                l2ids.append(mm.group(3).strip())
    for f in ("L1", "M1"):
        for t in TOPICS:
            put("%s:%s" % (f.lower(), t), per[(f, t)], "C07 V07 section C item lines (form %s, topic %s)" % (f, t))
    put("l2_lf13_lf17", sum(1 for x in l2ids if x in ("LF-13", "LF-17")), "C07 V07 section C L2 item lines")
    put("l2_ids", sorted(l2ids), "C07 V07 section C L2 item lines")
    # C09
    where, m = rawfind("V09_records_obs.txt", r"^A\. items: (\d+) \((.*)\)$")
    items = [x.strip() for x in m.group(2).split(",")]
    put("b22_items", int(m.group(1)), "C09 " + where)
    put("b22_A", sum(1 for x in items if re.fullmatch(r"A\d", x)), "C09 " + where + " (A1 to A7)")
    put("b22_B", sum(1 for x in items if re.fullmatch(r"B[1-7]", x)), "C09 " + where + " (B1 to B7)")
    put("b22_group", sum(1 for x in items if x == "B8 to B20"), "C09 " + where + " (B8 to B20, one item)")
    put("b22_C", sum(1 for x in items if re.fullmatch(r"C\d", x)), "C09 " + where + " (C1 to C4)")
    # C10
    where, m = rawfind("V10_deviations.txt", r"events 1 to 3 \(noted, not numbered\) \| no C-number")
    put("noted_events", 3, "C10 " + where + " (events 1 to 3)")
    # C11
    where, m = rawfind("V11_phase2.txt", r"^  occurrences: (\d+)$")
    put("fsc", int(m.group(1)), "C11 " + where)
    n = 0
    first = None
    for i, l in enumerate(raw_lines("V11_phase2.txt"), 1):
        if re.match(r"^  B00 A11-0\d L\d+ quoted consideration", l):
            n += 1
            first = first or i
    put("b00_fsc", n, "C11 V11 L%d to L%d (A11-01 to A11-05, each with its quoted consideration)" % (first, first + n - 1))
    # C12
    where, m = rawfind("V12_references.txt", r"definitions found in the evidence files: (\d+) \((.*)\)")
    d = dict((k, int(v)) for k, v in re.findall(r"([A-Z0-9-]+) (\d+)", m.group(2)))
    s_tot = sum(v for k, v in d.items() if re.fullmatch(r"P\d-S", k))
    m_tot = sum(v for k, v in d.items() if re.fullmatch(r"P\d-M", k))
    put("study_S", s_tot, "C12 " + where + " (P1-S to P7-S)")
    put("study_M", m_tot, "C12 " + where + " (P1-M to P7-M)")
    put("study_SM", s_tot + m_tot, "C12 " + where + " (P1-S to P7-S + P1-M to P7-M)")
    put("study_parts", len(set(k[:2] for k in d if re.fullmatch(r"P\d-S", k))), "C12 " + where + " (P1 to P7)")
    where, m = rawfind("V12_references.txt", r"^A\. THE A11 FOLDER AT 35a0516: (\d+) files")
    put("ev_files", int(m.group(1)) - 3, "C12 " + where + " (less the AUDIT, the STUDY and the intent-sources file)")
    where, m = rawfind("V12_references.txt", r"rows in the intent-sources file: IS (\d+) .*?, IC (\d+) .*?, RS (\d+)")
    put("IS", int(m.group(1)), "C12 " + where)
    put("IC", int(m.group(2)), "C12 " + where)
    put("RS", int(m.group(3)), "C12 " + where)


# ------------------------------------------------------------------ counted here (v13)
def counted_here():
    als = lib.lines(lib.AUDIT)
    _secs, subs, blocks, _mrows = lib.audit_structure(als)
    # section 2 coverage keys
    s2 = next(i for i, t in enumerate(als, 1) if t.startswith("## 2. "))
    s3 = next(i for i, t in enumerate(als, 1) if t.startswith("## 3. "))
    keys = []
    for i in range(s2, s3):
        t = als[i - 1]
        if t.startswith("| "):
            c = lib.split_row(t)
            if re.fullmatch(r"(?:[A-EGH]-(?:U-)?[a-z]?\d{1,3}|FH-\d{2})", c[0]):
                keys.append(c[0])
    cls = collections.Counter("F" if k.startswith("FH") else k[0] for k in keys)
    put("keys", len(keys), "v13 AUDIT section 2 table rows by key (lines %d-%d): %s; distinct %d" % (
        s2, s3 - 1, ", ".join("%s %d" % (c, cls[c]) for c in sorted(cls)), len(set(keys))))
    put("keys_E", cls["E"], "v13 AUDIT section 2.6 rows (E keys)")
    put("keys_F", cls["F"], "v13 AUDIT section 2.7 rows (FH-01 to FH-38)")
    put("alloc", cls["A"] + cls["B"] + cls["D"] + cls["C"] - CNT["oir_ref"][0],
        "v13 AUDIT section 2 keys A %d + B %d + D %d + C %d, less the %d reference-only entries (C07)" % (
            cls["A"], cls["B"], cls["D"], cls["C"], CNT["oir_ref"][0]))
    # 15.4 rows
    i154 = next(i for i, t in enumerate(als, 1) if t.startswith("### 15.4"))
    i155 = next(i for i, t in enumerate(als, 1) if t.startswith("### 15.5"))
    rows154 = [lib.split_row(als[i - 1])[0] for i in range(i154, i155) if re.match(r"^\| \d+ \|", als[i - 1])]
    put("rows154", len(rows154), "v13 AUDIT 15.4 table rows %s to %s (lines %d-%d); C09 mapped rows 1 to 18" % (
        rows154[0], rows154[-1], i154, i155 - 1))
    put("rows154_res", sum(1 for r in rows154 if int(r) <= 4), "v13 AUDIT 15.4 rows 1 to 4 (the Revision 1 "
                                                                   "resolutions); OIR A11-77 to A11-80")
    # blocks without an evidence field; Depends on naming the three items
    item_rx = r"P7-S(?:129|130|132)\b"
    dep_blk, dep_none = [], []
    for b in blocks:
        txt = lib.strip_draft(b.field("Depends on")[1] or "").strip() if b.part else ""
        if re.search(item_rx, txt):
            (dep_none if re.match(r"^none\b", txt) else dep_blk).append(b.id)
    dep_rows = []
    for rid, ln, cells, sb in _mrows:
        hit = [k for k, c in enumerate(cells) if re.search(item_rx, c)]
        if hit:
            dep_rows.append("%s (row L%d, cell %s)" % (rid, ln, "/".join(str(k + 1) for k in hit)))
    dep = sorted(dep_blk + [x.split(" ")[0] for x in dep_rows])
    put("dep_records", len(dep), "v13 AUDIT section 12's rule: record blocks whose 'Depends on' field names P7-S129, "
                                 "P7-S130 or P7-S132 and does not begin 'none' (%d) + MATCH rows naming one (%d: %s); "
                                 "fields that name an item but begin 'none' (not counted): %s" % (
                                     len(dep_blk), len(dep_rows), ", ".join(dep_rows), ", ".join(sorted(dep_none))))
    put("dep_ids", dep, "v13")
    # intent sources at each commit that holds the file
    iscount = {}
    for c in ("b7a0377", "84749ee", "e00a1e4", "35a0516"):
        t = lib.show(lib.INTENT, commit=c)
        iscount[c] = len(set(re.findall(r"^\| (IS-\d{3}) \|", t, re.M)))
    put("IS_added", iscount["84749ee"] - iscount["b7a0377"], "v13 IS rows at b7a0377 %d, 84749ee %d, e00a1e4 %d, "
                                                             "35a0516 %d" % tuple(iscount[c] for c in (
                                                                 "b7a0377", "84749ee", "e00a1e4", "35a0516")))
    # registers
    afr = lib.lines(lib.AFR)
    rows, _s, _e = lib.afr_a11_rows(afr)
    agreed = collections.Counter()
    for _ln, cells in rows:
        if cells[-1].startswith("AGREED") or "AGREED" == cells[-1].split(" ")[0]:
            agreed[lib.PREFIX_PART[cells[0][:2]]] += 1
    for p in PARTS:
        put("pa:" + p, agreed[p], "v13 AFR A11 findings rows with status AGREED, part %s" % p)
    i1947 = next(i for i, t in enumerate(afr, 1) if "by their titles in the briefing:" in t)
    seg = afr[i1947 - 1].split("by their titles in the briefing:", 1)[1]
    titles = sorted(set(int(x) for x in re.findall(r'"(\d+)\. [A-Z]', seg)))
    put("safeguards", len(titles), "v13 AFR L%d: the titles quoted after 'by their titles in the briefing:' (numbers "
                                   "%d to %d)" % (i1947, titles[0], titles[-1]))
    oir = lib.lines(lib.OIR)
    ent, summ, _b = lib.oir_a11_entries(oir)
    put("oir_entries", len(ent), "v13 OIR A11 entries at 35a0516 (headings '### A11-nn'); summary rows %d" % len(summ))
    ent4, summ4, _b4 = lib.oir_a11_entries(lib.lines(lib.OIR, commit="4ead07a"))
    put("oir_entries_4ead07a", len(ent4), "v13 OIR A11 entries at 4ead07a (the commit before 35a0516)")
    kinds = {}
    batch = {}
    for k, (_ln, cells) in summ.items():
        a = cells[1]
        kind = ("routing" if "routing question" in a else "intent" if "intent question" in a else
                "confirmation" if "confirmation question" in a else "reading" if "contested KNOWN DEFECT reading" in a
                else "recall" if "recall question" in a else "records" if a.startswith("Records observation") else
                "row154" if a.startswith("AUDIT 15.4 row") else "deviations" if "process deviations" in a else
                "control" if "stronger control" in a else "other")
        kinds[k] = kind
        mb = re.search(r"batch (B\d\d)", cells[2])
        batch[k] = mb.group(1) if mb else "-"
    CNT["_kinds"] = (kinds, "")
    CNT["_batch"] = (batch, "")
    CNT["_summ"] = (summ, "")
    unk = set(CNT["unknown_ids"][0])
    rec_unk = sorted(set(x for k, (_ln, cells) in summ.items() if kinds[k] == "recall"
                         for x in re.findall(r"[A-Z]{2}-\d{2}", cells[1]) if x in unk))
    q_unk = sorted(set(x for k, (_ln, cells) in summ.items() if kinds[k] in ("intent", "recall", "confirmation")
                       for x in re.findall(r"[A-Z]{2}-\d{2}", cells[1]) if x in unk))
    put("recall_unknown", len(rec_unk), "v13 UNKNOWN records named in OIR entries filed as recall questions: %s" %
        ", ".join(rec_unk))
    put("q_unknown_ids", q_unk, "v13 UNKNOWN records named in OIR question entries (intent, confirmation or recall)")
    put("q_unknown", len(q_unk), "v13 UNKNOWN records named in OIR question entries (intent, confirmation or recall): "
                                 "%s" % ", ".join("%s (%s)" % (x, ", ".join("%s %s" % (k, kinds[k]) for k, (_l, c) in
                                                                          sorted(summ.items()) if x in c[1] and kinds[k]
                                                                          in ("intent", "recall", "confirmation")))
                                                  for x in q_unk))
    b00 = collections.Counter()
    for k in ("A11-01", "A11-02", "A11-03", "A11-04", "A11-05"):
        for x in set(re.findall(r"[A-Z]{2}-\d{2}", summ[k][1][1])):
            b00[x] += 1
    put("b00_records", len(b00), "v13 record IDs in the AUDIT IDs cells of A11-01 to A11-05 (summary rows); IDs in "
                                 "more than one of the five: %s; equal to the section 12 set: %s" % (
                                     ", ".join(sorted(x for x in b00 if b00[x] > 1)) or "none",
                                     "yes" if sorted(b00) == dep else "no"))
    put("b00_record_ids", sorted(b00), "v13")
    t84 = ent["A11-84"]["title"]
    put("c38_39", len(set(re.findall(r"\bC-\d+\b", t84))), "v13 C-numbers in the heading of entry A11-84: %s" %
        ", ".join(sorted(set(re.findall(r"\bC-\d+\b", t84)))))
    # commits and the register folder
    log = lib.git("log", "--format=%h %s", "7b83e37..35a0516").decode("utf-8").split("\n")
    s8 = [x for x in log if "issue discussion" in x]
    put("s8_commits", len(s8), "v13 git log 7b83e37..35a0516, subjects with 'issue discussion': %s" % ", ".join(
        x.split(" ")[0] for x in reversed(s8)))
    regs = [x for x in lib.git("ls-tree", "--name-only", lib.COMMIT, lib.REG).decode("utf-8").split("\n") if x]
    put("registers", len(regs), "v13 files in %s at 35a0516" % lib.REG)
    tcr = lib.lines(lib.TCR)
    scope = next(t for t in tcr if t.startswith("| Scope | ") and "smart_tgt_manager" in t)
    paths = sorted(set(re.findall(r"`(orders/[a-z_]+\.py)`", scope.split("; the index assigns")[0])))
    put("a11_paths", len(paths), "v13 TCR Scope: the `orders/` files named before 'the index assigns' (%s)" %
        ", ".join(p.split("/")[1] for p in paths))
    dr = lib.lines(lib.DR)
    d56 = next(t for t in dr if t.startswith("| Exact decision | (1) P-1:"))
    put("p_choices", len(set(re.findall(r"\bP-(\d)\b", d56))), "v13 D-56 Exact decision: P-1 to P-%s named" %
        max(re.findall(r"\bP-(\d)\b", d56)))
    d52 = next(t for t in dr if t.startswith("| Exact decision | (D1)"))
    put("d_choices", len(set(re.findall(r"\((D\d)\)", d52))), "v13 D-52 Exact decision: (D1) to (D%s)" %
        max(re.findall(r"\(D(\d)\)", d52)))
    put("checks", 15, "the range C1 to C15 named in the same sentence")
    put("C_ranges_note", 0, "")


# ------------------------------------------------------------------ the count table
G = None  # filled in main


def counted(key, groups_text):
    """(value, where) for a key; value may be a list for ID-list keys."""
    if key.startswith("nc:"):
        return None, key[3:]
    if key.startswith("oirn:"):
        a, b = key[5:].split(":")
        ids = [k for k in CNT["_summ"][0] if a <= k <= b]
        return len(ids), "v13 OIR summary rows %s to %s" % (a, b)
    if key.startswith("pk:") or key.startswith("bk:"):
        kind, scope, kinds_wanted = key[:2], key.split(":")[1], key.split(":")[2].split("+")
        batches = PART_BATCHES[scope] if kind == "pk" else [scope]
        ids = sorted(k for k, v in CNT["_kinds"][0].items() if v in kinds_wanted and CNT["_batch"][0][k] in batches)
        return len(ids), "v13 OIR summary rows, batch %s, kind %s: %s" % ("/".join(batches), "+".join(kinds_wanted),
                                                                           ", ".join(ids) if ids else "none")
    if key.startswith("named:"):
        g = int(key[6:])
        ids = re.findall(r"\b[A-Z]{1,2}-\d+\b", groups_text[g])
        return len(ids), "the IDs named in the same sentence (%s)" % ", ".join(ids)
    if key.startswith("idlist:"):
        g, k = key[7:].split(":", 1)
        stated = sorted(re.findall(r"[A-Z]{2}-\d{2}", groups_text[int(g)]))
        return CNT[k][0], CNT[k][1]
    if key.startswith("sum:"):
        parts = key[4:].split("+")
        return sum(CNT[p][0] for p in parts), " + ".join("%s (%s)" % (CNT[p][0], CNT[p][1]) for p in parts)
    return CNT[key]


CLAIMS = []


def C(cid, reg, line, rx, groups, flags=0):
    CLAIMS.append((cid, reg, line, rx, groups, flags))


def define_claims():
    # ---- TCR entry A11
    C("T01", "TCR", 204, r"its own side of (109) inherited items: the (100) items of the A11 owner rows",
      [("inherited items (L1 + L2)", "inh_LL"), ("owner-row items (L1)", "L1")])
    C("T02", "TCR", 204, r"A01 (\d+), A02 (\d+), A03 (\d+), A04 (\d+), A05 (\d+), A06 (\d+), A07 (none|\d+), A08 (\d+), "
                         r"A09 (\d+), A10 (\d+)\),? and (nine) items that A10 disposed of as pointers",
      [("L1 items of %s" % t, "l1:" + t) for t in TOPICS] + [("A10 pointer items (L2)", "L2")])
    C("T03", "TCR", 204, r"its own side of the (54) AUDIT records of A01 to A10 whose Owner text names A11",
      [("earlier records naming A11 (M1)", "M1")])
    C("T04", "TCR", 204, r"lists with pointers the (six) Audit Findings Register rows that name A11 in another field",
      [("AFR rows naming A11 elsewhere (M2)", "M2")])
    C("T05", "TCR", 204, r"about (3,000) lines", [("lines in A10's files", "nc:not counted (legacy code, not opened)")])
    C("T06", "TCR", 206, r"the (194) ISSUE findings in the themed batches B01 to B21", [("ISSUE findings", "ISSUE")])
    C("T07", "TCR", 206, r"Batch B00 \(the (five) sub-questions of the STUDY's (three) items OPEN FOR RAMA\)",
      [("B00 sub-questions", "bk:B00:routing"), ("STUDY items OPEN FOR RAMA", "nc:three IDs P7-S129, P7-S130, "
                                                                              "P7-S132 (C04, C08)")])
    C("T08", "TCR", 206, r"all (five) OPEN", [("B00 answers OPEN", "bk:B00:routing")])
    C("T09", "TCR", 206, r"Audit Findings Register, A11 section, (208) entries, every ISSUE entry pending",
      [("AFR A11 entries", "afr_rows")])
    for p, rx, extra in (
            ("AU1", r"the (eight) intent questions of part AU1", []),
            ("AU2", r"the (six) intent questions of part AU2 and its (two) contested KNOWN DEFECT readings",
             [("AU2 contested readings", "pk:AU2:reading")]),
            ("AU3", r"the (nine) questions of part AU3", []),
            ("AU4", r"the (five) questions of part AU4", []),
            ("AU5", r"the (seven) questions of part AU5", []),
            ("AU6", r"the (four) intent questions of part AU6 and its (three) recall questions",
             [("AU6 recall questions", "pk:AU6:recall")]),
            ("AU7", r"the (eight) intent questions of part AU7", [])):
        qk = "pk:%s:intent+confirmation" % p if p == "AU3" else "pk:%s:intent" % p
        C("T10-" + p, "TCR", 206, rx + r".{0,420}?the (\d+) %s ISSUE findings given T1 in (\w+) treatment groups" % p,
          [("%s questions" % p, qk)] + extra + [("%s ISSUE findings" % p, "pi:" + p), ("%s groups" % p, "pg:" + p)])
    C("T11", "TCR", 206, r"the (twelve) safeguards of its B05 briefing", [("B05 safeguards", "safeguards")])
    C("T12", "TCR", 206, r"the (four) Revision 1 resolutions of AUDIT 15.4", [("15.4 rows 1 to 4", "rows154_res")])
    C("T13", "TCR", 206, r"answered or left OPEN, in (nine) register commits", [("step-8 register commits",
                                                                                 "s8_commits")])
    C("T14", "TCR", 206, r"the naming of (three) unnumbered events", [("noted, unnumbered events", "noted_events")])
    C("T15", "TCR", 206, r"(fifteen) checks, C1 to C15", [("checks", "checks")])
    C("T16", "TCR", 206, r"The STUDY, with (nine) evidence files", [("STUDY evidence files", "ev_files")])
    C("T17", "TCR", 207, r"with (nine) evidence files in its `evidence/` subfolder", [("STUDY evidence files",
                                                                                       "ev_files")])
    C("T18", "TCR", 207, r"done in (seven) parts, P1 to P7", [("STUDY parts", "study_parts")])
    C("T19", "TCR", 207, r"(16) helper runs in (10) rounds, (1,110) statements \((920) carried as written, (164) in "
                         r"corrected form, (26) added at check\)",
      [("STUDY helper runs", "nc:process fact, not counted"), ("STUDY rounds", "nc:process fact, not counted"),
       ("STUDY statements", "study_SM"),
       ("carried as written", "nc:not counted in C1 to C12 as such; 920 + 164 = 1,084 = the Pn-Snnn definitions "
                              "counted in C12 (%d)" % CNT["study_S"][0]),
       ("carried in corrected form", "nc:not counted in C1 to C12 (the corrected-form marker was not counted); "
                                     "STUDY section 20, L1020, gives 164"),
       ("added at check", "study_M")])
    C("T20", "TCR", 207, r"passed the STUDY and its (nine) evidence files", [("STUDY evidence files", "ev_files")])
    C("T21", "TCR", 207, r"(three) statements remain OPEN FOR RAMA \(P7-S129, P7-S130 and P7-S132",
      [("statements OPEN FOR RAMA", "namedall")])
    C("T22", "TCR", 207, r"their (five) sub-questions were raised", [("B00 sub-questions", "bk:B00:routing")])
    C("T23", "TCR", 207, r"so all (three) stay OPEN FOR RAMA", [("statements OPEN FOR RAMA", "nc:the three IDs named "
                                                                                             "in the field")])
    C("T24", "TCR", 208, r"(409) allocated items in (seven) parts", [("allocated items", "alloc"),
                                                                    ("AUDIT parts", "nc:AU1 to AU7, seven")])
    C("T25", "TCR", 208, r"Results: (333) records \(ISSUE (194), UNKNOWN / NOT ESTABLISHED (14), MATCH (125)\)",
      [("records", "records"), ("ISSUE", "ISSUE"), ("UNKNOWN / NOT ESTABLISHED", "UNKNOWN"), ("MATCH", "MATCH")])
    C("T26", "TCR", 208, r"KNOWN DEFECT given (0), contested (5) \(([^)]*)\), considered and not given (119)",
      [("KNOWN DEFECT given", "kd_given"), ("contested", "kd_contested"), ("contested IDs", "idlist:2:contested_ids"),
       ("considered and not given", "kd_considered")])
    C("T27", "TCR", 208, r"every one of the (694) coverage keys has one row", [("coverage keys", "keys")])
    C("T28", "TCR", 208, r"the (18) conflicts and open points of the AUDIT's section 15.4", [("15.4 rows", "rows154")])
    C("T29", "TCR", 208, r"the (two) count_r10 figures", [("count_r10 figures", "nc:not counted")])
    C("T30", "TCR", 208, r"(83) intent-source rows added", [("IS rows added at Revision 1", "IS_added")])
    C("T31", "TCR", 208, r"intent sources IS-001 to IS-(587), of which IS-505 to IS-587 were added at Revision 1, "
                         r"conflicts between sources IC-001 to IC-(032), records of Rama's intent RS-01 to RS-(15)",
      [("IS rows (range end)", "IS"), ("IC rows (range end)", "IC"), ("RS rows (range end)", "RS")])
    C("T32", "TCR", 210, r"the (five) sub-questions of the STUDY's (three) items OPEN FOR RAMA \(P7-S129, P7-S130 and "
                         r"P7-S132", [("B00 sub-questions", "bk:B00:routing"), ("STUDY items OPEN FOR RAMA",
                                                                                "namedall")])
    C("T32b", "TCR", 210, r"and the (twelve) safeguards of its B05 briefing", [("B05 safeguards", "safeguards")])
    C("T32c", "TCR", 208, r"consolidated resolution of the (seven) checks", [("part checks", "nc:one check per part, "
                                                                                            "AU1 to AU7")])
    C("T32d", "DR", 759, r"(Seven) parts keep each part near the size", [("AUDIT parts", "nc:AU1 to AU7, seven")])
    C("T33", "TCR", 210, r"ChatGPT's (five) future-system suggestions accepted by him", [("B00 considerations",
                                                                                         "b00_fsc")])
    BATCH = [
        ("B01", r"(\d+) findings in (\w+) treatment groups and (\w+) intent questions\)", ["intent"]),
        ("B02", r"(\d+) findings in (\w+) treatment groups and (\w+) intent questions\)", ["intent"]),
        ("B03", r"(\d+) findings in (\w+) treatment groups, (\w+) intent questions and (\w+) contested KNOWN DEFECT "
                r"readings\)", ["intent", "reading"]),
        ("B04", r"(\d+) findings in (\w+) treatment groups and (\w+) intent questions\)", ["intent"]),
        ("B05", r"(\d+) findings in (\w+) treatment groups and (\w+) intent questions\)", ["intent"]),
        ("B06", r"(\d+) findings in (\w+) treatment groups and (\w+) questions, (\w+) of them confirmation questions",
         ["intent+confirmation", "confirmation"]),
        ("B07", r"(\d+) findings in (\w+) treatment groups, (no) question\)", ["intent+confirmation+recall+reading"]),
        ("B08", r"(\d+) findings in (\w+) treatment groups and (\w+) questions, Q3a, a confirmation question, and Q3b\)",
         ["intent+confirmation"]),
        ("B09", r"(\d+) findings in (\w+) treatment groups and (\w+) questions,", ["intent"]),
        ("B10", r"(\d+) findings in (\w+) treatment groups and (\w+) question,", ["intent"]),
        ("B11", r"(\d+) findings in (\w+) treatment groups and the contested KNOWN DEFECT reading R-3", []),
        ("B12", r"(\d+) findings in (\w+) treatment groups\)", []),
        ("B13", r"(\d+) findings in (\w+) treatment groups and (\w+) questions,", ["intent"]),
        ("B14", r"(\d+) findings in (\w+) treatment groups and (\w+) question,", ["intent"]),
        ("B15", r"(\d+) findings in (\w+) treatment groups, (\w+) questions,", ["intent"]),
        ("B16", r"(\d+) findings in (\w+) treatment groups, (\w+) intent questions, [^;]*?and (\w+) recall questions "
                r"on SH-29", ["intent", "recall"]),
        ("B17", r"(\d+) findings in (\w+) treatment groups\)", []),
        ("B18", r"(\d+) findings in (\w+) treatment groups\)", []),
        ("B19", r"(\d+) findings in (\w+) treatment groups and (\w+) intent question,", ["intent"]),
        ("B20", r"(\d+) findings in (\w+) treatment groups, (\w+) intent questions, AU7-Q1 to AU7-Q5, and, beside "
                r"AU7-Q4, part AU1's recall question", ["intent"]),
        ("B21", r"(\d+) findings in (\w+) treatment groups and (\w+) intent questions,", ["intent"])]
    for b, tail, qk in BATCH:
        C("T34-" + b, "TCR", 210, r"batch %s \([^;]*; " % b + tail,
          [("%s findings" % b, "bf:" + b), ("%s groups" % b, "bg:" + b)] +
          [("%s %s" % (b, k), "bk:%s:%s" % (b, k)) for k in qk])
    for p, (a, z) in zip(PARTS, (("06", "13"), ("14", "21"), ("22", "30"), ("31", "36"), ("37", "45"), ("46", "52"),
                                 ("53", "61"))):
        C("T35-" + p, "TCR", 210, r"A11-%s to A11-%s; Audit Findings Register, A11 section, (\d+) entries AGREED" % (a, z),
          [("%s AFR entries AGREED" % p, "pa:" + p)])
    for p in ("AU1", "AU2", "AU3", "AU4", "AU5", "AU6", "AU7"):
        pass
    C("T36", "TCR", 210, r"Rama answered the (eight) intent questions OPEN and chose T1 for the (nine) groups",
      [("AU1 questions", "pk:AU1:intent"), ("AU1 groups", "pg:AU1")])
    C("T37", "TCR", 210, r"Rama answered the (six) intent questions and the (two) readings OPEN and chose T1 for the "
                         r"(thirteen) groups", [("AU2 questions", "pk:AU2:intent"), ("AU2 readings", "pk:AU2:reading"),
                                                ("AU2 groups", "pg:AU2")])
    C("T38", "TCR", 210, r"Rama answered the (nine) questions OPEN and chose T1 for the (thirteen) groups",
      [("AU3 questions", "pk:AU3:intent+confirmation"), ("AU3 groups", "pg:AU3")])
    C("T39", "TCR", 210, r"Rama answered the (five) questions and the reading OPEN and chose T1 for the (thirteen) "
                         r"groups", [("AU4 questions", "pk:AU4:intent"), ("AU4 groups", "pg:AU4")])
    C("T40", "TCR", 210, r"Rama answered the (seven) questions and the (two) readings OPEN and chose T1 for the "
                         r"(twelve) groups", [("AU5 questions", "pk:AU5:intent"), ("AU5 readings", "pk:AU5:reading"),
                                              ("AU5 groups", "pg:AU5")])
    C("T41", "TCR", 210, r"Rama answered the (seven) questions OPEN and chose T1 for the (twelve) groups",
      [("AU6 questions (intent + recall)", "pk:AU6:intent+recall"), ("AU6 groups", "pg:AU6")])
    C("T42", "TCR", 210, r"Rama answered the (nine) questions OPEN and chose T1 for the (eight) groups",
      [("AU7 questions (intent + AU1's recall)", "pk:AU7:intent+recall"), ("AU7 groups", "pg:AU7")])
    C("T43", "TCR", 210, r"the (seven) records observations of D-55 \(2\), (seven) further records observations, the "
                         r"AUDIT's other part-level records observations as (one) group",
      [("B22 A items", "b22_A"), ("B22 B1 to B7", "b22_B"), ("B22 B8 to B20 group", "b22_group")])
    C("T44", "TCR", 211, r"A11-01 to A11-05 \(step 8, batch B00: the (five) sub-questions of the STUDY's (three) items",
      [("A11-01 to A11-05", "oirn:A11-01:A11-05"), ("STUDY items", "nc:the three IDs P7-S129, P7-S130, P7-S132")])
    C("T45", "TCR", 211, r"A11-06 to A11-13 \([^)]*?: the (eight) intent questions of part AU1",
      [("A11-06 to A11-13", "oirn:A11-06:A11-13")])
    C("T46", "TCR", 211, r"A11-14 to A11-21 \(.{0,80}?: the (six) intent questions of part AU2 and the (two) contested",
      [("A11-14 to A11-21 intent", "pk:AU2:intent"), ("A11-14 to A11-21 readings", "pk:AU2:reading")])
    C("T47", "TCR", 211, r"A11-22 to A11-30 \(.{0,80}?: the (nine) questions of part AU3, (five) of them confirmation "
                         r"questions", [("A11-22 to A11-30", "oirn:A11-22:A11-30"),
                                        ("confirmation questions", "pk:AU3:confirmation")])
    C("T48", "TCR", 211, r"A11-31 to A11-36 \(.{0,80}?: the (five) intent questions of part AU4",
      [("AU4 intent questions", "pk:AU4:intent")])
    C("T49", "TCR", 211, r"A11-37 to A11-45 \(.{0,80}?: the (seven) intent questions of part AU5",
      [("AU5 intent questions", "pk:AU5:intent")])
    C("T50", "TCR", 211, r"A11-46 to A11-52 \(.{0,80}?: the (four) intent questions of part AU6.{0,160}?its (three) "
                         r"recall questions", [("AU6 intent questions", "pk:AU6:intent"),
                                               ("AU6 recall questions", "pk:AU6:recall")])
    C("T51", "TCR", 211, r"A11-53 to A11-61 \(.{0,80}?: the (eight) intent questions of part AU7",
      [("AU7 intent questions", "pk:AU7:intent")])
    C("T52", "TCR", 211, r"and the (three) that mention A11 in other fields \(A10-34, A10-37 and A10-40\)",
      [("earlier entries mentioning A11 elsewhere", "oir_ref_other")])
    # ---- AFR header lines
    C("F01", "AFR", 1905, r"^(208), proposed: (194) ISSUE-category items and (14) UNKNOWN / NOT ESTABLISHED items "
                          r"\(([^)]*)\)", [("AFR A11 entries", "afr_rows"), ("ISSUE", "ISSUE"),
                                           ("UNKNOWN / NOT ESTABLISHED", "UNKNOWN"),
                                           ("UNKNOWN IDs", "idlist:3:unknown_ids")])
    C("F02", "AFR", 1905, r"ISSUE (\d+), (\d+), (\d+), (\d+), (\d+), (\d+) and (\d+); UNKNOWN / NOT ESTABLISHED (\d+), "
                          r"(\d+), (\d+), (\d+), (\d+), (\d+) and (\d+)\)",
      [("%s ISSUE" % p, "pi:" + p) for p in PARTS] + [("%s UNKNOWN" % p, "pu:" + p) for p in PARTS])
    C("F03", "AFR", 1905, r"KNOWN DEFECT given: (none); contested readings: (5) \(([^)]*)\)",
      [("KNOWN DEFECT given", "kd_given"), ("contested", "kd_contested"), ("contested IDs", "idlist:2:contested_ids")])
    C("F04", "AFR", 1905, r"Not entered: the (125) MATCH items", [("MATCH records", "MATCH")])
    C("F05", "AFR", 1907, r"(three) records give no separate evidence field \(([^)]*)\)",
      [("records without an evidence field", "noevid"), ("their IDs", "idlist:1:noevid_ids")])
    C("F06", "AFR", 1907, r"raised the (20) AU1 ISSUE entries, batches B03, B04 and B05 \(part AU2\) the (32) AU2 ISSUE "
                          r"entries, batches B06, B07 and B08 \(part AU3\) the (31) AU3 ISSUE entries, .{0,120}?the (37) "
                          r"AU4 ISSUE entries, .{0,120}?the (27) AU5 ISSUE entries, .{0,140}?the (30) AU6 ISSUE entries, "
                          r".{0,120}?the (17) AU7 ISSUE entries", [("%s AGREED" % p, "pa:" + p) for p in PARTS])
    C("F07", "AFR", 1907, r"(three) of them carry a recall question that the plan schedules \(([^)]*)\)",
      [("UNKNOWN records with a scheduled question", "q_unknown"), ("their IDs", "idlist:1:q_unknown_ids")])
    C("F08", "AFR", 2351, r"^(194) \(KNOWN DEFECT: (none) given; (5) contested readings, none given: ([^;]*); "
                          r"treatment AGREED for (194) \(parts AU1 to AU7, batches B01 to B21, all T1\), pending for "
                          r"(0)\)", [("ISSUE", "ISSUE"), ("KNOWN DEFECT given", "kd_given"), ("contested",
                                                                                            "kd_contested"),
                                     ("contested IDs", "idlist:3:contested_ids"), ("AGREED", "agreed"),
                                     ("pending", "pending")])
    C("F09", "AFR", 2352, r"^(14)$", [("UNKNOWN / NOT ESTABLISHED", "UNKNOWN")])
    C("F10", "AFR", 2353, r"^\*\*(208)\*\*$", [("entries", "afr_rows")])
    # ---- OIR Source and Discussion
    C("O01", "OIR", 6574, r"section 19.1 holds its (three) statements OPEN FOR RAMA", [("statements OPEN FOR RAMA",
                                                                                        "nc:three IDs (C04, C08)")])
    C("O02", "OIR", 6574, r"(84) entries: A11-01 to A11-05", [("OIR A11 entries", "oir_entries")])
    C("O03", "OIR", 6576, r"batch B00 asks the (five) sub-questions of the STUDY's (three) items",
      [("B00 sub-questions", "bk:B00:routing"), ("STUDY items", "nc:three IDs (C04, C08)")])
    C("O04", "OIR", 6576, r"raise the AUDIT's (194) ISSUE findings by theme, with the AUDIT's (51) draft questions",
      [("ISSUE findings", "ISSUE"), ("AUDIT draft questions", "draft_q")])
    C("O05", "OIR", 6576, r"The (14) UNKNOWN / NOT ESTABLISHED records are kept apart", [("UNKNOWN records",
                                                                                        "UNKNOWN")])
    C("O06", "OIR", 6576, r"Batch B00 asked (five) routing questions", [("B00 routing questions", "bk:B00:routing")])
    C("O07", "OIR", 6576, r"Rama answered all (five) OPEN", [("B00 answers OPEN", "bk:B00:routing")])
    C("O08", "OIR", 6576, r"the (20) records whose \"Depends on\" field names one of the items \(section 12\)",
      [("records depending on the three items", "dep_records")])
    for p, rx, extra in (
            ("AU1", r"asked the AUDIT's (eight) intent questions of part AU1", []),
            ("AU2", r"asked the AUDIT's (six) intent questions of part AU2 .{0,120}?its (two) contested KNOWN DEFECT "
                    r"readings", [("AU2 readings", "pk:AU2:reading")]),
            ("AU3", r"asked the AUDIT's (nine) questions of part AU3 .{0,160}?\((five) of them confirmation questions",
             [("AU3 confirmation questions", "pk:AU3:confirmation")]),
            ("AU4", r"asked the AUDIT's (five) questions of part AU4", []),
            ("AU5", r"asked the AUDIT's (seven) questions of part AU5 .{0,160}?its (two) contested KNOWN DEFECT "
                    r"readings", [("AU5 readings", "pk:AU5:reading")]),
            ("AU6", r"asked the AUDIT's (four) questions of part AU6 .{0,200}?its (three) recall questions",
             [("AU6 recall questions", "pk:AU6:recall")]),
            ("AU7", r"asked the AUDIT's (eight) questions of part AU7", [])):
        qk = "pk:%s:intent+confirmation" % p if p == "AU3" else "pk:%s:intent" % p
        C("O09-" + p, "OIR", 6576, rx + r".{0,700}?each of (\w+) treatment groups of the (\d+) %s ISSUE findings" % p,
          [("%s questions" % p, qk)] + extra + [("%s groups" % p, "pg:" + p), ("%s ISSUE findings" % p, "pi:" + p)])
    C("O10", "OIR", 6576, r"the (twelve) safeguards of its B05 briefing", [("B05 safeguards", "safeguards")])
    C("O11", "OIR", 6576, r"the (seven) records observations of D-55 \(2\) \(AUDIT 13.2, the RESOLUTION's section 10, "
                          r"items 1 to 7\), (seven) further records observations held during the discussion, the "
                          r"AUDIT's other part-level records observations as (one) group, the (four) Revision 1 "
                          r"resolutions of AUDIT 15.4 rows 1 to 4",
      [("B22 A items", "b22_A"), ("B22 B1 to B7", "b22_B"), ("B22 B8 to B20 group", "b22_group"),
       ("15.4 rows 1 to 4", "b22_C")])
    C("O12", "OIR", 6576, r"Claude reported (two) further process deviations of the same kind, C-38 and C-39",
      [("C-numbers in A11-84", "c38_39")])
    # ---- Decision Register D-52 to D-56
    C("D01", "DR", 730, r"its own side of (109) inherited items: the (100) items of the A11 owner rows",
      [("inherited items (L1 + L2)", "inh_LL"), ("owner-row items (L1)", "L1")])
    C("D02", "DR", 730, r"A01 (\d+), A02 (\d+), A03 (\d+), A04 (\d+), A05 (\d+), A06 (\d+), A07 (none|\d+), A08 (\d+), "
                        r"A09 (\d+), A10 (\d+)\),? and (nine) items that A10 disposed of as pointers",
      [("L1 items of %s" % t, "l1:" + t) for t in TOPICS] + [("A10 pointer items (L2)", "L2")])
    C("D03", "DR", 730, r"(seven) of D-49's (eleven) items \((A05 IN-07; [^)]*)\)",
      [("D-49 items listed", "named:3"), ("D-49 items", "nc:not counted (D-49, an A10 decision)"),
       ("(the seven IDs)", "nc:-")])
    C("D03b", "DR", 730, r"that no A11 owner row lists: seven of D-49's eleven items (\(A05 IN-07; [^)]*\) and A05 "
                         r"LF-13 and LF-17)", [("the nine L2 item IDs", "idlist:0:l2_ids")])
    C("D04", "DR", 730, r"its own side of the (54) AUDIT records of A01 to A10 whose Owner text names A11 and which no "
                        r"owner row hands to A11 \((16) ISSUE or UNKNOWN and (38) MATCH: A01 (\d+), A02 (\d+), A03 (\d+), "
                        r"A04 (\d+), A05 (\d+), A07 (\d+), A08 (\d+), A09 (\d+), A10 (\d+)\)",
      [("M1 records", "M1"), ("M1 ISSUE or UNKNOWN", "M1_iu"), ("M1 MATCH", "M1_match")] +
      [("M1 of %s" % t, "m1:" + t) for t in ("A01", "A02", "A03", "A04", "A05", "A07", "A08", "A09", "A10")])
    C("D05", "DR", 730, r"lists with pointers the (six) Audit Findings Register rows that name A11 in another field",
      [("M2 rows", "M2")])
    C("D06", "DR", 730, r"the STUDY is done in (seven) parts", [("STUDY parts", "study_parts")])
    C("D07", "DR", 730, r"\((16) helper runs in (10) rounds\)", [("STUDY helper runs", "nc:process fact, not counted"),
                                                                 ("STUDY rounds", "nc:process fact, not counted")])
    C("D08", "DR", 731, r"(nine) A10 pointer items on no A11 owner row, (two) of them \((A05 LF-13 and LF-17)\)",
      [("A10 pointer items (L2)", "L2"), ("named in the sentence", "named:3"), ("(names)", "nc:the two IDs; both "
                                                                                          "among the L2 items: %s" % (
           "yes" if CNT["l2_lf13_lf17"][0] == 2 else "no"))])
    C("D09", "DR", 731, r"and (54) AUDIT records whose Owner text names A11", [("M1 records", "M1")])
    C("D10", "DR", 733, r"all (five) decisions as recommended", [("D-52 decisions D1 to D5", "d_choices")])
    C("D11", "DR", 751, r"the timing of the (three) statements OPEN FOR RAMA", [("statements OPEN FOR RAMA",
                                                                               "nc:three IDs (C04, C08)")])
    C("D12", "DR", 758, r"(Seven) parts follow the STUDY's parts", [("AUDIT parts", "nc:AU1 to AU7, seven")])
    C("D13", "DR", 758, r"(409) items are each allocated to exactly one part: the (197) points .{0,300}?the (169) "
                        r"inherited items and records of D-52 D2 and D3 \((100) L1, (9) L2, (54) M1 and (6) M2\).{0,200}?"
                        r"the (18) UNKNOWN items A11-U-01 to A11-U-18; and the (25) Open Issues Register entries whose "
                        r"Owner field names A11, in part AU7, the (3) entries that mention A11 in another field and (1) "
                        r"false match",
      [("allocated items", "alloc"), ("points", "points"), ("inherited items", "inh"), ("L1", "L1"), ("L2", "L2"),
       ("M1", "M1"), ("M2", "M2"), ("UNKNOWN items", "u_items"), ("OIR entries owned by A11", "oir_stays"),
       ("OIR entries mentioning A11", "oir_ref_other"), ("false match", "oir_false")])
    C("D14", "DR", 758, r"Every one of the (140) functions and methods of the (nine) A11 paths and every row FH-01 to "
                        r"FH-(38)", [("functions (section 2.6)", "keys_E"), ("A11 paths", "a11_paths"),
                                     ("FH rows (section 2.7)", "keys_F")])
    C("D15", "DR", 758, r"reported apart from the (409); every one of the STUDY's (1,110) statements is read",
      [("allocated items", "alloc"), ("STUDY statements", "study_SM")])
    C("D16", "DR", 759, r"\((24) to (86) items each\); the (four)-part grouping of A10's form would have put up to (145) "
                        r"items and (319) statements in one part",
      [("smallest part", "nc:not counted (STUDY parts' sizes)"), ("largest part", "nc:not counted"),
       ("A10 form parts", "nc:not counted"), ("items", "nc:not counted"), ("statements", "nc:not counted")])
    C("D17", "DR", 772, r"the (seven) observations that Claude's consolidated resolution", [("records observations of "
                                                                                           "D-55 (2)", "b22_A")])
    C("D18", "DR", 772, r"among them (two) breaches of the D-07 search procedure \((C-3, Round 6, and K-1), Round 8",
      [("breaches named", "named:2"), ("(names)", "nc:the two IDs named; C-1 to C-18 are counted in C10")])
    C("D19", "DR", 786, r"(fifteen) checks, C1 to C15", [("checks", "checks")])
    C("D20", "DR", 786, r"the STUDY and its (nine) evidence files, the AUDIT and its intent-sources evidence file, and "
                        r"the (five) registers", [("STUDY evidence files", "ev_files"), ("registers", "registers")])
    C("D21", "DR", 786, r"the (212) KNOWN DEFECT category occurrences of the AUDIT's section 14.2 with its (208) ISSUE "
                        r"and UNKNOWN / NOT ESTABLISHED records", [("category occurrences", "kd_occ"),
                                                                    ("ISSUE + UNKNOWN records", "iu_blocks")])
    C("D22", "DR", 786, r"\(A11-84\) and the (three) events noted but not numbered", [("noted events", "noted_events")])
    C("D23", "DR", 787, r"\((333) AUDIT records, (208) Audit Findings Register entries, (83) A11 entries of the Open "
                        r"Issues Register before this commit, (169) inherited items\)",
      [("records", "records"), ("AFR A11 entries", "afr_rows"), ("OIR A11 entries at 4ead07a", "oir_entries_4ead07a"),
       ("inherited items", "inh")])
    C("D24", "DR", 787, r"the naming of the (three) unnumbered events in C10", [("noted events", "noted_events")])
    C("D25", "DR", 789, r"the (four) step 9 plan choices \(P-1 to P-4\)", [("plan choices", "p_choices")])
    C("D26", "DR", 789, r"Approve all (four) as recommended", [("plan choices", "p_choices")])


def run_claims(segs):
    bykey = {(r, i): (f, t) for r, i, f, t in segs}
    covered = collections.defaultdict(set)    # (reg, line) -> set of (a, b)
    rows = []
    for cid, reg, line, rx, groups, flags in CLAIMS:
        f, t = bykey[(reg, line)]
        ms = list(re.finditer(rx, t, flags))
        if not ms:
            rows.append("%s | %s L%d %s | PATTERN NOT FOUND: %s" % (cid, reg, line, f, rx[:90]))
            continue
        m = ms[0]
        gtexts = {}
        for gi in range(1, m.lastindex + 1 if m.lastindex else 1):
            gtexts[gi - 1] = m.group(gi)
        gtexts.update({str(k) + "b": v for k, v in gtexts.items()})
        gi = 0
        for label, key in groups:
            gi += 1
            a, b = m.span(gi)
            covered[(reg, line)].add((a, b))
            st = m.group(gi)
            if key == "namedall":
                ids = re.findall(r"\bP\d-S\d{3}\b", m.group(0))
                val, where = len(ids), "the IDs named in the same sentence (%s)" % ", ".join(ids)
            elif key.startswith("named:"):
                ids = re.findall(r"\b[A-Z]{1,2}-\d+\b", m.group(int(key[6:])) or "")
                val, where = len(ids), "the IDs named in the same sentence (%s)" % ", ".join(ids)
            else:
                val, where = counted(key, gtexts)
            if key.startswith("idlist:"):
                stated_ids = sorted(re.findall(r"[A-Z]{2}-\d{2}", st))
                verdict = "EQUAL" if stated_ids == val else "DIFFERENT"
                rows.append("%s | %s L%d %s | %s | stated %s | counted %s | %s | %s" % (
                    cid, reg, line, f, label, ", ".join(stated_ids), ", ".join(val), verdict, where))
                continue
            if val is None:
                rows.append("%s | %s L%d %s | %s | stated %s | counted - | NOT COUNTED | %s" % (
                    cid, reg, line, f, label, st, where))
                continue
            sv = num(st)
            verdict = "EQUAL" if sv == val else "DIFFERENT"
            rows.append("%s | %s L%d %s | %s | stated %s | counted %s | %s | %s" % (cid, reg, line, f, label, st, val,
                                                                                    verdict, where))
        if len(ms) > 1:
            rows.append("%s | note: the pattern matches %d times in the line; the first is used" % (cid, len(ms)))
    return rows, covered


def category(text, a, b, tok):
    after = text[b:b + 40]
    before = text[max(0, a - 30):a]
    if text[:a].count('"') % 2 == 1:
        return "inside a quotation (the words quoted, not a register count)"
    if tok.lower() == "one":
        if re.match(r"^\s*by one", after) or re.search(r"\bone by\s+$", before):
            return "wording: one by one"
        if re.match(r"^\s*combined answer sheet", after):
            return "process: one combined answer sheet"
        if re.match(r"^\s*(?:register commit|small first commit)", after):
            return "process: one commit"
        if re.match(r"^\s*(?:read-only|helper|after the other|time information)", after):
            return "process: one helper / one after the other"
        if re.match(r"^\s*(?:entry|row|part|treatment answer|of the|group|Phase 2 consideration|correction|line)", after) \
                or re.search(r"(?:has|have|exactly|each|every|no group has)\s+$", before):
            return "wording: one entry / one row / exactly one (method wording)"
        return "wording: one"
    if re.match(r"^\s*(?:helper|helpers|runs?|rounds?|reviews?|levels?|-step|at a time|independent helpers|"
                r"A11 AUDIT helper|AUDIT helper|helpers and|step 9 plan|exclusions)", after) or \
            re.match(r"^\s*(?:of the twelve A08|A08 STUDY)", after):
        return "process fact, not a count of a C1 to C12 result (not counted)"
    if re.match(r"^\s*(?:functions of A10|order files|D-49 carve-out|tenable readings|kinds of statement|lines)", after):
        return "not counted in C1 to C12 (outside the checks)"
    return "not counted in C1 to C12 (other)"


STALE = [r"\bpending\b", r"\bprovisional(?:ly)?\b", r"\buntil step\b", r"\bnot yet\b", r"\bnone yet\b",
         r"\bnot started\b", r"\bto be\b", r"\bwill\b", r"\bproposed\b", r"\bIN PROGRESS\b", r"\bwhen\b",
         r"\bawait\w*\b", r"\bnext\b", r"\blater\b", r"\bbefore step\b"]
READING = {
    ("TCR", 206, "pending"): "historical: the state recorded with batch B00 (17-Dec-2026, 'every ISSUE entry pending in "
                             "its batch'); the same field then gives each part's findings T1 (AGREED), and AFR L1907 "
                             "says 'no ISSUE entry is pending'; not a statement of the state at 35a0516",
    ("TCR", 206, "in progress"): "current: Status IN PROGRESS (topic open; step 9 started)",
    ("TCR", 206, "next"): "historical: 'Next, step 9 ...' in the B22 sentence; the same field then records step 9's "
                          "start (D-56)",
    ("TCR", 206, "later"): "wording: 'Claude's later process deviations' (not a stage)",
    ("TCR", 206, "before step"): "current: 'step 9 is its own gate before step 10' (D-56 (1))",
    ("TCR", 207, "next"): "historical: the STUDY's rounds ('before the next run started')",
    ("TCR", 208, "provisional"): "STALE CANDIDATE: 'every count is provisional until step 8': step 8 is complete (TCR "
                                 "L206: 'With B22, step 8 of A11 is complete'); the same field goes on to record "
                                 "batches B00 to B22 and ends 'the AUDIT is unchanged'; the sentence keeps the wording "
                                 "of the AUDIT stage",
    ("TCR", 208, "until step"): "the same sentence as 'provisional' (above)",
    ("TCR", 208, "later"): "wording: 'Claude's later process deviations' (not a stage)",
    ("TCR", 209, "not started"): "current: no RECONCILED TOPIC RECORD yet (step 10)",
    ("TCR", 210, "when"): "wording inside batch themes ('when a protective leg fails', 'when it acts')",
    ("TCR", 213, "none yet"): "current: the topic is not approved",
    ("AFR", 1905, "proposed"): "current: '208, proposed:'; the AFR sections of the approved topics A03 to A10 say "
                               "'approved by Rama on <date> with the topic package' instead (section E4 below); A11 is "
                               "not approved (TCR L213)",
    ("AFR", 1907, "pending"): "current: 'no ISSUE entry is pending'",
    ("AFR", 2351, "pending"): "current: 'treatment AGREED for 194 ..., pending for 0'",
    ("OIR", 6576, "proposed"): "method: 'Each batch is proposed by Claude' (the step-8 plan)",
    ("OIR", 6576, "later"): "method or wording: 'later batches add one entry ...' and 'Claude's later process "
                            "deviations'",
    ("DR", 730, "next"): "decision-time method wording (D-52 D4)",
    ("DR", 734, "when"): "decision-time wording '(when created)': the folder exists since 5b97a5a; a Decision Register "
                         "entry records the decision as made",
    ("DR", 744, "later"): "historical (D-53 (1))",
    ("DR", 745, "later"): "historical (ChatGPT's later reviews)",
    ("DR", 758, "provisional"): "method: the label 'KNOWN DEFECT (provisional)' (D-54)",
    ("DR", 758, "next"): "decision-time method wording (rounds)",
    ("DR", 759, "to be"): "historical: what ChatGPT asked for (D-54 rationale)",
    ("DR", 762, "when"): "decision-time wording '(when written)': the AUDIT exists since b7a0377",
    ("DR", 773, "to be"): "historical: what ChatGPT asked for (D-55 rationale)",
    ("DR", 786, "proposed"): "current method: each discrepancy with a proposed handling (D-56)",
    ("DR", 786, "before step"): "current: step 9 is its own gate before step 10",
}


def main():
    segs = segments()
    counted_from_raw()
    counted_here()
    define_claims()
    w("V13 — C13 counts and the Topic Completion Register entry (step9-checker, own script, 35a0516)")
    w("")
    w("SEGMENTS (register, line, field, characters)")
    for r, i, f, t in segs:
        w("  %s L%d %s: %d" % (r, i, f, len(t)))
    w("")
    w("A. NUMBERS (register L<line> field @offset token | context)")
    allnums = []
    for r, i, f, t in segs:
        for a, b, tok in numbers(t):
            allnums.append((r, i, f, a, b, tok))
            w("  %s L%d %s @%d %s | %s" % (r, i, f, a, tok, ctx(t, a, b)))
    w("  total numbers: %d" % len(allnums))
    w("")
    w("B. COUNTED VALUES (key | value | where: my raw file and line, or v13 = counted here)")
    for k in sorted(CNT):
        if k.startswith("_") or k == "C_ranges_note":
            continue
        v, where = CNT[k]
        vs = ", ".join(v) if isinstance(v, list) else str(v)
        w("  %s | %s | %s" % (k, vs, where))
    w("")
    w("C. THE COUNT TABLE (claim | where stated | subject | stated | counted | verdict | source of the count)")
    rows, covered = run_claims(segs)
    for r in rows:
        w("  " + r)
    verdicts = collections.Counter()
    for r in rows:
        for v in ("EQUAL", "DIFFERENT", "NOT COUNTED"):
            if (" | %s | " % v) in r:
                verdicts[v] += 1
                break
        else:
            if "PATTERN NOT FOUND" in r:
                verdicts["PATTERN NOT FOUND"] += 1
    w("  verdicts: %s" % ", ".join("%s %d" % (k, verdicts[k]) for k in ("EQUAL", "DIFFERENT", "NOT COUNTED",
                                                                       "PATTERN NOT FOUND")))
    w("")
    w("D. NUMBERS NOT IN THE COUNT TABLE (register L<line> field @offset token | category | context)")
    cats = collections.Counter()
    bykey = {(r, i): t for r, i, f, t in segs}
    for r, i, f, a, b, tok in allnums:
        if any(a >= x and b <= y for x, y in covered[(r, i)]):
            continue
        t = bykey[(r, i)]
        c = category(t, a, b, tok)
        cats[c] += 1
        w("  %s L%d %s @%d %s | %s | %s" % (r, i, f, a, tok, c, ctx(t, a, b, 36, 50)))
    w("  by category: %s" % "; ".join("%s %d" % (k, cats[k]) for k in sorted(cats)))
    w("  numbers in the count table: %d; not in it: %d; total %d" % (len(allnums) - sum(cats.values()),
                                                                     sum(cats.values()), len(allnums)))
    w("")
    w("E. STALE WORDING CANDIDATES (register L<line> field @offset word | my reading | context)")
    nostale = 0
    for r, i, f, t in segs:
        for rx in STALE:
            for m in re.finditer(rx, t, 0 if rx == r"\bIN PROGRESS\b" else re.I):
                key = (r, i, m.group(0).lower())
                rd = READING.get(key)
                if rd is None:
                    nostale += 1
                    rd = "NO READING RECORDED"
                w("  %s L%d %s @%d %s | %s | %s" % (r, i, f, m.start(), m.group(0), rd,
                                                     ctx(t, m.start(), m.end(), 70, 70)))
    w("  candidates without a reading: %d" % nostale)
    w("")
    w("E2. ENDINGS OF THE STATUS-LIKE FIELDS (last 300 characters)")
    for r, i, f, t in segs:
        if f.endswith("Status") or f in ("Source", "Discussion", "Approval", "Closure date", "RECONCILED TOPIC RECORD",
                                         "AUDIT", "Issues raised with Rama", "Open issues", "STUDY", "Entries"):
            w("  %s L%d %s: ...%s" % (r, i, f, lib.norm(t[-300:])))
    w("")
    w("E3. THE DECISION REGISTER: STATUS FIELDS WITH THE SENTENCE 'submitted for ChatGPT's review of its exact diff and "
      "for Rama's separate approval of its commit'")
    dr = lib.lines(lib.DR)
    cur = None
    withs, without = [], 0
    for t in dr:
        h = re.match(r"^## (D-\d+) —", t)
        if h:
            cur = h.group(1)
        if t.startswith("| Status |") and cur:
            if "submitted for ChatGPT's review of its exact diff and for Rama's separate approval of its commit" in t:
                withs.append(cur)
            else:
                without += 1
    w("  with the sentence: %s; Status fields without it: %d" % (", ".join(withs), without))
    tcr206 = next(t for r, i, f, t in segs if r == "TCR" and f == "Status")
    pv = []
    for m in re.finditer(r"\(`([0-9a-f]{7})`(, PUSH VERIFIED)?, (\d{1,2}-Dec-2026)\)", tcr206):
        if "verified" in tcr206[max(0, m.start() - 90):m.start()]:
            pv.append((m.group(1), m.group(3) + (", PUSH VERIFIED" if m.group(2) else "")))
    w("  verification records in TCR L206 ('verified' within 90 characters before): %s" % ", ".join(
        "%s (%s)" % x for x in pv))
    for d in withs:
        c = lib.git("log", "--format=%h", "--reverse", "-S", "## %s —" % d, "7b83e37..35a0516", "--",
                    lib.DR).decode("utf-8").split()
        intro = c[0] if c else "-"
        rec = [x for x in pv if intro.startswith(x[0]) or x[0].startswith(intro)]
        w("  %s: entry added in commit %s; TCR L206 records ChatGPT's verification of that commit: %s" % (
            d, intro, ("yes (%s)" % rec[0][1]) if rec else "no (expected for 35a0516, the commit under review)"
            if intro.startswith("35a0516") else "no"))
    w("")
    w("E4. THE AFR 'Entries:' LINE OF EACH TOPIC SECTION (first words)")
    afr = lib.lines(lib.AFR)
    topic = None
    for t in afr:
        h = re.match(r"^## (A\d\d) — ", t)
        if h:
            topic = h.group(1)
        if t.startswith("**Entries:**") and topic:
            w("  %s: %s" % (topic, lib.norm(t[:110])))
    lib.write_raw("V13_counts.txt", OUT)


if __name__ == "__main__":
    main()
