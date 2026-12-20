#!/usr/bin/env python3
"""V90 — part G: quotations, IDs and numbers in the drafting helper's results file (step9-checker's own script; not
its c99_selfcheck.py, which is neither imported nor adapted).

Input: draft/A11_STEP9_RESULTS_2026-12-19.txt (data). Sources searched: every committed file at 35a0516 (git ls-tree
and git show); the five registers at 7b83e37 (earlier wording); briefs/BRIEF_STEP9_DRAFTER.md, the common brief as it
stood on the branch (DWIP 5e0d9262, Revision 3) and as it stands now; the drafting helper's raw files, scripts,
START_LOG.md and PROGRESS_LOG.md lines 1 to 55; the results file itself. Provenance copies are not opened (the briefs
keep them to confirming Rama's answers in register entries); a quotation whose context names one is listed.
A. Quotations: every pair of straight double quotes (joined across line breaks), and every single-quoted form that
   holds a double quote. Each is looked up verbatim (white space collapsed; "..." and "…" split it into parts that
   must occur in order). Verdict: in a file named next to it; in a file not named next to it; no file named next to
   it; a placeholder form; not found. Where a line number stands right before or after it, whether the quotation is
   at that line (the cited line, 2 lines either side) of the named file.
B. IDs: every token of the form PREFIX-NUMBER (records, entries, decisions, deviations and the like), checked as a
   token in the committed files; the drafting helper's own S9- IDs are listed apart.
C. Numbers: every number that may be a count (not a line, section, date, time, year, ID or hash), checked as a token
   in the raw files its paragraph or section names; the rest listed with their sentence.
Output: raw/V90_results_check.txt. Deterministic.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

DC = "5e0d9262f7a4ddace35dc4b15785561f46bf2e26"
RESF = os.path.join(lib.DRAFT, "A11_STEP9_RESULTS_2026-12-19.txt")
OUT = []


def w(s=""):
    OUT.append(s)


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def short(s, n=150):
    s = norm(s)
    return s if len(s) <= n else s[:n - 3] + "..."


# ---- sources ---------------------------------------------------------------------------------------------------------
paths = sorted(x for x in lib.git("ls-tree", "-r", "--name-only", lib.COMMIT).decode("utf-8").split("\n") if x)
SRC = {}      # name -> (normalized text, list of raw lines)
for p in paths:
    t = lib.git("show", "%s:%s" % (lib.COMMIT, p)).decode("utf-8", "replace")
    SRC["committed:" + p] = t
for p in (lib.AUDIT, lib.STUDY, lib.AFR, lib.OIR, lib.TCR, lib.DR, lib.SI):
    try:
        SRC["7b83e37:" + p] = lib.git("show", "7b83e37:%s" % p).decode("utf-8", "replace")
    except RuntimeError:
        pass
SRC["brief:BRIEF_STEP9_DRAFTER.md"] = open(os.path.join(lib.F, "briefs", "BRIEF_STEP9_DRAFTER.md"),
                                           encoding="utf-8").read()
SRC["brief:BRIEF_STEP9_COMMON.md (Revision 3, branch)"] = lib.git(
    "show", "%s:WIP_A11_FIELDWORK/STEP9/briefs/BRIEF_STEP9_COMMON.md" % DC, repo=lib.DWIP).decode("utf-8")
SRC["brief:BRIEF_STEP9_COMMON.md (now)"] = open(os.path.join(lib.F, "briefs", "BRIEF_STEP9_COMMON.md"),
                                                encoding="utf-8").read()
for d in ("raw", "work"):
    for fn in sorted(os.listdir(os.path.join(lib.DRAFT, d))):
        if fn in ("C99_selfcheck.txt", "c99_selfcheck.py"):
            continue   # these hold copies of the results file's own quotations
        SRC["%s:%s" % (d, fn)] = open(os.path.join(lib.DRAFT, d, fn), encoding="utf-8").read()
SRC["log:START_LOG.md"] = open(os.path.join(lib.DRAFT, "START_LOG.md"), encoding="utf-8").read()
SRC["provenance via my C09:V09_records_obs.txt"] = open(os.path.join(lib.RAW, "V09_records_obs.txt"),
                                                       encoding="utf-8").read()
SRC["log:PROGRESS_LOG.md 1-55"] = "\n".join(
    open(os.path.join(lib.F, "PROGRESS_LOG.md"), encoding="utf-8").read().split("\n")[:55])
RES = open(RESF, encoding="utf-8").read()
SRC["self:results file"] = RES
NSRC = {k: norm(v) for k, v in SRC.items()}
LINES = {k: v.split("\n") for k, v in SRC.items()}
w("V90 — part G: quotations, IDs and numbers in the drafting helper's results file (step9-checker)")
w("Results file: draft/A11_STEP9_RESULTS_2026-12-19.txt, %d lines. Sources: %d committed files at 35a0516; %d "
  "registers at 7b83e37; 3 briefs; %d raw files, %d scripts, START_LOG.md, PROGRESS_LOG.md lines 1 to 55; the "
  "results file." % (len(RES.split("\n")) - 1, len(paths), sum(1 for k in SRC if k.startswith("7b83e37:")),
                     sum(1 for k in SRC if k.startswith("raw:")), sum(1 for k in SRC if k.startswith("work:"))))
w("")

# ---- the results file as one text with line positions ------------------------------------------------------------------
RL = RES.split("\n")
starts = []
o = 0
for ln in RL:
    starts.append(o)
    o += len(ln) + 1


def line_of(off):
    lo, hi = 0, len(starts) - 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if starts[mid] <= off:
            lo = mid
        else:
            hi = mid - 1
    return lo + 1


def heads():
    hs = []
    for i, t in enumerate(RL, 1):
        m = re.match(r"^(C\d\d)\. ", t) or re.match(r"^(\d{1,2})\. [A-Z]", t)
        if m:
            hs.append((i, m.group(1)))
    return hs


HS = heads()


def section(n):
    s = "(top)"
    for i, k in HS:
        if i <= n:
            s = k
    return s


def para_bounds(n):
    """Lines of the paragraph holding line n: up to a blank line, a heading or a line starting a bullet."""
    a = n
    while a > 1 and RL[a - 2].strip() and not re.match(r"^\s*(- |\d+\.\d* |[A-Z]\d\d\. |S9-)", RL[a - 1]):
        a -= 1
    b = n
    while b < len(RL) and RL[b].strip() and not re.match(r"^\s*(- |\d+\.\d* |C\d\d\. |S9-)", RL[b]):
        b += 1
    return a, b


# ---- file names next to a quotation -------------------------------------------------------------------------------------
TOPICS = {}
for p in paths:
    m = re.search(r"TOPIC_WISE_DOCUMENTATION/(A\d\d)_[^/]+/(A\d\d)_(AUDIT|RECONCILED_TOPIC_RECORD|STUDY)_", p)
    if m:
        TOPICS[(m.group(1), m.group(3))] = p
NAME_RX = [
    (r"\b(A\d\d) AUDIT\b", lambda m: ["committed:" + TOPICS.get((m.group(1), "AUDIT"), "")]),
    (r"\b(A\d\d) RECONCILED TOPIC RECORD\b",
     lambda m: ["committed:" + TOPICS.get((m.group(1), "RECONCILED_TOPIC_RECORD"), "")]),
    (r"\bAUDIT\b|A11_AUDIT_2026-12-16\.md", lambda m: ["committed:" + lib.AUDIT]),
    (r"\bSTUDY\b", lambda m: ["committed:" + lib.STUDY]),
    (r"\bAFR\b|Audit Findings Register", lambda m: ["committed:" + lib.AFR, "7b83e37:" + lib.AFR]),
    (r"\bOIR\b|Open Issues Register", lambda m: ["committed:" + lib.OIR, "7b83e37:" + lib.OIR]),
    (r"\bTCR\b|Topic Completion Register", lambda m: ["committed:" + lib.TCR, "7b83e37:" + lib.TCR]),
    (r"\bDR\b|Decision Register|\bD-\d+\b", lambda m: ["committed:" + lib.DR]),
    (r"Source Inventory", lambda m: ["committed:" + lib.SI]),
    (r"intent-sources|INTENT", lambda m: ["committed:" + lib.INTENT]),
    (r"evidence/(A11_[A-Z0-9_]+_2026-12-1\d\.md)", lambda m: ["committed:" + lib.TOPIC + "evidence/" + m.group(1)]),
    (r"raw/(C\d\d[A-Za-z0-9_]*\.txt)", lambda m: ["raw:" + m.group(1)]),
    (r"work/([a-z0-9_]+\.py)", lambda m: ["work:" + m.group(1)]),
    (r"drafter brief|BRIEF_STEP9_DRAFTER", lambda m: ["brief:BRIEF_STEP9_DRAFTER.md"]),
    (r"common brief|BRIEF_STEP9_COMMON", lambda m: ["brief:BRIEF_STEP9_COMMON.md (Revision 3, branch)",
                                                    "brief:BRIEF_STEP9_COMMON.md (now)"]),
    (r"\bbriefs?\b", lambda m: ["brief:BRIEF_STEP9_DRAFTER.md", "brief:BRIEF_STEP9_COMMON.md (Revision 3, branch)"]),
    (r"START_LOG", lambda m: ["log:START_LOG.md"]),
    (r"PROGRESS_LOG", lambda m: ["log:PROGRESS_LOG.md 1-55"]),
    (r"\bthis file\b|section \d\b|\bC\d\d\b|\bC\d{1,2}'s\b", lambda m: ["self:results file"]),
    (r"Rama's answers file|the B22 sheet|read-back|\bconfirmation\b",
     lambda m: ["provenance via my C09:V09_records_obs.txt"]),
    (r"provenance|answer sheet|answer files?|\bplan\b|inputs/provenance", lambda m: ["PROVENANCE"]),
]


def names_near(a, b):
    text = RES[a:b]
    out = []
    for rx, f in NAME_RX:
        for m in re.finditer(rx, text):
            for x in f(m):
                if x and x != "committed:" and x not in out:
                    out.append(x)
    return out


def parts_of(q):
    ps = [norm(x) for x in re.split(r"\.\.\.|…|«|»", q)]
    return [x for x in ps if x]


def found_in(ps, key):
    t = NSRC[key]
    pos = 0
    for x in ps:
        i = t.find(x, pos)
        if i < 0:
            return False
        pos = i + len(x)
    return True


def where(ps, a=None, b=None):
    """Sources holding the parts in order; for the results file itself, the quotation's own place is blanked."""
    out = []
    for k in SRC:
        if k == "self:results file":
            if a is None:
                continue
            t = norm(RES[:a] + " " * (b - a) + RES[b:])
            p0 = 0
            ok = True
            for x in ps:
                i = t.find(x, p0)
                if i < 0:
                    ok = False
                    break
                p0 = i + len(x)
            if ok:
                out.append(k)
        elif found_in(ps, k):
            out.append(k)
    return out


