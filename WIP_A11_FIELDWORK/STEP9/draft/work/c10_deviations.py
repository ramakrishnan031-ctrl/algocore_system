"""C10 Process deviations, each group kept distinct (A11 step 9, drafting helper).

Reads the AUDIT, the Decision Register, the Open Issues Register, the Topic Completion Register and the Audit Findings
Register at 35a0516 (git show), walks every committed file at 35a0516 (git show of the tree listings) for the
searches of section G, and reads one provenance copy (Rama's decision on the two stray-command events) from inputs/.
Writes raw/C10_deviations.txt. Deterministic; no timestamps.
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

out = lib.Out("C10_deviations.txt")
W = out.w

TOK = re.compile(r"(?<![A-Za-z0-9_-])C-(\d{1,2})(?![\d])")
RNG = re.compile(r"(?<![A-Za-z0-9_-])C-(\d{1,2}) to C-(\d{1,2})(?![\d])")
COVERAGE_LINE = [re.compile(p) for p in (r"\| C-\d\d \| AU7", r"C-\d\d \(AU7, 11\.2\.3\)", r"AU7 check B, C-\d\d",
                                         r"C-\d\d A0\d-\d\d", r"C-01, C-02, C-03", r"C-01 to C-25",
                                         r"OIR A\d\d-\d\d(?:, A\d\d-\d\d)* \(C-\d\d",
                                         r"\(C-\d\d: no A11 side found\)")]
NB = r"(?<![A-Za-z0-9_-])"
DEF_AUDIT = re.compile(NB + r"C-(\d{1,2})(?: \(|, (?:about |between |\d\d[:]\d\d|\d\d-Dec-2026))")
DEF_82 = re.compile(NB + r"C-(\d{1,2}) (\d\d-Dec-2026), ([^;]*); ([^`]*?) ?`((?:[^`\\]|\\.)*)`"
                    r"([^.]*\.(?: Nothing executed\.)?)")
DEF_84 = re.compile(NB + r"C-(\d{1,2}), (\d\d-Dec-2026), about (\d\d[:]\d\d) IST")
ACC = re.compile(r"\baccept(?:ed|ance|ing|s)?\b")
NEG_ACC = re.compile(r"neither accepted nor rejected|not accepted|not yet accepting|are not accepted|no acceptance|"
                     r"no deviation accepted")
OPEN_W = re.compile(r"\bOPEN\b")
COMPL = re.compile(r"compliance")
UNLIKE = re.compile(r"unlike C-1 to C-18")
TIMES_46 = ["19:51", "21:42", "22:06"]
TIMES_7 = ["21:53", "22:10", "22:28", "22:40"]
TIME_RE = re.compile(r"(?<![\d:])(" + "|".join(TIMES_46 + TIMES_7) + r")(?![\d])")
HIGH = re.compile(r"(?<![A-Za-z0-9_-])C-([4-9]\d)(?![\d])")
NOTED = ["prewrap_lines", "show_changes", "splice_c15"]


def group_of(n):
    if 1 <= n <= 18:
        return "G1"
    if 19 <= n <= 37:
        return "G2"
    if 38 <= n <= 39:
        return "G3"
    return "OTHER"


def numbers_in(text):
    """Deviation numbers named in text: ranges 'C-a to C-b' expanded, then single tokens outside ranges."""
    nums = set()
    spans = []
    for m in RNG.finditer(text):
        a, b = int(m.group(1)), int(m.group(2))
        nums.update(range(a, b + 1))
        spans.append((m.start(), m.end()))
    for m in TOK.finditer(text):
        if any(s <= m.start() < e for s, e in spans):
            continue
        if m.group(1).startswith("0"):
            continue
        nums.add(int(m.group(1)))
    return nums


def sentences(text):
    return [s for s in re.split(r"(?<=[.;])\s+(?=[A-Z(\"'`])", text) if s.strip()]


def clip(s, n=420):
    s = s.strip()
    return s if len(s) <= n else s[:n] + " [...]"


def fmt_nums(nums):
    if not nums:
        return "-"
    nums = sorted(nums)
    parts = []
    a = b = nums[0]
    for x in nums[1:]:
        if x == b + 1:
            b = x
            continue
        parts.append("C-%d" % a if a == b else "C-%d..C-%d" % (a, b))
        a = b = x
    parts.append("C-%d" % a if a == b else "C-%d..C-%d" % (a, b))
    return ",".join(parts)


def verdict(nums, s):
    groups = sorted({group_of(n) for n in nums})
    ph = []
    if ACC.search(s):
        ph.append("accept-word")
    if NEG_ACC.search(s):
        ph.append("not-accepted-word")
    if OPEN_W.search(s):
        ph.append("OPEN")
    if COMPL.search(s):
        ph.append("compliance-word")
    if UNLIKE.search(s):
        ph.append("unlike-C-1-to-C-18")
    reasons = []
    if len(groups) > 1:
        reasons.append("names more than one group")
    if "G1" in groups and ("OPEN" in ph or "not-accepted-word" in ph) and "unlike-C-1-to-C-18" not in ph:
        reasons.append("G1 number with OPEN / not-accepted words")
    if ("G2" in groups or "G3" in groups) and "accept-word" in ph and "not-accepted-word" not in ph:
        reasons.append("G2/G3 number with an accept word and no not-accepted words")
    return groups, ph, ("CHECK (" + "; ".join(reasons) + ")") if reasons else "CONSISTENT"


audit = lib.show_lines(lib.AUDIT)
secs = lib.heading_sections(audit)
oir = lib.show_lines(lib.OIR)
dr = lib.show_lines(lib.DR)
tcr = lib.show_lines(lib.TCR)
afr = lib.show_lines(lib.AFR)

W("C10 PROCESS DEVIATIONS, EACH GROUP KEPT DISTINCT (raw output of work/c10_deviations.py; files at %s)" % lib.COMMIT_FULL)
W("Groups (drafter brief, C10): G1 = C-1 to C-18 (D-55 (3)); G2 = C-19 to C-37 (OIR A11-82); G3 = C-38, C-39 (OIR A11-84);")
W("  the three events noted but not numbered; events 4 to 6 and event group 7 (source: the drafter brief only).")
W("Token rule: 'C-' + one or two digits, not preceded by a letter, digit, '_' or '-'; a leading zero ('C-01') is the")
W("  AUDIT coverage-key form. Ranges 'C-a to C-b' are expanded.")
W("")

# ---------------------------------------------------------------- A
W("A. SOURCES")
s111, e111 = lib.section_range(audit, "### 1.11 ")
W("AUDIT 1.11: lines %d-%d" % (s111 + 1, e111))
s154, e154 = lib.section_range(audit, "### 15.4 ")
W("AUDIT 15.4: lines %d-%d" % (s154 + 1, e154))
dev_rows = []
for ln, c in lib.table_rows(audit, s154, e154):
    if len(c) >= 6 and c[1].startswith("Deviation"):
        dev_rows.append((ln, c))
        W("  15.4 row %s (line %d): Kind %r; Status %r; Subject: %s" % (c[0], ln, c[1], c[-1], clip(c[2], 200)))
W("  15.4 rows of kind 'Deviation (process)': %d (%s)" % (len(dev_rows), ", ".join(c[0] for _, c in dev_rows)))
r = lib.section_range(dr, "## D-55 ")
d55s, d55e = r
W("DR D-55: lines %d-%d" % (d55s + 1, d55e))
d55_exact = None
for i in range(d55s, d55e):
    if dr[i].startswith("| Exact decision |"):
        d55_exact = (i + 1, dr[i])
m3 = re.search(r"\(3\) Process deviations: (.*?)\s*\|\s*$", d55_exact[1])
W("  D-55 Exact decision (line %d), clause (3): %s" % (d55_exact[0], m3.group(0)[:-1].strip() if m3 else "NOT FOUND"))
d55_status = [(i + 1, dr[i]) for i in range(d55s, d55e) if dr[i].startswith("| Status |")][0]
W("  D-55 Status (line %d): %s" % d55_status)
d56s, d56e = lib.section_range(dr, "## D-56 ")
W("DR D-56: lines %d-%d" % (d56s + 1, d56e))
for i in range(d56s, d56e):
    mm = re.search(r"check C10 keeps apart[^.]*\.", dr[i])
    if mm:
        W("  D-56 (line %d): %s" % (i + 1, mm.group(0)))
oir_sum, oir_ent = lib.parse_oir_a11(oir)
oas, oae = lib.section_range(oir, "## A11 ")
W("OIR A11 section: lines %d-%d; entries %d (%s to %s)" % (oas + 1, oae, len(oir_ent), min(oir_ent), max(oir_ent)))
for k in ("A11-82", "A11-83", "A11-84"):
    e = oir_ent[k]
    W("  %s (heading line %d, last field line %d): %s" % (k, e["line"], e["end"], e["title"]))
    for f in ("Status",):
        W("    %s (line %d): %s" % (f, e["fields"][f][0], e["fields"][f][1]))
tas, tae = lib.section_range(tcr, "## A11 ")
W("TCR entry A11: lines %d-%d" % (tas + 1, tae))
fas, fae = lib.section_range(afr, "## A11 ")
W("AFR A11 section: lines %d-%d" % (fas + 1, fae))
prov_rel = "provenance/step8/b22/tcr142/rama/A11_STEP8_STRAY_COMMAND_EVENTS_RAMA_DECISION_2026-12-19.txt"
with open(lib.INPUTS + "/" + prov_rel, "rb") as f:
    prov_b = f.read()
pin = None
with open(lib.INPUTS + "/PROVENANCE_PINS.tsv", encoding="utf-8") as f:
    for line in f:
        cells = line.rstrip("\n").split("\t")
        if cells and cells[0] == prov_rel:
            pin = cells[1]
ph = hashlib.sha256(prov_b).hexdigest()
W("Provenance: inputs/%s SHA-256 %s; pin %s; %s" % (prov_rel, ph, pin, "MATCH" if ph == pin else "MISMATCH"))
prov = prov_b.decode("utf-8").split("\n")
for i, ln in enumerate(prov):
    if re.search(r"C-3[89]|option A|Date:", ln):
        W("  provenance line %d: %s" % (i + 1, ln))
W("")

# ---------------------------------------------------------------- B
W("B. C-NUMBER TOKENS IN THE AUDIT, CLASSIFIED BY LINE")
cov = {}
dev_lines = []
uncl = []
for i, ln in enumerate(audit):
    toks = [m.group(1) for m in TOK.finditer(ln)]
    if not toks:
        continue
    sec = secs[i]
    covl = any(p.search(ln) for p in COVERAGE_LINE) or all(t.startswith("0") for t in toks)
    if covl:
        cov.setdefault(sec, []).append(i + 1)
        continue
    if sec == "" or sec.startswith("1.") or sec == "1" or sec.startswith("15.") or sec.startswith("16."):
        dev_lines.append(i)
    else:
        uncl.append(i)
W("B1. Coverage-key lines (leading-zero tokens, or rows '| C-nn | AU7', '- C-nn (AU7, 11.2.3)', 'C-nn A0n-nn',")
W("    'AU7 check B, C-nn', the list 'C-01, C-02, C-03 ...'): by section")
for sec in sorted(cov, key=lambda s: [int(x) if x.isdigit() else 0 for x in s.split(".")]):
    W("  section %s: %d lines: %s" % (sec or "(before 1)", len(cov[sec]), ", ".join(str(x) for x in cov[sec])))
W("B2. Deviation-context lines (sections before 1, 1.x, 15.x, 16.x): %d" % len(dev_lines))
for i in dev_lines:
    W("  line %d (section %s): numbers %s" % (i + 1, secs[i] or "(before 1)", fmt_nums(numbers_in(audit[i]))))
W("B3. Lines with a token in no class: %d" % len(uncl))
for i in uncl:
    W("  line %d (section %s): %s" % (i + 1, secs[i], clip(audit[i], 300)))
W("")

# ---------------------------------------------------------------- C
W("C. WHERE EACH C-NUMBER IS DESCRIBED (definition forms in the recording places)")
defs = {}
round_of = None
for i in range(s111, e111):
    ln = audit[i]
    mr = re.match(r"^(Round \d+) \(", ln)
    if mr:
        round_of = mr.group(1)
    if ln.startswith("#### "):
        round_of = ln[5:].strip()
    for m in DEF_AUDIT.finditer(ln):
        pre = ln[max(0, m.start() - 4):m.start()]
        if pre.endswith("to "):
            continue
        n = int(m.group(1))
        defs.setdefault(n, []).append(("AUDIT 1.11", i + 1, round_of, ln[m.start():m.start() + 150]))
e82 = oir_ent["A11-82"]["fields"]["Evidence"]
ev82 = e82[1]
d82 = {}
for m in DEF_82.finditer(ev82):
    n = int(m.group(1))
    d82[n] = (m.group(2), m.group(3), m.group(4), m.group(5), m.group(6))
    eff = m.group(6).strip()
    eff = eff[1:].strip() if eff.startswith(".") else eff
    defs.setdefault(n, []).append(("OIR A11-82 Evidence", e82[0], m.group(2) + ", " + m.group(3),
                                   "first reported: %s; typed: `%s`; then: %s" % (m.group(4), m.group(5), eff)))
e84 = oir_ent["A11-84"]["fields"]["Evidence"]
d84 = {}
for m in DEF_84.finditer(e84[1]):
    n = int(m.group(1))
    rest = e84[1][m.end():]
    cmd = re.search(r"`([^`]*)`", rest)
    d84[n] = (m.group(2), m.group(3), cmd.group(1) if cmd else None)
    defs.setdefault(n, []).append(("OIR A11-84 Evidence", e84[0], m.group(2) + ", about " + m.group(3) + " IST",
                                   "typed: `%s`" % (cmd.group(1) if cmd else "?")))
for n in range(1, 40):
    ds = defs.get(n, [])
    W("C-%d (%s): %d description(s)" % (n, group_of(n), len(ds)))
    for d in ds:
        W("   %s line %d [%s]: %s" % (d[0], d[1], d[2], clip(d[3], 260)))
extra = sorted(k for k in defs if not 1 <= k <= 39)
W("Descriptions of numbers outside 1-39: %s" % (", ".join("C-%d" % k for k in extra) or "none"))
W("Counts: AUDIT 1.11 describes %s; A11-82 Evidence describes %s; A11-84 Evidence describes %s" % (
    fmt_nums({n for n, v in defs.items() for d in v if d[0] == "AUDIT 1.11"}),
    fmt_nums(set(d82)), fmt_nums(set(d84))))
# C-19 and C-20: AUDIT against A11-82
for n in (19, 20):
    a = [d for d in defs.get(n, []) if d[0] == "AUDIT 1.11"]
    acmd = re.search(r"`([^`]*)`", audit[a[0][1] - 1][audit[a[0][1] - 1].find("C-%d" % n):]) if a else None
    W("C-%d typed text: AUDIT 1.11 `%s`; A11-82 `%s`; %s" % (n, acmd.group(1) if acmd else "?", d82.get(n, ("",) * 4)[3],
                                                     "EQUAL" if acmd and acmd.group(1) == d82.get(n, ("",) * 4)[3]
                                                     else "DIFFERENT"))
    ma = re.search(NB + r"C-%d, (\d\d-Dec-2026) ((?:about|between) \d\d[:]\d\d(?: and \d\d[:]\d\d)?) IST" % n,
                   audit[a[0][1] - 1]) if a else None
    da = (ma.group(1), ma.group(2)) if ma else None
    db = (d82[n][0], d82[n][1]) if n in d82 else None
    W("C-%d date and time: AUDIT 1.11 %s; A11-82 %s; %s" % (n, da, db, "EQUAL" if da and da == db else "DIFFERENT"))
# C-38 and C-39: A11-84 against the provenance copy
pv = "\n".join(prov)
for n in (38, 39):
    pm = re.search(r"C-%d \(Claude's report, not independently verified\): ~(\d\d[:]\d\d) IST.*?`([^`]*)`" % n, pv, re.S)
    W("C-%d: A11-84 about %s IST, typed `%s`; provenance ~%s IST, typed `%s`; %s" % (
        n, d84[n][1], d84[n][2], pm.group(1) if pm else "?", pm.group(2) if pm else "?",
        "EQUAL" if pm and pm.group(1) == d84[n][1] and pm.group(2) == d84[n][2] else "DIFFERENT"))
W("")

# ---------------------------------------------------------------- D
W("D. THE GROUP RECORDS")
g1 = numbers_in(m3.group(0)) if m3 else set()
mc = re.search(r"Claude's own \((C-\d+ to C-\d+)\)", m3.group(0)) if m3 else None
W("D-55 (3) names Claude's own deviations: %s -> %s" % (mc.group(1) if mc else "NOT FOUND",
                                                       fmt_nums(numbers_in(mc.group(1))) if mc else "-"))
W("  all deviation numbers named in D-55 (3): %s" % fmt_nums(g1))
g1 = numbers_in(mc.group(1)) if mc else set()
imp82 = oir_ent["A11-82"]["fields"]["Impact"]
m82 = re.search(r"Record IDs covered by this answer: ([^|]*?)\.\s*$", imp82[1])
g2 = numbers_in(m82.group(1)) if m82 else set()
W("A11-82 Impact (line %d) 'Record IDs covered by this answer:' %s -> %s" % (imp82[0], m82.group(1) if m82 else "?",
                                                                          fmt_nums(g2)))
imp84 = oir_ent["A11-84"]["fields"]["Impact"]
m84 = re.search(r"Record IDs covered: ([^|]*?)\.\s*$", imp84[1])
g3 = numbers_in(m84.group(1)) if m84 else set()
W("A11-84 Impact (line %d) 'Record IDs covered:' %s -> %s" % (imp84[0], m84.group(1) if m84 else "?", fmt_nums(g3)))
bad = []
for n in range(1, 40):
    member = [g for g, s in (("G1", g1), ("G2", g2), ("G3", g3)) if n in s]
    ok = member == [group_of(n)]
    if not ok:
        bad.append(n)
    W("  C-%d: in group record(s) %s; expected %s; %s" % (n, ",".join(member) or "none", group_of(n),
                                                       "OK" if ok else "PROBLEM"))
W("Group membership problems: %d%s" % (len(bad), (" (" + fmt_nums(set(bad)) + ")") if bad else ""))
for k in ("A11-82", "A11-84"):
    st = oir_ent[k]["fields"]["Status"]
    W("%s Status (line %d): %s" % (k, st[0], st[1]))
W("")

# ---------------------------------------------------------------- E
W("E. EVERY SENTENCE THAT NAMES A DEVIATION C-NUMBER: A11 REGISTER PARTS, THE REGISTERS' HEADER LINES AND THE AUDIT")
W("   (deviation-context lines of section B2)")
W("Verdict rule: CHECK if a sentence names numbers of more than one group; or a G1 number with OPEN or not-accepted")
W("  words (unless it says 'unlike C-1 to C-18'); or a G2/G3 number with an accept word and no not-accepted words.")
W("  CONSISTENT otherwise. Every CHECK is explained in the results file.")
contexts = []
for i in dev_lines:
    contexts.append(("AUDIT", i + 1, secs[i] or "(before 1)", audit[i]))
for name, lines_ in (("AFR", afr), ("OIR", oir), ("TCR", tcr), ("DR", dr)):
    first = [i for i, ln in enumerate(lines_) if ln.startswith("## ")][0]
    for i in range(0, first):
        if TOK.search(lines_[i]):
            contexts.append((name, i + 1, "register header (before the first '## ' heading)", lines_[i]))
for name, lines_, s, e in (("AFR", afr, fas, fae), ("OIR", oir, oas, oae), ("TCR", tcr, tas, tae),
                           ("DR", dr, lib.section_range(dr, "## D-52 ")[0], d56e)):
    cur = ""
    for i in range(s, e):
        ln = lines_[i]
        if ln.startswith("#"):
            cur = ln.lstrip("#").strip()[:40]
        if TOK.search(ln):
            fld = ""
            c = lib.split_row(ln)
            if c and len(c) >= 2:
                fld = c[0]
            contexts.append((name, i + 1, (cur + (" / " + fld if fld else "")), ln))
n_sent = 0
n_check = 0
checks = []
for name, lno, where, ln in contexts:
    for s in sentences(ln):
        nums = numbers_in(s)
        if not nums:
            continue
        n_sent += 1
        groups, phs, v = verdict(nums, s)
        if v != "CONSISTENT":
            n_check += 1
            checks.append((name, lno))
        W("  %s line %d [%s] numbers %s groups %s words %s -> %s" % (name, lno, where, fmt_nums(nums),
                                                                   ",".join(groups), ",".join(phs) or "-", v))
        W("      \"%s\"" % clip(s, 520))
W("Sentences naming a deviation number: %d; CONSISTENT %d; CHECK %d" % (n_sent, n_sent - n_check, n_check))
W("CHECK sentences at: %s" % ("; ".join("%s line %d" % c for c in checks) or "none"))
W("")

# ---------------------------------------------------------------- F
W("F. THE THREE EVENTS NOTED BUT NOT NUMBERED")
mn = re.search(r"Noted, not numbered.*?(?=FACT:)", ev82)
W("A11-82 Evidence (line %d): \"%s\"" % (e82[0], mn.group(0).strip() if mn else "NOT FOUND"))
W("  C-number tokens in that passage: %s" % (fmt_nums(numbers_in(mn.group(0))) if mn else "-"))
mn84 = re.search(r"C-38 is not the nonexistent-file attempt[^|]*", e84[1])
W("A11-84 Evidence (line %d): \"%s\"" % (e84[0], mn84.group(0).strip() if mn84 else "NOT FOUND"))
st82 = oir_ent["A11-82"]["fields"]["Status"]
W("A11-82 Status (line %d) names 'C-38' only as: %s" % (
    st82[0], "; ".join(x.strip() for x in re.findall(r"[^;:]*C-38[^;]*", st82[1]))))
res82 = oir_ent["A11-82"]["fields"]["Resolution"]
W("A11-82 Resolution (line %d) names 'C-38' only as: %s" % (
    res82[0], "; ".join(x.strip() for x in re.findall(r"[^.\"]*C-38[^.\"]*", res82[1]))))
for name, lines_ in (("AUDIT", audit), ("OIR", oir), ("AFR", afr), ("TCR", tcr), ("DR", dr)):
    for i, ln in enumerate(lines_):
        for key in NOTED:
            if key in ln:
                for s in sentences(ln):
                    if key in s:
                        W("  %s line %d: '%s' in a sentence naming deviation numbers %s" % (name, i + 1, key,
                                                                                     fmt_nums(numbers_in(s))))
W("")

# ---------------------------------------------------------------- G
W("G. EVENTS 4 TO 6 AND EVENT GROUP 7: SEARCH OF EVERY COMMITTED FILE AT 35a0516")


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
W("Files walked (git show %s:<dir>/ listings): %d" % (lib.COMMIT, len(allf)))
hi_hits = []
t_hits = []
for p in allf:
    txt = lib.show_bytes(p).decode("utf-8", "replace").split("\n")
    for i, ln in enumerate(txt):
        for m in HIGH.finditer(ln):
            hi_hits.append((p, i + 1, "C-" + m.group(1), ln[max(0, m.start() - 90):m.end() + 90]))
        for m in TIME_RE.finditer(ln):
            seg = ln[max(0, m.start() - 160):m.end() + 100]
            dates = sorted(set(re.findall(r"\d{1,2}-[A-Z][a-z]{2}-20\d\d", ln[max(0, m.start() - 200):m.end() + 40])))
            t_hits.append((p, i + 1, m.group(1), dates, seg))
W("G1. Tokens C-40 to C-99 (deviation form) in any committed file: %d" % len(hi_hits))
for h in hi_hits:
    W("  %s line %d: %s ... %s" % (h[0], h[1], h[2], clip(h[3], 220)))
for t in ("C-40", "C-41", "C-42"):
    W("  %s: %d occurrence(s)" % (t, sum(1 for h in hi_hits if h[2] == t)))
W("G2. The times of events 4 to 6 (%s) and of event group 7 (%s) in any committed file: %d occurrence(s)" % (
    ", ".join(TIMES_46), ", ".join(TIMES_7), len(t_hits)))
for t in TIMES_46 + TIMES_7:
    hs = [h for h in t_hits if h[2] == t]
    W("  %s: %d occurrence(s)" % (t, len(hs)))
    for h in hs:
        W("    %s line %d; dates within 200 characters before: %s; numbers in the passage: %s" % (
            h[0], h[1], ",".join(h[3]) or "-", fmt_nums(numbers_in(h[4]))))
        W("      \"%s\"" % clip(h[4], 300))
W("")

# ---------------------------------------------------------------- H
W("H. C-NUMBER TOKENS IN THE REGISTERS OUTSIDE THEIR A11 PARTS (other series; listed for completeness)")
for name, lines_, ranges in (("AFR", afr, [(fas, fae)]), ("OIR", oir, [(oas, oae)]), ("TCR", tcr, [(tas, tae)]),
                             ("DR", dr, [(lib.section_range(dr, "## D-52 ")[0], d56e)]),
                             ("SI", lib.show_lines(lib.SI), [])):
    hits = []
    cur = "header"
    for i, ln in enumerate(lines_):
        if ln.startswith("## "):
            cur = ln[3:].strip()[:50]
        if any(s <= i < e for s, e in ranges):
            continue
        if cur == "header" and name != "SI":
            continue  # header lines are read in section E
        toks = ["C-" + m.group(1) for m in TOK.finditer(ln)]
        if toks:
            hits.append((i + 1, cur, toks))
    W("  %s: %d line(s) outside the A11 part" % (name, len(hits)))
    for h in hits:
        W("    line %d [%s]: %s" % (h[0], h[1], " ".join(h[2])))
W("")

# ---------------------------------------------------------------- I
W("I. SUMMARY")
W("AUDIT lines with tokens: coverage-key %d; deviation-context %d; unclassified %d" % (
    sum(len(v) for v in cov.values()), len(dev_lines), len(uncl)))
one = [n for n in range(1, 40) if len([d for d in defs.get(n, []) if not (n in (19, 20) and d[0] == "AUDIT 1.11")]) == 1]
W("C-numbers 1-39 described exactly once in their recording place (C-19, C-20 counted in A11-82; their AUDIT 1.11")
W("  descriptions compared in C): %d of 39%s" % (len(one), "" if len(one) == 39 else " (not: %s)" % fmt_nums(
    set(range(1, 40)) - set(one))))
W("Group membership problems: %d" % len(bad))
W("Sentences naming a deviation number: %d (CONSISTENT %d, CHECK %d)" % (n_sent, n_sent - n_check, n_check))
W("C-40/C-41/C-42 in committed files: %d; any C-40 to C-99 token: %d" % (
    sum(1 for h in hi_hits if h[2] in ("C-40", "C-41", "C-42")), len(hi_hits)))
W("Time occurrences: events 4-6 times %d; group 7 times %d" % (
    sum(1 for h in t_hits if h[2] in TIMES_46), sum(1 for h in t_hits if h[2] in TIMES_7)))
p = out.close()
print("wrote", p)
