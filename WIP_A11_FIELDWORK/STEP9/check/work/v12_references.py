#!/usr/bin/env python3
"""C12 Evidence references resolve (step9-checker's own script, written before reading the drafting helper's C12).

Sources (35a0516): the AUDIT, the STUDY, the nine evidence files and the intent-sources file (the A11 folder), the
registers' A11 parts (AFR lines 1901-2353, OIR 6572-7923, TCR 198-216, DR D-52 to D-56).
A. The A11 folder's files: lines and SHA-256 at 35a0516.
B. Line references to files at 35a0516: B1 the registers' "AUDIT line" references; B2 the AUDIT's and the registers'
   references to the evidence files (by key EV-P1 to EV-P7, EV-HO, EV-INV, or by file name), immediately after the
   key; B3 statement-anchored references "Pn-Snnn (L<a>-<b>)" / "Pn-Snnn at L<a>-<b>": the statement's own line.
C. STUDY statement IDs cited (Pn-Snnn, Pn-Mnn, P3-APnn, INV-Snn) against their definitions in the evidence files that
   hold them (the STUDY's own header names those files) and against the STUDY's text.
D. Intent sources IS-nnn, conflicts IC-nnn and Rama records RS-nn cited, against the intent-sources file.
E. The SHA-256 values of STUDY section 20 and AUDIT section 16 against the files, at every commit that holds them.
Output: raw/V12_references.txt.
"""
import collections
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

FOLDER = lib.TOPIC
OUT = []


def w(s=""):
    OUT.append(s)


files = [p for p in lib.git("ls-tree", "-r", "--name-only", lib.COMMIT, "--", FOLDER).decode().split("\n") if p]
BASE = {p.rsplit("/", 1)[1]: p for p in files}
NL = {}
for b, p in BASE.items():
    NL[b] = len(lib.lines(p))
EVKEY = {}
for b in BASE:
    pass
KEYS = {"EV-P1": "A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md",
        "EV-P2": "A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md",
        "EV-P3": "A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md",
        "EV-P4": "A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md",
        "EV-P5": "A11_CNC_GTT_PROTECTION_2026-12-12.md",
        "EV-P6": "A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md",
        "EV-P7": "A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md",
        "EV-INV": "A11_SOURCE_FILE_INVENTORY_2026-12-12.md",
        "EV-HO": "A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md"}
PART_FILE = {str(i): KEYS["EV-P%d" % i] for i in range(1, 8)}

w("V12 evidence references (step9-checker, own script work/v12_references.py)")
w("")
w("A. THE A11 FOLDER AT 35a0516: %d files" % len(BASE))
for b in sorted(BASE):
    w("  %s | lines %d | SHA-256 %s" % (b, NL[b], hashlib.sha256(lib.show_bytes(BASE[b])).hexdigest()))
w("  keys used for the evidence files: " + "; ".join("%s = %s" % (k, KEYS[k]) for k in sorted(KEYS)))

# where to search
afr = lib.lines(lib.AFR)
oir = lib.lines(lib.OIR)
tcr = lib.lines(lib.TCR)
dr = lib.lines(lib.DR)
s_afr = lib.section_bounds(afr, "## A11 — ")
_e, _s, s_oir = lib.oir_a11_entries(oir)
dr_s = next(i for i, t in enumerate(dr, 1) if t.startswith("## D-52 "))
dr_e = len(dr)
for i in range(dr_s + 1, len(dr) + 1):
    if dr[i - 1].startswith("## ") and not re.match(r"## D-5[2-6]\b", dr[i - 1]):
        dr_e = i - 1
        break
SCOPES = [("AUDIT", lib.lines(lib.AUDIT), 1, NL["A11_AUDIT_2026-12-16.md"]),
          ("AFR", afr, s_afr[0], s_afr[1]), ("OIR", oir, s_oir[0], s_oir[1]), ("TCR", tcr, 198, 216),
          ("DR", dr, dr_s, dr_e)]
w("  places searched: " + "; ".join("%s lines %d-%d" % (n, a, b) for n, _l, a, b in SCOPES))