def at_line(ps, key, n1, n2):
    ls = LINES[key]
    a = max(0, n1 - 3)
    b = min(len(ls), n2 + 2)
    t = norm(" ".join(ls[a:b]))
    return all(x in t for x in ps[:1])


# ---- A. quotations -------------------------------------------------------------------------------------------------------
qs = []
dq = [m.start() for m in re.finditer('"', RES)]
prs = list(zip(dq[0::2], dq[1::2]))
for j, (a, b) in enumerate(prs):
    qs.append((a, b + 1, RES[a + 1:b], "double"))
    # a quotation nested at the end of another ("... marked "X"") pairs as a fragment and an empty pair: the outer
    # quotation, inner marks kept, is checked as a whole too
    if b == a + 1 and j > 0:
        a0 = prs[j - 1][0]
        qs.append((a0, b + 1, RES[a0 + 1:b], "nested (outer)"))
for m in re.finditer(r"(?<![A-Za-z0-9])'([^'\n]*(?:\n[^'\n]*)?\"[^'\n]*(?:\n[^'\n]*)?)'(?![A-Za-z0-9])", RES):
    qs.append((m.start(), m.end(), m.group(1), "single"))
qs.sort()
w("A. Quotations: %d (double-quote pairs %d, %s unpaired; single-quoted forms holding a double quote %d; nested "
  "quotations also checked whole %d)" % (
      len(qs), len(dq) // 2, "none" if len(dq) % 2 == 0 else "one", sum(1 for x in qs if x[3] == "single"),
      sum(1 for x in qs if x[3] == "nested (outer)")))
