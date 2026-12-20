#!/usr/bin/env python3
"""V83 — part E: the drafting helper's limits (its results section 6), each against the committed files at 35a0516
(step9-checker's own script).

For each limit: what the committed files hold on it, so that the report can say whether it is a real limit of the
committed files (or of D-12 and the briefs' rules) or whether the committed files could have settled it.
A. Legacy citations: where the AUDIT and the STUDY define OP and SYSTEM_MAP; whether any committed path is one of the
   cited legacy files; the five committed legacy technical records; D-12's decision text.
B. AUDIT 16.2 and 16.4 hash values: every committed file's SHA-256 at 35a0516 against the values those sections list;
   the section-14 script (sec14.py, counts.py) among the committed paths.
C. 14.2: which columns of its table name record IDs.
D. Screenshots and read-backs: image files among the committed paths; register lines naming a screenshot or 17:06.
E. Events 4 to 6 and group 7: committed lines naming C-40, C-41, C-42 or the seven times.
F. ChatGPT's guides: committed paths named as guides; the five contested readings: each double-quoted text in the
   OIR entry's "Question or discrepancy" field looked up in the AUDIT (the record's block, then the whole file).
G. B22 grouping: the OIR summary rows of the B22 entries and the AUDIT 13.2 table rows.
H. C13's corrected STUDY statements: committed lines stating a count of corrected statements.
I. C15: 14.2's AU3 row against the AU3 blocks by 14.2's rule (my v15_denominator.py's kd_class, imported).
Output: raw/V83_limits.txt. Deterministic.
"""
import collections
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402
import v15_denominator as v15  # noqa: E402

OUT = []


def w(s=""):
    OUT.append(s)


def short(s, n=170):
    s = lib.norm(s)
    return s if len(s) <= n else s[:n - 3] + "..."


paths = [p for p in lib.git("ls-tree", "-r", "--name-only", lib.COMMIT).decode("utf-8").split("\n") if p]
AUD = lib.lines(lib.AUDIT)
STU = lib.lines(lib.STUDY)
OIRL = lib.lines(lib.OIR)
AFRL = lib.lines(lib.AFR)
TCRL = lib.lines(lib.TCR)
DRL = lib.lines(lib.DR)
w("V83 — part E: the drafting helper's limits against the committed files at 35a0516 (step9-checker)")
w("committed paths at 35a0516: %d" % len(paths))
w("")

# A ------------------------------------------------------------------------------------------------------------------
w("A. Legacy citations (OP, SYSTEM_MAP and the like)")
for name, ls in (("AUDIT", AUD), ("STUDY", STU)):
    for i, t in enumerate(ls, 1):
        if "OP = orders/order_placer.py" in t or ("docs/SYSTEM_MAP.md" in t and "FACT (legacy documents" in t):
            w("  %s line %d: %s" % (name, i, short(t, 200)))
hits = [p for p in paths if p.endswith("SYSTEM_MAP.md") or p.endswith("order_placer.py")]
w("  committed paths ending in SYSTEM_MAP.md or order_placer.py: %s" % (", ".join(hits) or "none"))
legacy = [p for p in paths if "/00_EXISTING_LEGACY_TECHNICAL_RECORDS/" in p]
w("  committed legacy technical records: %d (%s)" % (len(legacy), ", ".join(p.rsplit("/", 1)[1] for p in legacy)))
d12 = next(i for i, t in enumerate(DRL, 1) if t.startswith("## D-12 "))
for i in range(d12, d12 + 12):
    if DRL[i - 1].startswith("| Exact decision"):
        w("  DR line %d (D-12, Exact decision): %s" % (i, short(DRL[i - 1], 520)))
w("")

# B ------------------------------------------------------------------------------------------------------------------
w("B. AUDIT 16.2 and 16.4: listed hash values against every committed file's SHA-256 at 35a0516")
shas = {}
for p in paths:
    shas[p] = hashlib.sha256(lib.git("show", "%s:%s" % (lib.COMMIT, p))).hexdigest()
s16 = {t.split(" ")[1]: i for i, t in enumerate(AUD, 1) if re.match(r"^### 16\.\d ", t)}
order16 = sorted(s16.items(), key=lambda x: x[1])
end16 = len(AUD)
for k, (sec, st) in enumerate(order16):
    en = order16[k + 1][1] - 1 if k + 1 < len(order16) else end16
    if sec not in ("16.2", "16.4"):
        continue
    w("  %s (lines %d to %d): %s" % (sec, st, en, short(AUD[st - 1], 100)))
    for i in range(st + 1, en + 1):
        t = AUD[i - 1]
        for m in re.finditer(r"\b([0-9a-f]{64}|[0-9a-f]{8})\b", t):
            v = m.group(1)
            if not re.search(r"[a-f]", v) and len(v) == 8:
                continue
            match = sorted(p for p, s in shas.items() if s.startswith(v))
            label = t[:m.start()].rsplit("|", 2)[-1] if "|" in t[:m.start()] else t[:m.start()]
            w("    line %d: %s... value %s -> committed file with this SHA-256: %s" % (
                i, short(label, 70), v[:8], ", ".join(match) or "none"))