# ------------------------------------------------------------------ B1. AUDIT line references in the registers
w("")
w("B. LINE REFERENCES TO FILES AT 35a0516")
naud = NL["A11_AUDIT_2026-12-16.md"]
b1 = collections.Counter()
b1_bad = []
B1RX = re.compile(r"(?<!A\d\d )\bAUDIT,? (?:lines?|L) ?(\d+)(?:(?: to |-|–)(\d+))?")  # not "<topic> AUDIT L<n>"
for name, ls, a, b in SCOPES:
    for n in range(a, b + 1):
        for m in B1RX.finditer(ls[n - 1]):
            x = int(m.group(1))
            y = int(m.group(2)) if m.group(2) else x
            b1[name] += 1
            if not (1 <= x <= y <= naud):
                b1_bad.append("%s L%d: %s" % (name, n, m.group(0)))
w("B1. 'AUDIT line(s) N' in the AUDIT and the registers' A11 parts: %s; total %d; outside 1-%d: %d %s" % (
    ", ".join("%s %d" % (k, b1[k]) for k in sorted(b1)), sum(b1.values()), naud, len(b1_bad),
    "; ".join(b1_bad)))

# ------------------------------------------------------------------ B2. evidence-file line references
LEDGER = re.compile(r"^L(?:1-\d{3}|2-\d{2})\b")
NAMES = "|".join(re.escape(k) for k in sorted(KEYS, key=len, reverse=True))
FNAMES = "|".join(re.escape(v[:-3]) for v in sorted(set(KEYS.values())) + ["A11_AUDIT_INTENT_SOURCES_2026-12-16.md",
                                                                           "A11_STUDY_2026-12-12.md"])
KEY_RX = re.compile(r"(?:\b(" + NAMES + r")\b|`?(?:evidence/)?(" + FNAMES + r")\.md`?|\b(the same file))")
# what may stand between the key and the line reference
GAP = re.compile(r"^(?:'s)?(?: statement)?(?: (P[1-7]-[SM]\d{2,3}))?(?: is at| at|,| \(| in full \(| header)?"
                 r"(?: line)? ?")
REF = re.compile(r"^(?:L(\d+)(?:-L?(\d+))?|(\d+)(?:-(\d+))?)\b")
MORE = re.compile(r"^(?:,| and) L(\d+)(?:-L?(\d+))?\b")
b2 = []
for name, ls, a, b in SCOPES:
    for n in range(a, b + 1):
        t = ls[n - 1]
        last_file = None
        for m in KEY_RX.finditer(t):
            if m.group(1):
                f = KEYS[m.group(1)]
            elif m.group(2):
                f = m.group(2) + ".md"
            else:
                f = last_file
            if m.group(1) or m.group(2):
                last_file = f
            if f is None:
                continue
            rest = t[m.end():m.end() + 80]
            g = GAP.match(rest)
            if not g:
                continue
            r = rest[g.end():]
            had_line_word = " line" in g.group(0) or g.group(0).endswith("L") or True
            if LEDGER.match(r):
                continue
            mm = REF.match(r)
            if not mm:
                continue
            if mm.group(3) and " line" not in g.group(0):
                continue  # a bare number without "line" is not a line reference
            x = int(mm.group(1) or mm.group(3))
            y = int(mm.group(2) or mm.group(4) or x)
            refs = [(x, y)]
            r2 = r[mm.end():]
            while True:
                m2 = MORE.match(r2)
                if not m2 or LEDGER.match(r2.lstrip(", and")):
                    break
                x2 = int(m2.group(1))
                y2 = int(m2.group(2) or x2)
                refs.append((x2, y2))
                r2 = r2[m2.end():]
            for x, y in refs:
                b2.append((name, n, f, x, y, g.group(1), m.group(0) + rest[:g.end() + mm.end()]))