cats = {"in a file named next to it": [], "in a file named in its paragraph": [], "in a file named in its section": [],
        "in a file not named next to it": [], "no file named next to it": [],
        "placeholder form": [], "names a provenance copy, not found elsewhere": [], "NOT FOUND": []}
SEC_SPAN = {}
for j, (i, k) in enumerate(HS):
    SEC_SPAN[k] = (i, HS[j + 1][0] - 1 if j + 1 < len(HS) else len(RL))
linechk = {"at the cited line": 0, "cited line differs": []}
for a, b, q, kind in qs:
    n = line_of(a)
    pa, pb = para_bounds(n)
    lo = max(starts[pa - 1], a - 260)
    hi = min(starts[pb - 1] + len(RL[pb - 1]), b + 120)
    near = names_near(lo, hi)
    ps = parts_of(q)
    rec = (n, section(n), kind, q, near)
    if re.search(r"<[A-Za-z][^<>]*>", q) or not ps or all(len(x) <= 2 for x in ps):
        cats["placeholder form"].append(rec + ([],))
        continue
    hits = where(ps, a, b)
    named = [k for k in near if k in SRC]
    inn = [k for k in hits if k in named]
    if inn:
        cats["in a file named next to it"].append(rec + (inn,))
        # line number right before or after the quotation
        before = RES[max(0, a - 45):a]
        after = RES[b:b + 45]
        mm = (re.search(r"(?:lines?|L)\s?(\d{1,5})(?:\s?(?:-|–|to)\s?(\d{1,5}))?[^\d]{0,12}$", before) or
              re.match(r"^[^\d\"]{0,14}?(?:lines?|L)\s?(\d{1,5})(?:\s?(?:-|–|to)\s?(\d{1,5}))?", after))
        if mm:
            n1 = int(mm.group(1))
            n2 = int(mm.group(2)) if mm.group(2) else n1
            if any(at_line(ps, k, n1, n2) for k in inn):
                linechk["at the cited line"] += 1
            else:
                linechk["cited line differs"].append((n, q, mm.group(0), inn))
    elif hits:
        pnames = [k for k in names_near(starts[pa - 1], starts[pb - 1] + len(RL[pb - 1])) if k in SRC]
        sa, sb = SEC_SPAN.get(section(n), (1, len(RL)))
        snames = [k for k in names_near(starts[sa - 1], starts[sb - 1] + len(RL[sb - 1])) if k in SRC]
        if [k for k in hits if k in pnames]:
            cats["in a file named in its paragraph"].append(rec + ([k for k in hits if k in pnames],))
        elif [k for k in hits if k in snames]:
            cats["in a file named in its section"].append(rec + ([k for k in hits if k in snames],))
        elif named:
            cats["in a file not named next to it"].append(rec + (hits,))
        else:
            cats["no file named next to it"].append(rec + (hits,))
    elif "PROVENANCE" in near:
        cats["names a provenance copy, not found elsewhere"].append(rec + ([],))
    else:
        cats["NOT FOUND"].append(rec + ([],))
