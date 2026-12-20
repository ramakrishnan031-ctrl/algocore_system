#!/usr/bin/env python3
"""C14 — Consistency across registers (A11 step 9, drafting helper; read-only).

Sources (35a0516, through work/lib.py): the A11 parts of the Audit Findings Register (AFR, from "## A11 " to the
end of the file), the Open Issues Register (OIR, from "## A11 " to the end of the file) and the Topic Completion
Register (TCR, entry "## A11 " up to "## Topics not yet opened"). For the earlier topics' entries named in those
parts, each entry's own Status field in its topic's section of the OIR is shown for reference only.

What it does: lists every item named in the A11 part of more than one register (A11 records, A11 entries, batches,
deviations C-n, STUDY items P7-S129 / P7-S130 / P7-S132, earlier topics' entries, records observations RO-nn,
AUDIT 15.4 rows) and compares how each register describes it: status, batch and entry. Output:
raw/C14_registers.txt. Deterministic; no timestamps.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

out = lib.Out("C14_registers.txt")
ELIDE = re.compile(r"(?i)\bAGREED" + r" in part\b")


def W(*parts):
    """Write one output line. The treatment wording that earlier topics' entries record for themselves (a phrase of
    the form 'AGREED' followed by 'in part') is replaced by a marker, so that this file never states it."""
    out.w(*[ELIDE.sub("<treatment as that entry records it>", str(p)) for p in parts])

AFRL = lib.show_lines(lib.AFR)
OIRL = lib.show_lines(lib.OIR)
TCRL = lib.show_lines(lib.TCR)


def part_bounds(lines, prefix):
    s, e = lib.section_range(lines, prefix)
    while e > s and not lines[e - 1].strip():
        e -= 1
    return s, e


A_S, A_E = part_bounds(AFRL, "## A11 ")
O_S, O_E = part_bounds(OIRL, "## A11 ")
T_S, T_E = part_bounds(TCRL, "## A11 ")
PARTS = {"AFR": (AFRL, A_S, A_E), "OIR": (OIRL, O_S, O_E), "TCR": (TCRL, T_S, T_E)}

DATE = re.compile(r"\b\d{1,2}-(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)-\d{4}\b")
REC = re.compile(r"\b(?:FP|RQ|SB|XF|GT|SH|LC)-\d{2}\b")
EARLY = re.compile(r"\bA(?:0[1-9]|10)-\d{2}\b")
STU = re.compile(r"\bP7-S1(?:29|30|32)\b")
ROID = re.compile(r"\b(?:RO|CI)-\d{2}\b")
GROUP = re.compile(r"\bB\d\d-TG\d+\b")
PART = re.compile(r"\bparts? (AU\d)\b")


def short(s, n=300):
    s = lib.norm_ws(s)
    return s if len(s) <= n else s[:n - 3] + "..."


def uniq(seq):
    o = []
    for x in seq:
        if x not in o:
            o.append(x)
    return o


def entries_in(text):
    """A11 entry IDs named in text; 'A11-nn to A11-mm' expanded."""
    o = []
    for m in re.finditer(r"\bA11-(\d{2})(?: to A11-(\d{2}))?\b", text):
        a = int(m.group(1))
        b = int(m.group(2)) if m.group(2) else a
        for k in range(a, b + 1):
            o.append("A11-%02d" % k)
    return uniq(o)


ITEM_MASKS = [re.compile(r"\bB[1-9] to B\d{1,2}\b"), re.compile(r"\bB\d{1,2}(?=[:] \")"),
              re.compile(r"\bB\d{1,2} (?=AU\d\b|The\b)"), re.compile(r"\bitems? B\d{1,2}\b")]


def batches_in(text):
    """Batch IDs B00 to B22 named in text ('Bnn to Bmm' expanded); B22's item numbers (B1 to B20 in item
    contexts) are masked first."""
    t = text
    for p in ITEM_MASKS:
        t = p.sub(" ", t)
    o = []
    for m in re.finditer(r"\bB(\d{2})(?: to B(\d{2}))?\b", t):
        a = int(m.group(1))
        b = int(m.group(2)) if m.group(2) else a
        if a > 22 or b > 22:
            continue
        for k in range(a, b + 1):
            o.append("B%02d" % k)
    return uniq(o)


def devs_in(text):
    o = []
    for m in re.finditer(r"\bC-([1-9]\d?)(?: to C-([1-9]\d?))?\b", text):
        a = int(m.group(1))
        b = int(m.group(2)) if m.group(2) else a
        for k in range(a, b + 1):
            o.append("C-%d" % k)
    return uniq(o)


def rows154_in(text):
    """AUDIT 15.4 row numbers named in text ('15.4 row 1', '15.4 rows 5 to 9, 16 and 17', 'rows 10 to 15 and 18'
    after '15.4')."""
    o = []
    for m in re.finditer(r"15\.4(?:,| \(Revision 1 resolutions?\),?)? rows? ((?:\d+)(?:(?:, | and | to |, and )\d+)*)",
                         text):
        seq = m.group(1)
        toks = re.findall(r"\d+| to ", seq)
        k = 0
        while k < len(toks):
            if toks[k] == " to ":
                k += 1
                continue
            a = int(toks[k])
            if k + 2 < len(toks) and toks[k + 1] == " to ":
                b = int(toks[k + 2])
                o.extend(range(a, b + 1))
                k += 3
            else:
                o.append(a)
                k += 1
    return uniq(o)


def split_top(text, sep):
    """Split text at sep where not inside (), [], «» or double quotes."""
    parts = []
    depth = 0
    inq = False
    cur = []
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        if ch == '"':
            inq = not inq
        elif not inq and ch in "([«":
            depth += 1
        elif not inq and ch in ")]»":
            depth = max(0, depth - 1)
        if depth == 0 and not inq and text.startswith(sep, i):
            parts.append("".join(cur))
            cur = []
            i += len(sep)
            continue
        cur.append(ch)
        i += 1
    parts.append("".join(cur))
    return [p for p in parts if p.strip()]


def sentences(text):
    o = []
    for s in split_top(text, ". "):
        o.append(s)
    return o


KIND_RE = re.compile(r"(?i)\b(intent|confirmation|recall) questions?\b|\bcontested KNOWN DEFECT readings?\b")
QKIND = {"intent question": "intent", "confirmation question": "confirmation", "recall question": "recall",
         "contested KNOWN DEFECT reading": "reading"}
ITEM_RE = re.compile(r"\bP7-S1(?:29|30|32)(?: SQ\d(?: (?:and|to) SQ\d)?)?")


def kinds_in(text):
    o = []
    for m in KIND_RE.finditer(text):
        o.append(m.group(1).lower() if m.group(1) else "reading")
    return uniq(o)


def status_words(text):
    words = []
    for w in ["OPEN FOR RAMA", "OPEN QUESTION", "answered OPEN", "Rama answered OPEN", "treatment OPEN", "OPEN",
              "AGREED", "agreed", "neither accepted nor rejected", "neither approved nor rejected", "not approved",
              "unchanged", "UNKNOWN / NOT ESTABLISHED", "no treatment", "MATCH", "CLOSED", "RESOLVED",
              "D-55 (3)", "no answer required", "not re-asked", "context only"]:
        if re.search(r"(?<![A-Za-z])" + re.escape(w) + r"(?![A-Za-z])", text):
            words.append(w)
    # keep the longest forms only
    keep = []
    for w in words:
        if not any(w != v and w in v for v in words):
            keep.append(w)
    return keep


# ---------------------------------------------------------------------------------------------------------------
# AFR: findings rows, treatment-decision paragraphs and bullets
# ---------------------------------------------------------------------------------------------------------------
afr_rows = {}
td_s = lib.find_line(AFRL, "### A11 treatment decisions", A_S, A_E) - 1
fi_s = lib.find_line(AFRL, "### A11 findings", A_S, A_E) - 1
co_s = lib.find_line(AFRL, "### A11 counts", A_S, A_E) - 1
for i in range(fi_s, co_s):
    c = lib.split_row(AFRL[i])
    if c and len(c) == 15 and re.fullmatch(lib.ID_RE, c[0]):
        afr_rows[c[0]] = {"line": i + 1, "c13": c[12], "c14": c[13], "c15": c[14]}

for rid, r in afr_rows.items():
    m = re.search(r"batch (B\d\d) \(treatment decision, group (B\d\d-TG\d+)\)", r["c13"])
    r["batch"] = m.group(1) if m else None
    r["group"] = m.group(2) if m else None
    m2 = re.search(r"A11 batch (B\d\d), group (B\d\d-TG\d+), T1", r["c14"])
    r["batch14"] = m2.group(1) if m2 else None
    r["group14"] = m2.group(2) if m2 else None
    d = DATE.search(r["c13"])
    r["date"] = d.group(0) if d else None
    r["clauses"] = []
    for cl in split_top(r["c13"], "; "):
        ents = entries_in(cl)
        if not ents:
            continue
        eb = batches_in(cl)
        rc = uniq(REC.findall(cl))
        r["clauses"].append({"text": cl, "entries": ents, "batches": eb,
                             "batch": eb[0] if eb else r["batch"], "explicit": bool(eb),
                             "dates": DATE.findall(cl), "status": status_words(cl),
                             "context": bool(rc) and rid not in rc, "kinds": kinds_in(cl),
                             "items": ITEM_RE.findall(cl)})
    r["entries"] = uniq(e for cl in r["clauses"] if not cl["context"] for e in cl["entries"])
    r["ctx_entries"] = uniq(e for cl in r["clauses"] if cl["context"] for e in cl["entries"])

# paragraphs and bullets of "A11 treatment decisions"
afr_units = []  # each: kind ('para'/'bullet'), line, batch, batches, part, text, records(own), group
cur_batch = None
cur_part = None
cur_para_batches = []
for i in range(td_s + 1, fi_s):
    ln = AFRL[i]
    if not ln.strip():
        continue
    if ln.startswith("- **"):
        m = re.match(r"^- \*\*Group (B\d\d-TG\d+) — .*?\((\d+) findings?: ([^)]*)\)\.\*\*", ln)
        m2 = re.match(r"^- \*\*(" + lib.ID_RE + r") \(item \d+; group (B\d\d-TG\d+) — ", ln)
        if m:
            own = REC.findall(m.group(3))
            grp = m.group(1)
        elif m2:
            own = [m2.group(1)]
            grp = m2.group(2)
        else:
            own = []
            grp = None
        afr_units.append({"kind": "bullet", "line": i + 1, "batch": cur_batch, "batches": cur_para_batches,
                          "part": cur_part, "text": ln, "own": own, "group": grp})
        continue
    m = re.match(r"^Batch (B\d\d) of A11's issue discussion", ln)
    mp = re.match(r"^Part (AU\d) of A11's issue discussion", ln)
    if m:
        cur_batch = m.group(1)
        pm = PART.search(ln)
        cur_part = pm.group(1) if pm else None
        cur_para_batches = [cur_batch]
        afr_units.append({"kind": "para", "line": i + 1, "batch": cur_batch, "batches": [cur_batch],
                          "part": cur_part, "text": ln, "own": [], "group": None})
    elif mp:
        cur_batch = None
        cur_part = mp.group(1)
        head = ln.split(";")[0:3]
        cur_para_batches = batches_in(" ".join(head) + " " + ln[:400])
        afr_units.append({"kind": "para", "line": i + 1, "batch": None, "batches": cur_para_batches,
                          "part": cur_part, "text": ln, "own": [], "group": None})
    else:
        afr_units.append({"kind": "other", "line": i + 1, "batch": None, "batches": [], "part": None,
                          "text": ln, "own": [], "group": None})

# ---------------------------------------------------------------------------------------------------------------
# OIR: summary rows and entries
# ---------------------------------------------------------------------------------------------------------------
summ, ents = lib.parse_oir_a11(OIRL)
EIDS = sorted(set(summ) | set(ents))


def label_of(status):
    s = status.strip()
    m = re.match(r"^(History|Reading|Recollection): OPEN QUESTION", s)
    if m:
        return m.group(0)
    if s.startswith("OPEN FOR RAMA"):
        return "OPEN FOR RAMA"
    if s.startswith("OPEN"):
        return "OPEN"
    return short(s, 40)


oir = {}
for e in EIDS:
    d = {"id": e}
    c, line = summ.get(e, ([], None))
    d["sline"] = line
    d["c1"] = c[0 + 1] if len(c) > 1 else ""
    d["c2"] = c[2] if len(c) > 2 else ""
    d["c3"] = c[3] if len(c) > 3 else ""
    m = re.search(r"(after )?batch[- ](B\d\d)", d["c1"])
    d["batch_c1"] = (("after " if m.group(1) else "") + m.group(2)) if m else None
    d["batch_c2"] = (batches_in(d["c2"]) or [None])[0]
    d["date_c2"] = (DATE.findall(d["c2"]) or [None])[0]
    pm = PART.search(d["c2"])
    d["part_c2"] = pm.group(1) if pm else None
    rec_part = d["c1"].split("records:", 1)[1] if "records:" in d["c1"] else ""
    d["recs"] = uniq(REC.findall(rec_part))
    mm = re.search(r"MATCH, no batch: (.*)$", rec_part)
    d["match_recs"] = uniq(REC.findall(mm.group(1))) if mm else []
    q = re.search(r"(intent question|confirmation question|recall question|contested KNOWN DEFECT reading)"
                  r" ([A-Z0-9][A-Za-z0-9-]*)", d["c1"])
    d["qkind"] = q.group(1) if q else None
    d["qid"] = q.group(2) if q else None
    d["label_c3"] = label_of(d["c3"])
    dd = re.search(r"Rama answered OPEN, (\d{1,2}-[A-Z][a-z]{2}-\d{4})", d["c3"])
    d["ans_c3"] = dd.group(1) if dd else None
    en = ents.get(e)
    d["title"] = en["title"] if en else ""
    d["eline"] = en["line"] if en else None
    hm = re.match(r"^(?:Batch (B\d\d)|After batch (B\d\d))", d["title"])
    d["batch_head"] = (hm.group(1) or ("after " + hm.group(2))) if hm else None
    f = en["fields"] if en else {}
    d["fields"] = f
    raised = f.get("Raised with Rama", (None, ""))[1]
    d["batch_raised"] = (batches_in(raised) or [None])[0]
    d["date_raised"] = (DATE.findall(raised) or [None])[0]
    st = f.get("Status", (None, ""))[1]
    d["status_f"] = st
    d["label_f"] = label_of(st)
    dd = re.search(r"Rama answered OPEN, (\d{1,2}-[A-Z][a-z]{2}-\d{4})", st)
    d["ans_f"] = dd.group(1) if dd else None
    imp = f.get("Impact", (None, ""))[1]
    mi = re.search(r"Record IDs covered by this answer: (.*)$", imp)
    d["recs_impact"] = uniq(REC.findall(mi.group(1))) if mi else None
    # treatment clauses: summary (lower case) and field (upper case)
    d["treat_c3"] = []
    for m in re.finditer(r"treatment of ([^:]+?): T1, agreed", d["c3"]):
        d["treat_c3"].extend(REC.findall(m.group(1)))
    d["treat_f"] = {}
    for m in re.finditer(r"Treatment of ([^:]+?): T1, AGREED \((groups? [^)]*)\)", st):
        for r_ in REC.findall(m.group(1)):
            d["treat_f"][r_] = GROUP.findall(m.group(2))
    d["notreat_c3"] = re.findall(r"no treatment \((" + lib.ID_RE + r"): MATCH, not an issue\)", d["c3"])
    oir[e] = d

# Every OIR text unit of the A11 part (summary rows, entry fields, other lines), for mention searches
oir_units = []
for i in range(O_S, O_E):
    ln = OIRL[i]
    if ln.strip():
        oir_units.append((i + 1, ln))


def oir_entry_at(line):
    best = None
    for e in EIDS:
        el = oir[e]["eline"]
        if el and el <= line:
            if best is None or el > oir[best]["eline"]:
                best = e
    if best and line <= (ents[best]["end"] or ents[best]["line"]):
        return best
    return None


# ---------------------------------------------------------------------------------------------------------------
# TCR: fields of entry A11, split into sentences
# ---------------------------------------------------------------------------------------------------------------
tcr_sent = []  # (line, field, sentence)
for i in range(T_S, T_E):
    c = lib.split_row(TCRL[i])
    if not c or len(c) < 2 or c[0] in ("Field", "---") or set(c[0]) <= set("-"):
        continue
    for s in sentences(" | ".join(c[1:])):
        tcr_sent.append((i + 1, c[0], s))


def tcr_for_entry(e):
    o = []
    for (ln, fld, s) in tcr_sent:
        if e in entries_in(s):
            o.append((ln, fld, s))
    return o


# ---------------------------------------------------------------------------------------------------------------
W("C14 — CONSISTENCY ACROSS REGISTERS (status, batch, entry) — raw output of work/c14_registers.py")
W("Commit: %s. Register parts read (1-based lines): AFR %d-%d; OIR %d-%d; TCR %d-%d." %
  (lib.COMMIT_FULL, A_S + 1, A_E, O_S + 1, O_E, T_S + 1, T_E))
W("Within them: AFR treatment decisions %d-%d, findings rows %d-%d (%d rows), counts %d-%d; OIR summary rows %d, "
  "entries %d; TCR fields %s." % (td_s + 1, fi_s, min(r["line"] for r in afr_rows.values()),
                                   max(r["line"] for r in afr_rows.values()), len(afr_rows), co_s + 1, A_E,
                                   len(summ), len(ents), ", ".join(sorted(set(f for (_, f, _) in tcr_sent)))))
W("Quoted text is the registers' own; where an earlier topic's entry states its own treatment as partly agreed,")
W("that wording is shown as '<treatment as that entry records it>' (read it at the line given).")
W("")

# ---------------------------------------------------------------------------------------------------------------
# Section A: inventory of items named in each register's A11 part
# ---------------------------------------------------------------------------------------------------------------
W("=" * 100)
W("A. ITEMS NAMED IN EACH REGISTER'S A11 PART (by kind) AND THOSE NAMED IN MORE THAN ONE")
W("Rules: A11 records (FP|RQ|SB|XF|GT|SH|LC)-nn; A11 entries A11-nn ('A11-nn to A11-mm' expanded); batches B00-B22")
W("('Bnn to Bmm' expanded; B22's item numbers B1-B20 masked); deviations C-n ('C-n to C-m' expanded); STUDY items")
W("P7-S129/P7-S130/P7-S132; earlier topics' entries A01-nn to A10-nn; records observations RO-nn and CI-nn; AUDIT")
W("15.4 rows ('15.4 row(s) n, n to m and n').")
kinds = {"record": lambda t: REC.findall(t), "entry": entries_in, "batch": batches_in, "deviation": devs_in,
         "study": lambda t: STU.findall(t), "earlier": lambda t: EARLY.findall(t), "ro": lambda t: ROID.findall(t),
         "row154": lambda t: ["15.4 row %d" % k for k in rows154_in(t)]}
named = {k: {"AFR": {}, "OIR": {}, "TCR": {}} for k in kinds}
for reg, (L, s, e) in PARTS.items():
    for i in range(s, e):
        for k, f in kinds.items():
            for x in f(L[i]):
                named[k][reg].setdefault(x, []).append(i + 1)


def sortkey(x):
    m = re.match(r"^([A-Za-z0-9. -]*?)(\d+)$", x)
    return (m.group(1), int(m.group(2))) if m else (x, 0)


multi = {}
for k in kinds:
    allx = set(named[k]["AFR"]) | set(named[k]["OIR"]) | set(named[k]["TCR"])
    multi[k] = sorted([x for x in allx if sum(1 for r in ("AFR", "OIR", "TCR") if x in named[k][r]) > 1],
                      key=sortkey)
    W("")
    W("A.%s: named in AFR %d, OIR %d, TCR %d; in more than one register: %d (in all three: %d)" % (
        k, len(named[k]["AFR"]), len(named[k]["OIR"]), len(named[k]["TCR"]), len(multi[k]),
        sum(1 for x in allx if all(x in named[k][r] for r in ("AFR", "OIR", "TCR")))))
    for x in multi[k]:
        W("  %s | %s" % (x, " ; ".join("%s %d (lines %s)" % (r, len(named[k][r][x]),
                                                                ",".join(str(v) for v in uniq(named[k][r][x])[:12])
                                                                + ("..." if len(uniq(named[k][r][x])) > 12 else ""))
                                         for r in ("AFR", "OIR", "TCR") if x in named[k][r])))
    only = sorted([x for x in allx if x not in multi[k]], key=sortkey)
    W("  named in one register only (%d): %s" % (len(only), ", ".join(
        "%s(%s)" % (x, [r for r in ("AFR", "OIR", "TCR") if x in named[k][r]][0]) for x in only)))
W("")
# contexts of B10-B20 tokens kept as batches in the OIR's B22 entries (to show that the masking is right)
W("A.check: B10-B20 tokens kept as batch IDs inside the OIR entries A11-62 to A11-84 (context, 60 characters):")
nchk = 0
for i in range(O_S, O_E):
    e = oir_entry_at(i + 1)
    in_b22 = (e and int(e[4:]) >= 62) or re.match(r"^\| A11-(6[2-9]|7\d|8[0-4]) \|", OIRL[i])
    if not in_b22:
        continue
    t = OIRL[i]
    for p in ITEM_MASKS:
        t = p.sub(" ", t)
    for m in re.finditer(r"\bB(1\d|20)\b", t):
        W("  line %d: ...%s..." % (i + 1, t[max(0, m.start() - 40):m.end() + 20]))
        nchk += 1
W("  (%d kept)" % nchk)
W("")

# ---------------------------------------------------------------------------------------------------------------
# Section B: the 84 A11 entries — OIR's own descriptions, the AFR's and the TCR's
# ---------------------------------------------------------------------------------------------------------------
W("=" * 100)
W("B. A11 ENTRIES A11-01 TO A11-84: BATCH, DATE, QUESTION AND STATUS AS EACH REGISTER DESCRIBES THEM")
W("OIR: summary row (cell 1 batch; cell 2 date, part, batch; cell 3 status label and answer date), entry heading")
W("(batch), entry fields 'Raised with Rama' (date, batch) and 'Status' (label, answer date). AFR: every mention")
W("(findings row cell 13 clause: the clause's own batch if it names one, else the row's batch; bullet or")
W("paragraph of 'A11 treatment decisions': the clause's own batch if any, else the paragraph's batch(es)). TCR:")
W("every sentence naming the entry (ranges expanded): its batches, dates and status words.")
W("")
W("A mention is 'context' when it stands in a bullet after 'Earlier register entries it touches' (or in a clause")
W("saying 'context only'), or in a findings-row clause that names other records but not the row's own record (for")
W("example LC-05's 'beside it, part AU1's recall question AU1-Q4 on FP-16'). For a mention whose clause names no")
W("batch but names a STUDY item (P7-S129, P7-S130, P7-S132 SQn), the batch is compared through the item: the OIR")
W("entry must name that item. Records are compared only for findings-row and bullet mentions that are not context.")
W("The OPEN word is looked for in the whole sentence of the mention. The question kind (intent, confirmation,")
W("recall, contested reading) is compared for findings-row clauses and for bullet clauses that name one entry only.")
W("")
entry_diffs = []
entry_notes = []
afr_mentions = {e: [] for e in EIDS}
# AFR mentions from rows
for rid in sorted(afr_rows, key=lambda x: afr_rows[x]["line"]):
    r = afr_rows[rid]
    for cl in r["clauses"]:
        for e in cl["entries"]:
            afr_mentions.setdefault(e, []).append(
                {"where": "row %s line %d" % (rid, r["line"]), "unit": "row",
                 "batches": cl["batches"] or ([r["batch"]] if r["batch"] else []),
                 "explicit": cl["explicit"], "status": cl["status"],
                 "dates": cl["dates"] or ([r["date"]] if r["date"] else []), "text": cl["text"],
                 "sentence": cl["text"], "recs": uniq(REC.findall(cl["text"])) or [rid], "row": rid,
                 "context": cl["context"], "kinds": cl["kinds"], "items": cl["items"]})
# AFR mentions from paragraphs and bullets (sentence/clause level)
for u in afr_units:
    tx = u["text"]
    ctx_at = tx.find("Earlier register entries it touches") if u["kind"] == "bullet" else -1
    pos = 0
    for s in (sentences(tx) if u["kind"] != "other" else [tx]):
        spos = tx.find(s, pos)
        if spos >= 0:
            pos = spos
        for t in split_top(s, "; "):
            es = entries_in(t)
            if not es:
                continue
            eb = batches_in(t)
            ctx = (ctx_at >= 0 and spos >= ctx_at) or ("context only" in t)
            for e in es:
                afr_mentions.setdefault(e, []).append(
                    {"where": "%s line %d" % (u["kind"], u["line"]), "unit": u["kind"],
                     "batches": eb or u["batches"] or ([u["batch"]] if u["batch"] else []), "explicit": bool(eb),
                     "status": status_words(t), "dates": DATE.findall(t), "text": t, "sentence": s,
                     "recs": uniq(REC.findall(t)), "row": None, "context": ctx, "kinds": kinds_in(t),
                     "items": ITEM_RE.findall(t)})
# any other AFR line in the A11 part naming an entry (header lines, counts)
covered = set([afr_rows[r]["line"] for r in afr_rows] + [u["line"] for u in afr_units])
for i in range(A_S, A_E):
    if (i + 1) in covered:
        continue
    for s in sentences(AFRL[i]):
        for t in split_top(s, "; "):
            for e in entries_in(t):
                afr_mentions.setdefault(e, []).append(
                    {"where": "line %d" % (i + 1), "unit": "other", "batches": batches_in(t),
                     "explicit": bool(batches_in(t)), "status": status_words(t), "dates": DATE.findall(t),
                     "text": t, "sentence": s, "recs": uniq(REC.findall(t)), "row": None, "context": False,
                     "kinds": kinds_in(t), "items": ITEM_RE.findall(t)})

for e in EIDS:
    d = oir[e]
    b = d["batch_c2"] or d["batch_c1"]
    W("%s | OIR summary line %s: c1 batch %s, question %s %s, records [%s]%s; c2 %s %s batch %s; c3 label '%s', "
      "answered %s" % (e, d["sline"], d["batch_c1"], d["qkind"], d["qid"], ", ".join(d["recs"]),
                       (" (MATCH, no batch: %s)" % ", ".join(d["match_recs"])) if d["match_recs"] else "",
                       d["date_c2"], d["part_c2"] or "-", d["batch_c2"], d["label_c3"], d["ans_c3"]))
    W("       OIR entry line %s: heading batch %s; Raised with Rama: %s batch %s; Status label '%s', answered %s;"
      " Impact records [%s]" % (d["eline"], d["batch_head"], d["date_raised"], d["batch_raised"], d["label_f"],
                                d["ans_f"], ", ".join(d["recs_impact"]) if d["recs_impact"] is not None else "-"))
    diffs = []
    # within the OIR
    bset = set(x for x in [d["batch_c1"], d["batch_c2"], d["batch_head"], d["batch_raised"]] if x)
    bnorm = set(x.replace("after ", "") for x in bset)
    if len(bnorm) > 1:
        diffs.append("OIR batches differ among summary/heading/field: %s" % sorted(bset))
    if d["label_c3"] != d["label_f"]:
        diffs.append("OIR status label: summary '%s' vs field '%s'" % (d["label_c3"], d["label_f"]))
    if d["ans_c3"] != d["ans_f"]:
        diffs.append("OIR answer date: summary %s vs field %s" % (d["ans_c3"], d["ans_f"]))
    if d["date_c2"] != d["date_raised"]:
        diffs.append("OIR raised date: summary %s vs field %s" % (d["date_c2"], d["date_raised"]))
    if d["recs_impact"] is not None and set(d["recs_impact"]) != set(d["recs"]):
        diffs.append("OIR records: summary [%s] vs Impact [%s]" % (", ".join(d["recs"]),
                                                                    ", ".join(d["recs_impact"])))
    # AFR
    ms = afr_mentions.get(e, [])
    W("       AFR: %d mention(s)" % len(ms))
    qk = QKIND.get(d["qkind"]) if d["qkind"] else None
    for mt in ms:
        how = "unit"
        if mt["explicit"]:
            ok_b = (b in mt["batches"]) if b else None
            how = "named"
        elif mt["items"]:
            ok_b = any(it.split(" ")[0] in d["c1"] and (" SQ" not in it or it.split(" ")[1] in d["c1"]
                                                         or " and " in it or " to " in it) for it in mt["items"])
            how = "item %s" % mt["items"]
        elif mt["context"]:
            ok_b = None
            how = "context"
        else:
            ok_b = (b in mt["batches"]) if (b and mt["batches"]) else None
        rec_ok = None
        if mt["unit"] in ("row", "bullet") and not mt["context"] and mt["recs"] and (d["recs"] or d["match_recs"]):
            rec_ok = bool(set(mt["recs"]) & (set(d["recs"]) | set(d["match_recs"])))
        kind_ok = None
        if qk and mt["kinds"] and not mt["context"] and (
                mt["unit"] == "row" or (mt["unit"] == "bullet" and len(entries_in(mt["text"])) == 1)):
            kind_ok = qk in mt["kinds"]
        W("         - %s%s: batches %s (%s); status words %s; dates %s; records named %s; kinds %s; batch %s; "
          "record %s; kind %s" % (
              mt["where"], " [context]" if mt["context"] else "", mt["batches"], how, mt["status"],
              uniq(mt["dates"]), mt["recs"], mt["kinds"], {True: "SAME", False: "DIFF", None: "n/a"}[ok_b],
              {True: "SAME", False: "DIFF", None: "n/a"}[rec_ok], {True: "SAME", False: "DIFF", None: "n/a"}[kind_ok]))
        if ok_b is False:
            diffs.append("AFR %s gives batch(es) %s (%s); OIR batch %s" % (mt["where"], mt["batches"], how, b))
        if rec_ok is False:
            diffs.append("AFR %s names records %s; OIR records [%s]" % (mt["where"], mt["recs"],
                                                                        ", ".join(d["recs"] + d["match_recs"])))
        if kind_ok is False:
            diffs.append("AFR %s calls the question %s; OIR summary: %s %s" % (mt["where"], mt["kinds"],
                                                                              d["qkind"], d["qid"]))
        if "OPEN" not in mt["sentence"]:
            diffs.append("AFR %s: no OPEN word in the sentence: %s" % (mt["where"], short(mt["sentence"], 160)))
    # TCR
    ts = tcr_for_entry(e)
    W("       TCR: %d sentence(s)" % len(ts))
    for (ln, fld, s) in ts:
        tb = batches_in(s)
        sw = status_words(s)
        if b and b.startswith("after "):
            if ("after batch " + b[6:]) in s:
                okb = True
            else:
                okb = None
                if "step 9" in s:
                    entry_notes.append((e, "TCR line %d (%s) describes %s by its stage, not by a batch: '%s'; "
                                           "the OIR: '%s'" % (ln, fld, e, short(s, 150), short(d["c1"], 150))))
        else:
            okb = (b in tb) if b else None
        st_ok = ("OPEN" in s) or ("neither accepted nor rejected" in s and "neither accepted nor rejected" in
                                                                         (d["c3"] + " " + d["status_f"]))
        W("         - line %d (%s): batches %s; dates %s; status words %s; batch %s; status %s" % (
            ln, fld, tb, uniq(DATE.findall(s)), sw,
            {True: "SAME (named)", False: "NOT NAMED", None: "n/a (stage)"}[okb],
            "SAME" if st_ok else "DIFF"))
        if okb is False:
            diffs.append("TCR line %d (%s) does not name batch %s in the sentence naming %s: %s" % (
                ln, fld, b, e, short(s, 200)))
        if not st_ok:
            diffs.append("TCR line %d (%s): no OPEN word (nor the OIR's own status words) in the sentence naming %s"
                         % (ln, fld, e))
    if not ts:
        diffs.append("TCR: no sentence names %s" % e)
    W("       => %s" % ("SAME" if not diffs else "DIFFERENCES: " + " || ".join(diffs)))
    for x in diffs:
        entry_diffs.append((e, x))
W("")
W("B.summary: %d entries; entries with a difference: %d; differences: %d" % (
    len(EIDS), len(set(e for e, _ in entry_diffs)), len(entry_diffs)))
for e, x in entry_diffs:
    W("  %s: %s" % (e, x))
W("B.notes (%d):" % len(entry_notes))
for e, x in entry_notes:
    W("  %s: %s" % (e, x))
nctx = sum(1 for e in EIDS for mt in afr_mentions.get(e, []) if mt["context"])
W("B.context: %d AFR mentions of A11 entries are context mentions (listed above with [context]); of them, naming"
  " an entry whose OIR records do not list the record concerned (the records named in the clause; if none, the"
  " bullet's or row's own record):" % nctx)
for e in EIDS:
    for mt in afr_mentions.get(e, []):
        if not mt["context"]:
            continue
        if mt["recs"]:
            own = mt["recs"]
        elif mt["row"]:
            own = [mt["row"]]
        else:
            ln_ = int(mt["where"].split()[-1])
            own = [u for u in afr_units if u["line"] == ln_][0]["own"]
        miss = [r_ for r_ in own if r_ not in oir[e]["recs"] and r_ not in oir[e]["match_recs"]]
        if miss:
            W("  %s: AFR %s (record(s) %s): '%s'; OIR %s records [%s]" % (
                e, mt["where"], ", ".join(miss), short(mt["text"], 200), e,
                ", ".join(oir[e]["recs"] + oir[e]["match_recs"])))
W("")
# ---------------------------------------------------------------------------------------------------------------
# Section B2: every mention of a recall question, and the question kind of A11-30 (Q3b)
# ---------------------------------------------------------------------------------------------------------------
W("B2. EVERY 'recall question(s)' MENTION IN THE THREE A11 PARTS (clause, records and entries named)")
for reg in ("AFR", "OIR", "TCR"):
    L, s0, e0 = PARTS[reg]
    for i in range(s0, e0):
        if "recall question" not in L[i]:
            continue
        for s in sentences(L[i]):
            for t in split_top(s, "; "):
                if "recall question" in t:
                    W("  %s line %d: records %s; entries %s: %s" % (reg, i + 1, uniq(REC.findall(t)), entries_in(t),
                                                                  short(t, 260)))
W("  Questions named in the OIR summary as recall questions: %s" % ", ".join(
    "%s %s (records %s)" % (e, oir[e]["qid"], ", ".join(oir[e]["recs"])) for e in EIDS if oir[e]["qkind"] ==
    "recall question"))
W("  A11-30 in the OIR: summary cell 1 '%s'; status label '%s'; heading '%s'" % (
    short(oir["A11-30"]["c1"], 120), oir["A11-30"]["label_c3"], short(oir["A11-30"]["title"], 100)))
W("")

# ---------------------------------------------------------------------------------------------------------------
# Section C: A11 records named in more than one register
# ---------------------------------------------------------------------------------------------------------------
W("=" * 100)
W("C. A11 RECORDS NAMED IN MORE THAN ONE REGISTER: ENTRY, BATCH, GROUP AND STATUS")
W("AFR row: status (cell 15), batch and group (cells 13 and 14), entries (cell 13 clauses). AFR bullets: the")
W("treatment-decision bullet(s) whose own records include the record (group, batch). OIR: the entries whose summary")
W("row lists the record after 'records:' (with MATCH, also, with, linked); groups from the entries' Status fields;")
W("treatment words from the summary status cells. TCR: the sentences naming the record.")
W("")
rec_oir = {}
for e in EIDS:
    for r_ in oir[e]["recs"]:
        rec_oir.setdefault(r_, []).append(e)
rec_diffs = []
B22E = set("A11-%02d" % k for k in range(62, 85))
for rid in multi["record"]:
    row = afr_rows.get(rid)
    bul = [u for u in afr_units if u["kind"] == "bullet" and rid in u["own"]]
    oes = rec_oir.get(rid, [])
    tss = [(ln, fld, s) for (ln, fld, s) in tcr_sent if rid in REC.findall(s)]
    diffs = []
    notes = []
    if row:
        W("%s | AFR row line %d: status '%s'; batch %s group %s (cell 14: %s %s); entries %s%s" % (
            rid, row["line"], row["c15"], row["batch"], row["group"], row["batch14"], row["group14"],
            row["entries"], ("; context clause entries %s" % row["ctx_entries"]) if row["ctx_entries"] else ""))
    else:
        W("%s | AFR: no findings row (named at AFR lines %s)" % (
            rid, ",".join(str(v) for v in uniq(named["record"]["AFR"].get(rid, [])))))
    for u in bul:
        W("       AFR bullet line %d: batch %s, group %s" % (u["line"], u["batch"], u["group"]))
        if row and (u["group"] != row["group"] or u["batch"] != row["batch"]):
            diffs.append("AFR bullet line %d group/batch %s/%s vs row %s/%s" % (u["line"], u["group"], u["batch"],
                                                                                row["group"], row["batch"]))
    for e in oes:
        d = oir[e]
        tf = d["treat_f"].get(rid)
        kind = "MATCH" if rid in d["match_recs"] else "record"
        W("       OIR %s (summary line %s): %s; batch %s; question %s %s; status '%s'; treatment in summary: %s; "
          "group in Status field: %s" % (e, d["sline"], kind, d["batch_c2"] or d["batch_c1"], d["qkind"], d["qid"],
                                         d["label_c3"], "T1, agreed" if rid in d["treat_c3"] else (
                                             "no treatment (MATCH)" if rid in d["notreat_c3"] else "-"),
                                         tf if tf is not None else "-"))
    for (ln, fld, s) in tss:
        W("       TCR line %d (%s): %s" % (ln, fld, short(s, 260)))
    # comparisons
    if row:
        ro = set(row["entries"])
        oo = set(oes)
        if row["batch14"] != row["batch"] or row["group14"] != row["group"]:
            diffs.append("AFR cells 13/14 batch-group %s/%s vs %s/%s" % (row["batch"], row["group"],
                                                                         row["batch14"], row["group14"]))
        only_afr = sorted(ro - oo)
        only_oir = sorted(oo - ro)
        for e in only_afr:
            diffs.append("AFR row names %s; that OIR entry's records do not list %s (OIR records of %s: [%s])" % (
                e, rid, e, ", ".join(oir[e]["recs"]) if e in oir else "no such entry"))
        for e in only_oir:
            if e in B22E:
                notes.append("OIR %s (batch B22 or after) lists %s; the AFR row does not name it" % (e, rid))
            else:
                diffs.append("OIR %s lists %s; the AFR row does not name %s" % (e, rid, e))
        for e in row["ctx_entries"]:
            notes.append("AFR row context clause names %s (OIR records of %s: [%s])" % (
                e, e, ", ".join(oir[e]["recs"]) if e in oir else "no such entry"))
        for cl in row["clauses"]:
            for e in cl["entries"]:
                if e not in oir:
                    continue
                ob = oir[e]["batch_c2"] or oir[e]["batch_c1"]
                if cl["batch"] != ob:
                    diffs.append("AFR row clause gives %s batch %s; OIR batch %s" % (e, cl["batch"], ob))
                elif cl["explicit"] and ob != row["batch"]:
                    notes.append("%s: OIR batch %s differs from the row's batch %s and the AFR clause names it: "
                                 "'%s'" % (e, ob, row["batch"], short(cl["text"], 150)))
                if "OPEN" not in cl["text"]:
                    diffs.append("AFR row clause for %s has no OPEN word" % e)
                qk = QKIND.get(oir[e]["qkind"]) if oir[e]["qkind"] else None
                if qk and cl["kinds"] and qk not in cl["kinds"]:
                    diffs.append("question kind: AFR row clause calls %s's question %s (\"%s\"); OIR %s summary: "
                                 "\"%s %s\"" % (e, cl["kinds"], short(cl["text"], 90), e, oir[e]["qkind"],
                                                oir[e]["qid"]))
        for e in oes:
            d = oir[e]
            tf = d["treat_f"].get(rid)
            if tf is not None and row["group"] and row["group"] not in tf:
                diffs.append("OIR %s Status field group %s vs AFR row group %s" % (e, tf, row["group"]))
            if rid in d["treat_c3"] and row["c15"] != "AGREED":
                diffs.append("OIR %s summary 'T1, agreed' vs AFR status '%s'" % (e, row["c15"]))
            if row["c15"].startswith("UNKNOWN") and e not in B22E:
                unk_c1 = "UNKNOWN / NOT ESTABLISHED" in d["c1"]
                unk_f = bool(re.search(re.escape(rid) + r"[^.;]{0,40}UNKNOWN / NOT ESTABLISHED", d["status_f"]))
                imp = d["fields"].get("Impact", (None, ""))[1]
                unk_i = bool(re.search(re.escape(rid) + r"[^.;]{0,40}UNKNOWN / NOT ESTABLISHED", imp))
                if not (unk_c1 or unk_f):
                    diffs.append("AFR status UNKNOWN; OIR %s says UNKNOWN / NOT ESTABLISHED for %s in neither the "
                                 "summary cell 1 nor the Status field" % (e, rid))
                elif not unk_c1:
                    notes.append("OIR %s: the Status field (%s) and Impact (%s) say %s is UNKNOWN / NOT ESTABLISHED"
                                 " with no treatment; the summary row's cell 1 lists it among the records without "
                                 "that label" % (e, "yes" if unk_f else "no", "yes" if unk_i else "no", rid))
            if row["c15"] == "AGREED" and e not in B22E and rid not in d["treat_c3"] and tf is None:
                notes.append("OIR %s names no treatment for %s in its status (row status AGREED)" % (e, rid))
    else:
        for e in oes:
            d = oir[e]
            if rid in d["match_recs"] or rid in d["notreat_c3"]:
                notes.append("OIR %s: %s as MATCH (no AFR row: MATCH records are not entered)" % (
                    e, rid))
            elif e in B22E:
                notes.append("OIR %s (batch B22 or after) names %s (no AFR row)" % (e, rid))
            else:
                diffs.append("OIR %s lists %s as a record, and the AFR has no row for it" % (e, rid))
    for x in notes:
        W("       note: %s" % x)
    W("       => %s" % ("SAME" if not diffs else "DIFFERENCES: " + " || ".join(diffs)))
    for x in diffs:
        rec_diffs.append((rid, x))
W("")
W("C.summary: records named in more than one register: %d (AFR+OIR %d, AFR+TCR %d, OIR+TCR %d, all three %d); "
  "records with a difference: %d; differences: %d" % (
      len(multi["record"]),
      sum(1 for x in multi["record"] if x in named["record"]["AFR"] and x in named["record"]["OIR"]),
      sum(1 for x in multi["record"] if x in named["record"]["AFR"] and x in named["record"]["TCR"]),
      sum(1 for x in multi["record"] if x in named["record"]["OIR"] and x in named["record"]["TCR"]),
      sum(1 for x in multi["record"] if all(x in named["record"][r] for r in ("AFR", "OIR", "TCR"))),
      len(set(r for r, _ in rec_diffs)), len(rec_diffs)))
for r_, x in rec_diffs:
    W("  %s: %s" % (r_, x))
W("")
# the other direction: every A11 record listed by an OIR entry A11-01 to A11-61, with or without an AFR row
W("C.reverse: records listed by OIR entries A11-01 to A11-61 (summary 'records:') against the AFR rows")
nrev = 0
for e in EIDS:
    if e in B22E:
        continue
    for r_ in oir[e]["recs"]:
        row = afr_rows.get(r_)
        if row is None:
            st = "MATCH (no row)" if (r_ in oir[e]["match_recs"] or r_ in oir[e]["notreat_c3"]) else "NO ROW"
        else:
            st = "row names %s: %s" % (e, "YES" if e in row["entries"] else "NO")
        W("  %s %s: %s" % (e, r_, st))
        nrev += 1
W("  (%d pairs)" % nrev)
W("")


def rec_batch(r_):
    """The batch the AFR gives a record: its row's treatment batch; for an UNKNOWN row, the batch its cell 13
    names; None for a record without a row."""
    row = afr_rows.get(r_)
    if not row:
        return None
    if row["batch"]:
        return row["batch"]
    bb = batches_in(row["c13"])
    return bb[0] if bb else None


W("C.annot: every '<record> (Bnn)', '<record> in Bnn' and '<record>, already treated in Bnn' in the three A11 parts")
W("against the batch the AFR row gives the record (UNKNOWN rows: the batch their cell 13 names; MATCH records: the")
W("batch of the OIR entries listing them, if any)")
ann_diffs = []
nann = 0
ANN = re.compile(r"\b(" + lib.ID_RE + r")(?: \(| in |, already treated in )(B\d\d)\b")
for reg in ("AFR", "OIR", "TCR"):
    L, s0, e0 = PARTS[reg]
    for i in range(s0, e0):
        for m in ANN.finditer(L[i]):
            r_, bb = m.group(1), m.group(2)
            rb = rec_batch(r_)
            src = "AFR row"
            if rb is None:
                ob = uniq((oir[e]["batch_c2"] or oir[e]["batch_c1"]) for e in rec_oir.get(r_, []) if e not in B22E)
                rb = ob[0] if len(ob) == 1 else (ob if ob else None)
                src = "OIR entries"
            ok = (bb == rb) if isinstance(rb, str) else (bb in rb if rb else None)
            nann += 1
            if ok is not True:
                ann_diffs.append((reg, i + 1, r_, bb, rb, src, L[i][max(0, m.start() - 60):m.end() + 40]))
            if reg != "AFR" or ok is not True:
                W("  %s line %d: %s %s; %s batch %s: %s" % (reg, i + 1, r_, bb, src, rb,
                                                          {True: "SAME", False: "DIFF", None: "n/a"}[ok]))
W("  (%d annotations; AFR annotations that agree are counted, not listed; not agreeing: %d)" % (nann, len(ann_diffs)))
for (reg, ln, r_, bb, rb, src, ctx) in ann_diffs:
    W("    %s line %d: %s given %s, %s batch %s: ...%s..." % (reg, ln, r_, bb, src, rb, lib.norm_ws(ctx)))
W("")
W("C.tcr: each TCR sentence naming an A11 record: the batches it names against the record's batch")
tcr_rec_diffs = []
for (ln, fld, s) in tcr_sent:
    for r_ in uniq(REC.findall(s)):
        rb = rec_batch(r_)
        if rb is None:
            ob = uniq((oir[e]["batch_c2"] or oir[e]["batch_c1"]) for e in rec_oir.get(r_, []) if e not in B22E)
            rbs = ob
        else:
            rbs = [rb]
        # precise form: 'batch Bnn (... <record> ...)'
        prec = None
        for m in re.finditer(r"\bbatch (B\d\d) \(", s):
            depth = 0
            for j in range(m.end() - 1, len(s)):
                if s[j] == "(":
                    depth += 1
                elif s[j] == ")":
                    depth -= 1
                    if depth == 0:
                        if r_ in s[m.end():j]:
                            prec = m.group(1)
                        break
        tb = batches_in(s)
        if prec:
            ok = prec in rbs
            how = "named in 'batch %s (...)'" % prec
        else:
            ok = bool(set(rbs) & set(tb)) if tb else None
            how = "sentence batches %s" % tb
        W("  line %d (%s): %s, record's batch %s; %s: %s" % (ln, fld, r_, rbs, how,
                                                            {True: "SAME", False: "DIFF", None: "n/a"}[ok]))
        if ok is False:
            tcr_rec_diffs.append((ln, fld, r_, rbs, how, short(s, 200)))
W("  not agreeing: %d" % len(tcr_rec_diffs))
for x in tcr_rec_diffs:
    W("    line %d (%s): %s %s; %s: %s" % x)
W("")

# ---------------------------------------------------------------------------------------------------------------
# Section D: batches
# ---------------------------------------------------------------------------------------------------------------
W("=" * 100)
W("D. BATCHES B00 TO B22: DATE AND PART AS EACH REGISTER DESCRIBES THEM")
W("AFR: the batch paragraph's first date and part; the findings rows of the batch (cell 13 dates). OIR: the")
W("summary rows whose cell 2 names the batch (dates, parts) and the Source line. TCR: the sentences of Status (206)")
W("and Issues raised with Rama (210) that name the batch. A TCR sentence's batch date is the date of 'answered by")
W("Rama on <date>' (Status) or of 'Step 8, part AUn, <date>' / 'Step 8, batch Bnn, <date>' (Issues raised); its")
W("part is the first 'part AUn' / 'Part AUn'. A sentence that names more than five batches (the step-8 plan) or no")
W("batch date is listed and not compared.")
W("")
bat_diffs = []
TB_DATE = re.compile(r"answered by Rama on (\d{1,2}-[A-Z][a-z]{2}-\d{4})|^Step 8, (?:part AU\d|batch B\d\d), "
                     r"(\d{1,2}-[A-Z][a-z]{2}-\d{4})")
TB_PART = re.compile(r"\b[Pp]art (AU\d)\b")
for k in range(0, 23):
    bid = "B%02d" % k
    para = [u for u in afr_units if u["kind"] == "para" and u["batch"] == bid]
    pdate = (DATE.findall(para[0]["text"]) or [None])[0] if para else None
    ppart = para[0]["part"] if para else None
    rdates = uniq(r["date"] for r in afr_rows.values() if r["batch"] == bid)
    nrows = sum(1 for r in afr_rows.values() if r["batch"] == bid)
    oents = [e for e in EIDS if (oir[e]["batch_c2"] == bid)]
    odates = uniq(oir[e]["date_c2"] for e in oents)
    oparts = uniq(oir[e]["part_c2"] for e in oents if oir[e]["part_c2"])
    tsents = [(ln, fld, s) for (ln, fld, s) in tcr_sent if bid in batches_in(s) and fld in (
        "Status", "Issues raised with Rama")]
    W("%s | AFR paragraph line %s: date %s, part %s; rows %d, row dates %s | OIR entries %s: dates %s, parts %s" % (
        bid, para[0]["line"] if para else "-", pdate, ppart, nrows, rdates,
        (oents[0] + " to " + oents[-1] + " (%d)" % len(oents)) if oents else "none", odates, oparts or "-"))
    diffs = []
    dates_all = set([x for x in [pdate] + rdates + odates if x])
    for (ln, fld, s) in tsents:
        nb = len(batches_in(s))
        dm = TB_DATE.search(s.strip())
        tdate = (dm.group(1) or dm.group(2)) if dm else None
        pm = TB_PART.search(s)
        tpart = pm.group(1) if pm else None
        if nb > 5 or not tdate:
            W("       TCR line %d (%s): not compared (%s): %s" % (
                ln, fld, "names %d batches" % nb if nb > 5 else "no batch date", short(s, 160)))
            continue
        W("       TCR line %d (%s): batch date %s, part %s: %s" % (ln, fld, tdate, tpart, short(s, 160)))
        if dates_all and tdate not in dates_all:
            diffs.append("TCR line %d date %s vs AFR/OIR dates %s" % (ln, tdate, sorted(dates_all)))
        if ppart and tpart and ppart != tpart:
            diffs.append("TCR line %d part %s vs AFR part %s" % (ln, tpart, ppart))
    if len(dates_all) > 1:
        diffs.append("AFR/OIR dates differ: %s" % sorted(dates_all))
    if ppart and oparts and set(oparts) != {ppart}:
        diffs.append("OIR parts %s vs AFR part %s" % (oparts, ppart))
    W("       => %s" % ("SAME" if not diffs else "DIFFERENCES: " + " || ".join(diffs)))
    for x in diffs:
        bat_diffs.append((bid, x))
W("")
W("D.summary: batches with a difference: %d; differences: %d" % (len(set(b for b, _ in bat_diffs)), len(bat_diffs)))
for b_, x in bat_diffs:
    W("  %s: %s" % (b_, x))
W("")

# ---------------------------------------------------------------------------------------------------------------
# Section E: deviations, STUDY items, AUDIT 15.4 rows, records observations, earlier topics' entries
# ---------------------------------------------------------------------------------------------------------------
W("=" * 100)
W("E. OTHER ITEMS NAMED IN MORE THAN ONE REGISTER")
W("")


def mentions(reg, finder, x, unit="clause"):
    L, s, e = PARTS[reg]
    o = []
    for i in range(s, e):
        if x not in finder(L[i]):
            continue
        if reg == "TCR":
            c = lib.split_row(L[i])
            fld = c[0] if c else ""
            for snt in sentences(" | ".join(c[1:]) if c else L[i]):
                if x in finder(snt):
                    o.append((i + 1, fld, snt))
        else:
            for snt in sentences(L[i]):
                for cl in split_top(snt, "; "):
                    if x in finder(cl):
                        o.append((i + 1, "", cl))
    return o


W("E.1 Deviations C-1 to C-39 (AFR names none). For each: the OIR entries whose summary row lists it after")
W("'records:', every OIR and TCR clause naming it (by range), and the status words of each.")
dev_rows = []
for k in range(1, 40):
    x = "C-%d" % k
    oe = [e for e in EIDS if x in devs_in(oir[e]["c1"].split("records:", 1)[-1] if "records:" in oir[e]["c1"]
                                          else "")]
    om = mentions("OIR", devs_in, x)
    tm = mentions("TCR", devs_in, x)
    am = mentions("AFR", devs_in, x)
    ow = uniq(w for (_, _, c) in om for w in status_words(c))
    tw = uniq(w for (_, _, c) in tm for w in status_words(c))
    W("  %s | OIR entries (records) %s; OIR clauses %d at lines %s, status words %s | TCR clauses %d at lines %s, "
      "status words %s | AFR clauses %d" % (x, oe or "-", len(om), uniq(ln for (ln, _, _) in om), ow, len(tm),
                                            uniq(ln for (ln, _, _) in tm), tw, len(am)))
    dev_rows.append((x, oe, om, tm))
W("  Clause texts for C-1, C-18, C-19, C-37, C-38 and C-39 (each register):")
for (x, oe, om, tm) in dev_rows:
    if x not in ("C-1", "C-18", "C-19", "C-37", "C-38", "C-39"):
        continue
    for (ln, fld, c) in om:
        W("    %s OIR line %d (%s): %s" % (x, ln, oir_entry_at(ln) or "summary/part text", short(c, 330)))
    for (ln, fld, c) in tm:
        W("    %s TCR line %d (%s): %s" % (x, ln, fld, short(c, 330)))
W("")

W("E.2 STUDY items P7-S129, P7-S130, P7-S132 (with SQ1 to SQ3): entry and batch in each register")
for x in ["P7-S129", "P7-S130", "P7-S132"]:
    oe = [e for e in EIDS if x in oir[e]["c1"]]
    W("  %s | OIR entries naming it in summary cell 1: %s" % (x, ", ".join(
        "%s (%s; batch %s; '%s')" % (e, short(oir[e]["c1"].split(";")[0], 60), oir[e]["batch_c2"] or
                                     oir[e]["batch_c1"], oir[e]["label_c3"]) for e in oe)))
    # AFR rows: "the STUDY item that its "Depends on" field names, <item>[ SQn], was raised in batch B00 ... (A11-nn)"
    pairs = {}
    for rid, r in afr_rows.items():
        for cl in r["clauses"]:
            m = re.search(r"names, (P7-S1\d\d(?: SQ\d)?), was raised in batch (B\d\d) on (\S+) and answered OPEN",
                          cl["text"])
            if m and m.group(1).startswith(x):
                key = (m.group(1), m.group(2), m.group(3), tuple(cl["entries"]))
                pairs.setdefault(key, []).append(rid)
    for key in sorted(pairs):
        item, bt, dt, es = key
        ok = all((oir[e]["batch_c2"] == bt and item in oir[e]["c1"]) for e in es if e in oir)
        W("    AFR rows: '%s, was raised in batch %s on %s and answered OPEN (%s)': %d rows (%s); OIR: %s" % (
            item, bt, dt.rstrip(","), ", ".join(es), len(pairs[key]), ", ".join(sorted(pairs[key])),
            "SAME (entry names the item, batch %s)" % bt if ok else "DIFF"))
    for (ln, fld, s) in mentions("TCR", lambda t: STU.findall(t), x):
        W("    TCR line %d (%s): %s" % (ln, fld, short(s, 300)))
W("")

W("E.3 AUDIT 15.4 rows: the OIR entries that list each row, and the TCR sentences naming rows (AFR: %d mentions)"
  % sum(len(v) for v in named["row154"]["AFR"].values()))
for k in range(1, 19):
    x = "15.4 row %d" % k
    oe = [e for e in EIDS if k in rows154_in(oir[e]["c1"])]
    tm = [(ln, fld, s) for (ln, fld, s) in tcr_sent if k in rows154_in(s)]
    W("  row %d | OIR entries (summary cell 1): %s | TCR sentences: %s" % (
        k, ", ".join("%s ('%s'; %s)" % (e, oir[e]["label_c3"], short(oir[e]["c3"], 110)) for e in oe) or "-",
        "; ".join("line %d (%s) words %s" % (ln, fld, status_words(s)) for (ln, fld, s) in tm) or "-"))
for (ln, fld, s) in tcr_sent:
    if rows154_in(s):
        W("    TCR line %d (%s) rows %s: %s" % (ln, fld, rows154_in(s), short(s, 330)))
W("")

W("E.4 Records observations RO-nn / CI-nn named in more than one register")
for x in multi["ro"]:
    for reg in ("AFR", "OIR", "TCR"):
        for (ln, fld, c) in mentions(reg, lambda t: ROID.findall(t), x):
            W("  %s %s line %d%s: %s" % (x, reg, ln, (" (" + (oir_entry_at(ln) or "") + ")") if reg == "OIR"
                                          else "", short(c, 260)))
W("")

W("E.5 Earlier topics' entries named in more than one register's A11 part: each clause, its status words, and")
W("    (for reference, outside the A11 parts) the opening of the entry's own Status field in its topic's section.")
own_status = {}
for i, ln in enumerate(OIRL):
    m = re.match(r"^### (A(?:0[1-9]|10)-\d\d) — ", ln)
    if m:
        eid = m.group(1)
        j = i + 1
        while j < len(OIRL) and not re.match(r"^#{1,3} ", OIRL[j]):
            c = lib.split_row(OIRL[j])
            if c and len(c) >= 2 and c[0] == "Status":
                own_status[eid] = (j + 1, " | ".join(c[1:]))
                break
            j += 1
early_diffs = []
for x in multi["earlier"]:
    sl = own_status.get(x)
    W("  %s | own Status (OIR line %s): %s" % (x, sl[0] if sl else "-", short(sl[1], 200) if sl else "-"))
    for reg in ("AFR", "OIR", "TCR"):
        for (ln, fld, c) in mentions(reg, lambda t: EARLY.findall(t), x):
            # the innermost parenthesis around the mention, if any
            pos = c.find(x)
            ctx = c
            depth = 0
            st = None
            for j in range(pos, -1, -1):
                if c[j] == ")":
                    depth += 1
                elif c[j] == "(":
                    if depth == 0:
                        st = j
                        break
                    depth -= 1
            if st is not None:
                d2 = 0
                en_ = len(c)
                for j in range(st, len(c)):
                    if c[j] == "(":
                        d2 += 1
                    elif c[j] == ")":
                        d2 -= 1
                        if d2 == 0:
                            en_ = j + 1
                            break
                ctx = c[st:en_]
            sw = status_words(ctx)
            W("    %s line %d: words %s: %s" % (reg, ln, sw, short(ctx, 240)))
            if sl and "OPEN" in " ".join(sw) and "OPEN" not in sl[1]:
                early_diffs.append((x, "%s line %d says OPEN; own Status: %s" % (reg, ln, short(sl[1], 120))))
            for w_ in ("CLOSED", "RESOLVED"):
                if sl and w_ in sw and w_ not in sl[1]:
                    early_diffs.append((x, "%s line %d says %s; own Status: %s" % (reg, ln, w_, short(sl[1], 120))))
W("  E.5 differences (status word in an A11 part not found in the entry's own Status): %d" % len(early_diffs))
for x, t in early_diffs:
    W("    %s: %s" % (x, t))
W("")

# ---------------------------------------------------------------------------------------------------------------
W("=" * 100)
W("F. SUMMARY")
for k in kinds:
    W("  %s: named in more than one register %d" % (k, len(multi[k])))
W("  B (entries): %d differences in %d entries" % (len(entry_diffs), len(set(e for e, _ in entry_diffs))))
W("  B (entries): notes %d" % len(entry_notes))
W("  C (records): %d differences in %d records" % (len(rec_diffs), len(set(r for r, _ in rec_diffs))))
W("  C.annot (batch annotations): %d checked, %d not agreeing" % (nann, len(ann_diffs)))
W("  C.tcr (TCR sentences naming records): %d not agreeing" % len(tcr_rec_diffs))
W("  D (batches): %d differences in %d batches" % (len(bat_diffs), len(set(b for b, _ in bat_diffs))))
W("  E.5 (earlier topics' entries): %d differences" % len(early_diffs))
print("C14: wrote", out.close())