bad2 = [r for r in b2 if not (1 <= r[3] <= r[4] <= NL[r[2]])]
# where the reference is followed by a quotation (': "...', ' reads "...', ' ends "...', ' "...'), its first words
QRX = re.compile(r'^(?::| reads| ends)? "([^"]{6,60})')
qchk = []
for name, n, f, x, y, sid, written in b2:
    t = dict((s[0], s[1]) for s in SCOPES)[name][n - 1] if False else None
for name, ls, a, b in SCOPES:
    for r in [r for r in b2 if r[0] == name]:
        t = ls[r[1] - 1]
        k = t.find(r[6])
        if k < 0:
            continue
        after = t[k + len(r[6]):]
        mq = QRX.match(after)
        if not mq:
            continue
        frag = re.split(r"\[|…|\(…\)", mq.group(1))[0].strip()[:30]
        fl = lib.lines(BASE[r[2]])
        seg = " ".join(re.sub(r"^>\s*", "", x) for x in fl[r[3] - 1:min(r[4], len(fl))]) if r[3] <= len(fl) \
            else ""  # quotation-block markers at line starts removed
        qchk.append((name, r[1], r[2], r[3], r[4], frag, lib.norm(frag) in lib.norm(seg)))
cnt2 = collections.Counter((r[0], r[2]) for r in b2)
w("B2. evidence-file line references (key or file name, then the line reference): %d; outside the file: %d" %
  (len(b2), len(bad2)))
for (name, f), c in sorted(cnt2.items()):
    w("    %s -> %s (%d lines): %d" % (name, f, NL[f], c))
for r in bad2:
    w("    OUTSIDE: %s L%d: %s -> %s L%d-%d" % (r[0], r[1], r[6], r[2], r[3], r[4]))
w("  references followed by a quotation: %d; its first words found on the cited line(s): %d" % (
    len(qchk), sum(1 for q in qchk if q[6])))
for q in qchk:
    if not q[6]:
        w("    QUOTE NOT ON THE LINE: %s L%d -> %s L%d-%d: \"%s\"" % (q[0], q[1], q[2][:40], q[3], q[4], q[5]))
w("  every reference (place, line, file, range, as written):")
for r in b2:
    w("    %s L%d | %s | %d-%d | %s" % (r[0], r[1], r[2][:40], r[3], r[4], r[6][:70]))

# ------------------------------------------------------------------ definitions of statement IDs
DEF = {}
for i in range(1, 8):
    f = PART_FILE[str(i)]
    for n, t in enumerate(lib.lines(BASE[f]), 1):
        m = re.match(r"^- (P%d-(?:S\d{3}|M\d{2}|AP\d{2}))\b" % i, t)
        if m and m.group(1) not in DEF:
            DEF[m.group(1)] = (f, n)
for n, t in enumerate(lib.lines(BASE[KEYS["EV-INV"]]), 1):
    m = re.match(r"^- \*\*(INV-S\d{2})\*\*", t)
    if m and m.group(1) not in DEF:
        DEF[m.group(1)] = (KEYS["EV-INV"], n)
study_text = "\n".join(lib.lines(lib.STUDY))
# each statement's span: from its line to the line before the next statement, heading or end of its list
SPAN = {}
for f in sorted(set(v[0] for v in DEF.values())):
    fl = lib.lines(BASE[f])
    starts = sorted((n, k) for k, (ff, n) in DEF.items() if ff == f)
    for idx, (n, k) in enumerate(starts):
        nxt = starts[idx + 1][0] if idx + 1 < len(starts) else len(fl) + 1
        end = n
        for j in range(n + 1, nxt):
            tj = fl[j - 1]
            if tj.startswith("#") or (tj.startswith("- ") and not tj.startswith("  ")):
                break
            end = j
        SPAN[k] = (n, end)