for k, v in cats.items():
    w("  %s: %d" % (k, len(v)))
w("  of those in a named file with a line number right before or after: at the cited line (2 either side) %d; "
  "not there %d" % (linechk["at the cited line"], len(linechk["cited line differs"])))
w("")


def srcshort(k):
    return re.sub(r"^committed:.*/", "committed:", k)


for k in ("in a file not named next to it", "no file named next to it", "names a provenance copy, not found elsewhere",
          "NOT FOUND", "placeholder form"):
    w("A.%s — %s (%d)" % ({"in a file not named next to it": "1", "no file named next to it": "2",
                           "names a provenance copy, not found elsewhere": "3", "NOT FOUND": "4",
                           "placeholder form": "5"}[k], k, len(cats[k])))
    for n, sec, kind, q, near, hits in cats[k]:
        w("  line %d (%s, %s): \"%s\"" % (n, sec, kind, short(q, 110)))
        if k != "placeholder form":
            w("      named next to it: %s; found in: %s" % (
                ", ".join(srcshort(x) for x in near) or "none",
                ", ".join(srcshort(x) for x in hits[:4]) + (" (+%d more)" % (len(hits) - 4) if len(hits) > 4 else "")
                if hits else "none"))
    w("")
w("A.6 — in a named file, but not at the line number next to it (%d); the sources that hold it at that line" % len(
    linechk["cited line differs"]))
