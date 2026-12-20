"""C11 Phase 2 inputs (A11 step 9, drafting helper).

Reads, at 35a0516 (git show): the Audit Findings Register, A11 section; the Open Issues Register, A11 section; the
Topic Completion Register, entry A11. Reads, from inputs/provenance/step8/ (pinned; provenance only): Rama's answer
files of B00 to B08, AU4 to AU7 and B22, for the words in which he accepted the future-system suggestions.
Writes raw/C11_phase2.txt. Deterministic; no timestamps.

Rules:
- Label forms: L1 "CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design
  decision" (the treatment bullets' form); L1s "CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only" (the
  answer sheets' form, quoted in the batch paragraphs; counted only where L1 does not stand); L2 "carried forward,
  not approved"; L3 "Phase 2 investigation inputs only"; L3s "Phase 2 investigation input" without "s only".
  Also counted: P2C "Phase 2 consideration", CF "for carry-forward".
- Texts: a table row is cut into its cells (the field-name cell of an OIR or TCR row left out); any other line is
  one text. Sentences: a text is split after ". " or "; " followed by a capital, a quotation mark, a parenthesis or
  a backtick, outside parentheses and outside double quotation marks.
- An acceptance sentence has an accept word (accept, accepted, accepts, acceptance, accepting) and a consideration
  word (consideration, recommendation, suggestion, safeguard, future-system, Phase 2 input). Its class: LABEL (a
  label form in the sentence); LIMIT (no label form, but "not approved", "not approve", "does not approve" or "does
  not answer" in the sentence); PARAGRAPH (neither, but a label form in the same line, that is the same paragraph,
  bullet or field cell); NONE (to be read).
- Requirement and design words (requirement, require, must, shall, design) in acceptance sentences: "negated" when
  "not", "no", "nor", "never" or "without" stands in the 60 characters before; "quoted" when inside double quotation
  marks (the quoted words of ChatGPT or Rama); "other" otherwise (listed).
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

out = lib.Out("C11_phase2.txt")
W = out.w

L1 = "CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision"
L1S = "CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only"
LABELS = [("L1", re.compile(re.escape(L1))),
          ("L1s", re.compile(re.escape(L1S) + r"(?!; a Phase 2 input, not a design decision)")),
          ("L1b", re.compile(r"CARRIED FORWARD - NOT APPROVED(?!; Phase 2 consideration only)")),
          ("L2", re.compile(r"carried forward, not approved")),
          ("L3", re.compile(r"Phase 2 investigation inputs only")),
          ("L3s", re.compile(r"Phase 2 investigation input(?!s only)"))]
OTHER = [("P2C", re.compile(r"Phase 2 consideration")), ("CF", re.compile(r"for carry-forward"))]
FORMS = LABELS + OTHER
ACC = re.compile(r"\baccept(?:ed|s|ance|ing)?\b", re.I)
CONS = re.compile(r"consideration|recommendation|suggestion|safeguard|future-system|Phase 2 input", re.I)
LIMIT = re.compile(r"not approved|not approve\b|does not approve|does not answer", re.I)
REQ = re.compile(r"\b(requirements?|require[sd]?|must|shall|design(?:s|ed)?)\b", re.I)
NEG = re.compile(r"\b(not|no|nor|never|without)\b", re.I)


def sentences(text):
    res = []
    start = 0
    depth = 0
    inq = False
    n = len(text)
    for i, ch in enumerate(text):
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        elif ch == '"':
            inq = not inq
        elif ch in ".;" and depth == 0 and not inq and i + 2 < n and text[i + 1] == " " and \
                re.match(r"[A-Z(\"'`«]", text[i + 2]):
            res.append(text[start:i + 1])
            start = i + 2
    res.append(text[start:])
    return [s for s in res if s.strip()]


def clip(s, n=300):
    s = s.strip()
    return s if len(s) <= n else s[:n] + " [...]"


def labels_in(s):
    return [f for f, rx in LABELS if rx.search(s)]


afr = lib.show_lines(lib.AFR)
oir = lib.show_lines(lib.OIR)
tcr = lib.show_lines(lib.TCR)
fas, fae = lib.section_range(afr, "## A11 ")
oas, oae = lib.section_range(oir, "## A11 ")
tas, tae = lib.section_range(tcr, "## A11 ")
oir_sum, oir_ent = lib.parse_oir_a11(oir)
ent_line = {}
for k, e in oir_ent.items():
    for f, (ln, _t) in e["fields"].items():
        ent_line[ln] = (k, f)
    ent_line[e["line"]] = (k, "heading")
sum_line = {v[1]: k for k, v in oir_sum.items()}


def afr_entry(i):
    ln = afr[i]
    m = re.match(r"^- \*\*Group (B\d\d-TG\d+) — ", ln)
    if m:
        return "group " + m.group(1)
    m = re.match(r"^- \*\*(" + lib.ID_RE + r") \(item \d+; group (B\d\d-TG\d+) — ", ln)
    if m:
        return "record bullet %s (group %s)" % (m.group(1), m.group(2))
    m = re.match(r"^Batch (B\d\d) of A11", ln)
    if m:
        return "batch " + m.group(1) + " paragraph"
    m = re.match(r"^Part (AU\d) of A11", ln)
    if m:
        return "part " + m.group(1) + " paragraph"
    c = lib.split_row(ln)
    if c and re.fullmatch(lib.ID_RE, c[0]):
        return "finding row " + c[0]
    return "text: " + ln[:40].replace("|", "/")


units = []   # (register, line, entry, full line, [texts])
for i in range(fas, fae):
    ln = afr[i]
    if ln.strip():
        c = lib.split_row(ln)
        units.append(("AFR", i + 1, afr_entry(i), ln, c if c else [ln]))
for i in range(oas, oae):
    ln = oir[i]
    if not ln.strip():
        continue
    c = lib.split_row(ln)
    if i + 1 in ent_line:
        k, f = ent_line[i + 1]
        where = "%s / %s" % (k, f)
        texts = c[1:] if c else [ln]
    elif i + 1 in sum_line:
        where = "summary row %s" % sum_line[i + 1]
        texts = c
    else:
        where = "text: " + ln[:40].replace("|", "/")
        texts = c if c else [ln]
    units.append(("OIR", i + 1, where, ln, texts))
for i in range(tas, tae):
    ln = tcr[i]
    if ln.strip():
        c = lib.split_row(ln)
        units.append(("TCR", i + 1, "field " + (c[0] if c else ln[:30]), ln, c[1:] if c else [ln]))

W("C11 PHASE 2 INPUTS (raw output of work/c11_phase2.py; files at %s)" % lib.COMMIT_FULL)
W("AFR A11 section lines %d-%d; OIR A11 section lines %d-%d (%d entries); TCR entry A11 lines %d-%d" % (
    fas + 1, fae, oas + 1, oae, len(oir_ent), tas + 1, tae))
W("Label forms: L1 = '%s'; L1s = '%s' (where L1 does not stand);" % (L1, L1S))
W("  L1b = 'CARRIED FORWARD - NOT APPROVED' (where neither L1 nor L1s stands);")
W("  L2 = 'carried forward, not approved'; L3 = 'Phase 2 investigation inputs only'; L3s = 'Phase 2 investigation")
W("  input' (not followed by 's only'); P2C = 'Phase 2 consideration'; CF = 'for carry-forward'.")
W("")

# ---------------------------------------------------------------- A
W("A. EVERY OCCURRENCE OF A FORM, BY REGISTER, LINE AND ENTRY")
counts = {}
for reg, lno, where, ln, _t in units:
    hit = [(f, len(rx.findall(ln))) for f, rx in FORMS if rx.search(ln)]
    for f, n in hit:
        counts[(reg, f)] = counts.get((reg, f), 0) + n
    if hit:
        W("  %s line %d [%s]: %s" % (reg, lno, where, ", ".join("%s x%d" % h for h in hit)))
for reg in ("AFR", "OIR", "TCR"):
    W("A totals %s: %s" % (reg, ", ".join("%s %d" % (f, counts.get((reg, f), 0)) for f, _ in FORMS)))
W("")

# ---------------------------------------------------------------- B
W("B. AFR TREATMENT BULLETS (group bullets of B01 to B08; record bullets of B09 to B21): EACH FUTURE-SYSTEM")
W("   CONSIDERATION ACCEPTED BY RAMA AND ITS LABEL")
grp = [(lno, where, ln) for reg, lno, where, ln, _t in units if reg == "AFR" and
       (where.startswith("group ") or where.startswith("record bullet "))]
fsc = re.compile(r"Future-system considerations? accepted by Rama \(((?:[^()]|\([^()]*\))*)\)")
bad_b = []
n_phr = 0
for lno, where, ln in grp:
    ps = [m.group(1) for m in fsc.finditer(ln)]
    n_phr += len(ps)
    ok = bool(ps) and all(L1 in p for p in ps)
    if not ok:
        bad_b.append(where)
    src = "; ".join(sorted(set(p.split("; ")[0] for p in ps)))
    W("  %s (line %d): phrases %d; L1 in each: %s; source: %s" % (where, lno, len(ps), "yes" if ok else "NO",
                                                                 clip(src, 170)))
n_g = sum(1 for g in grp if g[1].startswith("group "))
W("B totals: bullets %d (group %d, record %d); consideration phrases %d; without L1: %d %s" % (
    len(grp), n_g, len(grp) - n_g, n_phr, len(bad_b), bad_b))
W("")

# ---------------------------------------------------------------- C
W("C. ACCEPTANCE SENTENCES AND THEIR CLASS (LABEL, LIMIT, PARAGRAPH, NONE)")
acc_rows = []
for reg, lno, where, ln, texts in units:
    for t in texts:
        for s in sentences(t):
            if not (ACC.search(s) and CONS.search(s)):
                continue
            labs = labels_in(s)
            if labs:
                cls = "LABEL " + ",".join(labs)
            elif LIMIT.search(s):
                cls = "LIMIT"
            elif labels_in(ln):
                cls = "PARAGRAPH (" + ",".join(labels_in(ln)) + " in the same line)"
            else:
                cls = "NONE"
            acc_rows.append((reg, lno, where, cls, s))
for reg, lno, where, cls, s in acc_rows:
    W("  %s line %d [%s] %s" % (reg, lno, where, cls))
    W("      \"%s\"" % clip(s, 420))
tot = {}
for r in acc_rows:
    key = (r[0], r[3].split(" ")[0])
    tot[key] = tot.get(key, 0) + 1
W("C totals: %s" % "; ".join("%s %s %d" % (k[0], k[1], v) for k, v in sorted(tot.items())))
W("C, class NONE (each read in the results file):")
for reg, lno, where, cls, s in acc_rows:
    if cls == "NONE":
        W("  %s line %d [%s]: \"%s\"" % (reg, lno, where, clip(s, 700)))
W("")

# ---------------------------------------------------------------- D
W("D. REQUIREMENT AND DESIGN WORDS IN EVERY SENTENCE OF A LINE THAT CARRIES A LABEL FORM (L1, L1s, L1b, L2, L3, L3s)")
nneg = nquo = 0
others = []
quoted_words = {}
nlab_lines = 0
for reg, lno, where, ln, texts in units:
    if not labels_in(ln):
        continue
    nlab_lines += 1
    for t in texts:
        for s in sentences(t):
            for m in REQ.finditer(s):
                before = s[max(0, m.start() - 60):m.start()]
                if s[:m.start()].count('"') % 2 == 1:
                    nquo += 1
                    w = m.group(1).lower()
                    quoted_words[w] = quoted_words.get(w, 0) + 1
                elif NEG.search(before):
                    nneg += 1
                else:
                    others.append((reg, lno, where, m.group(1), s[max(0, m.start() - 150):m.end() + 100]))
W("Lines with a label form: %d. Words: negated %d; quoted %d (%s); other %d" % (
    nlab_lines, nneg, nquo, ", ".join("%s %d" % kv for kv in sorted(quoted_words.items())), len(others)))
for o in others:
    W("  %s line %d [%s] '%s': \"...%s...\"" % (o[0], o[1], o[2], o[3], clip(o[4], 300)))
W("")

# ---------------------------------------------------------------- E
W("E. OIR A11 ENTRIES: PHASE 2 WORDING BY ENTRY (Status first; other fields after)")
no_p2 = []
for k in sorted(oir_ent):
    e = oir_ent[k]
    found = []
    for f, (ln, t) in sorted(e["fields"].items(), key=lambda x: x[1][0]):
        for s in sentences(t):
            fs = [n for n, rx in FORMS if rx.search(s)]
            if fs:
                found.append((f, ln, ",".join(fs), s))
    if not found:
        no_p2.append(k)
        W("  %s: no Phase 2 wording; title: %s" % (k, clip(e["title"], 200)))
        continue
    st = [x for x in found if x[0] == "Status"]
    W("  %s: %d sentence(s); Status (line %d): %s" % (k, len(found), e["fields"]["Status"][0],
                                                     " / ".join("[%s] %s" % (x[2], clip(x[3], 230)) for x in st)
                                                     if st else "no Phase 2 wording in Status"))
    for f, ln, fs, s in found:
        if f != "Status":
            W("      %s (line %d) [%s]: \"%s\"" % (f, ln, fs, clip(s, 230)))
W("OIR entries with no Phase 2 wording: %d (%s)" % (len(no_p2), ", ".join(no_p2) or "none"))
W("")

# ---------------------------------------------------------------- F
W("F. TCR ENTRY A11: EVERY SENTENCE WITH A FORM")
for reg, lno, where, ln, texts in units:
    if reg != "TCR":
        continue
    for t in texts:
        for s in sentences(t):
            fs = [n for n, rx in FORMS if rx.search(s)]
            if fs:
                W("  line %d [%s] [%s]: \"%s\"" % (lno, where, ",".join(fs), clip(s, 400)))
W("")

# ---------------------------------------------------------------- G
W("G. PROVENANCE: RAMA'S WORDS OF ACCEPTANCE IN EACH ANSWER FILE (pinned copies; provenance only)")
pins = {}
with open(lib.INPUTS + "/PROVENANCE_PINS.tsv", encoding="utf-8") as f:
    for line in f:
        c = line.rstrip("\n").split("\t")
        if len(c) >= 2:
            pins[c[0]] = c[1]
answer_files = sorted(p for p in pins if p.startswith("provenance/step8/") and "/rama/" in p and re.search(
    r"ANSWERS|DECISIONS|REPLY_TO_CLAUDE", os.path.basename(p)) and "READBACK" not in p and "STRAY" not in p)
for rel in answer_files:
    with open(lib.INPUTS + "/" + rel, "rb") as f:
        b = f.read()
    h = hashlib.sha256(b).hexdigest()
    W("  %s (SHA-256 %s; pin %s)" % (rel, h[:8], "MATCH" if pins[rel] == h else "MISMATCH"))
    for i, ln in enumerate(b.decode("utf-8").split("\n")):
        if ACC.search(ln) and re.search(r"Phase 2|future|carr|suggest|recommend|safeguard", ln, re.I):
            W("      line %d: %s" % (i + 1, clip(ln, 320)))
W("")

# ---------------------------------------------------------------- H
W("H. SUMMARY")
for reg in ("AFR", "OIR", "TCR"):
    W("%s: %s" % (reg, ", ".join("%s %d" % (f, counts.get((reg, f), 0)) for f, _ in FORMS)))
W("AFR treatment bullets %d (group %d, record %d): consideration phrases %d, each with L1: %s" % (
    len(grp), n_g, len(grp) - n_g, n_phr, "yes" if not bad_b else "NO"))
W("Acceptance sentences %d: LABEL %d; LIMIT %d; PARAGRAPH %d; NONE %d" % (
    len(acc_rows), sum(1 for r in acc_rows if r[3].startswith("LABEL")), sum(1 for r in acc_rows if r[3] == "LIMIT"),
    sum(1 for r in acc_rows if r[3].startswith("PARAGRAPH")), sum(1 for r in acc_rows if r[3] == "NONE")))
W("Requirement/design words in the %d lines with a label form: negated %d; quoted %d; other %d" % (
    nlab_lines, nneg, nquo, len(others)))
W("OIR entries with no Phase 2 wording: %d" % len(no_p2))
p = out.close()
print("wrote", p)
