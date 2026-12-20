#!/usr/bin/env python3
"""V99 — the checker's self-check of its own report (step9-checker's own script).

Input: check/A11_STEP9_CHECK_2026-12-20.txt. Sources: the committed files at 35a0516; the five registers at 7b83e37;
the briefs (now, and the common brief as on the branch, Revision 3); the drafting helper's files (results file, raw
files, scripts, START_LOG.md), PROGRESS_LOG.md, the hand-back and the input lists; my START_LOG.md and raw files
(including part B's repro/raw/); the report itself with the quotation's own place blanked.
A. Every quotation in the report (straight double-quote pairs; single-quoted forms holding a double quote; nested
   quotations as a whole where they close together): found in a file named next to it, in its paragraph, in its
   section, elsewhere only, or not found; placeholder forms listed.
B. Every ID token (PREFIX-NUMBER): found in the committed files, the drafting helper's files or my raw files.
C. Every number that may be a count: found as a token in my raw files named in its paragraph or section, in any of
   my raw files, or in the drafting helper's file its paragraph names; the rest listed.
Output: raw/V99_selfcheck.txt. Deterministic.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

DC = "5e0d9262f7a4ddace35dc4b15785561f46bf2e26"
REP = os.path.join(lib.CHECK, "A11_STEP9_CHECK_2026-12-20.txt")
OUT = []


def w(s=""):
    OUT.append(s)


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def short(s, n=140):
    s = norm(s)
    return s if len(s) <= n else s[:n - 3] + "..."


def rd(p):
    return open(p, encoding="utf-8").read()


paths = sorted(x for x in lib.git("ls-tree", "-r", "--name-only", lib.COMMIT).decode("utf-8").split("\n") if x)
SRC = {}
for p in paths:
    SRC["committed:" + p] = lib.git("show", "%s:%s" % (lib.COMMIT, p)).decode("utf-8", "replace")
for p in (lib.AFR, lib.OIR, lib.TCR, lib.DR, lib.SI):
    SRC["7b83e37:" + p] = lib.git("show", "7b83e37:%s" % p).decode("utf-8", "replace")
for fn in sorted(os.listdir(os.path.join(lib.F, "briefs"))):
    SRC["brief:" + fn] = rd(os.path.join(lib.F, "briefs", fn))
SRC["brief:BRIEF_STEP9_COMMON.md (Revision 3, branch)"] = lib.git(
    "show", "%s:WIP_A11_FIELDWORK/STEP9/briefs/BRIEF_STEP9_COMMON.md" % DC, repo=lib.DWIP).decode("utf-8")
SRC["draft:results"] = rd(os.path.join(lib.DRAFT, "A11_STEP9_RESULTS_2026-12-19.txt"))
SRC["draft:START_LOG.md"] = rd(os.path.join(lib.DRAFT, "START_LOG.md"))
SRC["DWIP 2397883d:results"] = lib.git(
    "show", "2397883d:WIP_A11_FIELDWORK/STEP9/draft/A11_STEP9_RESULTS_2026-12-19.txt", repo=lib.DWIP).decode("utf-8")
for d in ("raw", "work"):
    for fn in sorted(os.listdir(os.path.join(lib.DRAFT, d))):
        SRC["draft %s:%s" % (d, fn)] = rd(os.path.join(lib.DRAFT, d, fn))
SRC["PROGRESS_LOG.md"] = rd(os.path.join(lib.F, "PROGRESS_LOG.md"))
SRC["hand-back"] = rd(os.path.join(lib.F, "inputs", "checker", "DRAFTER_HANDBACK_2026-12-20.txt"))
for fn in ("COMMITTED_PINS.tsv", "PROVENANCE_PINS.tsv"):
    SRC["inputs:" + fn] = rd(os.path.join(lib.F, "inputs", fn))
SRC["inputs:DRAFTER_OUTPUT_PINS.tsv"] = rd(os.path.join(lib.F, "inputs", "checker", "DRAFTER_OUTPUT_PINS.tsv"))
SRC["tools:backup_wip_step9.sh"] = rd(os.path.join(lib.F, "tools", "backup_wip_step9.sh"))
SRC["mine:START_LOG.md"] = rd(os.path.join(lib.CHECK, "START_LOG.md"))
for fn in sorted(os.listdir(lib.RAW)):
    if fn != "V99_selfcheck.txt":
        SRC["mine raw:" + fn] = rd(os.path.join(lib.RAW, fn))
for fn in sorted(os.listdir(os.path.join(lib.CHECK, "repro", "raw"))):
    SRC["mine repro:" + fn] = rd(os.path.join(lib.CHECK, "repro", "raw", fn))
for fn in sorted(os.listdir(os.path.join(lib.CHECK, "work"))):
    SRC["mine work:" + fn] = rd(os.path.join(lib.CHECK, "work", fn))
RES = rd(REP)
# section 11 reports this script's own counts (copied from this raw file); it is checked by that copying, not here
CUT = RES.find("\n11. CHECKER'S SELF-CHECK\n")
RES = RES[:CUT + 1] if CUT >= 0 else RES
NSRC = {k: norm(v) for k, v in SRC.items()}
RL = RES.split("\n")
starts = []
o = 0
for ln in RL:
    starts.append(o)
    o += len(ln) + 1

w("V99 — the checker's self-check of check/A11_STEP9_CHECK_2026-12-20.txt (step9-checker)")
w("Report: lines 1 to %d (sections 1 to 10; section 11 holds this file's counts). Sources: %d committed files; "
  "5 registers at 7b83e37; %d briefs; the drafting helper's files; "
  "PROGRESS_LOG.md; the hand-back; the input lists; my START_LOG.md, %d raw files, %d repro raw files, %d scripts." % (
      len(RL) - 1, len(paths), sum(1 for k in SRC if k.startswith("brief:")),
      sum(1 for k in SRC if k.startswith("mine raw:")), sum(1 for k in SRC if k.startswith("mine repro:")),
      sum(1 for k in SRC if k.startswith("mine work:"))))
w("")


def line_of(off):
    lo, hi = 0, len(starts) - 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if starts[mid] <= off:
            lo = mid
        else:
            hi = mid - 1
    return lo + 1


HS = []
for i, t in enumerate(RL, 1):
    m = re.match(r"^(C\d\d)\. ", t) or re.match(r"^(\d{1,2})\. [A-Z]{2}", t)
    if m:
        HS.append((i, m.group(1)))
SEC_SPAN = {}
for j, (i, k) in enumerate(HS):
    SEC_SPAN[k] = (i, HS[j + 1][0] - 1 if j + 1 < len(HS) else len(RL))


def section(n):
    s = "(top)"
    for i, k in HS:
        if i <= n:
            s = k
    return s


def para_bounds(n):
    a = n
    while a > 1 and RL[a - 2].strip() and not re.match(r"^\s*(- |\d+\.\d* |[A-Z]\d\d\. |S9-)", RL[a - 1]):
        a -= 1
    b = n
    while b < len(RL) and RL[b].strip() and not re.match(r"^\s*(- |\d+\.\d* |C\d\d\. |S9-)", RL[b]):
        b += 1
    return a, b


TOPICS = {}
for p in paths:
    m = re.search(r"TOPIC_WISE_DOCUMENTATION/(A\d\d)_[^/]+/(A\d\d)_(AUDIT|RECONCILED_TOPIC_RECORD|STUDY)_", p)
    if m:
        TOPICS[(m.group(1), m.group(3))] = p
REG7 = [lib.AFR, lib.OIR, lib.TCR]
NAME_RX = [
    (r"\b(A\d\d) AUDIT\b", lambda m: ["committed:" + TOPICS.get((m.group(1), "AUDIT"), "")]),
    (r"\bAUDIT\b", lambda m: ["committed:" + lib.AUDIT]),
    (r"\bSTUDY\b", lambda m: ["committed:" + lib.STUDY]),
    (r"\bAFR\b|Audit Findings Register", lambda m: ["committed:" + lib.AFR, "7b83e37:" + lib.AFR]),
    (r"\bOIR\b|Open Issues Register", lambda m: ["committed:" + lib.OIR, "7b83e37:" + lib.OIR]),
    (r"\bTCR\b|Topic Completion Register", lambda m: ["committed:" + lib.TCR, "7b83e37:" + lib.TCR]),
    (r"\bDR\b|Decision Register|\bD-\d+\b", lambda m: ["committed:" + lib.DR]),
    (r"intent|INTENT", lambda m: ["committed:" + lib.INTENT]),
    (r"evidence|P6", lambda m: ["committed:" + p for p in paths if "/evidence/" in p and lib.TOPIC in p]),
    (r"raw/(V\d\d[A-Za-z0-9_]*\.txt)", lambda m: ["mine raw:" + m.group(1)]),
    (r"repro/raw|copy|repro", lambda m: ["mine repro:C99_selfcheck.txt"]),
    (r"raw/(C\d\d[A-Za-z0-9_]*\.txt)", lambda m: ["draft raw:" + m.group(1)]),
    (r"draft/work/([a-z0-9_]+\.py)|\b(c\d\d[a-z0-9_]*\.py|lib\.py)",
     lambda m: ["draft work:" + (m.group(1) or m.group(2))]),
    (r"\bresults\b|its file|\bC\d\d\b", lambda m: ["draft:results"]),
    (r"START_LOG", lambda m: ["draft:START_LOG.md", "mine:START_LOG.md"]),
    (r"PROGRESS_LOG|\blog\b|\blines? \d+", lambda m: ["PROGRESS_LOG.md"]),
    (r"hand-back", lambda m: ["hand-back"]),
    (r"drafter brief|DRAFTER", lambda m: ["brief:BRIEF_STEP9_DRAFTER.md"]),
    (r"common brief|COMMON|Revision 3", lambda m: ["brief:BRIEF_STEP9_COMMON.md (Revision 3, branch)",
                                                   "brief:BRIEF_STEP9_COMMON.md"]),
    (r"CHECKER", lambda m: ["brief:BRIEF_STEP9_CHECKER.md"]),
    (r"backup script|tools/backup", lambda m: ["tools:backup_wip_step9.sh"]),
    (r"COMMITTED_PINS", lambda m: ["inputs:COMMITTED_PINS.tsv"]),
    (r"DWIP|branch|save|commit|\[[A-T](?:, [A-T])*\]", lambda m: ["mine raw:V84_deviations.txt",
                                                               "mine raw:V81_branch.txt"]),
    (r"Rama's (?:B22 )?answers?|answer lines", lambda m: ["mine raw:V09_records_obs.txt"]),
]


def names_near(a, b):
    text = RES[a:b]
    out = []
    for rx, f in NAME_RX:
        for m in re.finditer(rx, text):
            for x in f(m):
                if x and x != "committed:" and x in SRC and x not in out:
                    out.append(x)
    return out


def parts_of(q):
    return [x for x in (norm(y) for y in re.split(r"\.\.\.|…|«|»", q)) if x]


def found_in(ps, t):
    p0 = 0
    for x in ps:
        i = t.find(x, p0)
        if i < 0:
            return False
        p0 = i + len(x)
    return True


def where(ps, a, b):
    out = [k for k in SRC if found_in(ps, NSRC[k])]
    if found_in(ps, norm(RES[:a] + " " * (b - a) + RES[b:])):
        out.append("self:report")
    return out


qs = []
dq = [m.start() for m in re.finditer('"', RES)]
prs = list(zip(dq[0::2], dq[1::2]))
for j, (a, b) in enumerate(prs):
    qs.append((a, b + 1, RES[a + 1:b], "double"))
    if b == a + 1 and j > 0:
        a0 = prs[j - 1][0]
        qs.append((a0, b + 1, RES[a0 + 1:b], "nested (outer)"))
for m in re.finditer(r"(?<![A-Za-z0-9])'([^'\n]*(?:\n[^'\n]*)?\"[^'\n]*(?:\n[^'\n]*)?)'(?![A-Za-z0-9])", RES):
    qs.append((m.start(), m.end(), m.group(1), "single"))
qs.sort()
cats = {k: [] for k in ("next to it", "in its paragraph", "in its section", "elsewhere only", "in the report only",
                        "placeholder form", "NOT FOUND")}
for a, b, q, kind in qs:
    n = line_of(a)
    pa, pb = para_bounds(n)
    ps = parts_of(q)
    rec = (n, section(n), kind, q)
    if re.search(r"<[A-Za-z][^<>]*>", q) and not re.search(r"<owner>|<REPO>|<A11 folder>", q) or not ps or all(
            len(x) <= 2 for x in ps):
        cats["placeholder form"].append(rec + ([],))
        continue
    hits = where(ps, a, b)
    near = names_near(max(starts[pa - 1], a - 260), min(starts[pb - 1] + len(RL[pb - 1]), b + 120))
    pn = names_near(starts[pa - 1], starts[pb - 1] + len(RL[pb - 1]))
    sa, sb = SEC_SPAN.get(section(n), (1, len(RL)))
    sn = names_near(starts[sa - 1], starts[sb - 1] + len(RL[sb - 1]))
    if not hits:
        cats["NOT FOUND"].append(rec + ([],))
    elif [k for k in hits if k in near]:
        cats["next to it"].append(rec + ([k for k in hits if k in near],))
    elif [k for k in hits if k in pn]:
        cats["in its paragraph"].append(rec + ([k for k in hits if k in pn],))
    elif [k for k in hits if k in sn]:
        cats["in its section"].append(rec + ([k for k in hits if k in sn],))
    elif hits == ["self:report"]:
        cats["in the report only"].append(rec + (hits,))
    else:
        cats["elsewhere only"].append(rec + (hits,))
w("A. Quotations: %d (double-quote pairs %d, %s; single-quoted forms %d; nested checked whole %d)" % (
    len(qs), len(prs), "none unpaired" if len(dq) % 2 == 0 else "ONE UNPAIRED",
    sum(1 for x in qs if x[3] == "single"), sum(1 for x in qs if x[3] == "nested (outer)")))
for k, v in cats.items():
    w("  found in a file named %s: %d" % (k, len(v)) if k in ("next to it", "in its paragraph", "in its section")
      else "  %s: %d" % (k, len(v)))
for k in ("elsewhere only", "in the report only", "NOT FOUND", "placeholder form"):
    w("  -- %s:" % k)
    for n, sec, kind, q, hits in cats[k]:
        w("    line %d (%s, %s): \"%s\"%s" % (n, sec, kind, short(q, 100), (
            "; found in: " + ", ".join(re.sub(r"^committed:.*/", "committed:", x) for x in hits[:3])) if hits else ""))
w("")

# B ---------------------------------------------------------------------------------------------------------------------
w("B. IDs")
COMM = "\n".join(v for k, v in SRC.items() if k.startswith("committed:"))
OTHER = "\n".join(v for k, v in SRC.items() if not k.startswith("committed:"))
idrx = re.compile(r"(?<![A-Za-z0-9-])((?:[A-Z][A-Za-z0-9]{0,3})-(?:[A-Z]?\d{1,4}[a-z]?))(?![A-Za-z0-9]|-\d)")
ids = {}
for m in idrx.finditer(RES):
    t = m.group(1)
    if re.match(r"^(SHA|UTF|ISO|IST)-", t):
        continue
    ids.setdefault(t, []).append(line_of(m.start()))
own = sorted(t for t in ids if t.startswith("S9-X"))
nf, oth = [], []
for t in sorted(ids):
    if t in own:
        continue
    rx = r"(?<![A-Za-z0-9-])%s(?![A-Za-z0-9]|-\d)" % re.escape(t)
    if re.search(rx, COMM):
        continue
    if re.search(rx, OTHER):
        oth.append(t)
    else:
        nf.append(t)
sec9 = "\n".join(RL[SEC_SPAN["9"][0] - 1:SEC_SPAN["9"][1]])
w("  distinct tokens: %d; my S9-X IDs: %d, each with its entry in section 9: %s" % (
    len(ids), len(own), "yes" if all(re.search(r"^%s \(" % re.escape(t), sec9, re.M) for t in own) else "NO"))
w("  in the committed files: %d; only in the drafting helper's files, the briefs, the logs or my raw files: %d (%s)" % (
    len(ids) - len(own) - len(nf) - len(oth), len(oth), ", ".join(oth)))
w("  found nowhere: %d" % len(nf))
for t in nf:
    w("    %s (lines %s): \"%s\"" % (t, ", ".join(map(str, sorted(set(ids[t]))[:5])), short(RL[ids[t][0] - 1], 100)))
w("")

# C ---------------------------------------------------------------------------------------------------------------------
w("C. Numbers that may be counts")
numrx = re.compile(r"(?<![\w.:/#-])(\d{1,3}(?:,\d{3})+|\d+)(?![\w:/]|\.\d|-\d)")
SKIP = re.compile(r"(?:\blines?|\bL|\bsections?|\bsteps?|\bRevision|\bcolumns?|\bcheck|\bpart|\bitems?|\brows?|"
                  r"\bRound|\bbatch|\bto|\band|\bor|,|\bAU|\bDocuments?|\bn\.|\bentry|\bentries|\bclause)\s*$")
MYRAW = {k: v for k, v in SRC.items() if k.startswith("mine raw:") or k.startswith("mine repro:")}
DRAW = {k: v for k, v in SRC.items() if k.startswith("draft") or k in ("hand-back", "PROGRESS_LOG.md",
                                                                         "mine:START_LOG.md")}
total = 0
res = {"named raw file of mine": 0, "another raw file of mine": 0, "the drafting helper's file or a log": 0}
left = []


def has(v, s, t):
    return re.search(r"(?<![\d.])(%s|%s)(?![\d])" % (re.escape(v), re.escape(s)), t)


for i, t in enumerate(RL, 1):
    sec = section(i)
    pa, pb = para_bounds(i)
    ptxt = "\n".join(RL[pa - 1:pb])
    named = set("mine raw:" + x for x in re.findall(r"raw/(V\d\d[A-Za-z0-9_]*\.txt)", ptxt))
    sa, sb = SEC_SPAN.get(sec, (1, len(RL)))
    named |= set("mine raw:" + x for x in re.findall(r"raw/(V\d\d[A-Za-z0-9_]*\.txt)", "\n".join(RL[sa - 1:sb])))
    for m in numrx.finditer(t):
        s = m.group(1)
        before = t[:m.start()]
        after = t[m.end():]
        if s == "2026" or re.match(r"^-[A-Z][a-z]{2}", after) or re.search(r"\d{1,2}-[A-Za-z]{3}-$", before):
            continue
        if (before.endswith("(") and after[:1] == ")") or (m.start() == 0 and re.match(r"^\d{1,2}\. [A-Z]", t)):
            continue
        if re.search(r"(STEP|RESUME|Opus|effort)\s*$", before) or re.match(r"^\s?(IST|s\b|min\b|%)", after):
            continue
        if SKIP.search(before[-22:]) and (not re.search(r"(?:\band|\bor|,|\bto)\s*$", before[-6:]) or re.search(
                r"(?:lines?|L|sections?|rows?)\s+[\d, -]*(?:and|or|,|to)\s*$", before[-40:])):
            continue
        total += 1
        v = s.replace(",", "")
        if any(has(v, s, SRC[k]) for k in sorted(named) if k in SRC):
            res["named raw file of mine"] += 1
        elif any(has(v, s, x) for x in MYRAW.values()):
            res["another raw file of mine"] += 1
        elif any(has(v, s, x) for x in DRAW.values()):
            res["the drafting helper's file or a log"] += 1
        else:
            left.append((i, sec, s, t))
w("  numbers: %d; found as a token in: %s; in none: %d" % (
    total, "; ".join("%s %d" % (k, v) for k, v in res.items()), len(left)))
for i, sec, s, t in left:
    w("    line %d (%s): %s — \"%s\"" % (i, sec, s, short(t, 100)))

lib.write_raw("V99_selfcheck.txt", OUT)
print("V99: %d lines; quotations %d, not found %d, elsewhere only %d; IDs found nowhere %d; numbers in none %d" % (
    len(OUT), len(qs), len(cats["NOT FOUND"]), len(cats["elsewhere only"]), len(nf), len(left)))