for n, q, cite, inn in linechk["cited line differs"]:
    mm = re.search(r"(\d{1,5})(?:\s?(?:-|–|to)\s?(\d{1,5}))?", cite)
    n1 = int(mm.group(1))
    n2 = int(mm.group(2)) if mm.group(2) else n1
    ps = parts_of(q)
    there = [k for k in SRC if k != "self:results file" and at_line(ps, k, n1, n2)]
    near15 = [k for k in inn if k != "self:results file" and at_line(ps, k, n1 + 2, n2 + 15)]
    firsts = []
    for k in inn[:2]:
        if k == "self:results file":
            continue
        key = ps[0][:40]
        hit = [j for j, x in enumerate(LINES[k], 1) if key in norm(x)]
        firsts.append("%s line %s" % (srcshort(k), ", ".join(map(str, hit[:4])) or "(spans lines)"))
    w("  line %d: \"%s\"; cited \"%s\"; found in: %s; at that line in: %s%s; first found at: %s" % (
        n, short(q, 80), norm(cite), ", ".join(srcshort(x) for x in inn),
        ", ".join(srcshort(x) for x in there) or "no source",
        "; within 15 lines after it in: " + ", ".join(srcshort(x) for x in near15) if near15 else "",
        "; ".join(firsts) or "-"))
w("")

# ---- B. IDs ---------------------------------------------------------------------------------------------------------------
w("B. IDs")
COMM = "\n".join(v for k, v in SRC.items() if k.startswith("committed:"))
idrx = re.compile(r"(?<![A-Za-z0-9-])((?:[A-Z][A-Za-z0-9]{0,3})-(?:[A-Z]?\d{1,4}[a-z]?))(?![A-Za-z0-9]|-\d)")
ids = {}
for m in idrx.finditer(RES):
    tok = m.group(1)
    if re.match(r"^(SHA|UTF|ISO|IST)-", tok):
        continue
    ids.setdefault(tok, []).append(line_of(m.start()))
own = sorted(t for t in ids if t.startswith("S9-"))
rest = sorted(t for t in ids if not t.startswith("S9-"))
miss = []
for t in rest:
    if not re.search(r"(?<![A-Za-z0-9-])%s(?![A-Za-z0-9]|-\d)" % re.escape(t), COMM):
        miss.append(t)