# B3. statement-anchored line references
B3RX = re.compile(r"\b(P[1-7]-(?:S\d{3}|M\d{2}))(?: \((?:EV-P\d )?| is at | at )L(\d+)(?:-L?(\d+)| onward)?")
b3 = []
for name, ls, a, b in SCOPES:
    for n in range(a, b + 1):
        for m in B3RX.finditer(ls[n - 1]):
            sid = m.group(1)
            x = int(m.group(2))
            y = int(m.group(3)) if m.group(3) else None
            d = DEF.get(sid)
            if d is None:
                b3.append((name, n, sid, x, y, None, "ID NOT DEFINED"))
                continue
            s0, s1 = SPAN[sid]
            yy = y if y is not None else (s1 if "onward" in m.group(0) else x)
            if x <= s0 and yy >= s0:
                verdict = "the range holds the statement's first line"
            elif s0 <= x <= s1:
                verdict = "the range starts inside the statement (L%d-%d)" % (s0, s1)
            else:
                verdict = "NOT IN THE STATEMENT (L%d-%d)" % (s0, s1)
            b3.append((name, n, sid, x, y, s0, verdict))
w("B3. statement-anchored line references ('Pn-Snnn (L<a>-<b>)', '... at L<a>-<b>'): %d; holding the statement's"
  " first line: %d; starting inside the statement: %d; not in the statement: %d" % (
      len(b3), sum(1 for r in b3 if r[6].startswith("the range holds")),
      sum(1 for r in b3 if r[6].startswith("the range starts inside")),
      sum(1 for r in b3 if r[6].startswith("NOT"))))
for r in b3:
    w("    %s L%d %s L%s%s: statement at L%s: %s" % (r[0], r[1], r[2], r[3], ("-%d" % r[4]) if r[4] else "",
                                                   r[5], r[6]))

# ------------------------------------------------------------------ C. statement IDs
w("")
w("C. STUDY STATEMENT IDs CITED (Pn-Snnn, Pn-Mnn, P3-APnn, INV-Snn)")
w("  definitions found in the evidence files: %d (%s)" % (len(DEF), ", ".join(
    "%s %d" % (k, v) for k, v in sorted(collections.Counter(re.sub(r"\d+$", "", d) for d in DEF).items()))))
SID = re.compile(r"\b(P[1-7]-(?:S\d{3}|M\d{2}|AP\d{2})|INV-S\d{2})\b")
cited = collections.Counter()
cited_by = collections.defaultdict(collections.Counter)
for name, ls, a, b in SCOPES:
    for n in range(a, b + 1):
        for m in SID.finditer(ls[n - 1]):
            cited[m.group(1)] += 1
            cited_by[name][m.group(1)] += 1
undef = sorted(k for k in cited if k not in DEF)
not_in_study = sorted(k for k in cited if k in DEF and not re.search(r"\b%s\b" % re.escape(k), study_text))
w("  occurrences: %d (%s); distinct IDs: %d" % (sum(cited.values()), ", ".join(
    "%s %d" % (k, sum(v.values())) for k, v in sorted(cited_by.items())), len(cited)))
w("  distinct IDs not defined in their evidence file: %d %s" % (len(undef), " ".join(undef)))
w("  distinct IDs defined but not named in the STUDY's own text: %d %s" % (len(not_in_study),
                                                                         " ".join(not_in_study[:60])))

# ------------------------------------------------------------------ D. IS, IC, RS
w("")
w("D. INTENT SOURCES, CONFLICTS AND RAMA RECORDS CITED")
idef = {}
for n, t in enumerate(lib.lines(lib.INTENT), 1):
    m = re.match(r"^\| ((?:IS-\d{3})|(?:IC-\d{3})|(?:RS-\d{2})) \|", t)
    if m and m.group(1) not in idef:
        idef[m.group(1)] = n
kinds = collections.Counter(k[:2] for k in idef)
w("  rows in the intent-sources file: IS %d (%s to %s), IC %d (%s to %s), RS %d (%s to %s)" % (
    kinds["IS"], min(k for k in idef if k.startswith("IS")), max(k for k in idef if k.startswith("IS")),
    kinds["IC"], min(k for k in idef if k.startswith("IC")), max(k for k in idef if k.startswith("IC")),
    kinds["RS"], min(k for k in idef if k.startswith("RS")), max(k for k in idef if k.startswith("RS"))))
