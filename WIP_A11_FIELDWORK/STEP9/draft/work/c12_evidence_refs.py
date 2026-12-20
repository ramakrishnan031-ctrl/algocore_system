"""C12 Evidence references resolve (A11 step 9, drafting helper).

Reads at 35a0516 (git show): the AUDIT, the STUDY, its nine evidence files, the intent-sources file, the registers
(their A11 parts: AFR "## A11", OIR "## A11", TCR "## A11", DR D-52 to D-56) and, for the citations of earlier
topics' AUDIT lines, those topics' AUDIT files (found by listing the tree with git show 35a0516:<folder>/). For the
SHA-256 values it reads each file's earlier versions with git log and git show <commit>:<path>.
Writes raw/C12_evidence_refs.txt. Deterministic; no timestamps.

Citations checked (committed files only; legacy code citations such as "OP L2860" are out of scope, the legacy
repository not being available):
 E  "EV-HO", "EV-INV", "EV-P1" to "EV-P7" (the AUDIT's short names of the evidence files, AUDIT 16.1) and
    "INVENTORY" followed by "L<n>" or "L<n>-<m>" (and further ", L<n>" items): the file exists and every line is within
    it; where a quotation follows (': "...'), its first 40 characters (whitespace normalised) are found in the cited
    lines.
 S  "STUDY L<n>[-<m>]" and "STUDY line(s) <n>[-<m>]": within the STUDY.
 A  "AUDIT line(s) <n>[-<m>]" (in the AUDIT and the register parts): within the AUDIT.
 O  "OIR L<n>": within the Open Issues Register; where an entry ID stands in the same citation ("A03-03 / AU7 / (OIR
    L766)" or 'OIR L766 "A03-03 — '), line n is that entry's heading "### <ID> — ".
 F  "AFR L<n>": within the Audit Findings Register; in "<topic> <ID> [record L<r>; AFR L<n>]" line n is a row whose
    first cell is <ID>.
 R  "<topic> <ID> [record L<r>" or "[table L<r>": line r of that topic's AUDIT holds <ID> (as a "##### <ID> " heading,
    a row "| <ID> |" or the ID elsewhere on the line, each reported).
 ID STUDY statement IDs (P1-S001 style, P1-M01 style, P3-AP01 style, INV-S01 style; ranges "<a> to <b>" expanded):
    each exists as a statement line ("- <ID> " or "> - <ID> ") in the evidence files.
 IS intent sources IS-nnn, conflicts IC-nnn and Rama records RS-nn (not preceded by a letter, digit or '-', so local
    IDs such as AU4-IS-069 are not read as IS-069; ranges expanded): each exists as a row "| <ID> |" of the
    intent-sources file.
 H  the SHA-256 values of STUDY section 20 and AUDIT sections 16.1, 16.2 and 16.4: matched with every committed
    version of the file named (16.4 names working material that is not committed).
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

out = lib.Out("C12_evidence_refs.txt")
W = out.w

EVD = lib.A11DIR + "evidence/"
EVFILES = {
    "EV-P1": EVD + "A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md",
    "EV-P2": EVD + "A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md",
    "EV-P3": EVD + "A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md",
    "EV-P4": EVD + "A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md",
    "EV-P5": EVD + "A11_CNC_GTT_PROTECTION_2026-12-12.md",
    "EV-P6": EVD + "A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md",
    "EV-P7": EVD + "A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md",
    "EV-INV": EVD + "A11_SOURCE_FILE_INVENTORY_2026-12-12.md",
    "INVENTORY": EVD + "A11_SOURCE_FILE_INVENTORY_2026-12-12.md",
    "EV-HO": EVD + "A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md",
}
NB = r"(?<![A-Za-z0-9-])"


def clip(s, n=200):
    s = s.strip()
    return s if len(s) <= n else s[:n] + " [...]"


def nlines(path):
    b = lib.show_bytes(path)
    return b.count(b"\n") + (0 if b.endswith(b"\n") or not b else 1)


def lines_of(path):
    return lib.show_lines(path)


audit = lines_of(lib.AUDIT)
study = lines_of(lib.STUDY)
intent = lines_of(lib.INTENT)
oir = lines_of(lib.OIR)
afr = lines_of(lib.AFR)
tcr = lines_of(lib.TCR)
dr = lines_of(lib.DR)
N = {"AUDIT": nlines(lib.AUDIT), "STUDY": nlines(lib.STUDY), "OIR": nlines(lib.OIR), "AFR": nlines(lib.AFR)}
for k, p in EVFILES.items():
    N[k] = nlines(p)

# texts searched: the AUDIT (all lines) and the A11 register parts
texts = []
for i, ln in enumerate(audit):
    texts.append(("AUDIT", i + 1, ln))
for name, lines_, rng in (("AFR", afr, lib.section_range(afr, "## A11 ")), ("OIR", oir, lib.section_range(oir, "## A11 ")),
                          ("TCR", tcr, lib.section_range(tcr, "## A11 "))):
    for i in range(rng[0], rng[1]):
        texts.append((name, i + 1, lines_[i]))
d52 = lib.section_range(dr, "## D-52 ")[0]
d56e = lib.section_range(dr, "## D-56 ")[1]
for i in range(d52, d56e):
    texts.append(("DR", i + 1, dr[i]))

W("C12 EVIDENCE REFERENCES RESOLVE (raw output of work/c12_evidence_refs.py; files at %s)" % lib.COMMIT_FULL)
W("Texts searched: the AUDIT (%d lines) and the A11 parts of the AFR, OIR and TCR and DR D-52 to D-56 (%d lines)" % (
    len(audit), len(texts) - len(audit)))
W("File line counts at 35a0516: " + "; ".join("%s %d" % (k, N[k]) for k in sorted(N)))
W("")

problems = []


def prob(kind, src, lno, msg):
    problems.append((kind, src, lno, msg))


# ---------------------------------------------------------------- E
W("E. EVIDENCE-FILE CITATIONS (EV-HO, EV-INV, EV-P1 to EV-P7, INVENTORY)")
R_EV = re.compile(r"\b(EV-(?:HO|INV|P[1-7])|INVENTORY)((?:,? L\d+(?:[-–]\d+)?)+)(:? ?\"([^\"]{0,200}))?")
cnt_e = {}
q_ok = q_bad = 0
for src, lno, ln in texts:
    for m in R_EV.finditer(ln):
        short = m.group(1)
        refs = re.findall(r"L(\d+)(?:[-–](\d+))?", m.group(2))
        cnt_e[short] = cnt_e.get(short, 0) + len(refs)
        flines = lines_of(EVFILES[short])
        span = []
        for a, b in refs:
            a = int(a)
            b = int(b) if b else a
            if not (1 <= a <= b <= N[short]):
                prob("E", src, lno, "%s L%d-%d outside the file (%d lines)" % (short, a, b, N[short]))
            span.extend(range(a, b + 1))
        if m.group(4) and m.group(3).startswith(':'):
            q = lib.norm_ws(m.group(4))[:40]
            seg = lib.norm_ws(" ".join(flines[x - 1] for x in span if 1 <= x <= len(flines)))
            seg2 = seg.replace("**", "").replace("`", "")
            if q and (q in seg or q.replace("`", "").replace("**", "") in seg2):
                q_ok += 1
            else:
                q_bad += 1
                prob("EQ", src, lno, "%s %s quotation not found in the cited lines: \"%s\"" % (
                    short, m.group(2).strip(), q))
W("Line references by short name: " + "; ".join("%s %d" % kv for kv in sorted(cnt_e.items())))
W("Quotations after a citation: found %d; not found %d" % (q_ok, q_bad))
W("")

# ---------------------------------------------------------------- S, A
W("S, A. STUDY AND AUDIT LINE CITATIONS")
R_ST = re.compile(r"\bSTUDY,? (?:L|lines? )(\d+)(?:[-–](\d+))?")
R_AU = re.compile(r"\bAUDIT,? lines? (\d+)(?:(?:[-–]| to )(\d+))?")
cs = ca = 0
by_src_a = {}
for src, lno, ln in texts:
    for m in R_ST.finditer(ln):
        cs += 1
        a = int(m.group(1))
        b = int(m.group(2)) if m.group(2) else a
        if not (1 <= a <= b <= N["STUDY"]):
            prob("S", src, lno, "STUDY L%d-%d outside the file (%d lines)" % (a, b, N["STUDY"]))
    for m in R_AU.finditer(ln):
        ca += 1
        by_src_a[src] = by_src_a.get(src, 0) + 1
        a = int(m.group(1))
        b = int(m.group(2)) if m.group(2) else a
        if not (1 <= a <= b <= N["AUDIT"]):
            prob("A", src, lno, "AUDIT line %d-%d outside the file (%d lines)" % (a, b, N["AUDIT"]))
W("STUDY line citations: %d" % cs)
W("AUDIT line citations: %d (%s)" % (ca, "; ".join("%s %d" % kv for kv in sorted(by_src_a.items()))))
W("")

# ---------------------------------------------------------------- O, F, R
W("O, F, R. REGISTER LINES AND EARLIER TOPICS' AUDIT LINES CITED IN THE AUDIT")


def walk(d):
    lst = lib.git("show", "%s:%s" % (lib.COMMIT, d)).decode("utf-8").split("\n")
    files = []
    for ent in lst[2:]:
        if not ent:
            continue
        if ent.endswith("/"):
            files.extend(walk(d + ent))
        else:
            files.append(d + ent)
    return files


allf = sorted(walk(""))
topic_audit = {}
for p in allf:
    m = re.search(r"TOPIC_WISE_DOCUMENTATION/(A\d\d)_[^/]+/(A\d\d)_AUDIT_[^/]*\.md$", p)
    if m and m.group(1) == m.group(2):
        topic_audit.setdefault(m.group(1), []).append(p)
W("Topic AUDIT files at 35a0516: " + "; ".join("%s %s" % (k, ",".join(os.path.basename(x) for x in v))
                                             for k, v in sorted(topic_audit.items())))
R_OIR = re.compile(r"\bOIR L(\d+)")
R_OIR_ID1 = re.compile(r"(A\d\d-\d\d) / AU\d / \(OIR L(\d+)\)")
R_OIR_ID2 = re.compile(r"OIR L(\d+) \"(A\d\d-\d\d) — ")
R_AFR = re.compile(r"\bAFR L(\d+)")
R_REC = re.compile(r"\b(A\d\d) ([A-Z][A-Za-z0-9]{0,4}-\d{1,3}[a-z]?) \[(record|table) L(\d+)(?:; AFR L(\d+)|; not in AFR)?")
co = cf = 0
co_id = co_id_ok = cf_id = cf_id_ok = 0
cr = {"heading": 0, "row": 0, "on line": 0, "NOT FOUND": 0}
for src, lno, ln in texts:
    if src != "AUDIT":
        continue
    for m in R_OIR.finditer(ln):
        co += 1
        n = int(m.group(1))
        if not 1 <= n <= N["OIR"]:
            prob("O", src, lno, "OIR L%d outside the file" % n)
    for m in list(R_OIR_ID1.finditer(ln)) + [None]:
        if m is None:
            break
        co_id += 1
        n = int(m.group(2))
        if 1 <= n <= N["OIR"] and oir[n - 1].startswith("### %s — " % m.group(1)):
            co_id_ok += 1
        else:
            prob("O", src, lno, "OIR L%d is not the heading of %s: %s" % (n, m.group(1), clip(oir[n - 1], 80)))
    for m in R_OIR_ID2.finditer(ln):
        co_id += 1
        n = int(m.group(1))
        if 1 <= n <= N["OIR"] and oir[n - 1].startswith("### %s — " % m.group(2)):
            co_id_ok += 1
        else:
            prob("O", src, lno, "OIR L%d is not the heading of %s: %s" % (n, m.group(2), clip(oir[n - 1], 80)))
    for m in R_AFR.finditer(ln):
        cf += 1
        n = int(m.group(1))
        if not 1 <= n <= N["AFR"]:
            prob("F", src, lno, "AFR L%d outside the file" % n)
    for m in R_REC.finditer(ln):
        topic, rid, kind, rl = m.group(1), m.group(2), m.group(3), int(m.group(4))
        if m.group(5):
            cf_id += 1
            n = int(m.group(5))
            c = lib.split_row(afr[n - 1]) if 1 <= n <= N["AFR"] else None
            if c and c[0] == rid:
                cf_id_ok += 1
            else:
                prob("F", src, lno, "AFR L%d first cell is not %s: %s" % (n, rid, clip(afr[n - 1], 80)))
        files = topic_audit.get(topic, [])
        if len(files) != 1:
            prob("R", src, lno, "%s: %d AUDIT files" % (topic, len(files)))
            cr["NOT FOUND"] += 1
            continue
        tl = lines_of(files[0])
        t = tl[rl - 1] if 1 <= rl <= len(tl) else ""
        if re.match(r"^#{2,6} " + re.escape(rid) + r"\b", t):
            cr["heading"] += 1
        elif re.match(r"^\|\s*(?:\*\*)?" + re.escape(rid) + r"(?:\*\*)?\s*\|", t):
            cr["row"] += 1
        elif re.search(NB + re.escape(rid) + r"\b", t):
            cr["on line"] += 1
        else:
            cr["NOT FOUND"] += 1
            prob("R", src, lno, "%s AUDIT line %d does not hold %s [%s]: %s" % (topic, rl, rid, kind, clip(t, 90)))
W("OIR L citations in the AUDIT: %d; with an entry ID: %d, heading found %d" % (co, co_id, co_id_ok))
W("AFR L citations in the AUDIT: %d; in '[record L; AFR L]' form: %d, first cell found %d" % (cf, cf_id, cf_id_ok))
W("Earlier topics' AUDIT lines ('[record L' or '[table L'): %d; the ID as heading %d, as row %d, elsewhere on the "
  "line %d, not found %d" % (sum(cr.values()), cr["heading"], cr["row"], cr["on line"], cr["NOT FOUND"]))
W("")

# ---------------------------------------------------------------- ID
W("ID. STUDY STATEMENT IDS")
DEF_ST = re.compile(r"^(?:> )?- (P[1-7]-(?:S\d{3}|M\d{2}|AP\d{2})|INV-S\d{2})\b")
defined = {}
per_file = {}
for k in ("EV-P1", "EV-P2", "EV-P3", "EV-P4", "EV-P5", "EV-P6", "EV-P7", "EV-INV"):
    for i, ln in enumerate(lines_of(EVFILES[k])):
        m = DEF_ST.match(ln)
        if m:
            defined.setdefault(m.group(1), []).append((k, i + 1))
            per_file[k] = per_file.get(k, 0) + 1
W("Statement lines per evidence file: " + "; ".join("%s %d" % (k, per_file.get(k, 0)) for k in
                                                   ("EV-P1", "EV-P2", "EV-P3", "EV-P4", "EV-P5", "EV-P6", "EV-P7",
                                                    "EV-INV")))
dups = sorted(k for k, v in defined.items() if len(v) > 1)
W("IDs defined on more than one statement line: %d %s" % (len(dups), dups[:20]))
kinds = {}
for k in defined:
    kk = re.sub(r"\d+$", "", k)
    kinds[kk] = kinds.get(kk, 0) + 1
W("Defined IDs by kind: " + "; ".join("%s %d" % kv for kv in sorted(kinds.items())))
R_SID = re.compile(NB + r"(P[1-7]-(?:S\d{3}|M\d{2}|AP\d{2})|INV-S\d{2})(?!\d)")
R_SRNG = re.compile(NB + r"(P[1-7])-(S|AP)(\d{2,3}) to (?:\1-\2)?(\d{2,3})(?!\d)")
cited = {}
for src, lno, ln in texts:
    for m in R_SID.finditer(ln):
        cited.setdefault(m.group(1), []).append((src, lno))
    for m in R_SRNG.finditer(ln):
        w = len(m.group(3))
        for x in range(int(m.group(3)), int(m.group(4)) + 1):
            cited.setdefault("%s-%s%0*d" % (m.group(1), m.group(2), w, x), []).append((src, lno))
missing = sorted(k for k in cited if k not in defined)
W("Distinct STUDY statement IDs cited (ranges expanded): %d; occurrences %d; not defined: %d" % (
    len(cited), sum(len(v) for v in cited.values()), len(missing)))
for k in missing:
    W("  NOT DEFINED %s cited at %s" % (k, ", ".join("%s %d" % x for x in cited[k][:6])))
    prob("ID", cited[k][0][0], cited[k][0][1], "STUDY statement ID %s not defined in the evidence files" % k)
W("")

# ---------------------------------------------------------------- IS
W("IS. INTENT SOURCES, CONFLICTS AND RAMA RECORDS")
DEF_IS = re.compile(r"^\| (IS-\d{3}|IC-\d{3}|RS-\d{2}) \|")
idef = {}
for i, ln in enumerate(intent):
    m = DEF_IS.match(ln)
    if m:
        idef.setdefault(m.group(1), []).append(i + 1)
for pre, w, hi in (("IS", 3, 587), ("IC", 3, 32), ("RS", 2, 15)):
    have = sorted(k for k in idef if k.startswith(pre + "-"))
    exp = ["%s-%0*d" % (pre, w, x) for x in range(1, hi + 1)]
    W("%s rows: %d; expected %s-%0*d to %s-%0*d: missing %s; extra %s; repeated %s" % (
        pre, len(have), pre, w, 1, pre, w, hi, [x for x in exp if x not in idef], [x for x in have if x not in exp],
        [x for x in have if len(idef[x]) > 1]))
R_IID = re.compile(NB + r"(IS-\d{3}|IC-\d{3}|RS-\d{2})(?!\d)")
R_IRNG = re.compile(NB + r"(IS|IC|RS)-(\d{2,3}) to (?:\1-)?(\d{2,3})(?!\d)")
icit = {}
srcs = texts + [("INTENT", i + 1, ln) for i, ln in enumerate(intent)]
for src, lno, ln in srcs:
    for m in R_IID.finditer(ln):
        icit.setdefault(m.group(1), []).append((src, lno))
    for m in R_IRNG.finditer(ln):
        w = len(m.group(2))
        for x in range(int(m.group(2)), int(m.group(3)) + 1):
            icit.setdefault("%s-%0*d" % (m.group(1), w, x), []).append((src, lno))
imiss = sorted(k for k in icit if k not in idef)
by_pre = {}
for k, v in icit.items():
    by_pre.setdefault(k[:2], [0, 0])
    by_pre[k[:2]][0] += 1
    by_pre[k[:2]][1] += len(v)
W("Cited (AUDIT, register parts and the intent-sources file itself; ranges expanded): " + "; ".join(
    "%s %d distinct, %d occurrences" % (k, v[0], v[1]) for k, v in sorted(by_pre.items())))
W("Cited but not defined: %d" % len(imiss))
for k in imiss:
    W("  NOT DEFINED %s cited at %s" % (k, ", ".join("%s %d" % x for x in icit[k][:6])))
    prob("IS", icit[k][0][0], icit[k][0][1], "%s not defined in the intent-sources file" % k)
au_cited = {k for k, v in icit.items() if any(s == "AUDIT" for s, _ in v)}
W("Defined but never cited in the AUDIT: %d %s" % (len([k for k in idef if k not in au_cited]),
                                                  sorted(k for k in idef if k not in au_cited)[:30]))
W("")

# ---------------------------------------------------------------- H
W("H. SHA-256 VALUES OF STUDY SECTION 20 AND AUDIT SECTION 16")


def history(path):
    cs = lib.git("log", "--format=%h", "--abbrev=7", lib.COMMIT, "--", path).decode().split()
    vals = {}
    for c in cs:
        try:
            vals[c] = hashlib.sha256(lib.show_bytes(path, c)).hexdigest()
        except RuntimeError:
            vals[c] = None
    return cs, vals


hist_cache = {}


def match_commits(path, value):
    if path not in hist_cache:
        hist_cache[path] = history(path)
    cs, vals = hist_cache[path]
    return [c for c in cs if vals[c] == value], cs


def report(label, path, value, extra=""):
    if path is None:
        W("  %s: %s -> not a committed file (working material)%s" % (label, value[:8], extra))
        return
    mc, cs = match_commits(path, value)
    now = hashlib.sha256(lib.show_bytes(path)).hexdigest()
    W("  %s: %s; equals the file at 35a0516: %s; versions of the file (newest first) %s; value matches %s%s" % (
        label, value[:8], "yes" if now == value else "no (35a0516: %s)" % now[:8], ",".join(cs),
        ",".join(mc) if mc else "NONE", extra))
    if not mc:
        prob("H", label, 0, "%s matches no committed version of %s" % (value[:8], os.path.basename(path)))


s20 = lib.section_range(study, "## 20. ")
W("STUDY section 20 (lines %d-%d): file | Lines stated | lines at 35a0516 | SHA-256" % (s20[0] + 1, s20[1]))
for ln_no, c in lib.table_rows(study, s20[0], s20[1]):
    fn = c[0].strip("`")
    sha = [x for x in re.findall(r"\b[0-9a-f]{64}\b", c[-1])]
    path = EVD + fn
    if not lib.exists(path):
        W("  line %d: %s NOT FOUND in evidence/" % (ln_no, fn))
        prob("H", "STUDY 20", ln_no, fn + " not found")
        continue
    nl = nlines(path)
    W("  line %d: %s | Lines %s | %d %s" % (ln_no, fn, c[3], nl, "EQUAL" if c[3] == str(nl) else "DIFFERENT"))
    if c[3] != str(nl):
        prob("H", "STUDY 20", ln_no, "%s: Lines %s, file has %d" % (fn, c[3], nl))
    for v in sha:
        report("STUDY 20 line %d %s" % (ln_no, fn), path, v)
for sec in ("### 16.1 ", "### 16.2 ", "### 16.4 "):
    r = lib.section_range(audit, sec)
    W("AUDIT %s(lines %d-%d)" % (sec[4:], r[0] + 1, r[1]))
    for ln_no, c in lib.table_rows(audit, r[0], r[1]):
        fn = c[0].strip("`")
        cand = None
        if fn.startswith("evidence/") or fn.startswith("A11_STUDY"):
            cand = lib.A11DIR + fn
        vals = re.findall(r"(?:([^;:(]{0,120}?): )?\b([0-9a-f]{64})\b", c[-1])
        for lab, v in vals:
            extra = (" [stated with: %s]" % clip(lab, 120)) if lab.strip() else ""
            report("AUDIT %s line %d %s" % (sec[4:8], ln_no, fn), cand if cand and lib.exists(cand) else None, v,
                   extra)
W("")

# ---------------------------------------------------------------- P
W("P. EVERY REFERENCE THAT DOES NOT RESOLVE")
for p in problems:
    W("  [%s] %s line %s: %s" % p)
W("Total: %d" % len(problems))
W("")
W("SUMMARY")
W("Evidence-file line references %d (quotations found %d, not found %d); STUDY line citations %d; AUDIT line "
  "citations %d; OIR L %d (entry headings %d of %d); AFR L %d (first cells %d of %d); earlier AUDIT lines %d (not "
  "found %d); STUDY IDs %d distinct (not defined %d); IS/IC/RS %d distinct (not defined %d); problems %d" % (
      sum(cnt_e.values()), q_ok, q_bad, cs, ca, co, co_id_ok, co_id, cf, cf_id_ok, cf_id, sum(cr.values()),
      cr["NOT FOUND"], len(cited), len(missing), len(icit), len(imiss), len(problems)))
p = out.close()
print("wrote", p)