w("  distinct tokens: %d; the drafting helper's own S9- IDs: %d (%s)" % (len(ids), len(own), ", ".join(own)))
w("  other tokens: %d; found as a token in the committed files: %d; not found: %d" % (len(rest), len(rest) - len(miss),
                                                                                   len(miss)))
for t in miss:
    ln = ids[t]
    w("    %s (results lines %s): \"%s\"" % (t, ", ".join(map(str, sorted(set(ln))[:6])),
                                            short(RL[ln[0] - 1], 110)))
pref = {}
for t in rest:
    pref.setdefault(re.sub(r"\d.*$", "", t), 0)
    pref[re.sub(r"\d.*$", "", t)] += 1
w("  tokens by prefix: %s" % ", ".join("%s %d" % (k, v) for k, v in sorted(pref.items())))
w("")

# ---- C. numbers -----------------------------------------------------------------------------------------------------------
w("C. Numbers that may be counts, against the raw files named in their paragraph or section")
sec_raw = {}
for i, t in enumerate(RL, 1):
    for m in re.finditer(r"raw/(C\d\d[A-Za-z0-9_]*\.txt)", t):
        sec_raw.setdefault(section(i), set()).add(m.group(1))
CHK_RAW = {}
for fn in os.listdir(os.path.join(lib.DRAFT, "raw")):
    CHK_RAW.setdefault(fn[:3], set()).add(fn)
numrx = re.compile(r"(?<![\w.:/#-])(\d{1,3}(?:,\d{3})+|\d+)(?![\w:/]|\.\d|-\d)")
SKIP_BEFORE = re.compile(r"(?:\blines?|\bL|\bsection|\bsections|\bstep|\bsteps|\bRevision|\bcolumn|\bcolumns|\bcell|"
                         r"\bcells|\bcheck|\bpart|\bitem|\bitems|\brow|\brows|\bRound|\bbatch|\bto|\band|\bor|,|\bAU|"
                         r"\bDocument|\bfield lines|\bn\.|\bentry|\bentries)\s*$")
total = found = 0
notf = []
for i, t in enumerate(RL, 1):
    sec = section(i)
    pa, pb = para_bounds(i)
    ptxt = "\n".join(RL[pa - 1:pb])
    rawn = set(re.findall(r"raw/(C\d\d[A-Za-z0-9_]*\.txt)", ptxt)) | sec_raw.get(sec, set())
    for cm in re.findall(r"\b(C\d\d)\b", ptxt):
        rawn |= CHK_RAW.get(cm, set())
    if not rawn:
        rawn = set(CHK_RAW.get(sec, set()))
    for m in numrx.finditer(t):
        s = m.group(1)
        before = t[:m.start()]
        if re.search(r"(\d{1,2}-[A-Za-z]{3}-)$", before) or s in ("2026",):
            continue
        if re.match(r"^-[A-Z][a-z]{2}-\d{4}", t[m.end():]) or re.search(r"(STEP|RESUME)\s*$", before) or (
                before.endswith("(") and t[m.end():m.end() + 1] == ")") or (
                m.start() == 0 and re.match(r"^\d{1,2}\. [A-Z]", t)):
            continue   # a date, a title or label number, a clause number, a heading number
        if SKIP_BEFORE.search(before[-22:]):
            # a line, section, step, revision, row or range end; but keep "and"/"or"/"," lists of counts below
            if not re.search(r"(?:\band|\bor|,|\bto)\s*$", before[-6:]) or re.search(
                    r"(?:lines?|L|sections?|rows?)\s+[\d, -]*(?:and|or|,|to)\s*$", before[-40:]):
                continue
        after = t[m.end():m.end() + 6]
        if re.match(r"^\s?(IST|bytes|s\b|min\b)", after) or re.match(r"^\s?%", after):
            continue
        total += 1
        v = s.replace(",", "")
        ok = False
        for fn in sorted(rawn):
            p = os.path.join(lib.DRAFT, "raw", fn)
            if not os.path.isfile(p):
                continue
            rt = open(p, encoding="utf-8").read()
            if re.search(r"(?<![\d.])(%s|%s)(?![\d])" % (re.escape(v), re.escape(s)), rt):
                ok = True
                break
        if ok:
            found += 1
        else:
            notf.append((i, sec, s, sorted(rawn), t))