gaps = []
for pre, lo, hi, wd in (("IS", 1, 587, 3), ("IC", 1, 32, 3), ("RS", 1, 15, 2)):
    for i in range(lo, hi + 1):
        k = "%s-%0*d" % (pre, wd, i)
        if k not in idef:
            gaps.append(k)
w("  numbers missing from IS-001..IS-587, IC-001..IC-032, RS-01..RS-15: %d %s" % (len(gaps), " ".join(gaps)))
IRX = re.compile(r"\b(IS-\d{3}|IC-\d{3}|RS-\d{2})\b")
icited = collections.Counter()
iby = collections.defaultdict(collections.Counter)
for name, ls, a, b in SCOPES:
    for n in range(a, b + 1):
        for m in IRX.finditer(ls[n - 1]):
            icited[m.group(1)] += 1
            iby[name][m.group(1)[:2]] += 1
iundef = sorted(k for k in icited if k not in idef)
w("  occurrences: %d (%s); distinct: IS %d, IC %d, RS %d" % (
    sum(icited.values()), "; ".join("%s %s" % (k, dict(sorted(v.items()))) for k, v in sorted(iby.items())),
    len([k for k in icited if k.startswith("IS")]), len([k for k in icited if k.startswith("IC")]),
    len([k for k in icited if k.startswith("RS")])))
w("  distinct IDs not in the file: %d %s" % (len(iundef), " ".join(iundef)))
nocite = [k for k in sorted(idef) if k not in icited]
w("  IDs of the file cited nowhere in the places searched: %d %s" % (len(nocite), " ".join(nocite[:80])))

# ------------------------------------------------------------------ E. SHA-256 tables
w("")
w("E. SHA-256 VALUES: STUDY SECTION 20 AND AUDIT SECTION 16")
HEX = re.compile(r"\b([0-9a-f]{64})\b")
commits = [c for c in lib.git("rev-list", "--reverse", "7b83e3792f8d7f12d3251370dd72c4420d2e4e89..35a0516")
           .decode().split()]
FIRST = "5537631d1fcfc732617cc02c9da02064518fbf51"


def tables(path, start_head, stop_prefix):
    ls = lib.lines(path)
    s = next(i for i, t in enumerate(ls, 1) if t.startswith(start_head))
    out = []
    for n in range(s + 1, len(ls) + 1):
        t = ls[n - 1]
        if t.startswith(stop_prefix) and n > s + 1 and not t.startswith(start_head):
            if re.match(r"^## \d", t):
                break
        if t.startswith("| ") and HEX.search(t):
            cells = lib.split_row(t)
            fm = re.search(r"(A11_[A-Z0-9_]+_2026-12-1\d\.md)", cells[0])
            for hm in HEX.finditer(t):
                label = re.sub(r"[0-9a-f]{12,}", "<value>", lib.norm(t[max(0, hm.start() - 70):hm.start()]))
                out.append((n, fm.group(1) if fm else cells[0], hm.group(1), label))
    return out


def sha_at(base, commit):
    p = BASE.get(base)
    if p is None:
        return None
    try:
        return hashlib.sha256(lib.git("show", "%s:%s" % (commit, p))).hexdigest()
    except RuntimeError:
        return None


rows_e = [("STUDY 20",) + r for r in tables(lib.STUDY, "## 20. Evidence index", "## ")]
rows_e += [("AUDIT 16",) + r for r in tables(lib.AUDIT, "## 16. Evidence index", "## ")]
w("  values: %d (STUDY 20: %d; AUDIT 16: %d)" % (len(rows_e), sum(1 for r in rows_e if r[0] == "STUDY 20"),
                                              sum(1 for r in rows_e if r[0] == "AUDIT 16")))
