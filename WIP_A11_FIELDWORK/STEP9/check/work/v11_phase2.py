#!/usr/bin/env python3
"""C11 Phase 2 inputs (step9-checker's own script, written before reading the drafting helper's C11).

Sources: the Audit Findings Register's A11 section (its header, "A11 treatment decisions", and its findings table),
the Open Issues Register's A11 section (discussion note, summary rows, entries), the Topic Completion Register's A11
entry (lines 198-216), all at 35a0516; provenance: each batch's sheet, read-back and Rama's files (pins checked; used
only to confirm that the registers carry Rama's acceptance as he gave it).

A. AFR header: each batch's acceptance sentence and its label; every "Future-system consideration accepted by Rama"
   with its label; B05's safeguards; the findings table's treatment wording (context: treatments, not
   considerations).
B. OIR A11: every occurrence, by entry and field, with its wording form.
C. TCR A11 entry: every occurrence with its wording form.
D. Requirement / design / approval words in the registers' own text around the accepted items (quotations removed).
E. Provenance: Rama's quoted acceptance words and the labels against the batch files.
Output: raw/V11_phase2.txt.
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

PROV = lib.F + "/inputs/provenance/step8/"
OUT = []


def w(s=""):
    OUT.append(s)


# ------------------------------------------------------------------ wording forms
FORMS = [
    ("F1 'CARRIED FORWARD - NOT APPROVED'", re.compile(r"CARRIED FORWARD - NOT APPROVED")),
    ("F2 'carried forward, not approved'", re.compile(r"carried forward, not approved")),
    ("F3 'Phase 2 investigation inputs only - not approved'",
     re.compile(r"Phase 2 investigation inputs only(?: -|,) not approved")),
    ("F4 'Phase 2 investigation input (not approved)'", re.compile(r"Phase 2 investigation input \(not approved\)")),
    ("F5 'Phase 2 considerations only'", re.compile(r"Phase 2 considerations? only")),
    ("F6 'carry-forward, not approved'", re.compile(r"carry-forward, not approved")),
]


def forms_in(t):
    return [n.split(" ")[0] for n, rx in FORMS if rx.search(t)]


ITEM_WORD = re.compile(r"recommendation|suggestion|consideration|safeguard|investigation input", re.I)
ACCEPT = re.compile(r"\baccept(?:ed|s|ing|ance)?\b", re.I)  # not "acceptable"


def continuation_forms(line, s):
    """Wording forms in the text that continues sentence s on its line, up to the next topic (at most 1500
    characters): a list that a sentence split at ';' leaves after its first item."""
    k = line.find(s)
    if k < 0:
        return []
    rest = line[k + len(s):k + len(s) + 1500]
    for stop in ("Each group's recommendation is quoted", "ChatGPT's briefing", "As the read-back set out"):
        j = rest.find(stop)
        if j >= 0:
            rest = rest[:j]
    return forms_in(rest)


def sentences(text):
    """Split a register line into sentences outside double quotes (straight quotes only)."""
    out, cur, inq = [], [], False
    i = 0
    while i < len(text):
        ch = text[i]
        cur.append(ch)
        if ch == '"':
            inq = not inq
        elif not inq and ch in ".;" and i + 1 < len(text) and text[i + 1] == " ":
            nxt = text[i + 2:i + 3]
            if nxt and (nxt.isupper() or nxt in '("'):
                out.append("".join(cur).strip())
                cur = []
        i += 1
    if "".join(cur).strip():
        out.append("".join(cur).strip())
    return out


def unquote(t):
    return re.sub(r'"[^"]*"', '"…"', t)


NEG = re.compile(r"\b(not|no|neither|nor|without|never)\b", re.I)
REQ = re.compile(r"\b(requirements?|design|designs|approved|approval|approve|specifications?)\b", re.I)


def req_words(t):
    """Requirement / design / approval words in t outside quotations; for each, whether it is negated: a negation
    stands in the same clause before it (clause = text since the last ';', ':', '(' or closing quotation), or the
    clause ends ", none"."""
    u = unquote(t)
    res = []
    for m in REQ.finditer(u):
        start = max(u.rfind(";", 0, m.start()), u.rfind(":", 0, m.start()), u.rfind("(", 0, m.start()),
                    u.rfind('"', 0, m.start()))
        clause = u[start + 1:m.start()]
        after = re.split(r"[;.]", u[m.end():], maxsplit=1)[0]
        res.append((m.group(0), bool(NEG.search(clause)) or after.rstrip().endswith(", none")))
    return res


def short(t, n=150):
    t = lib.norm(t)
    return t if len(t) <= n else t[:n] + " [...]"


# ------------------------------------------------------------------ provenance
PPINS = {}
with open(lib.F + "/inputs/PROVENANCE_PINS.tsv", encoding="utf-8") as fh:
    for ln in fh.read().split("\n"):
        if ln and not ln.startswith("#"):
            p, s, _b = ln.split("\t")[:3]
            PPINS[p] = s


def prov_files(folder):
    res = []
    base = PROV + folder
    for root, _dirs, files in os.walk(base):
        for f in files:
            res.append(os.path.join(root, f))
    return sorted(res)


PTEXT = {}


def ptext(path):
    if path not in PTEXT:
        with open(path, "rb") as fh:
            b = fh.read()
        rel = path[len(lib.F + "/inputs/"):]
        ok = PPINS.get(rel) == hashlib.sha256(b).hexdigest()
        PTEXT[path] = (b.decode("utf-8"), ok, lib.sha8(b))
    return PTEXT[path]


def qnorm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u2013", "-").replace("\u2014", "-")
    return lib.norm(s)


def find_quote(q, files):
    """Files (relative names) whose normalised text holds every fragment of quote q (fragments split at ellipses)."""
    frags = [f.strip(" ,;") for f in re.split(r"\[\.\.\.\]|\(…\)|…|\.\.\.", qnorm(q)) if len(f.strip(" ,;")) >= 6]
    if not frags:
        return None
    hits = []
    for p in files:
        t = qnorm(ptext(p)[0])
        if all(f in t for f in frags):
            hits.append(p[len(PROV):])
    return hits


BATCH_FOLDER = {"B00": "b00", "B01": "b01", "B02": "b02", "B03": "b03", "B04": "b04", "B05": "b05", "B06": "b06",
                "B07": "b07", "B08": "b08", "AU4": "au4", "AU5": "au5", "AU6": "au6", "AU7": "au7", "B22": "b22"}

# ------------------------------------------------------------------ A. AFR header
afr = lib.lines(lib.AFR)
rows, tstart, tend = lib.afr_a11_rows(afr)
s0, e0 = lib.section_bounds(afr, "## A11 — ")
w("V11 Phase 2 inputs (step9-checker, own script work/v11_phase2.py)")
w("Wording forms searched: " + "; ".join(n for n, _ in FORMS))
w("")
w("A. AUDIT FINDINGS REGISTER, A11 SECTION (lines %d-%d), HEADER LINES %d-%d" % (s0, e0, s0, tstart - 1))
paras = []
for n in range(s0, tstart):
    t = afr[n - 1]
    m = re.match(r"^(Batch (B\d\d)|Part (AU\d)) of A11's issue discussion", t)
    if m:
        paras.append((n, m.group(2) or m.group(3), t))
w("A1. batch / part paragraphs: %d (%s)" % (len(paras), ", ".join("%s L%d" % (b, n) for n, b, _ in paras)))
accept_rows = []
for n, b, t in paras:
    ma = re.search(r"(?:He|Rama) accepted ChatGPT's", t)
    i = ma.start() if ma else -1
    if i < 0:
        w("  %s L%d: no 'accepted ChatGPT's' sentence (sub-batch of a part, or no acceptance here)" % (b, n))
        continue
    # window: from the acceptance to the sentence that begins the next topic
    j = len(t)
    for stop in ("Each group's recommendation is quoted", "Each is quoted in its Open Issues Register entry",
                 "As the read-back set out", "ChatGPT's briefing", "ChatGPT's answer guide", "Claude's recommendations"):
        k = t.find(stop, i)
        if 0 <= k < j:
            j = k
    win = t[i:j]
    quotes = re.findall(r'"([^"]+)"', win)
    labels = [q for q in quotes if "CARRIED FORWARD" in q or "investigation inputs only" in q]
    accept_rows.append((n, b, win, quotes, labels))
    w("  %s L%d: forms %s; labels quoted: %s" % (b, n, ",".join(forms_in(win)) or "NONE",
                                                  " | ".join(labels) if labels else "none"))
    w("    acceptance: " + short(win, 700))

w("")
w("A2. 'Future-system consideration accepted by Rama (...)': every occurrence in the header")
FSC = re.compile(r"Future-system consideration accepted by Rama \((.*?)\): \"")
fsc = []
for n in range(s0, tstart):
    t = afr[n - 1]
    for m in FSC.finditer(t):
        par = m.group(1)
        head = re.match(r"^- \*\*(.*?)\*\*", t)
        who = head.group(1) if head else "?"
        idm = re.match(r"^(?:Group )?((?:B\d\d-TG\d+)|(?:(?:FP|RQ|SB|XF|GT|SH|LC)-\d\d))", who)
        ident = idm.group(1) if idm else who[:30]
        bm = re.search(r"batch (B\d\d)|part (AU\d)", par)
        batch = (bm.group(1) or bm.group(2)) if bm else "?"
        gm = re.search(r"group (B\d\d-TG\d+)", t[:400])
        quote = t[m.end():]
        q_end = quote.rfind('"')
        quote = quote[:q_end] if q_end >= 0 else quote
        fsc.append((n, batch, ident, gm.group(1) if gm else ident, par, quote))
per_batch = {}
for n, batch, ident, grp, par, quote in fsc:
    per_batch.setdefault(batch, []).append((n, ident, grp))
w("  occurrences: %d" % len(fsc))
for b in sorted(per_batch):
    lst = per_batch[b]
    groups = sorted(set(g for _, _, g in lst))
    w("  %s: %d line(s), %d group(s): %s" % (b, len(lst), len(groups), ", ".join(groups)))
lab_ok = sum(1 for x in fsc if "CARRIED FORWARD - NOT APPROVED" in x[4] and "Phase 2 consideration only" in x[4])
nd_ok = sum(1 for x in fsc if "not a design decision" in x[4])
w("  label 'CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only' in the parenthesis: %d of %d" %
  (lab_ok, len(fsc)))
w("  'a Phase 2 input, not a design decision' in the parenthesis: %d of %d" % (nd_ok, len(fsc)))
pars = {}
for x in fsc:
    key = re.sub(r"B\d\d-TG\d+|batch B\d\d|part AU\d|\d\d-Dec-2026", "#", x[4])
    pars.setdefault(key, 0)
    pars[key] += 1
w("  parenthesis forms (batch, group and date replaced by #):")
for k in sorted(pars):
    w("    %3d x (%s)" % (pars[k], k))
# group consistency: within a part's group, the quote is the same on each line
gq = {}
for n, batch, ident, grp, par, quote in fsc:
    gq.setdefault((batch, grp), set()).add(lib.norm(quote))
diff_groups = [k for k, v in gq.items() if len(v) > 1]
w("  groups whose lines carry different texts: %d %s" % (len(diff_groups), diff_groups if diff_groups else ""))
w("  the occurrences (line | batch | item | group | quoted text, start):")
for n, batch, ident, grp, par, quote in fsc:
    w("    L%d | %s | %s | %s | %s" % (n, batch, ident, grp, short(quote, 90)))

w("")
w("A2b. header item lines without a future-system consideration (lines '- **<ID> (item n; group ...' or '- **Group'):")
for n in range(s0, tstart):
    t = afr[n - 1]
    if t.startswith("- **") and "Future-system consideration accepted by Rama" not in t:
        w("    L%d: %s" % (n, short(t, 160)))

w("")
w("A3. B05's safeguards (the batch paragraph):")
for n, b, t in paras:
    if "safeguard" not in t:
        continue
    for m in re.finditer(r"safeguard", t):
        a = max(t.rfind(". ", 0, m.start()), t.rfind("; ", 0, m.start()))
        st = a + 2 if a >= 0 else 0
        if st in getattr(sys.modules[__name__], "_sg_seen", set()):
            continue
        globals().setdefault("_sg_seen", set()).add(st)
        k = t.find("(D-17)", m.start())
        en = k + 6 if k >= 0 else min(len(t), m.start() + 500)
        if "twelve safeguards of the briefing's section 5, accepted by Rama" in t[st:en]:
            en = t.find("ChatGPT's briefing", m.start())
        seg = t[st:en]
        w("  %s L%d [%s]: %s" % (b, n, ",".join(forms_in(seg)) or "no form in the segment", short(seg, 900)))

w("")
w("A4. findings table (lines %d-%d, %d rows): treatment column wording (context: T1 treatments, Status AGREED;"
  " these are treatments, not the accepted considerations)" % (tstart, tend, len(rows)))
tw = {}
for n, cells in rows:
    tr = re.sub(r"B\d\d-TG\d+", "#", re.sub(r"batch B\d\d", "batch #", cells[13])) if len(cells) > 13 else "?"
    st = cells[14] if len(cells) > 14 else "?"
    tw.setdefault((tr, st), 0)
    tw[(tr, st)] += 1
for k in sorted(tw):
    w("  %3d x treatment '%s' | status '%s'" % (tw[k], k[0], k[1]))

w("")
w("A5. other header sentences that speak of accepting a recommendation, suggestion or consideration:")
seen = set(n for n, *_ in fsc)
cnt = 0
for n in range(s0, tstart):
    t = afr[n - 1]
    for s in sentences(t):
        if ACCEPT.search(unquote(s)) and ITEM_WORD.search(s) and "Future-system consideration accepted by Rama" not in s:
            cnt += 1
            fs = ",".join(forms_in(s))
            if not fs:
                cf = continuation_forms(t, s)
                fs = ("no form in the sentence; in its continuation: " + ",".join(cf)) if cf else \
                    "no form in the sentence or its continuation"
            w("  L%d [%s]: %s" % (n, fs, short(s, 260)))
w("  sentences: %d" % cnt)

# ------------------------------------------------------------------ B. OIR
w("")
oir = lib.lines(lib.OIR)
entries, summary, (os_, oe) = lib.oir_a11_entries(oir)
w("B. OPEN ISSUES REGISTER, A11 SECTION (lines %d-%d)" % (os_, oe))
w("B1. discussion note (line 6576): sentences on accepted recommendations, suggestions or considerations")
for s in sentences(oir[6575]):
    if ITEM_WORD.search(s) and (ACCEPT.search(s) or "Phase 2" in s):
        w("  [%s] %s" % (",".join(forms_in(s)) or "NONE", short(s, 330)))
w("B2. summary rows whose status cell speaks of Phase 2:")
for i in sorted(summary):
    n, cells = summary[i]
    st = cells[-1] if cells else ""
    if "Phase 2" in st:
        m = re.search(r"Phase 2[^;|]*", st)
        w("  %s L%d [%s]: ...%s" % (i, n, ",".join(forms_in(st)) or "NONE", m.group(0) if m else ""))
w("B3. entries: every field sentence on an accepted recommendation, suggestion or consideration, or a Phase 2"
  " consideration or investigation input")
PATS = [
    ("P1 Status 'Phase 2 consideration: carried forward, not approved'",
     re.compile(r"Phase 2 consideration: carried forward, not approved")),
    ("P2 'Phase 2 consideration (... accepted by Rama for carry-forward; carried forward, not approved): \"'",
     re.compile(r"Phase 2 consideration \([^)]*accepted by Rama for carry-forward; carried forward, not approved\): \"")),
    ("P3 '(3) Treatment: ... recorded with ChatGPT's recommendation for the group, accepted by Rama for carry-forward,"
     " carried forward, not approved'",
     re.compile(r"recorded with ChatGPT's recommendation for the group, accepted by Rama for carry-forward, carried "
                r"forward, not approved")),
    ("P4 'Phase 2 investigation input, under Rama's label \"Accepted as Phase 2 investigation inputs only - not"
     " approved V2 requirements, architecture, design or implementation.\"'",
     re.compile(r"Phase 2 investigation input, under Rama's label \"Accepted as Phase 2 investigation inputs only - "
                r"not approved V2 requirements, architecture, design or implementation\.\"")),
    ("P5 '(4) Phase 2 investigation inputs (ChatGPT's answer guide of 19-Dec-2026, accepted by Rama; ...)'",
     re.compile(r"\(4\) Phase 2 investigation inputs \(ChatGPT's answer guide of 19-Dec-2026, accepted by Rama;")),
]
pat_hits = {k: [] for k, _ in PATS}
other = []
for i in sorted(entries):
    e = entries[i]
    for fname in sorted(e["fields"], key=lambda f: e["fields"][f][0]):
        n, text = e["fields"][fname]
        for k, rx in PATS:
            for _m in rx.finditer(text):
                pat_hits[k].append((i, fname, n))
        for s in sentences(text):
            if not ITEM_WORD.search(s):
                continue
            if not (ACCEPT.search(unquote(s)) or "Phase 2 consideration" in s or "investigation input" in s):
                continue
            if any(rx.search(s) for _k, rx in PATS):
                continue
            other.append((i, fname, n, s))
for k, _rx in PATS:
    lst = pat_hits[k]
    w("  %s: %d" % (k, len(lst)))
    by = {}
    for i, fname, n in lst:
        by.setdefault(fname, []).append("%s L%d" % (i, n))
    for fname in sorted(by):
        w("    field %s: %s" % (fname, ", ".join(by[fname])))
w("  other sentences of this kind (each listed with its wording form):")
for i, fname, n, s in other:
    w("    %s %s L%d [%s]: %s" % (i, fname, n, ",".join(forms_in(s)) or "no form in the sentence", short(s, 230)))
w("  other sentences: %d" % len(other))
# B00 items: the quoted consideration per entry, and B22's (4)
w("B4. the quoted considerations: A11-01 to A11-05 (B00) and the B22 entries' (4)")
for i in sorted(entries):
    for fname, (n, text) in sorted(entries[i]["fields"].items(), key=lambda x: x[1][0]):
        m = PATS[1][1].search(text)
        if m:
            par = re.search(r"Phase 2 consideration \(([^)]*)\)", text).group(1)
            w("  %s %s L%d (%s): \"%s" % (i, fname, n, short(par, 170), short(text[m.end():], 80)))
        m = PATS[4][1].search(text)
        if m:
            qs = re.findall(r'"([^"]+)"', text[m.start():])
            w("  %s %s L%d: (4) quotes %d string(s); first: \"%s\"" % (i, fname, n, len(qs), short(qs[0], 90)
                                                                     if qs else ""))

w("B5. entries holding none of P1 to P5, with their occurrences of 'Phase 2', 'carried forward' or 'carry"
  " forward' / 'carry-forward' (any field):")
withp = set(i for k in pat_hits for i, _f, _n in pat_hits[k])
rest_ids = [i for i in sorted(entries) if i not in withp]
for i in rest_ids:
    alltext = " ".join(t for _n, t in entries[i]["fields"].values())
    p2 = len(re.findall(r"Phase 2", alltext))
    cf = len(re.findall(r"carried forward|carry[- ]forward", alltext, re.I))
    w("  %s: 'Phase 2' %d, carry/carried forward %d" % (i, p2, cf))
w("  entries: %d with P1 to P5, %d without; total %d" % (len(withp), len(rest_ids), len(entries)))

# ------------------------------------------------------------------ C. TCR
w("")
tcr = lib.lines(lib.TCR)
w("C. TOPIC COMPLETION REGISTER, A11 ENTRY (lines 198-216): sentences on accepted recommendations, suggestions or"
  " considerations")
tcr_occ = []
for n in range(198, 217):
    for s in sentences(tcr[n - 1]):
        if ITEM_WORD.search(s) and ACCEPT.search(unquote(s)):
            tcr_occ.append((n, s))
            m = re.search(r"(ChatGPT's [^;]*?(?:recommendation|suggestion)[^;]*)", s)
            w("  L%d [%s]: %s" % (n, ",".join(forms_in(s)) or "NONE", short(m.group(1) if m else s, 250)))
w("  occurrences: %d" % len(tcr_occ))

w("")
w("C2. OCCURRENCES OF EACH WORDING STRING (exclusive forms; every occurrence, not lines), per register part")
XFORMS = [
    ("X1 'CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision'",
     r"CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision"),
    ("X2 'CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only' (not X1)",
     r"CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only(?!; a Phase 2 input)"),
    ("X3 'CARRIED FORWARD - NOT APPROVED' alone", r"CARRIED FORWARD - NOT APPROVED(?!; Phase 2)"),
    ("X4 'carried forward, not approved'", r"carried forward, not approved"),
    ("X5 'carry-forward, not approved'", r"carry-forward, not approved"),
    ("X6 'Phase 2 investigation inputs only'", r"Phase 2 investigation inputs only"),
    ("X7 'Phase 2 investigation input' (singular)", r"Phase 2 investigation input(?!s)"),
]
parts_txt = [("AFR A11 section", "\n".join(afr[s0 - 1:e0])), ("OIR A11 section", "\n".join(oir[os_ - 1:oe])),
             ("TCR A11 entry", "\n".join(tcr[197:216]))]
for name, rx in XFORMS:
    w("  %s: %s" % (name, "; ".join("%s %d" % (pn, len(re.findall(rx, pt))) for pn, pt in parts_txt)))

# ------------------------------------------------------------------ D. requirement / design words
w("")
w("D. REQUIREMENT, DESIGN AND APPROVAL WORDS IN THE REGISTERS' OWN TEXT AROUND THE ACCEPTED ITEMS (quotations"
  " removed; a word counts as negated when 'not', 'no', 'neither', 'nor', 'without' or 'never' stands before it in"
  " its clause, or its clause ends ', none')")
pool = []
for n, b, win, quotes, labels in accept_rows:
    pool.append(("AFR L%d (%s acceptance)" % (n, b), win))
for n, batch, ident, grp, par, quote in fsc:
    pool.append(("AFR L%d (%s, parenthesis)" % (n, ident), par))
for s in sentences(oir[6575]):
    if ITEM_WORD.search(s) and (ACCEPT.search(s) or "Phase 2" in s):
        pool.append(("OIR L6576", s))
for i in sorted(entries):
    for fname, (n, text) in entries[i]["fields"].items():
        for s in sentences(text):
            if ITEM_WORD.search(s) and (ACCEPT.search(unquote(s)) or "Phase 2 consideration" in s or
                                        "investigation input" in s):
                pool.append(("OIR %s %s L%d" % (i, fname, n), s))
for n, s in tcr_occ:
    pool.append(("TCR L%d" % n, s))
tot = neg = 0
nonneg = []
for where, t in pool:
    for word, isneg in req_words(t):
        tot += 1
        if isneg:
            neg += 1
        else:
            nonneg.append((where, word, t))
w("  texts examined: %d; such words: %d; negated: %d; not negated: %d" % (len(pool), tot, neg, len(nonneg)))
for where, word, t in nonneg:
    u = unquote(t)
    k = u.find(word)
    w("    %s '%s': ...%s..." % (where, word, lib.norm(u[max(0, k - 110):k + 60])))
musts = sum(1 for x in fsc if re.search(r"\bmust\b", x[5]))
w("  quoted texts (ChatGPT's words, quoted word for word) holding 'must': %d of %d; each stands under the label of"
  " A2" % (musts, len(fsc)))

# ------------------------------------------------------------------ E. provenance
w("")
w("E. PROVENANCE (pins checked; used only to confirm that the registers carry Rama's acceptance as he gave it)")
used = set()
for n, b, win, quotes, labels in accept_rows:
    folder = BATCH_FOLDER.get(b)
    files = prov_files(folder) if folder else []
    rama = [p for p in files if "/rama/" in p]
    for p in files:
        used.add(p)
    w("  %s (AFR L%d): files %d (Rama's: %d)" % (b, n, len(files), len(rama)))
    for q in quotes:
        hits_r = find_quote(q, rama)
        hits_a = find_quote(q, files)
        if hits_r is None:
            continue
        w("    \"%s\": in Rama's files: %s; in the batch files: %s" % (
            short(q, 100), ", ".join(h.split("/")[-1][:40] for h in hits_r) or "NONE",
            ", ".join(h.split("/")[-1][:40] for h in hits_a) or "NONE"))
# B22: the (4) field's quoted words
b22 = prov_files("b22")
rama22 = [p for p in b22 if "/rama/" in p]
for p in b22:
    used.add(p)
for i in sorted(entries):
    for fname, (n, text) in sorted(entries[i]["fields"].items(), key=lambda x: x[1][0]):
        m = PATS[4][1].search(text)
        if not m:
            continue
        seg = text[m.start():]
        k = seg.find("):")
        head = seg[:k if k > 0 else len(seg)]
        for q in re.findall(r'"([^"]+)"', head):
            hits_r = find_quote(q, rama22)
            if hits_r is None:
                continue
            w("  B22 %s (4) L%d \"%s\": in Rama's files: %s" % (i, n, short(q, 90),
                                                               ", ".join(h.split("/")[-1][:40] for h in hits_r)
                                                               or "NONE"))
# A11-01 to A11-05: the B00 quoted considerations against ChatGPT's file of proposed answers (which Rama accepted)
b00 = prov_files("b00")
for i in sorted(entries):
    for fname, (n, text) in sorted(entries[i]["fields"].items(), key=lambda x: x[1][0]):
        m = PATS[1][1].search(text)
        if not m:
            continue
        rest = text[m.end():]
        q = rest[:rest.find('"')]
        hits = find_quote(q, b00)
        w("  B00 %s L%d quoted consideration (%d chars): in the batch files: %s" % (
            i, n, len(q), ", ".join(h.split("/")[-1][:40] for h in hits) if hits else "NONE"))
# the label in each batch's sheet
w("  label counts in the batch sheets (Revision 1):")
for b in ("B01", "B02", "B03", "B04", "B05", "B06", "B07", "B08", "AU4", "AU5", "AU6", "AU7"):
    sheet = [p for p in prov_files(BATCH_FOLDER[b]) if "_REV1_" in p and "/rama/" not in p]
    for p in sheet:
        t = ptext(p)[0]
        w("    %s %s: 'CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only' x%d; register lines for the batch:"
          " %d" % (b, p.split("/")[-1][:45], t.count("CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only"),
                   len(per_batch.get(b if not b.startswith("AU") else b, []))))
w("E2. the 146 quoted recommendations of A2 against their batch's sheet (Revision 1), after whitespace and quotation-"
  "mark normalisation:")
found = missing = 0
miss = []
for n, batch, ident, grp, par, quote in fsc:
    sheet = [p for p in prov_files(BATCH_FOLDER[batch]) if "_REV1_" in p and "/rama/" not in p]
    hits = find_quote(quote, sheet)
    if hits:
        found += 1
    else:
        missing += 1
        miss.append("L%d %s" % (n, ident))
    for p in sheet:
        used.add(p)
w("  found word for word: %d; not found: %d %s" % (found, missing, ", ".join(miss)))
w("  provenance files read: %d; pins: %s" % (
    len(used), "all MATCH" if all(ptext(p)[1] for p in used) else
    "MISMATCH " + ", ".join(p for p in sorted(used) if not ptext(p)[1])))

lib.write_raw("V11_phase2.txt", OUT)
print("V11 written: %d lines" % len(OUT))