w("  numbers: %d; found as a token in a raw file named in the paragraph or section: %d; not found there: %d" % (
    total, found, len(notf)))


def rawtext(fn):
    return open(os.path.join(lib.DRAFT, "raw", fn), encoding="utf-8").read()


def settle(i, s):
    """Numbers settled from the raw files or the committed files (recomputed, or found in another named file)."""
    if s == "1149":
        ln = [x for x in rawtext("C12_evidence_refs.txt").split("\n") if x.startswith("Defined IDs by kind:")][0]
        v = sum(int(x) for x in re.findall(r" (\d+)(?:;|$)", ln))
        return "recomputed: the sum of raw/C12_evidence_refs.txt \"Defined IDs by kind\" = %d" % v, v == 1149
    if s == "256":
        v = 0
        f = False
        for x in rawtext("C14_registers.txt").split("\n"):
            if x.startswith("A.entry:"):
                f = True
                continue
            if f and re.match(r"^[A-Z]\.", x):
                f = False
            if f and re.match(r"^  A11-\d+ \|", x):
                mm = re.search(r"TCR (\d+)", x)
                v += int(mm.group(1)) if mm else 0
        return "recomputed: the sum of the TCR counts of the 84 entries in raw/C14_registers.txt A.entry = %d" % v, \
            v == 256
    if s == "127":
        rows = [x.split(" | ") for x in rawtext("C03_severity.txt").split("\n") if re.match(r"^[A-Z]{2}-\d\d \|", x)]
        lat = [r[0] for r in rows if len(r) > 4 and r[4].strip() == "latent"]
        held = [h for h in ("XF-61", "LC-25") if h in lat]
        return "recomputed: raw/C03_severity.txt section A rows marked latent %d, less the held items %s = %d" % (
            len(lat), " and ".join(held), len(lat) - len(held)), len(lat) - len(held) == 127
    if s == "64":
        ok = "provenance pins checked: 64" in rawtext("C00_pins.txt")
        return "found in raw/C00_pins.txt (\"provenance pins checked: 64\"), which the header's paragraph does not " \
               "name", ok
    if s in ("2749", "4337", "6165", "7992", "9610", "10578"):
        sec = {"2749": "6.2.1", "4337": "7.2.1", "6165": "8.2.1", "7992": "9.2.1", "9610": "10.2.1",
               "10578": "11.2.1"}[s]
        al = lib.lines(lib.AUDIT)
        ok = sec in al[int(s) - 1]
        return "a line number (the %s heading): AUDIT line %s holds \"%s\": %s" % (sec, s, sec, "yes" if ok else "no"), \
            ok
    return None


left = []
for i, sec, s, rawn, t in notf:
    r = settle(i, s)
    if r:
        w("    line %d (%s): %s — %s: %s" % (i, sec, s, r[0], "EQUAL" if r[1] else "NOT EQUAL"))
    else:
        left.append((i, sec, s, rawn, t))
w("  not settled (%d):" % len(left))
for i, sec, s, rawn, t in left:
    w("    line %d (%s): %s — raw files: %s — \"%s\"" % (i, sec, s, ", ".join(rawn) or "none", short(t, 100)))

lib.write_raw("V90_results_check.txt", OUT)
print("V90: %d lines; quotations %d; NOT FOUND %d; IDs not found %d; numbers not found %d" % (
    len(OUT), len(qs), len(cats["NOT FOUND"]), len(miss), len(notf)))