for src, n, base, sha, label in rows_e:
    if base not in BASE:
        w("  %s L%d %s: %s | not a file of the A11 folder at 35a0516 (working material, not committed)" % (
            src, n, base[:70], sha[:8]))
        continue
    matches = [c[:8] for c in commits if sha_at(base, c) == sha]
    at_head = sha_at(base, lib.COMMIT_FULL) == sha
    hist = lib.git("log", "--format=%h", "7b83e3792f8d7f12d3251370dd72c4420d2e4e89..35a0516", "--",
                   BASE[base]).decode().split()
    first = [c for c in reversed(hist) if sha_at(base, c) == sha]
    w("  %s L%d %s: %s | equals the file at 35a0516: %s | equals the version committed at: %s | the file changed"
      " in: %s | text before the value: ...%s" % (src, n, base, sha[:8], "yes" if at_head else "no",
                                                  " ".join(first) or "none (no committed version)",
                                                  " ".join(reversed(hist)), label[-60:]))

# ------------------------------------------------------------------ F. other repository files cited with lines
w("")
w("F. OTHER REPOSITORY FILES CITED WITH LINE NUMBERS (in the AUDIT and the registers' A11 parts)")
tree = [p for p in lib.git("ls-tree", "-r", "--name-only", lib.COMMIT).decode().split("\n") if p]
TAUD = {}
for p in tree:
    m = re.search(r"/(A\d\d)_AUDIT_2026-1\d-\d\d\.md$", p)
    if m and "/evidence/" not in p:
        TAUD[m.group(1)] = p
INDEX = next(p for p in tree if "MASTER_SYSTEM_INVESTIGATION_INDEX_" in p)


def file_lines(path, commit=lib.COMMIT):
    return lib.git("show", "%s:%s" % (commit, path)).decode("utf-8").split("\n")[:-1]


FL = {}


def fl(path, commit=lib.COMMIT):
    if (path, commit) not in FL:
        FL[(path, commit)] = file_lines(path, commit)
    return FL[(path, commit)]


def rng(m, i=1):
    x = int(m.group(i))
    y = m.group(i + 1)
    return x, int(y) if y else x


res = collections.defaultdict(list)
for name, ls, a, b in SCOPES:
    for n in range(a, b + 1):
        t = ls[n - 1]
        for m in re.finditer(r"\bSTUDY,? (?:L|lines? )(\d+)(?:(?:-L?| to )(\d+))?", t):
            x, y = rng(m)
            res["F1 STUDY lines"].append((name, n, x, y, 1 <= x <= y <= NL["A11_STUDY_2026-12-12.md"], m.group(0)))
        for m in re.finditer(r"\b(A\d\d) AUDIT,? (?:L|lines? )(\d+)(?:(?:-L?| to )(\d+))?", t):
            x, y = rng(m, 2)
            ok = m.group(1) in TAUD and 1 <= x <= y <= len(fl(TAUD[m.group(1)]))
            res["F2 <topic> AUDIT lines"].append((name, n, x, y, ok, m.group(0)))
        for m in re.finditer(r"\[(record|table) L(\d+)", t):
            pre = t[:m.start()]
            mi = list(re.finditer(r"\b(A\d\d) ([A-Z]{1,3}-\d{2,3})\b", pre))
            if not mi:
                res["F3 [record/table L<n>]"].append((name, n, int(m.group(2)), int(m.group(2)), False,
                                                      "no topic and ID before: " + m.group(0)))
                continue
            top, rid = mi[-1].group(1), mi[-1].group(2)
            x = int(m.group(2))
            ok = top in TAUD and x <= len(fl(TAUD[top])) and re.search(r"\b%s\b" % re.escape(rid),
                                                                        fl(TAUD[top])[x - 1]) is not None
            res["F3 [record/table L<n>]"].append((name, n, x, x, ok, "%s %s %s" % (top, rid, m.group(0))))
        for m in re.finditer(r"\bOIR L(\d+)(?:-L?(\d+))?", t):
            x, y = rng(m)
            pre = t[max(0, m.start() - 60):m.start()]
            ids = re.findall(r"\b(A\d\d-\d\d)\b", pre)
            base_l = fl(lib.OIR, FIRST)
            ok_r = 1 <= x <= y <= len(base_l)
            same = ok_r and y <= len(fl(lib.OIR)) and base_l[x - 1:y] == fl(lib.OIR)[x - 1:y]
            named = bool(ids) and ok_r and any(ids[-1] in z for z in base_l[x - 1:y])
            res["F4 OIR L<n>"].append((name, n, x, y, ok_r, "%s | same at 5537631 and 35a0516: %s | entry %s on the"
                                       " line: %s" % (m.group(0), "yes" if same else "no",
                                                      ids[-1] if ids else "-", "yes" if named else "no")))
        for m in re.finditer(r"\bAFR L(\d+)", t):
            x = int(m.group(1))
            pre = t[max(0, m.start() - 60):m.start()]
            ids = re.findall(r"\b([A-Z]{1,3}-\d{2,3})\b", pre)
            base_l = fl(lib.AFR, FIRST)
            ok_r = 1 <= x <= len(base_l)
            cell0 = lib.split_row(base_l[x - 1])[0] if ok_r and base_l[x - 1].startswith("|") else ""
            same = ok_r and x <= len(fl(lib.AFR)) and base_l[x - 1] == fl(lib.AFR)[x - 1]
            res["F5 AFR L<n>"].append((name, n, x, x, ok_r, "%s | same at 5537631 and 35a0516: %s | first cell %r, ID"
                                       " before %s: %s" % (m.group(0), "yes" if same else "no", cell0[:12],
                                                          ids[-1] if ids else "-",
                                                          "equal" if ids and cell0 == ids[-1] else "not equal")))
        for m in re.finditer(r"\bindex,? L(\d+)(?:-L?(\d+))?", t):
            x, y = rng(m)
            res["F6 index L<n>"].append((name, n, x, y, 1 <= x <= y <= len(fl(INDEX)), m.group(0)))
        mrow = re.match(r"^\| (A\d\d) \(L(\d+)\)", t)
        if mrow:
            x = int(mrow.group(2))
            ok = 1 <= x <= len(fl(INDEX))
            line_ok = ok and "Paths" in fl(INDEX)[x - 1]
            res["F6b index rows '| <topic> (L<n>) |'"].append((name, n, x, x, ok, "%s | the index line holds 'Paths':"
                                                              " %s" % (mrow.group(0), "yes" if line_ok else "no")))
        for m in re.finditer(r"\bDR L(\d+)", t):
            x = int(m.group(1))
            res["F7 DR L<n>"].append((name, n, x, x, 1 <= x <= len(dr), m.group(0)))
