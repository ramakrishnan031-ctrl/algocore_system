"""C12 Evidence references resolve (A11 step 9, drafting helper).

Reads at 35a0516 (git show): the AUDIT, the STUDY, its nine evidence files, the intent-sources file, the registers
(their A11 parts: AFR "## A11", OIR "## A11", TCR "## A11", DR D-52 to D-56), the Master System Investigation Index
and, for the citations of earlier topics' AUDIT lines, those topics' AUDIT files (found by listing the tree with
git show 35a0516:<folder>/). For line references made at the D-54 state it also reads the cited files at 5537631; for
the SHA-256 values it reads each file's committed versions with git log and git show <commit>:<path>.
Writes raw/C12_evidence_refs.txt. Deterministic; no timestamps.

Citations checked (committed files only; legacy code and legacy document citations such as "OP L2860" or
"SYSTEM_MAP L1375" are out of scope, the legacy repository not being available):
 E  the AUDIT's short names of the evidence files ("EV-HO", "EV-INV", "EV-P1" to "EV-P7", "INVENTORY"; AUDIT 16.1)
    and the evidence files' own names (with or without "_2026-12-12.md"), followed by "L<n>", "L<n>-<m>" or
    "L<n>-L<m>" (and further ", L<n>" items): the file exists and every line is within it; where a quotation follows
    (': "...'), its first 40 characters (whitespace normalised) are found in the cited lines.
 S  "STUDY L<n>[-<m>]" and "STUDY line(s) <n>[-<m>]": within the STUDY.
 A  "AUDIT line(s) <n>[-<m>]" not preceded by a topic code: within the AUDIT. (The AFR's "(AUDIT line N)" references
    were matched with the field lines in C01.)
 T  "<topic> AUDIT L<n>[-<m>]" (an earlier topic's AUDIT): within that file; where "<topic> <ID>" stands shortly
    before, the ID is on the cited lines or on the heading of the block that holds them.
 O  "OIR L<n>[-<m>]": within the Open Issues Register; where an entry ID stands in the same citation ("A03-03 / AU7 /
    (OIR L766)" or 'OIR L766 "A03-03 — '), line n is that entry's heading "### <ID> — "; the cited line is the same
    at 5537631 and at 35a0516.
 F  "AFR L<n>": within the Audit Findings Register; where "<topic> <ID>" stands shortly before, line n is a row whose
    first cell is <ID>; the cited line is the same at 5537631 and at 35a0516.
 R  "[record L<r>" or "[table L<r>" after "<topic> <ID>": line r of that topic's AUDIT holds <ID> (as a heading, a
    row "| <ID> |" or elsewhere on the line, each reported).
 X  "index L<n>[-L<m>]" and the boundary table's "| <topic> (L<n>) |": within the Master System Investigation Index;
    the topic entry (or table row) that holds the line is reported.
 D  "DR L<n>": within the Decision Register.
 N  file names of the project form (NAME_YYYY-MM-DD.ext): present in the tree at 35a0516, or named in AUDIT 16.4 as
    working material.
 ID STUDY statement IDs (P1-S001 style, P1-M01 style, P3-AP01 style, INV-S01 style; ranges "<a> to <b>" expanded):
    each exists as a statement line ("- <ID> ", "- **<ID>**", "> - <ID> ") in the evidence files or the STUDY.
 IS intent sources IS-nnn, conflicts IC-nnn and Rama records RS-nn (not preceded by a letter, digit or '-', so local
    IDs such as AU4-IS-069 are not read as IS-069; ranges expanded): each exists as a row "| <ID> |" of the
    intent-sources file; an ID that does not is looked for in the earlier topics' AUDITs.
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
D54 = "5537631"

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
BASES = {}
for _k in ("EV-P1", "EV-P2", "EV-P3", "EV-P4", "EV-P5", "EV-P6", "EV-P7", "EV-INV", "EV-HO"):
    BASES[os.path.basename(EVFILES[_k])[:-len("_2026-12-12.md")]] = _k
INDEX = "doc/01_PRE_PHASE/04_MASTER_SYSTEM_INVESTIGATION_INDEX/MASTER_SYSTEM_INVESTIGATION_INDEX_2026-11-04.md"
NB = r"(?<![A-Za-z0-9-])"
TID = re.compile(r"(?<![A-Za-z0-9-])(A\d\d)(?: \||\s‖)? \"?([A-Z][A-Za-z0-9]{0,4}-\d{1,3}[a-z]?)\b")


def clip(s, n=200):
    s = s.strip()
    return s if len(s) <= n else s[:n] + " [...]"


def lines_of(path, commit=lib.COMMIT):
    ls = lib.show_lines(path, commit)
    if ls and ls[-1] == "":
        ls = ls[:-1]
    return ls


def nlines(path, commit=lib.COMMIT):
    return len(lines_of(path, commit))


def near_tid(ln, pos, maxdist=40):
    """The last '<topic> <ID>' that ends at most maxdist characters before pos on the line, or None."""
    pre = ln[max(0, pos - 160):pos]
    ms = list(TID.finditer(pre))
    if not ms:
        return None
    m = ms[-1]
    if len(pre) - m.end() > maxdist:
        return None
    return m.group(1), m.group(2)


audit = lines_of(lib.AUDIT)
study = lines_of(lib.STUDY)
intent = lines_of(lib.INTENT)
oir = lines_of(lib.OIR)
afr = lines_of(lib.AFR)
tcr = lines_of(lib.TCR)
dr = lines_of(lib.DR)
idx = lines_of(INDEX)
oir54 = lines_of(lib.OIR, D54)
afr54 = lines_of(lib.AFR, D54)
N = {"AUDIT": len(audit), "STUDY": len(study), "OIR": len(oir), "AFR": len(afr), "DR": len(dr), "INDEX": len(idx)}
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
    W("Register part searched: %s lines %d-%d" % (name, rng[0] + 1, rng[1]))
d52 = lib.section_range(dr, "## D-52 ")[0]
d56e = lib.section_range(dr, "## D-56 ")[1]
W("Register part searched: DR lines %d-%d (D-52 to D-56)" % (d52 + 1, d56e))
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
W("E. EVIDENCE-FILE CITATIONS (short names and file names)")
R_EV = re.compile(r"(?<![A-Za-z0-9_])(EV-(?:HO|INV|P[1-7])|INVENTORY|" + "|".join(re.escape(b) for b in sorted(BASES)) +
                  r")(?:_2026-12-12\.md)?`?((?:,? L\d+(?:[-–]L?\d+)?)+)(:? ?\"([^\"]{0,200}))?")
cnt_e = {}
q_ok = q_bad = 0
e_list = []
for src, lno, ln in texts:
    for m in R_EV.finditer(ln):
        name = m.group(1)
        short = name if name in EVFILES else BASES[name]
        label = name if name in EVFILES else "%s (by file name)" % short
        refs = re.findall(r"L(\d+)(?:[-–]L?(\d+))?", m.group(2))
        cnt_e[label] = cnt_e.get(label, 0) + len(refs)
        flines = lines_of(EVFILES[short])
        span = []
        for a, b in refs:
            a = int(a)
            b = int(b) if b else a
            if not (1 <= a <= b <= N[short]):
                prob("E", src, lno, "%s L%d-%d outside the file (%d lines)" % (label, a, b, N[short]))
            span.extend(range(a, b + 1))
        if name not in EVFILES or name == "INVENTORY":
            e_list.append("  %s %d: %s%s -> %s" % (src, lno, name, m.group(2), clip(flines[span[0] - 1], 90)))
        if m.group(4) and m.group(3).startswith(':'):
            q = lib.norm_ws(m.group(4))[:40]
            seg = lib.norm_ws(" ".join(flines[x - 1] for x in span if 1 <= x <= len(flines)))
            seg2 = seg.replace("**", "").replace("`", "")
            if q and (q in seg or q.replace("`", "").replace("**", "") in seg2):
                q_ok += 1
            else:
                q_bad += 1
                prob("EQ", src, lno, "%s %s quotation not found in the cited lines: \"%s\"" % (
                    label, m.group(2).strip(), q))
W("Line references by name: " + "; ".join("%s %d" % kv for kv in sorted(cnt_e.items())))
W("Quotations after a citation: found %d; not found %d" % (q_ok, q_bad))
W("Citations by file name or by 'INVENTORY' (cited line shown):")
for x in e_list:
    W(x)
W("")

# ---------------------------------------------------------------- S, A
W("S, A. STUDY AND AUDIT LINE CITATIONS")
R_ST = re.compile(r"\bSTUDY,? (?:L|lines? )(\d+)(?:[-–](\d+))?")
R_AU = re.compile(r"\bAUDIT,? lines? (\d+)(?:(?:[-–]| to )(\d+))?")
cs = ca = 0
by_src_s = {}
by_src_a = {}
for src, lno, ln in texts:
    for m in R_ST.finditer(ln):
        cs += 1
        by_src_s[src] = by_src_s.get(src, 0) + 1
        a = int(m.group(1))
        b = int(m.group(2)) if m.group(2) else a
        if not (1 <= a <= b <= N["STUDY"]):
            prob("S", src, lno, "STUDY L%d-%d outside the file (%d lines)" % (a, b, N["STUDY"]))
    for m in R_AU.finditer(ln):
        if re.search(r"A\d\d $", ln[:m.start()]):
            continue
        ca += 1
        by_src_a[src] = by_src_a.get(src, 0) + 1
        a = int(m.group(1))
        b = int(m.group(2)) if m.group(2) else a
        if not (1 <= a <= b <= N["AUDIT"]):
            prob("A", src, lno, "AUDIT line %d-%d outside the file (%d lines)" % (a, b, N["AUDIT"]))
W("STUDY line citations: %d (%s)" % (cs, "; ".join("%s %d" % kv for kv in sorted(by_src_s.items()))))
W("AUDIT line citations: %d (%s)" % (ca, "; ".join("%s %d" % kv for kv in sorted(by_src_a.items()))))
W("")

# ---------------------------------------------------------------- tree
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
basenames = {}
for p in allf:
    basenames.setdefault(os.path.basename(p), []).append(p)
topic_audit = {}
for p in allf:
    m = re.search(r"TOPIC_WISE_DOCUMENTATION/(A\d\d)_[^/]+/(A\d\d)_AUDIT_[^/]*\.md$", p)
    if m and m.group(1) == m.group(2):
        topic_audit.setdefault(m.group(1), []).append(p)
W("Files in the tree at 35a0516: %d" % len(allf))
W("Topic AUDIT files at 35a0516: " + "; ".join("%s %s" % (k, ",".join(os.path.basename(x) for x in v))
                                             for k, v in sorted(topic_audit.items())))
W("")


def topic_lines(topic):
    files = topic_audit.get(topic, [])
    if len(files) != 1:
        return None
    return lines_of(files[0])


def block_heading(tl, n):
    for j in range(n - 1, -1, -1):
        if re.match(r"^#{2,6} ", tl[j]):
            return j + 1, tl[j]
    return None, ""


# ---------------------------------------------------------------- T
W("T. EARLIER TOPICS' AUDIT LINES ('<topic> AUDIT L<n>')")
R_TAU = re.compile(r"\b(A\d\d) AUDIT,? (?:L|lines? )(\d+)(?:[-–]L?(\d+))?")
ct = 0
for src, lno, ln in texts:
    for m in R_TAU.finditer(ln):
        ct += 1
        topic, a = m.group(1), int(m.group(2))
        b = int(m.group(3)) if m.group(3) else a
        tl = topic_lines(topic)
        if tl is None:
            prob("T", src, lno, "%s: no single AUDIT file" % topic)
            continue
        if not (1 <= a <= b <= len(tl)):
            prob("T", src, lno, "%s AUDIT L%d-%d outside the file (%d lines)" % (topic, a, b, len(tl)))
            continue
        pre = ln[max(0, m.start() - 60):m.start()]
        post = ln[m.end():m.end() + 200]
        ids = [x for x in TID.findall(pre) if x[0] == topic]
        if not ids:
            ids = [x for x in re.findall(r"(?<![A-Za-z0-9-])(A\d\d) ([A-Z][A-Za-z]{0,4}-?\d{1,3}[a-z]?)\b", pre)
                   if x[0] == topic]
        if not ids:
            pm = re.match(r"^\s*\(([A-Z][A-Za-z]{0,4}-?\d{1,3}[a-z]?)\)", post)
            if pm:
                ids = [(topic, pm.group(1))]
        verdict = "no '<topic> <ID>' just before or '(<ID>)' just after"
        cm = re.match(r"^ cell \"([^\"]{1,80})\"", post)
        if cm and not ids:
            q = cm.group(1)
            on = all(q in tl[x - 1] for x in range(a, b + 1))
            verdict = "cell text \"%s\" %s" % (q, "on the cited line(s)" if on else "NOT on every cited line")
            if not on:
                prob("T", src, lno, "%s AUDIT L%d-%d: %s" % (topic, a, b, verdict))
        if ids:
            rid = ids[-1][1]
            on = any(re.search(NB + re.escape(rid) + r"\b", tl[x - 1]) for x in range(a, b + 1))
            hl, ht = block_heading(tl, a)
            if on:
                verdict = "%s on the cited lines" % rid
            elif hl and re.search(NB + re.escape(rid) + r"\b", ht):
                verdict = "%s on the heading of the block (line %d)" % (rid, hl)
            else:
                verdict = "%s NOT on the cited lines or their block heading" % rid
                prob("T", src, lno, "%s AUDIT L%d-%d: %s" % (topic, a, b, verdict))
        W("  %s %d: %s AUDIT L%d%s (file %d lines): %s; line %d: %s" % (
            src, lno, topic, a, ("-%d" % b) if b != a else "", len(tl), verdict, a, clip(tl[a - 1], 70)))
W("Total: %d" % ct)
W("")

# ---------------------------------------------------------------- O, F, R
W("O, F, R. REGISTER LINES AND EARLIER TOPICS' RECORD AND TABLE LINES CITED IN THE AUDIT")
R_OIR = re.compile(r"\bOIR L(\d+)(?:[-–](\d+))?")
R_OIR_ID1 = re.compile(r"(A\d\d-\d\d) / AU\d / \(OIR L(\d+)\)")
R_OIR_ID2 = re.compile(r"OIR L(\d+) \"(A\d\d-\d\d) — ")
R_AFR = re.compile(r"\bAFR L(\d+)")
R_BR = re.compile(r"\[(record|table) L(\d+)")
co = cf = 0
co_id = co_id_ok = cf_id = cf_id_ok = 0
co_same = cf_same = 0
oir_other = []
afr_other = []
cr = {"heading": 0, "row": 0, "on line": 0, "NOT FOUND": 0, "no ID": 0}
br_noid = []
br_fallback = []
afr_fallback = []
for src, lno, ln in texts:
    if src != "AUDIT":
        continue
    id_pos = set()
    for m in R_OIR_ID1.finditer(ln):
        co_id += 1
        n = int(m.group(2))
        id_pos.add(m.start(2) - 5)
        if 1 <= n <= N["OIR"] and oir[n - 1].startswith("### %s — " % m.group(1)):
            co_id_ok += 1
        else:
            prob("O", src, lno, "OIR L%d is not the heading of %s: %s" % (n, m.group(1), clip(oir[n - 1], 80)))
    for m in R_OIR_ID2.finditer(ln):
        co_id += 1
        n = int(m.group(1))
        id_pos.add(m.start())
        if 1 <= n <= N["OIR"] and oir[n - 1].startswith("### %s — " % m.group(2)):
            co_id_ok += 1
        else:
            prob("O", src, lno, "OIR L%d is not the heading of %s: %s" % (n, m.group(2), clip(oir[n - 1], 80)))
    for m in R_OIR.finditer(ln):
        co += 1
        a = int(m.group(1))
        b = int(m.group(2)) if m.group(2) else a
        if not 1 <= a <= b <= N["OIR"]:
            prob("O", src, lno, "OIR L%d-%d outside the file" % (a, b))
            continue
        if all(oir[x - 1] == (oir54[x - 1] if x <= len(oir54) else None) for x in range(a, b + 1)):
            co_same += 1
        else:
            prob("O", src, lno, "OIR L%d-%d differs between 5537631 and 35a0516" % (a, b))
        if m.start() not in id_pos:
            oir_other.append("  AUDIT %d: OIR L%d%s -> %s" % (lno, a, ("-%d" % b) if b != a else "",
                                                             clip(oir[a - 1], 90)))
    for m in R_AFR.finditer(ln):
        cf += 1
        n = int(m.group(1))
        if not 1 <= n <= N["AFR"]:
            prob("F", src, lno, "AFR L%d outside the file" % n)
            continue
        if afr[n - 1] == (afr54[n - 1] if n <= len(afr54) else None):
            cf_same += 1
        else:
            prob("F", src, lno, "AFR L%d differs between 5537631 and 35a0516" % n)
        t = near_tid(ln, m.start(), 60)
        if not t:
            fm = re.search(r"(?<![A-Za-z0-9-])(A\d\d) (?:\| )?\"?([A-Z][A-Za-z0-9]{0,4}-\d{1,3}[a-z]?) \"?\[(?:record|"
                           r"table) L\d+; AFR L%d\b" % n, ln)
            if fm:
                t = (fm.group(1), fm.group(2))
                afr_fallback.append("  AUDIT %d: AFR L%d -> '<topic> <ID>' from the same bracket elsewhere on the "
                                    "line: %s %s" % (lno, n, t[0], t[1]))
        c = lib.split_row(afr[n - 1])
        if t:
            cf_id += 1
            if c and c[0] == t[1]:
                cf_id_ok += 1
            else:
                prob("F", src, lno, "AFR L%d first cell is not %s: %s" % (n, t[1], clip(afr[n - 1], 80)))
        else:
            afr_other.append("  AUDIT %d: AFR L%d -> %s" % (lno, n, clip(afr[n - 1], 90)))
    for m in R_BR.finditer(ln):
        kind, rl = m.group(1), int(m.group(2))
        t = near_tid(ln, m.start(), 40)
        if not t:
            fm = re.search(r"(?<![A-Za-z0-9-])(A\d\d) (?:\| )?\"?([A-Z][A-Za-z0-9]{0,4}-\d{1,3}[a-z]?) \"?\[%s L%d\b" % (
                kind, rl), ln)
            if fm:
                t = (fm.group(1), fm.group(2))
                br_fallback.append("  AUDIT %d: [%s L%d] -> '<topic> <ID>' from the same bracket elsewhere on the "
                                   "line: %s %s" % (lno, kind, rl, t[0], t[1]))
        if not t:
            cr["no ID"] += 1
            br_noid.append("  AUDIT %d: [%s L%d] -> no '<topic> <ID>' just before: %s" % (
                lno, kind, rl, clip(ln[max(0, m.start() - 80):m.start() + 40], 130)))
            continue
        topic, rid = t
        tl = topic_lines(topic)
        if tl is None:
            prob("R", src, lno, "%s: no single AUDIT file" % topic)
            cr["NOT FOUND"] += 1
            continue
        tx = tl[rl - 1] if 1 <= rl <= len(tl) else ""
        if re.match(r"^#{2,6} " + re.escape(rid) + r"\b", tx):
            cr["heading"] += 1
        elif re.match(r"^\|\s*(?:\*\*)?" + re.escape(rid) + r"(?:\*\*)?\s*\|", tx):
            cr["row"] += 1
        elif re.search(NB + re.escape(rid) + r"\b", tx):
            cr["on line"] += 1
        else:
            cr["NOT FOUND"] += 1
            prob("R", src, lno, "%s AUDIT line %d does not hold %s [%s]: %s" % (topic, rl, rid, kind, clip(tx, 90)))
W("OIR L citations in the AUDIT: %d (each the same line at 5537631 and 35a0516: %d); with an entry ID: %d, heading "
  "found %d" % (co, co_same, co_id, co_id_ok))
W("OIR L citations without an entry ID in the citation (cited line shown):")
for x in oir_other:
    W(x)
W("AFR L citations in the AUDIT: %d (each the same line at 5537631 and 35a0516: %d); with '<topic> <ID>' just "
  "before: %d, first cell found %d" % (cf, cf_same, cf_id, cf_id_ok))
W("AFR L citations whose '<topic> <ID>' was taken from the same bracket elsewhere on the line: %d" % len(afr_fallback))
for x in afr_fallback:
    W(x)
W("AFR L citations without any '<topic> <ID>' (cited line shown): %d" % len(afr_other))
for x in afr_other:
    W(x)
W("Earlier topics' AUDIT lines ('[record L' or '[table L'): %d; the ID as heading %d, as row %d, elsewhere on the "
  "line %d, not found %d; no '<topic> <ID>' %d" % (
      sum(cr.values()), cr["heading"], cr["row"], cr["on line"], cr["NOT FOUND"], cr["no ID"]))
W("Of these, '<topic> <ID>' taken from the same bracket elsewhere on the line: %d" % len(br_fallback))
for x in br_fallback:
    W(x)
for x in br_noid:
    W(x)
W("")

# ---------------------------------------------------------------- X
W("X. MASTER SYSTEM INVESTIGATION INDEX LINES")
same_idx = lib.show_bytes(INDEX) == lib.show_bytes(INDEX, D54)
W("Index file: %s (%d lines); identical at 5537631 and 35a0516: %s; versions (newest first): %s" % (
    os.path.basename(INDEX), len(idx), "yes" if same_idx else "NO",
    ",".join(lib.git("log", "--format=%h", "--abbrev=7", lib.COMMIT, "--", INDEX).decode().split())))


def idx_owner(n):
    c = lib.split_row(idx[n - 1])
    if c and re.fullmatch(r"A\d\d", c[0]):
        return "row of %s" % c[0]
    for j in range(n - 1, -1, -1):
        m = re.match(r"^### (A\d\d) ", idx[j])
        if m:
            return "entry %s" % m.group(1)
        if re.match(r"^#{1,2} ", idx[j]):
            break
    return "outside the topic entries"


R_IDX = re.compile(r"\bindex L(\d+)(?:[-–]L?(\d+))?")
R_BT = re.compile(r"^\| (A\d\d) \(L(\d+)\)")
cx = cbt = cbt_ok = 0
for src, lno, ln in texts:
    for m in R_IDX.finditer(ln):
        cx += 1
        a = int(m.group(1))
        b = int(m.group(2)) if m.group(2) else a
        if not 1 <= a <= b <= len(idx):
            prob("X", src, lno, "index L%d-%d outside the file" % (a, b))
            continue
        W("  %s %d: index L%d%s -> %s: %s | text before: %s" % (
            src, lno, a, ("-%d" % b) if b != a else "", idx_owner(a), clip(idx[a - 1], 60),
            clip(ln[max(0, m.start() - 50):m.start()], 50)))
    m = R_BT.match(ln)
    if m and src == "AUDIT":
        cbt += 1
        n = int(m.group(2))
        own = idx_owner(n) if 1 <= n <= len(idx) else "outside the file"
        ok = own == "entry %s" % m.group(1) and idx[n - 1].startswith("- **Paths:**")
        cbt_ok += ok
        if not ok:
            prob("X", src, lno, "boundary row %s (L%d): %s, line: %s" % (m.group(1), n, own, clip(idx[n - 1], 60)))
W("'index L' citations: %d; boundary-table rows '| <topic> (L<n>) |': %d, line n the Paths line of that topic's "
  "entry: %d" % (cx, cbt, cbt_ok))
W("")

# ---------------------------------------------------------------- D
W("D. DECISION REGISTER LINES ('DR L<n>')")
R_DRL = re.compile(r"\bDR L(\d+)(?:[-–](\d+))?")
cd = 0
for src, lno, ln in texts:
    for m in R_DRL.finditer(ln):
        cd += 1
        a = int(m.group(1))
        b = int(m.group(2)) if m.group(2) else a
        if not 1 <= a <= b <= len(dr):
            prob("D", src, lno, "DR L%d outside the file" % a)
            continue
        W("  %s %d: DR L%d -> %s | text before: %s" % (src, lno, a, clip(dr[a - 1], 80),
                                                     clip(ln[max(0, m.start() - 60):m.start()], 60)))
W("Total: %d" % cd)
W("")

# ---------------------------------------------------------------- N
W("N. FILE NAMES OF THE PROJECT FORM")
r164 = lib.section_range(audit, "### 16.4 ")
wm = set()
for ln_no, c in lib.table_rows(audit, r164[0], r164[1]):
    wm.add(c[0].strip("`"))
R_FN = re.compile(r"(?<![A-Za-z0-9_-])([A-Z0-9][A-Za-z0-9_]+_\d{4}-\d{2}-\d{2}(?:_[A-Za-z0-9_]+)?"
                  r"\.(?:md|txt|tsv|jsonl|csv|yaml))\b")
fn_seen = {}
for src, lno, ln in texts:
    for m in R_FN.finditer(ln):
        fn_seen.setdefault(m.group(1), []).append((src, lno))
for fn in sorted(fn_seen):
    occ = fn_seen[fn]
    if fn in basenames:
        st = "in the tree (%s)" % ", ".join(basenames[fn])
    elif fn in wm:
        st = "not in the tree; named in AUDIT 16.4 as working material (not committed; D-17)"
    else:
        st = "NOT in the tree and not in AUDIT 16.4"
        prob("N", occ[0][0], occ[0][1], "%s not in the tree at 35a0516" % fn)
    W("  %s: %d occurrence(s), first %s %d: %s" % (fn, len(occ), occ[0][0], occ[0][1], st))
W("")

# ---------------------------------------------------------------- ID
W("ID. STUDY STATEMENT IDS")
DEF_ST = re.compile(r"^(?:> )?- (?:\*\*)?(P[1-7]-(?:S\d{3}|M\d{2}|AP\d{2})|INV-S\d{2})(?!\d)")
defined = {}
per_file = {}
for k in ("EV-P1", "EV-P2", "EV-P3", "EV-P4", "EV-P5", "EV-P6", "EV-P7", "EV-INV"):
    for i, ln in enumerate(lines_of(EVFILES[k])):
        m = DEF_ST.match(ln)
        if m:
            defined.setdefault(m.group(1), []).append((k, i + 1))
            per_file[k] = per_file.get(k, 0) + 1
st_in_study = 0
for i, ln in enumerate(study):
    m = DEF_ST.match(ln)
    if m:
        st_in_study += 1
        defined.setdefault(m.group(1), []).append(("STUDY", i + 1))
W("Statement lines per evidence file: " + "; ".join("%s %d" % (k, per_file.get(k, 0)) for k in
                                                   ("EV-P1", "EV-P2", "EV-P3", "EV-P4", "EV-P5", "EV-P6", "EV-P7",
                                                    "EV-INV")))
W("Statement lines in the STUDY file itself: %d; IDs found only in the STUDY file (not in an evidence file): %d %s" % (
    st_in_study, len([k for k, v in defined.items() if all(x[0] == "STUDY" for x in v)]),
    sorted(k for k, v in defined.items() if all(x[0] == "STUDY" for x in v))[:12]))
dups = sorted(k for k, v in defined.items() if len(set(x[0] for x in v)) > 1 or
              len([x for x in v if x[0] != "STUDY"]) > 1)
W("IDs on more than one statement line (evidence files and STUDY): %d %s" % (len(dups), dups[:12]))
dup_ev = sorted(k for k, v in defined.items() if len([x for x in v if x[0] != "STUDY"]) > 1)
W("IDs on more than one statement line within the evidence files: %d %s" % (len(dup_ev), dup_ev[:12]))
kinds = {}
for k in defined:
    kk = re.sub(r"\d+$", "", k)
    kinds[kk] = kinds.get(kk, 0) + 1
W("Defined IDs by kind: " + "; ".join("%s %d" % kv for kv in sorted(kinds.items())))
R_SID = re.compile(NB + r"(P[1-7]-(?:S\d{3}|M\d{2}|AP\d{2})|INV-S\d{2})(?!\d)")
R_SRNG = re.compile(NB + r"(P[1-7])-(S|AP)(\d{2,3}) to (?:\1-\2)?(\d{2,3})(?!\d)")
cited = {}
cited_text = {}
for src, lno, ln in texts:
    for m in R_SID.finditer(ln):
        cited.setdefault(m.group(1), []).append((src, lno))
        cited_text.setdefault(m.group(1), []).append(ln[m.end():m.end() + 20])
    for m in R_SRNG.finditer(ln):
        w = len(m.group(3))
        for x in range(int(m.group(3)), int(m.group(4)) + 1):
            cited.setdefault("%s-%s%0*d" % (m.group(1), m.group(2), w, x), []).append((src, lno))
missing = sorted(k for k in cited if k not in defined)
W("Distinct STUDY statement IDs cited (ranges expanded): %d; occurrences %d; not defined: %d" % (
    len(cited), sum(len(v) for v in cited.values()), len(missing)))
for k in missing:
    after = sorted(set(cited_text.get(k, [])))
    W("  NOT DEFINED %s cited at %s; text after the ID: %s" % (k, ", ".join("%s %d" % x for x in cited[k][:6]),
                                                              after))
    prob("ID", cited[k][0][0], cited[k][0][1], "STUDY statement ID %s not defined (text after it: %s)" % (k, after))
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
icit_q = {}
srcs = texts + [("INTENT", i + 1, ln) for i, ln in enumerate(intent)]
for src, lno, ln in srcs:
    for m in R_IID.finditer(ln):
        icit.setdefault(m.group(1), []).append((src, lno))
        icit_q.setdefault(m.group(1), []).append(ln[:m.start()].count('"') % 2 == 1)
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
    elsewhere = []
    for topic in sorted(topic_audit):
        if topic == "A11":
            continue
        tl = topic_lines(topic)
        for j, x in enumerate(tl or []):
            if x.startswith("| %s |" % k):
                elsewhere.append("%s AUDIT line %d: %s" % (topic, j + 1, clip(x, 80)))
    inq = icit_q.get(k, [])
    W("  NOT DEFINED %s cited at %s; inside a double-quoted text on the citing line: %d of %d; defined elsewhere: %s" % (
        k, ", ".join("%s %d" % x for x in icit[k][:6]), sum(inq), len(inq), elsewhere or "none"))
    prob("IS", icit[k][0][0], icit[k][0][1], "%s not defined in the intent-sources file (inside a quotation %d of %d; "
         "defined elsewhere: %s)" % (k, sum(inq), len(inq), "; ".join(elsewhere) or "none"))
au_cited = {k for k, v in icit.items() if any(s == "AUDIT" for s, _ in v)}
W("Defined but never cited in the AUDIT: %d %s" % (len([k for k in idef if k not in au_cited]),
                                                  sorted(k for k in idef if k not in au_cited)[:30]))
W("")

# ---------------------------------------------------------------- H
W("H. SHA-256 VALUES OF STUDY SECTION 20 AND AUDIT SECTION 16")


def history(path):
    cl = lib.git("log", "--format=%h", "--abbrev=7", lib.COMMIT, "--", path).decode().split()
    vals = {}
    for c in cl:
        try:
            vals[c] = hashlib.sha256(lib.show_bytes(path, c)).hexdigest()
        except RuntimeError:
            vals[c] = None
    return cl, vals


hist_cache = {}


def match_commits(path, value):
    if path not in hist_cache:
        hist_cache[path] = history(path)
    cl, vals = hist_cache[path]
    return [c for c in cl if vals[c] == value], cl


h_n = h_match = h_wm = h_none = 0


def report(label, path, value, extra=""):
    global h_n, h_match, h_wm, h_none
    h_n += 1
    if path is None:
        h_wm += 1
        W("  %s: %s -> not a committed file (working material)%s" % (label, value[:8], extra))
        return
    mc, cl = match_commits(path, value)
    now = hashlib.sha256(lib.show_bytes(path)).hexdigest()
    try:
        d54 = hashlib.sha256(lib.show_bytes(path, D54)).hexdigest()
    except RuntimeError:
        d54 = None
    W("  %s: %s; equals the file at 35a0516: %s; at 5537631: %s; versions of the file (newest first) %s; value "
      "matches %s%s" % (label, value[:8], "yes" if now == value else "no (35a0516: %s)" % now[:8],
                        "not present" if d54 is None else ("yes" if d54 == value else "no (%s)" % d54[:8]),
                        ",".join(cl), ",".join(mc) if mc else "NONE", extra))
    if mc:
        h_match += 1
    else:
        h_none += 1
        prob("H", label, 0, "%s matches no committed version of %s%s" % (value[:8], os.path.basename(path), extra))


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
W("SHA-256 values: %d; matching a committed version %d; working material (16.4, not committed) %d; matching no "
  "committed version %d" % (h_n, h_match, h_wm, h_none))
W("")

# ---------------------------------------------------------------- P
W("P. EVERY REFERENCE THAT DOES NOT RESOLVE")
for p in problems:
    W("  [%s] %s line %s: %s" % p)
W("Total: %d" % len(problems))
W("")
W("SUMMARY")
W("Evidence-file line references %d (quotations found %d, not found %d); STUDY line citations %d; AUDIT line "
  "citations %d; earlier-topic 'AUDIT L' %d; OIR L %d (entry headings %d of %d); AFR L %d (first cells %d of %d); "
  "earlier record/table lines %d (not found %d, no ID just before %d); index L %d and boundary rows %d (%d Paths "
  "lines); DR L %d; file names %d; STUDY IDs %d distinct (not defined %d); IS/IC/RS %d distinct (not defined %d); "
  "SHA-256 values %d (matching %d, working material %d, no committed match %d); problems %d" % (
      sum(cnt_e.values()), q_ok, q_bad, cs, ca, ct, co, co_id_ok, co_id, cf, cf_id_ok, cf_id, sum(cr.values()),
      cr["NOT FOUND"], cr["no ID"], cx, cbt, cbt_ok, cd, len(fn_seen), len(cited), len(missing), len(icit),
      len(imiss), h_n, h_match, h_wm, h_none, len(problems)))
p = out.close()
print("wrote", p)