names = [p for p in paths if p.rsplit("/", 1)[-1] in ("sec14.py", "counts.py")]
w("  committed paths named sec14.py or counts.py: %s" % (", ".join(names) or "none"))
for i, t in enumerate(AUD, 1):
    if "sec14.py" in t:
        w("  AUDIT line %d names sec14.py: ...%s..." % (i, short(t[max(0, t.find("sec14.py") - 80):t.find("sec14.py") + 60],
                                                       160)))
w("")

# C ------------------------------------------------------------------------------------------------------------------
w("C. AUDIT 14.2: the table's columns and the record IDs each names")
s142 = next(i for i, l in enumerate(AUD, 1) if l.startswith("### 14.2 "))
e142 = next(i for i, l in enumerate(AUD, 1) if i > s142 and l.startswith("### ")) - 1
hdr = None
cols = collections.Counter()
for i in range(s142, e142 + 1):
    t = AUD[i - 1]
    if t.startswith("|") and i < len(AUD) and AUD[i].startswith("|---"):
        hdr = lib.split_row(t)
        w("  header (line %d): %s" % (i, " | ".join(hdr)))
        continue
    if hdr and (t.startswith("| AU") or t.startswith("| Total")):
        c = lib.split_row(t)
        for k, cell in enumerate(c[1:], 1):
            if lib.ID_RE.search(cell):
                cols[hdr[k] if k < len(hdr) else str(k)] += 1
w("  columns whose cells name record IDs (rows naming them): %s" % (
    "; ".join("%s %d" % (k, v) for k, v in sorted(cols.items())) or "none"))
w("")

# D ------------------------------------------------------------------------------------------------------------------
w("D. Screenshots and read-backs")
imgs = [p for p in paths if re.search(r"(?i)\.(png|jpe?g|gif|webp|bmp)$", p)]
w("  image files among the committed paths: %s" % (", ".join(imgs) or "none"))
s, e = lib.section_bounds(OIRL, "## A11 — ")
for i in range(s, e + 1):
    t = OIRL[i - 1]
    for m in re.finditer(r"(?i)screenshot|17:06", t):
        w("  OIR line %d: ...%s..." % (i, short(t[max(0, m.start() - 110):m.end() + 70], 200)))
w("")

# E ------------------------------------------------------------------------------------------------------------------
w("E. Events 4 to 6 and event group 7: committed lines naming C-40, C-41, C-42 or the seven times")
times = ["19:51", "21:42", "22:06", "21:53", "22:10", "22:28", "22:40"]
nC = 0
nT = collections.Counter()
for p in paths:
    if not re.search(r"\.(md|txt|tsv|yaml|yml|json|py)$", p):
        continue
    t = lib.git("show", "%s:%s" % (lib.COMMIT, p)).decode("utf-8", "replace").split("\n")
    for i, l in enumerate(t, 1):
        if re.search(r"\bC-4[012]\b", l):
            nC += 1
            w("  %s line %d names C-40/41/42: %s" % (p, i, short(l, 120)))
        for tm in times:
            if tm in l:
                nT[tm] += 1
                w("  %s line %d holds %s: ...%s..." % (p.rsplit("/", 1)[-1], i, tm,
                                                       short(l[max(0, l.find(tm) - 90):l.find(tm) + 50], 150)))
w("  lines naming C-40, C-41 or C-42: %d; lines holding the times: %s" % (
    nC, ", ".join("%s %d" % (tm, nT[tm]) for tm in times)))
w("")