for k in sorted(res):
    lst = res[k]
    w("  %s: %d; within the file: %d; outside: %d" % (k, len(lst), sum(1 for r in lst if r[4]),
                                                    sum(1 for r in lst if not r[4])))
    by = collections.Counter(r[0] for r in lst)
    w("    by place: " + ", ".join("%s %d" % (p, c) for p, c in sorted(by.items())))
    for r in lst:
        flag = "" if r[4] else "NOT RESOLVED: "
        listed = (k.startswith(("F1", "F2", "F6 ", "F7")) or (k.startswith("F4") and not r[5].endswith("yes")) or
                  (k.startswith("F5") and not r[5].endswith(": equal")) or
                  (k.startswith("F6b") and not r[5].endswith("yes")))
        if listed or not r[4]:
            w("    %s%s L%d: %s" % (flag, r[0], r[1], r[5][:150]))
f4_named = sum(1 for r in res["F4 OIR L<n>"] if r[5].endswith("yes") and "entry -" not in r[5])
w("  F4 lines naming the entry cited just before: %d of %d; lines the same at 5537631 and 35a0516: %d" % (
    f4_named, len(res["F4 OIR L<n>"]), sum(1 for r in res["F4 OIR L<n>"] if "35a0516: yes" in r[5])))
w("  F5 rows whose first cell is the ID cited just before: %d of %d; the same at 5537631 and 35a0516: %d" % (
    sum(1 for r in res["F5 AFR L<n>"] if r[5].endswith(": equal")), len(res["F5 AFR L<n>"]),
    sum(1 for r in res["F5 AFR L<n>"] if "35a0516: yes" in r[5])))

lib.write_raw("V12_references.txt", OUT)
print("V12 written: %d lines" % len(OUT))
