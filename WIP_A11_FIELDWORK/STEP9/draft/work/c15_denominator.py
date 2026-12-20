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


def sentences_with(t, word):
    out_ = []
    for s in re.split(r"(?<=[.;])\s+(?=[A-Z(])", t):
        if word in s:
            out_.append(s.strip())
    return out_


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
    tot[0] += ssum
    tot[1] += iu
    W("  %s | %d | %d | %+d | %s | %s | none" % (p, ssum, iu, ssum - iu, ", ".join(
        "%s (%s)" % e for e in extra) or "none", "none" if missing == 0 else str(missing)))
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
    for s in sentences_with(x["text"], "KNOWN DEFECT"):
        W("    KNOWN DEFECT sentence: %s" % s)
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
W("G. WHERE THE REGISTERS AND THE AUDIT STATE THE KNOWN DEFECT COUNTS (sentence with its denominator)")
src = [("TCR", lib.TCR), ("AFR", lib.AFR), ("DR", lib.DR)]
for lab, path in src:
    L = lib.show_lines(path)
    for i, ln in enumerate(L):
        if not re.search(r"KNOWN DEFECT", ln):
            continue
        for s in re.split(r"(?<=[.;])\s+", ln):
            if re.search(r"considered and not given \d+|considered, not given \d+|\b212\b|contested (?:readings: )?5\b"
                         r"|contested 5\b|5 contested", s) and ("KNOWN DEFECT" in s or "212" in s):
                W("  %s line %d: %s" % (lab, i + 1, lib.norm_ws(s)[:600]))
for i, ln in enumerate(A):
    if re.search(r"considered, not given \d+|considered and not given \d+", ln):
        W("  AUDIT line %d: %s" % (i + 1, lib.norm_ws(ln)[:300]))
W("")
W("=" * 100)
W("H. SUMMARY")
W("  14.2 class sum %d = ISSUE/UNKNOWN blocks %d + MATCH blocks %d (%s); MATCH rows not counted %d" % (
    tot[0], sum(1 for x in rows if x["result"] != "MATCH"), sum(1 for x in rows if x["result"] == "MATCH"),
    ", ".join(x["id"] for x in rows if x["result"] == "MATCH"), len(mrows)))
print("C15: wrote", out.close())
