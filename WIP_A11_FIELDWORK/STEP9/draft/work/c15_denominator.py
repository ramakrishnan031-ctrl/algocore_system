#!/usr/bin/env python3
"""C15 — The KNOWN DEFECT denominator (A11 step 9, drafting helper; read-only).

Reads (git show 35a0516, through work/lib.py): the AUDIT (sections 14, 14.1 and 14.2 with their opening text;
every '##### <ID> — ' block's 'Result and classification' field, kept draft wording removed; the MATCH table rows
of n.4; the line of section 15 that states the split of the 333 records) and, for the statements of the KNOWN
DEFECT counts, the Topic Completion Register entry A11, the Audit Findings Register A11 header and counts lines and
Decision Register D-56. Writes raw/C15_denominator.txt. Deterministic; no timestamps.

KNOWN DEFECT class: the same rule as work/c03_severity.py (its function kd_class, copied unchanged), which is that
script's reading of the rule AUDIT 14.2 states; C03 found its counts equal to 14.2 per part.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

out = lib.Out("C15_denominator.txt")
W = out.w
A = lib.show_lines(lib.AUDIT)
recs = lib.parse_audit_records(A)
ids = lib.audit_ids(A, recs)

# ---- the rule of work/c03_severity.py, copied unchanged ----
CONT_ITSELF = re.compile(r"contested, not given|[Cc]ontested; none given|no classification is given|"
                         r"Both readings tenable")
COND = re.compile(r"\(([a-e])\)\s*(?::\s*)?(?:at most\s+)?(holds|fails|not established|contested)")


def kd_class(t):
    if re.search(r"(?<!'s )KNOWN DEFECT \(provisional\)", t):
        return "given?"
    conds = COND.findall(t)
    d_cont = any(c == "d" and s == "contested" for c, s in conds)
    other_bad = any(c != "d" and s in ("fails", "not established") for c, s in conds)
    if CONT_ITSELF.search(t) or (d_cont and not other_bad):
        return "contested"
    if re.search(r"\b[Nn]ot considered\b", t):
        return "not considered"
    if re.search(r"\bconsidered\b", t) or conds:
        return "considered, not given"
    return "not stated"
# ---- end of the copied rule ----


def phrases(t):
    """Which class phrases the field contains (several may stand in one field; the rule takes the first that
    applies, in the order given, not considered, considered)."""
    p = []
    if re.search(r"(?<!'s )KNOWN DEFECT \(provisional\)", t):
        p.append("KNOWN DEFECT (provisional)")
    if CONT_ITSELF.search(t):
        p.append("contested wording")
    if any(c == "d" and s == "contested" for c, s in COND.findall(t)):
        p.append("(d) contested")
    if re.search(r"\b[Nn]ot considered\b", t):
        p.append("not considered")
    if re.search(r"(?<![Nn]ot )\bconsidered\b", t):
        p.append("considered")
    return p


CATS = ["given?", "contested", "considered, not given", "not considered", "not stated"]
CATNAME = {"given?": "KNOWN DEFECT given", "contested": "contested (none given)",
           "considered, not given": "considered, not given", "not considered": "not considered ((a) fails)",
           "not stated": "not stated in the result field"}

rows = []
for r in recs:
    rf = r["fields"].get("Result and classification")
    t = lib.strip_draft(rf[1]) if rf else ""
    rows.append({"id": r["id"], "part": r["part"], "result": r["result"], "kd": kd_class(t), "rline": rf[0] if rf
                 else None, "text": t, "phr": phrases(t), "nkd": len(re.findall(r"KNOWN DEFECT", t)),
                 "line": r["line"], "section": r["section"]})

W("C15 — THE KNOWN DEFECT DENOMINATOR — raw output of work/c15_denominator.py")
W("Commit: %s; AUDIT %s" % (lib.COMMIT_FULL, lib.AUDIT))
W("")

# ---------------------------------------------------------------------------------------------------------------
W("=" * 100)
W("A. WHAT SECTION 14 SAYS IT COUNTS (opening texts, verbatim)")
s14, e14 = lib.section_range(A, "## 14. ")
s141, e141 = lib.section_range(A, "### 14.1 ")
s142, e142 = lib.section_range(A, "### 14.2 ")
for (lab, s, e) in (("14 opening", s14 + 1, s141), ("14.2 opening", s142 + 1, e142)):
    for i in range(s, e):
        ln = A[i]
        if ln.strip() and not ln.startswith("|"):
            W("  %s, line %d: %s" % (lab, i + 1, ln))
m03 = lib.find_line(A, "The bounded completeness check of all 333 records")
if m03:
    seg = A[m03 - 1]
    k = seg.find("all 333 records")
    W("  section 15, line %d: ...%s..." % (m03, seg[k:k + 70]))
W("")

# ---------------------------------------------------------------------------------------------------------------
W("=" * 100)
W("B. AUDIT 14.1 AND 14.2 TABLES (as stated)")
t141 = {}
for i in range(s141, e141):
    c = lib.split_row(A[i])
    if c and c[0] in lib.PARTS + ["Total"]:
        t141[c[0]] = {"line": i + 1, "ISSUE": int(c[1]), "UNKNOWN": int(c[2]), "MATCH": int(c[3]),
                      "Records": int(c[4])}
t142 = {}
for i in range(s142, e142):
    c = lib.split_row(A[i])
    if c and c[0] in lib.PARTS + ["Total"]:
        def idl(cell):
            return re.findall(lib.ID_RE, cell)

        def num(cell):
            m = re.match(r"^(\d+)", cell)
            return int(m.group(1)) if m else len(idl(cell))
        t142[c[0]] = {"line": i + 1, "given?": num(c[1]), "contested": num(c[2]), "contested_ids": idl(c[2]),
                      "considered, not given": num(c[3]), "not considered": num(c[4]), "not stated": num(c[5]),
                      "notstated_ids": idl(c[5])}
for p in lib.PARTS + ["Total"]:
    a = t141[p]
    b = t142[p]
    ssum = sum(b[k] for k in CATS)
    W("  %s | 14.1 line %d: ISSUE %d, UNKNOWN %d, MATCH %d, records %d | 14.2 line %d: given %d, contested %d, "
      "considered not given %d, not considered %d, not stated %d; sum %d" % (
          p, a["line"], a["ISSUE"], a["UNKNOWN"], a["MATCH"], a["Records"], b["line"], b["given?"], b["contested"],
          b["considered, not given"], b["not considered"], b["not stated"], ssum))
W("")

# ---------------------------------------------------------------------------------------------------------------
W("=" * 100)
W("C. EVERY BLOCK BY PART AND CLASS (the IDs behind each 14.2 count; ISSUE and UNKNOWN blocks, then MATCH blocks)")
recount = {}
for p in lib.PARTS:
    W("")
    W("%s:" % p)
    for k in CATS:
        iu = [x["id"] for x in rows if x["part"] == p and x["kd"] == k and x["result"] in
              ("ISSUE", "UNKNOWN / NOT ESTABLISHED")]
        mb = [x["id"] for x in rows if x["part"] == p and x["kd"] == k and x["result"] == "MATCH"]
        recount[(p, k)] = (iu, mb)
        st = t142[p][k]
        W("  %s: 14.2 %d | counted %d = ISSUE/UNKNOWN %d + MATCH blocks %d | %s" % (
            CATNAME[k], st, len(iu) + len(mb), len(iu), len(mb), "EQUAL" if st == len(iu) + len(mb) else "DIFF"))
        if iu:
            W("     ISSUE/UNKNOWN: %s" % ", ".join(iu))
        if mb:
            W("     MATCH blocks: %s" % ", ".join(mb))
W("")
W("C.check: listed IDs in 14.2 against the classes counted:")
for p in lib.PARTS:
    ci = t142[p]["contested_ids"]
    ni = t142[p]["notstated_ids"]
    cc = sorted(recount[(p, "contested")][0] + recount[(p, "contested")][1])
    cn = sorted(recount[(p, "not stated")][0] + recount[(p, "not stated")][1])
    W("  %s: contested listed %s, counted %s: %s; not stated listed %s, counted %s: %s" % (
        p, ci or "-", cc or "-", "EQUAL" if sorted(ci) == cc else "DIFF", ni or "-", cn or "-",
        "EQUAL" if sorted(ni) == cn else "DIFF"))
W("")

# ---------------------------------------------------------------------------------------------------------------
W("=" * 100)
W("D. UNIT OF COUNT: each block is put in exactly one class (one result field, one class)")
seen = {}
for x in rows:
    seen.setdefault(x["id"], []).append(x["kd"])
dup = {k: v for k, v in seen.items() if len(v) > 1}
W("  blocks: %d; distinct IDs: %d; IDs with more than one block: %d %s" % (len(rows), len(seen), len(dup),
                                                                         sorted(dup) if dup else ""))
W("  blocks by result: %s" % {k: sum(1 for x in rows if x["result"] == k) for k in
                               ("ISSUE", "UNKNOWN / NOT ESTABLISHED", "MATCH")})
W("  sum of the class counts over all blocks: %d (= blocks %d)" % (sum(1 for x in rows if x["kd"] in CATS),
                                                                    len(rows)))
mrows = [k for k, v in ids.items() if v["kind"] == "row"]
W("  MATCH table rows (not blocks): %d; 14.2: \"MATCH rows carry no KNOWN DEFECT field.\"" % len(mrows))
W("")
W("  Blocks whose result field holds more than one class phrase, or names KNOWN DEFECT more than once (the one class")
W("  the rule gives is shown; these are not counted twice):")
nmulti = 0
for x in rows:
    if len(x["phr"]) > 1 or x["nkd"] > 1:
        nmulti += 1
        W("    %s (%s, %s, line %s): class '%s'; phrases %s; 'KNOWN DEFECT' %d times" % (
            x["id"], x["part"], x["result"], x["rline"], x["kd"], x["phr"], x["nkd"]))
W("  (%d blocks)" % nmulti)
W("")

# ---------------------------------------------------------------------------------------------------------------
W("=" * 100)
W("E. PER-PART RECONCILIATION: the 14.2 class sum against ISSUE + UNKNOWN of 14.1")
W("  Part | 14.2 sum | 14.1 ISSUE+UNKNOWN | difference | blocks counted by 14.2 that are not ISSUE/UNKNOWN (class) "
  "| ISSUE/UNKNOWN blocks not counted | IDs counted twice")
tot = [0, 0]
for p in lib.PARTS:
    ssum = sum(t142[p][k] for k in CATS)
    iu = t141[p]["ISSUE"] + t141[p]["UNKNOWN"]
    extra = [(x["id"], x["kd"]) for x in rows if x["part"] == p and x["result"] == "MATCH"]
    counted_iu = [x["id"] for x in rows if x["part"] == p and x["result"] != "MATCH"]
    missing = iu - len(counted_iu)
    twice = sorted(k for k in dup if lib.PREFIX_PART.get(k[:2]) == p)
    tot[0] += ssum
    tot[1] += iu
    W("  %s | %d | %d | %+d | %s | %s | %s" % (p, ssum, iu, ssum - iu, ", ".join(
        "%s (%s)" % e for e in extra) or "none", "none" if missing == 0 else str(missing),
        ", ".join(twice) or "none"))
W("  Total | %d | %d | %+d | %s" % (tot[0], tot[1], tot[0] - tot[1], ", ".join(
    x["id"] for x in rows if x["result"] == "MATCH")))
W("")
W("  Over the 208 ISSUE and UNKNOWN blocks only (the same rule): %s" % ", ".join(
    "%s %d" % (CATNAME[k], sum(1 for x in rows if x["kd"] == k and x["result"] != "MATCH")) for k in CATS))
W("  Over the 4 MATCH blocks: %s" % ", ".join(
    "%s %d" % (CATNAME[k], sum(1 for x in rows if x["kd"] == k and x["result"] == "MATCH")) for k in CATS))
W("")

# ---------------------------------------------------------------------------------------------------------------
W("=" * 100)
W("F. THE MATCH BLOCKS COUNTED BY 14.2: each one's own text (heading, place, result field; draft wording removed)")
for x in rows:
    if x["result"] != "MATCH":
        continue
    W("")
    W("  %s | part %s, section %s, heading line %d: %s" % (x["id"], x["part"], x["section"], x["line"],
                                                          A[x["line"] - 1][6:]))
    W("    result field (line %s), class '%s': %s" % (x["rline"], x["kd"], x["text"]))
    fl = [x["rline"]]
    while fl[-1] < len(A) and A[fl[-1]].startswith("  ") and A[fl[-1]].strip():
        fl.append(fl[-1] + 1)
    first = next((n for n in fl if "KNOWN DEFECT" in A[n - 1]), None)
    for n in fl:
        if first and n >= first:
            t_ = A[n - 1].strip()
            if n == first:
                t_ = t_[t_.find("KNOWN DEFECT"):]
            W("    verbatim, line %d: %s" % (n, t_))
    W("    14.1 counts it as MATCH (part %s: MATCH %d = %d table rows + %d blocks)" % (
        x["part"], t141[x["part"]]["MATCH"], sum(1 for k in mrows if ids[k]["part"] == x["part"]),
        sum(1 for y in rows if y["part"] == x["part"] and y["result"] == "MATCH")))
W("")
W("F.rows: MATCH table rows whose text names KNOWN DEFECT (not counted by 14.2, which counts blocks):")
nr = 0
for k in sorted(mrows):
    ln = A[ids[k]["line"] - 1]
    if "KNOWN DEFECT" in ln:
        nr += 1
        j = ln.find("KNOWN DEFECT")
        W("  %s (line %d): ...%s..." % (k, ids[k]["line"], ln[max(0, j - 100):j + 120]))
W("  (%d rows)" % nr)
W("")

# ---------------------------------------------------------------------------------------------------------------
W("=" * 100)
W("G. WHERE THE REGISTERS AND THE AUDIT STATE THE KNOWN DEFECT COUNTS (A11 parts of the registers; each sentence that")
W("   names KNOWN DEFECT and a count; Decision Register: the lines naming check C15; AUDIT: 14.7 and 15.4)")


def part_bounds(lines, prefix):
    s_, e_ = lib.section_range(lines, prefix)
    while e_ > s_ and not lines[e_ - 1].strip():
        e_ -= 1
    return s_, e_


AFRL = lib.show_lines(lib.AFR)
OIRL = lib.show_lines(lib.OIR)
TCRL = lib.show_lines(lib.TCR)
DRL = lib.show_lines(lib.DR)
REG = [("AFR", AFRL) + part_bounds(AFRL, "## A11 "), ("OIR", OIRL) + part_bounds(OIRL, "## A11 "),
       ("TCR", TCRL) + part_bounds(TCRL, "## A11 ")]
for lab, L, s_, e_ in REG:
    W("  (%s A11 part: lines %d to %d)" % (lab, s_ + 1, e_))
CNT = re.compile(r"KNOWN DEFECT given:? (?:\d+|none)|contested(?: readings)?:? \d+|(?<![-\w])\d+ contested|"
                 r"considered(?:,| and) not given:? \d+|not considered:? \d+|\"not considered\" as \d+|"
                 r"(?<![-\w.])(?:212|208|119|117|87|85)(?![-\w.])")
ng = 0
for lab, L, s_, e_ in REG:
    for i in range(s_, e_):
        if "KNOWN DEFECT" not in L[i]:
            continue
        for snt in re.split(r"(?<=\.)\s+(?=[A-Z])", L[i]):
            if "KNOWN DEFECT" in snt and CNT.search(snt):
                ng += 1
                W("  %s line %d: %s" % (lab, i + 1, lib.norm_ws(snt)[:700]))
for i, ln in enumerate(DRL):
    if "C15" in ln:
        for snt in re.split(r"(?<=[.;])\s+", ln):
            if "C15" in snt:
                ng += 1
                W("  DR line %d: %s" % (i + 1, lib.norm_ws(snt)[:700]))
for (lab, pref) in (("14.7", "### 14.7 "), ("15.4", "### 15.4 ")):
    s_, e_ = lib.section_range(A, pref)
    for i in range(s_, e_):
        if "KNOWN DEFECT" in A[i]:
            ng += 1
            W("  AUDIT %s line %d: %s" % (lab, i + 1, lib.norm_ws(A[i])[:600]))
W("  (%d statements)" % ng)
W("")

# ---------------------------------------------------------------------------------------------------------------
W("=" * 100)
W("I. THE PARTS' OWN KNOWN DEFECT LISTS (AUDIT n.6 Totals) AGAINST 14.2 (14.2's classes as counted in section C)")
W("  Method: each bullet or table row of the part's n.6 section whose label names a KNOWN DEFECT class; draft wording")
W("  removed; bracketed notes removed unless they open with a record ID list; 'XX-nn to XX-mm' expanded; IDs taken")
W("  from the label sentence and from sentences opening with 'Added:', 'The other' or a class label; an ID that")
W("  'leaves the list' or is 'not applicable' is shown apart; other sentences naming IDs are shown, not counted.")
LIST_PAREN = re.compile(r"^\s*" + lib.ID_RE + r"(?:\s*(?:[,;)]|to\b)|\s*$)")
RANGE = re.compile(r"(" + lib.ID_RE + r")(?:\s+to\s+(" + lib.ID_RE + r"))?")
LABELS = [("given?", re.compile(r"^(?:KNOWN DEFECT (?:\(provisional\) )?)?[Gg]iven\b")),
          ("contested", re.compile(r"^(?:KNOWN DEFECT )?[Cc]ontested\b")),
          ("considered, not given", re.compile(r"^(?:KNOWN DEFECT )?[Cc]onsidered and not given\b")),
          ("not considered", re.compile(r"^(?:KNOWN DEFECT )?[Nn]ot considered\b")),
          ("not stated", re.compile(r"^Not applicable\b"))]
OUTSIDE = re.compile(r"(" + lib.ID_RE + r")(?:\s+leaves the list|:\s+not applicable)")
PARTNOTE = re.compile(r"(" + lib.ID_RE + r")(?:,\s*|\s+\(|\s+)([a-z-]+ part)\b")


def expand(t):
    o = []
    for m in RANGE.finditer(t):
        a, b = m.group(1), m.group(2)
        if b and a[:2] == b[:2] and int(b[3:]) >= int(a[3:]):
            o += ["%s-%02d" % (a[:2], n) for n in range(int(a[3:]), int(b[3:]) + 1)]
        else:
            o.append(a)
    return o


def drop_notes(t):
    while True:
        m = re.search(r"\(([^()]*)\)", t)
        if not m:
            return t
        keep = m.group(1) if LIST_PAREN.match(m.group(1)) else ""
        t = t[:m.start()] + " " + keep + " " + t[m.end():]


def label_of(t):
    for k, rx in LABELS:
        if rx.search(t.strip()):
            return k
    return None


def n6_items(p):
    s_, e_ = lib.section_range(A, "### %d.6 " % lib.PART_SECTION[p])
    items = []
    i = s_ + 1
    while i < e_:
        ln = A[i]
        if ln.startswith("- "):
            j = i + 1
            while j < e_ and A[j].startswith("  ") and A[j].strip():
                j += 1
            items.append((i + 1, j, " ".join(x.strip() for x in A[i:j])[2:]))
            i = j
            continue
        if ln.startswith("|"):
            c = lib.split_row(ln)
            if c and "KNOWN DEFECT" in c[0]:
                items.append((i + 1, i + 1, ": ".join(c)))
        i += 1
    return s_ + 1, items


diffs = []
n6tot = {}
for p in lib.PARTS:
    hl, items = n6_items(p)
    W("")
    W("%s (section %d.6, heading line %d):" % (p, lib.PART_SECTION[p], hl))
    got = {k: [] for k in CATS}
    outside, inherited, notes = [], [], []
    for (l1, l2, raw) in items:
        k0 = label_of(raw)
        if not k0:
            continue
        W("  lines %d-%d [%s]: %s" % (l1, l2, k0, lib.norm_ws(raw)))
        t = lib.strip_draft(raw)
        for m in PARTNOTE.finditer(t):
            notes.append("%s (%s, in the '%s' item)" % (m.group(1), m.group(2), k0))
        for m in OUTSIDE.finditer(t):
            outside.append((m.group(1), l1))
        t = OUTSIDE.sub(" ", t)
        t = drop_notes(t)
        for n_, snt in enumerate(re.split(r"(?<=\.)\s+(?=[A-Z])", t)):
            ids_ = expand(snt)
            k = label_of(snt) if n_ else k0
            if n_ and k is None and re.match(r"^(?:Added:|The other\b)", snt.strip()):
                k = k0
                if snt.strip().startswith("The other"):
                    if re.search(r"\b[Nn]ot considered\b", snt):
                        k = "not considered"
                    elif re.search(r"\b[Cc]onsidered and not given\b", snt):
                        k = "considered, not given"
            if snt.strip().startswith("Inherited"):
                inherited += ids_
                continue
            if k is None:
                if ids_:
                    W("     not counted (sentence of the item that is not a list): %s" % lib.norm_ws(snt))
                continue
            for x in ids_:
                if x not in got[k]:
                    got[k].append(x)
    for k in CATS:
        c142 = sorted(recount[(p, k)][0] + recount[(p, k)][1])
        n6 = sorted(got[k])
        only6 = [x for x in n6 if x not in c142]
        only14 = [x for x in c142 if x not in n6]
        W("  %s: n.6 lists %d %s | 14.2 class %d | %s" % (
            CATNAME[k], len(n6), n6 or "-", len(c142), "SAME IDs" if not (only6 or only14) else
            "n.6 only: %s; 14.2 only: %s" % (only6 or "-", only14 or "-")))
        for x in only6 + only14:
            diffs.append((p, x, k, "n.6 only" if x in only6 else "14.2 only"))
    multi = sorted(x for x in set(sum(got.values(), [])) if sum(1 for k in CATS if x in got[k]) > 1)
    W("  IDs in more than one n.6 list: %s" % (", ".join(multi) or "none"))
    W("  record parts named: %s" % ("; ".join(notes) or "none"))
    W("  named as leaving the list or not applicable: %s" % (", ".join(
        "%s (line %d; 14.2 class '%s')" % (x, ln_, next(r["kd"] for r in rows if r["id"] == x)) for x, ln_ in outside)
        or "none"))
    W("  inherited KNOWN DEFECTs cited (earlier topics' records, not A11 classes): %s" % (", ".join(inherited)
                                                                                          or "none"))
    blocks_p = sorted(x["id"] for x in rows if x["part"] == p)
    named = set(sum(got.values(), [])) | set(x for x, _ in outside)
    W("  blocks of the part named in no n.6 KNOWN DEFECT item: %s" % (", ".join(
        "%s (%s; 14.2 '%s')" % (b, next(r["result"] for r in rows if r["id"] == b),
                                next(r["kd"] for r in rows if r["id"] == b)) for b in blocks_p if b not in named)
        or "none"))
    for b in blocks_p:
        if b in named:
            continue
        r = next(r for r in rows if r["id"] == b)
        fl = [r["rline"]]
        while fl[-1] < len(A) and A[fl[-1]].startswith("  ") and A[fl[-1]].strip():
            fl.append(fl[-1] + 1)
        for n in fl:
            if "KNOWN DEFECT" in A[n - 1]:
                t_ = A[n - 1].strip()
                W("     %s verbatim, line %d: ...%s" % (b, n, t_[t_.find("KNOWN DEFECT"):][:200]))
    for k in CATS:
        n6tot.setdefault(k, 0)
        n6tot[k] += len(got[k])
W("")
W("I.summary: every ID listed differently by n.6 and 14.2 (part, ID, 14.2's class or the n.6 list, side):")
for d in diffs:
    W("  %s %s: %s (%s)" % d)
W("  (%d differences)" % len(diffs))
W("  Totals by class: n.6 list entries (an ID listed in two lists counts in each) | 14.2 (212 blocks) | the same")
W("  rule over the 208 ISSUE and UNKNOWN blocks only:")
for k in CATS:
    W("    %s: n.6 %d | 14.2 %d | 208 blocks %d" % (CATNAME[k], n6tot[k], t142["Total"][k], sum(
        1 for x in rows if x["kd"] == k and x["result"] != "MATCH")))
W("")

# ---------------------------------------------------------------------------------------------------------------
W("=" * 100)
W("J. REGISTER TEXTS (A11 parts of the AFR, OIR and TCR) ON THE KNOWN DEFECT CLASSES OF 14.2 AND THE n.6 LISTS")
W("J.1 sentences naming AUDIT 14.2 together with 'considered' (the classes that differ in section I):")
nj = 0
for lab, L, s_, e_ in REG:
    for i in range(s_, e_):
        for snt in re.split(r"(?<=\.)\s+(?=[A-Z])", L[i]):
            if "14.2" in snt and "considered" in snt:
                nj += 1
                W("  %s line %d: %s" % (lab, i + 1, lib.norm_ws(snt)[:900]))
W("  (%d sentences)" % nj)
W("J.2 sentences naming KNOWN DEFECT together with one of the IDs of section I.summary:")
DIFF_IDS = sorted(set(d[1] for d in diffs))
nj2 = 0
for lab, L, s_, e_ in REG:
    for i in range(s_, e_):
        if "KNOWN DEFECT" not in L[i]:
            continue
        for snt in re.split(r"(?<=\.)\s+(?=[A-Z])", L[i]):
            hit = [x for x in DIFF_IDS if re.search(r"\b%s\b" % x, snt)]
            if hit and "KNOWN DEFECT" in snt:
                nj2 += 1
                W("  %s line %d [%s]: %s" % (lab, i + 1, ", ".join(hit), lib.norm_ws(snt)[:500]))
W("  (%d sentences)" % nj2)
W("")
W("=" * 100)
W("H. SUMMARY")
W("  14.2 class sum %d = ISSUE/UNKNOWN blocks %d + MATCH blocks %d (%s); MATCH rows not counted %d" % (
    tot[0], sum(1 for x in rows if x["result"] != "MATCH"), sum(1 for x in rows if x["result"] == "MATCH"),
    ", ".join(x["id"] for x in rows if x["result"] == "MATCH"), len(mrows)))
W("  blocks counted twice by 14.2: %d; n.6 against 14.2: %d ID differences (section I.summary)" % (len(dup),
                                                                                                  len(diffs)))
print("C15: wrote", out.close())