# F ------------------------------------------------------------------------------------------------------------------
w("F. ChatGPT's guides and the five contested readings")
g = [p for p in paths if re.search(r"(?i)guide", p.rsplit("/", 1)[-1])]
w("  committed paths whose name holds \"guide\": %s" % (", ".join(g) or "none"))
pv = open(os.path.join(lib.F, "inputs", "PROVENANCE_PINS.tsv"), encoding="utf-8").read().split("\n")
gp = [x.split("\t")[-1] for x in pv if re.search(r"(?i)guide", x)]
w("  provenance copies (inputs/PROVENANCE_PINS.tsv) whose name holds \"guide\": %d" % len(gp))
entries, summary, _b = lib.oir_a11_entries(OIRL)
_secs, _subs, blocks, mrows = lib.audit_structure(AUD)
bl = {b.id: b for b in blocks}
heads = sorted(b.line for b in blocks)
for eid, rid in (("A11-16", "RQ-06"), ("A11-17", "RQ-26"), ("A11-36", "XF-22"), ("A11-44", "GT-13"),
                 ("A11-45", "GT-18")):
    ln, q = entries[eid]["fields"]["Question or discrepancy"]
    b = bl[rid]
    nxt = min([h for h in heads if h > b.line] + [len(AUD) + 1])
    btxt = lib.norm(" ".join(AUD[b.line - 1:nxt - 1]))
    atxt = lib.norm(" ".join(AUD))
    quotes = [x for x in q.split('"')[1::2] if len(x) >= 4]
    res = []
    for x in quotes:
        nx = lib.norm(x)
        where = "in the record's block" if nx in btxt else ("elsewhere in the AUDIT" if nx in atxt else "NOT FOUND")
        res.append((x, where))
    w("  %s (OIR line %d, record %s, block lines %d to %d): %d quoted texts (paired quotation marks, 4 characters or"
      " more)" % (eid, ln, rid, b.line, nxt - 1, len(quotes)))
    for x, where in res:
        w("    \"%s\" -> %s" % (short(x, 110), where))
    for lab in ("The texts:", "The outcome:", "Reading 1:", "Reading 2:"):
        k = q.find(lab)
        if k < 0:
            continue
        rest = q[k + len(lab):]
        stop = [rest.find(x) for x in ("Reading 1:", "Reading 2:", "Which reading holds") if rest.find(x) > 0]
        seg = lib.norm(rest[:min(stop)] if stop else rest).rstrip(".")
        found_all = seg in btxt
        head = seg[:60]
        where_all = [i for i in range(1, len(AUD) + 1) if head in lib.norm(AUD[i - 1])]
        w("    %s %d characters; whole text in the record's block: %s; its first 60 characters in the block: %s; "
          "whole text in the AUDIT: %s; lines holding its first 60 characters: %s" % (
              lab, len(seg), "YES" if found_all else "NO", "YES" if head in btxt else "NO",
              "YES" if seg in atxt else "NO", ", ".join(map(str, where_all[:6])) or "none"))
w("")

# G ------------------------------------------------------------------------------------------------------------------
w("G. B22 grouping: the OIR summary rows of the B22 entries; AUDIT 13.2")
for eid in sorted(summary):
    ln, cells = summary[eid]
    if "batch B22" in OIRL[ln - 1] and re.search(r"item B7\b|items? B8 to B20|B8 to B20", OIRL[ln - 1]):
        w("  OIR line %d %s: %s" % (ln, eid, short(" | ".join(cells[1:3]), 220)))
w("")

# H ------------------------------------------------------------------------------------------------------------------
w("H. Counts of corrected STUDY statements stated in the committed files")
for name, ls, rng in (("STUDY", STU, range(1, len(STU) + 1)), ("TCR", TCRL, range(198, 217)),
                      ("DR", DRL, range(1, len(DRL) + 1)), ("AUDIT", AUD, range(1, len(AUD) + 1))):
    for i in rng:
        t = ls[i - 1]
        for m in re.finditer(r"\b(\d{2,4}) (?:corrected|statements? corrected)\b|\bcorrected statements?[^.;]{0,30}?\b(\d{2,4})\b|"
                             r"\b(1,?110|1,?084|920|164)\b(?= (?:statements|S statement|statement lines|corrected))", t):
            w("  %s line %d: ...%s..." % (name, i, short(t[max(0, m.start() - 100):m.end() + 80], 200)))
w("")

# I ------------------------------------------------------------------------------------------------------------------
w("I. C15: 14.2's AU3 row against the AU3 blocks by 14.2's rule")
row = next((i, t) for i, t in enumerate(AUD, 1) if i > s142 and t.startswith("| AU3 "))
w("  14.2 line %d: %s" % (row[0], short(row[1], 200)))
cnt = collections.Counter()
for b in blocks:
    if b.part != "AU3":
        continue
    ln, txt = b.field("Result and classification")
    if txt is None:
        continue
    rw = lib.result_word(b)
    cnt[(rw in ("ISSUE", "UNKNOWN"), v15.kd_class(v15.clean(txt)))] += 1
w("  AU3 ISSUE and UNKNOWN blocks by class: %s" % "; ".join(
    "%s %d" % (k[1], v) for k, v in sorted(cnt.items()) if k[0]))
w("  AU3 MATCH blocks by class: %s" % "; ".join("%s %d" % (k[1], v) for k, v in sorted(cnt.items()) if not k[0]))

lib.write_raw("V83_limits.txt", OUT)
print("V83: %d lines" % len(OUT))
