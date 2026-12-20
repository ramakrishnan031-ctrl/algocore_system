#!/usr/bin/env python3
"""V84 — part F: the drafting helper's recorded deviations, checked against its files and the branch history
(step9-checker's own script).

Reads only: draft/ (its START_LOG.md and scripts), PROGRESS_LOG.md lines 1 to 55, inputs/COMMITTED_PINS.tsv, REPO at
35a0516 and DWIP at 5e0d9262 through read-only git (log, show, diff, ls-tree). No author names or addresses are read
or written.
A. Every path that any save put under WIP_A11_FIELDWORK/STEP9/ (hidden files, *.bak, .tmp files, paths outside draft/).
B. draft/work/lib.py and every draft/raw/ file: SHA-256 at each save where it changed.
C. PROGRESS_LOG.md lines 16 to 18 at the save of 10:03 (8e3cf365) and at the next save.
D. The C10 fix (c10_deviations.py and raw/C10 at 8cfd142e) and the C13 fix (c13_table.py, raw/C13_table.txt and
   PROGRESS_LOG.md at 35a9cc31).
E. c99_selfcheck.py's kept raw-file hashes against the raw files.
F. The git subcommands each final script uses; lib.exists users.
G. The results file between consecutive saves from 2397883d (11:25:07, before the self-check) to 5e0d9262: every
   changed line, with the numbers and the result and status words of the old and new text.
H. Where START_LOG.md and PROGRESS_LOG.md lines 1 to 55 record the hand-back's items (search words per item).
I. Every draft/work/*.py file: SHA-256 at each save where it changed.
J. PROGRESS_LOG.md and START_LOG.md: lines changed after a save (not appended), save by save.
K. The results file, save by save: the sections each save changed, lines removed and added, numbers and result
   and status words; the text of every changed (not only added) line.
L. lib.py at each change: lines removed and added, functions added or removed.
M. raw/C06_study_refined.txt and c06_study_refined.py between 3109da35 and 4ec8c550.
N. The C05 section of the results file at 2ef0402f, d8da83ae and now.
O. inputs/COMMITTED_PINS.tsv: the line holding f04343e8.
P. Committed files at 35a0516 holding the token RE-22.
Q. draft/ now: hidden names, *.bak, links.
Output: raw/V84_deviations.txt. Deterministic.
"""
import collections
import datetime
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

DC = "5e0d9262f7a4ddace35dc4b15785561f46bf2e26"
STEP = "WIP_A11_FIELDWORK/STEP9/"
RES = STEP + "draft/A11_STEP9_RESULTS_2026-12-19.txt"
WORDS = (r"\b(PASS|DISCREPANCY|POINT|AGREED|OPEN|DONE|IN PROGRESS|ISSUE|MATCH|UNKNOWN|CONFIRMED|EXTENDED|NARROWED|"
         r"CORRECTED|FAIL|FAILED)\b")
OUT = []


def w(s=""):
    OUT.append(s)


def dgit(*args):
    return lib.git(*args, repo=lib.DWIP)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def short(s, n=160):
    s = lib.norm(s)
    return s if len(s) <= n else s[:n - 3] + "..."


def blob(c, p):
    try:
        return dgit("show", "%s:%s" % (c, p))
    except RuntimeError:
        return None


def ist(ts):
    return (datetime.datetime(1970, 1, 1) + datetime.timedelta(seconds=ts + 19800)).strftime("%d-%b %H:%M:%S")


log = dgit("log", "--format=%H%x09%ct%x09%s", DC, "--", STEP).decode("utf-8")
commits = []
for ln in log.split("\n"):
    if ln.strip():
        h, ct, s = ln.split("\t", 2)
        lab = re.sub(r"^WIP A11 step 9: | \(temporary branch; never merged into main\)$", "", s)
        commits.append((h, int(ct), lab))
commits.reverse()
pos = [h[:8] for h, ct, lab in commits]


def cname(h8):
    h, ct, lab = commits[pos.index(h8)]
    return "%s (%s, \"%s\")" % (h8, ist(ct), lab)


def diff_hunks(a, b, path):
    d = dgit("diff", "-U0", a, b, "--", path).decode("utf-8").split("\n")
    hunks = []
    cur = None
    for t in d:
        m = re.match(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", t)
        if m:
            cur = {"old": int(m.group(1)), "new": int(m.group(3)), "minus": [], "plus": []}
            hunks.append(cur)
        elif cur is not None and t.startswith("-") and not t.startswith("---"):
            cur["minus"].append(t[1:])
        elif cur is not None and t.startswith("+") and not t.startswith("+++"):
            cur["plus"].append(t[1:])
    return hunks


def nums(s):
    return sorted(re.findall(r"\b\d[\d,]*\b", s))


def words(s):
    return sorted(re.findall(WORDS, s))


def cdiff(a, b):
    ca, cb = collections.Counter(a), collections.Counter(b)
    return sorted((ca - cb).elements()), sorted((cb - ca).elements())


def same_or(a, b):
    if a == b:
        return "the same"
    r, ad = cdiff(a, b)
    return "DIFFER: removed %s; added %s" % (r, ad)


w("V84 — part F: the drafting helper's recorded deviations against its files and the branch (step9-checker)")
w("DWIP at %s; %d saves under %s" % (DC, len(commits), STEP))
w("")

# A -------------------------------------------------------------------------------------------------------------------
w("A. Every path any save put under %s" % STEP)
ever = collections.OrderedDict()
for h, ct, lab in commits:
    names = dgit("show", "--format=", "--name-status", "--no-renames", h, "--", STEP).decode("utf-8")
    for x in names.split("\n"):
        if x.strip():
            st, p = x.split("\t")[0], x.split("\t")[-1]
            ever.setdefault(p[len(STEP):], []).append("%s %s" % (st[0], h[:8]))
w("  distinct paths: %d" % len(ever))
odd = [p for p in ever if re.search(r"(^|/)\.|\.bak$|\.tmp|tmp_|/tmp/", p) or not (
    p.startswith("draft/") or p.startswith("briefs/") or p == "PROGRESS_LOG.md")]
w("  hidden, *.bak, temporary or outside draft/, briefs/, PROGRESS_LOG.md: %s" % (", ".join(odd) or "none"))
deleted = [p for p, v in ever.items() if any(x.startswith("D ") for x in v)]
w("  paths deleted by a save: %s" % (", ".join(deleted) or "none"))
w("  .tmp_audit_check in any save: %s" % ("YES" if any("tmp_audit_check" in p for p in ever) else "NO"))
w("")


def track_sha(paths, title):
    w(title)
    for p in paths:
        seq = []
        prev = None
        for h, ct, lab in commits:
            b = blob(h, STEP + p)
            v = sha(b)[:8] if b is not None else "-"
            if v != prev:
                seq.append("%s %s (%s, \"%s\")" % (v, h[:8], ist(ct), lab))
                prev = v
        w("  %s: %s" % (p, " -> ".join(seq)))
    w("")


# B -------------------------------------------------------------------------------------------------------------------
track_sha(["draft/work/lib.py"] + sorted(p for p in ever if p.startswith("draft/raw/")),
          "B. draft/work/lib.py and every draft/raw/ file: SHA-256 (first 8) at each save where it changed")

# C -------------------------------------------------------------------------------------------------------------------
w("C. PROGRESS_LOG.md lines 16 to 18 at the save of 10:03 (8e3cf365) and at the next save (0e0edb9d)")
for h in ("8e3cf365", "0e0edb9d"):
    b = blob(h, STEP + "PROGRESS_LOG.md").decode("utf-8").split("\n")
    for n in (16, 17, 18):
        if n <= len(b):
            w("  %s line %d: %s" % (h, n, short(b[n - 1], 120)))
w("")

# D -------------------------------------------------------------------------------------------------------------------
w("D. The C10 and C13 fixes")
c10 = blob("8cfd142e", STEP + "draft/work/c10_deviations.py").decode("utf-8")
w("  c10_deviations.py at 8cfd142e: lines holding \"[:]\": %s; lines holding a letter, colon and backslash: %d" % (
    ", ".join(str(i) for i, t in enumerate(c10.split("\n"), 1) if "[:]" in t) or "none",
    sum(1 for t in c10.split("\n") if re.search(r"\b[A-Za-z][:]\\\\", t))))
w("  raw/C10_deviations.txt at 8cfd142e: %s; at 4ec8c550 (save before): %s" % (
    sha(blob("8cfd142e", STEP + "draft/raw/C10_deviations.txt"))[:8],
    "absent" if blob("4ec8c550", STEP + "draft/raw/C10_deviations.txt") is None else "present"))
w("  c10_deviations.py at 4ec8c550 (save before): %s" % (
    "absent" if blob("4ec8c550", STEP + "draft/work/c10_deviations.py") is None else "present"))
c13 = blob("35a9cc31", STEP + "draft/work/c13_table.py").decode("utf-8")
w("  c13_table.py at 35a9cc31: holds \"KD ISSUE+UNKNOWN\": %s; a two-capitals-and-three-digits token: %s" % (
    "YES" if "KD ISSUE+UNKNOWN" in c13 else "NO", "YES" if re.search(r"\b[A-Z]{2}[0-9]{3}\b", c13) else "NO"))
w("  c13_table.py and raw/C13_table.txt at fda9202b (save before): %s, %s" % (
    "absent" if blob("fda9202b", STEP + "draft/work/c13_table.py") is None else "present",
    "absent" if blob("fda9202b", STEP + "draft/raw/C13_table.txt") is None else "present"))
w("  raw/C13_table.txt at 35a9cc31: %s; final: %s" % (
    sha(blob("35a9cc31", STEP + "draft/raw/C13_table.txt"))[:8], sha(blob(DC, STEP + "draft/raw/C13_table.txt"))[:8]))
p24 = blob("35a9cc31", STEP + "PROGRESS_LOG.md").decode("utf-8").split("\n")
fin = blob(DC, STEP + "PROGRESS_LOG.md").decode("utf-8").split("\n")
w("  PROGRESS_LOG.md at 35a9cc31: %d lines; line 24 equal to the final line 24: %s; lines 1 to 24 equal to the final "
  "lines 1 to 24: %s; a two-capitals-and-three-digits token in it: %s" % (
      len(p24) - 1, "YES" if p24[23] == fin[23] else "NO", "YES" if p24[:24] == fin[:24] else "NO",
      "YES" if re.search(r"\b[A-Z]{2}[0-9]{3}\b", "\n".join(p24)) else "NO"))
i0, i1 = pos.index("fda9202b"), pos.index("35a9cc31")
w("  saves between fda9202b (%s) and 35a9cc31 (%s), in branch order: %s" % (
    ist(commits[i0][1]), ist(commits[i1][1]), ", ".join(pos[i0 + 1:i1]) or "none"))
i0, i1 = pos.index("4ec8c550"), pos.index("8cfd142e")
w("  saves between 4ec8c550 (%s) and 8cfd142e (%s), in branch order: %s" % (
    ist(commits[i0][1]), ist(commits[i1][1]), ", ".join(pos[i0 + 1:i1]) or "none"))
w("")

# E -------------------------------------------------------------------------------------------------------------------
w("E. c99_selfcheck.py's kept hashes of the raw files")
c99 = open(os.path.join(lib.DRAFT, "work", "c99_selfcheck.py"), encoding="utf-8").read()
kept = re.findall(r'"(C\d\d[A-Za-z0-9_]*\.txt)"\s*:\s*"([0-9a-f]{64})"', c99)
eq = sum(1 for n, s in kept if os.path.isfile(os.path.join(lib.DRAFT, "raw", n)) and
         sha(open(os.path.join(lib.DRAFT, "raw", n), "rb").read()) == s)
w("  name/hash pairs kept in c99_selfcheck.py: %d; equal to the raw file now: %d" % (len(kept), eq))
w("")

# F -------------------------------------------------------------------------------------------------------------------
w("F. Git subcommands in the final scripts (draft/work/)")
for fn in sorted(os.listdir(os.path.join(lib.DRAFT, "work"))):
    t = open(os.path.join(lib.DRAFT, "work", fn), encoding="utf-8").read()
    subs = sorted(set(re.findall(r'\b(?:lib\.)?git\(\s*"([a-z-]+)"', t)) |
                  set(re.findall(r'"git", "-C", [A-Za-z_.]+, "([a-z-]+)"', t)))
    ex = len(re.findall(r"\blib\.exists\(", t))
    if subs or ex:
        w("  %s: %s%s" % (fn, ", ".join(subs) or "-", "; lib.exists calls %d" % ex if ex else ""))
w("")

# G -------------------------------------------------------------------------------------------------------------------
w("G. The results file between consecutive saves from 2397883d to 5e0d9262 (git diff -U0)")
seq = [c for c in commits if c[0][:8] in ("2397883d", "5ef93dc9", "2cd87980", "f22e38ec", "5e0d9262")]
for (a, at, al), (b, bt, bl) in zip(seq, seq[1:]):
    hunks = diff_hunks(a, b, RES)
    nm = sum(len(x["minus"]) for x in hunks)
    npl = sum(len(x["plus"]) for x in hunks)
    w("  %s (%s) -> %s (%s): %d hunks, %d lines removed, %d added" % (a[:8], ist(at), b[:8], ist(bt), len(hunks), nm,
                                                                   npl))
    for x in hunks:
        old = " ".join(x["minus"])
        new = " ".join(x["plus"])
        w("    old line %d (%d lines) -> new line %d (%d lines); numbers %s; result and status words %s" % (
            x["old"], len(x["minus"]), x["new"], len(x["plus"]), same_or(nums(old), nums(new)),
            same_or(words(old), words(new))))
        if x["minus"]:
            w("      old: %s" % short(old, 230))
        if x["plus"]:
            w("      new: %s" % short(new, 230))
tot = diff_hunks("2397883d", DC, RES)
w("  whole span 2397883d -> 5e0d9262: %d hunks, %d lines removed, %d added" % (
    len(tot), sum(len(x["minus"]) for x in tot), sum(len(x["plus"]) for x in tot)))
w("")

# H -------------------------------------------------------------------------------------------------------------------
w("H. Where START_LOG.md and PROGRESS_LOG.md lines 1 to 55 record each hand-back item (search words; line: words)")
sl = open(os.path.join(lib.DRAFT, "START_LOG.md"), encoding="utf-8").read().split("\n")
pl = open(os.path.join(lib.F, "PROGRESS_LOG.md"), encoding="utf-8").read().split("\n")[:55]
items = [("1 skeleton backup refused (403)", r"403|BACKUP FAILED"),
         ("1 backups of C01 to C04 on 19-Dec", r"backup[^.;]{0,40}C0[1-4]|C0[1-4][^.;]{0,40}backup"),
         ("2 time typos 10:04", r"10:04"), ("3 lib.py", r"lib\.py"), ("4 .tmp_audit_check", r"tmp_audit_check"),
         ("5 C10 windows_path", r"windows_path"), ("6 sed -i.bak", r"sed -i"), ("7 C13 client_id", r"client_id"),
         ("8 rev-list", r"rev-list"), ("8 rev-parse", r"rev-parse"), ("8 cat-file or lib.exists", r"cat-file|lib\.exists"),
         ("8 ls-tree", r"ls-tree"), ("8 git grep", r"git grep|<REPO> grep"), ("9 /tmp", r"/tmp"),
         ("10 S9-P01's plan quotation", r"provenance copy|plan's C6"),
         ("11 c13_table reads raw C02 to C04", r"C02_treatments|C03_severity|C04_questions|raw C0[234]|reads my own"),
         ("11 c15 reuses C03's rule", r"C03's rule|reuses")]
for name, rx in items:
    for lab_, src in (("START_LOG.md", sl), ("PROGRESS_LOG.md", pl)):
        hits = []
        for i, t in enumerate(src, 1):
            m = re.search(rx, t)
            if m:
                a = max(0, m.start() - 40)
                hits.append("%d: \"%s\"" % (i, short(t[a:m.end() + 40], 90)))
        w("  item %s, %s: %s" % (name, lab_, "; ".join(hits) or "none"))
w("")

# I -------------------------------------------------------------------------------------------------------------------
track_sha(sorted(p for p in ever if p.startswith("draft/work/")),
          "I. Every draft/work/ file: SHA-256 (first 8) at each save where it changed")

# J -------------------------------------------------------------------------------------------------------------------
w("J. PROGRESS_LOG.md and START_LOG.md: lines changed after a save (removed or rewritten, not appended)")
for p in ("PROGRESS_LOG.md", "draft/START_LOG.md"):
    any_ = False
    for (a, at, al), (b, bt, bl) in zip(commits, commits[1:]):
        hunks = diff_hunks(a, b, STEP + p)
        ch = [x for x in hunks if x["minus"]]
        app = sum(len(x["plus"]) for x in hunks if not x["minus"])
        if ch:
            any_ = True
            w("  %s, %s -> %s: %d changed hunks (%d lines appended elsewhere)" % (p, a[:8], b[:8], len(ch), app))
            for x in ch:
                w("    old line %d (%d lines) -> new line %d (%d lines)" % (x["old"], len(x["minus"]), x["new"],
                                                                         len(x["plus"])))
                w("      old: %s" % short(" ".join(x["minus"]), 230))
                if x["plus"]:
                    w("      new: %s" % short(" ".join(x["plus"]), 230))
    if not any_:
        w("  %s: no line changed after a save; every save only appended" % p)
w("")

# K -------------------------------------------------------------------------------------------------------------------
w("K. The results file, save by save: sections changed (section: lines removed/added; numbers; result and status "
  "words); text of every changed line (removed and replaced, not only added)")


def headings(text):
    hs = []
    for i, t in enumerate(text.split("\n"), 1):
        m = re.match(r"^(C\d\d)\. ", t) or re.match(r"^(\d)\. [A-Z]", t)
        if m:
            hs.append((i, m.group(1)))
    return hs


def sec_of(hs, n):
    s = "(before 1)"
    for i, k in hs:
        if i <= n:
            s = k
    return s


for (a, at, al), (b, bt, bl) in zip(commits, commits[1:]):
    hunks = diff_hunks(a, b, RES)
    if not hunks:
        continue
    ta = blob(a, RES)
    tb = blob(b, RES)
    ha = headings(ta.decode("utf-8")) if ta is not None else []
    hb = headings(tb.decode("utf-8")) if tb is not None else []
    per = collections.OrderedDict()
    for x in hunks:
        k = sec_of(hb, x["new"]) if x["plus"] else sec_of(ha, x["old"])
        e = per.setdefault(k, {"minus": [], "plus": [], "changed": []})
        e["minus"] += x["minus"]
        e["plus"] += x["plus"]
        if x["minus"]:
            e["changed"].append(x)
    w("  %s -> %s:" % (cname(a[:8]), cname(b[:8])))
    for k, e in per.items():
        old = " ".join(e["minus"])
        new = " ".join(e["plus"])
        w("    %s: -%d +%d; numbers %s; words %s" % (k, len(e["minus"]), len(e["plus"]),
                                                    "the same" if nums(old) == nums(new) else "differ",
                                                    "the same" if words(old) == words(new) else "differ"))
        if a[:8] in ("2397883d", "5ef93dc9", "2cd87980", "f22e38ec"):
            continue
        for x in e["changed"]:
            o = " ".join(x["minus"])
            n = " ".join(x["plus"])
            w("      old line %d (%d) -> new line %d (%d); numbers %s; words %s" % (
                x["old"], len(x["minus"]), x["new"], len(x["plus"]), same_or(nums(o), nums(n)),
                same_or(words(o), words(n))))
            w("        old: %s" % short(o, 230))
            if x["plus"]:
                w("        new: %s" % short(n, 230))
w("")

# L -------------------------------------------------------------------------------------------------------------------
w("L. lib.py at each change: lines removed and added, functions added or removed")
lseq = []
prev = None
for h, ct, lab in commits:
    b = blob(h, STEP + "draft/work/lib.py")
    v = sha(b) if b is not None else None
    if v != prev:
        lseq.append(h)
        prev = v
for a, b in zip(lseq, lseq[1:]):
    hunks = diff_hunks(a, b, STEP + "draft/work/lib.py")
    rm = [t for x in hunks for t in x["minus"]]
    ad = [t for x in hunks for t in x["plus"]]
    fa = [m.group(1) for t in ad for m in [re.match(r"^def (\w+)", t)] if m]
    fr = [m.group(1) for t in rm for m in [re.match(r"^def (\w+)", t)] if m]
    la = len(blob(a, STEP + "draft/work/lib.py").decode("utf-8").split("\n")) - 1
    w("  %s -> %s: %d hunks; %d lines removed, %d added; functions added: %s; removed: %s; lines before: %d; "
      "first hunk at old line %d" % (a[:8], b[:8], len(hunks), len(rm), len(ad), ", ".join(fa) or "none",
                                     ", ".join(fr) or "none", la, hunks[0]["old"] if hunks else 0))
    for x in hunks:
        if x["minus"]:
            w("    changed: old line %d (%d) -> new line %d (%d): old: %s | new: %s" % (
                x["old"], len(x["minus"]), x["new"], len(x["plus"]), short(" ".join(x["minus"]), 120),
                short(" ".join(x["plus"]), 120)))
w("")

# M -------------------------------------------------------------------------------------------------------------------
w("M. raw/C06_study_refined.txt and c06_study_refined.py between 3109da35 and 4ec8c550")
for p in ("draft/work/c06_study_refined.py", "draft/raw/C06_study_refined.txt"):
    hunks = diff_hunks("3109da35", "4ec8c550", STEP + p)
    w("  %s: %d hunks; %d lines removed, %d added" % (p, len(hunks), sum(len(x["minus"]) for x in hunks),
                                                     sum(len(x["plus"]) for x in hunks)))
    for x in hunks:
        o = " ".join(x["minus"])
        n = " ".join(x["plus"])
        w("    old line %d (%d) -> new line %d (%d); numbers %s" % (x["old"], len(x["minus"]), x["new"],
                                                                 len(x["plus"]), same_or(nums(o), nums(n))))
        if x["minus"]:
            w("      old: %s" % short(o, 200))
        if x["plus"]:
            w("      new: %s" % short(n, 200))
w("")

# N -------------------------------------------------------------------------------------------------------------------
w("N. The C05 section of the results file at 893100b4, 2ef0402f, d8da83ae and now")


def c05(c):
    t = blob(c, RES)
    if t is None:
        return None
    ls = t.decode("utf-8").split("\n")
    s = [i for i, x in enumerate(ls) if x.startswith("C05. ")]
    e = [i for i, x in enumerate(ls) if x.startswith("C06. ")]
    if not s:
        return None
    return ls[s[0]:e[0] if e else s[0] + 60]


now = c05(DC)
for c in ("893100b4", "2ef0402f", "d8da83ae", "3109da35"):
    x = c05(c)
    if x is None:
        w("  %s: no C05 section" % c)
        continue
    st = [t for t in x if t.startswith("STATUS")]
    w("  %s: %d lines; heading: %s; STATUS lines: %s; equal to the C05 section now: %s" % (
        c, len(x), short(x[0], 100), "; ".join(short(t, 60) for t in st) or "none", "YES" if x == now else "NO"))
w("  now: %d lines" % len(now))
w("")

# O -------------------------------------------------------------------------------------------------------------------
w("O. inputs/COMMITTED_PINS.tsv: the line holding f04343e8")
for i, t in enumerate(open(os.path.join(lib.F, "inputs", "COMMITTED_PINS.tsv"), encoding="utf-8").read().split("\n"),
                      1):
    if "f04343e8" in t:
        w("  line %d: path ends \"%s\"" % (i, [c for c in t.split("\t") if "/" in c][0].split("/")[-1]))
w("")

# P -------------------------------------------------------------------------------------------------------------------
w("P. Committed files at 35a0516 holding the token RE-22")
paths = lib.git("ls-tree", "-r", "--name-only", lib.COMMIT).decode("utf-8").split("\n")
hold = []
for p in sorted(x for x in paths if x):
    t = lib.git("show", "%s:%s" % (lib.COMMIT, p)).decode("utf-8", "replace")
    if re.search(r"(?<![A-Za-z0-9-])RE-22(?![0-9])", t):
        hold.append(p)
w("  committed paths: %d; holding RE-22: %d" % (len([x for x in paths if x]), len(hold)))
for p in hold:
    w("    %s" % p)
PH = ["each with one disposition", "each of the 197 points with exactly one disposition"]
for ph in PH:
    n = 0
    for p in sorted(x for x in paths if x):
        t = lib.norm(lib.git("show", "%s:%s" % (lib.COMMIT, p)).decode("utf-8", "replace"))
        if ph in t:
            n += 1
    br = [i for i, t in enumerate(open(os.path.join(lib.F, "briefs", "BRIEF_STEP9_DRAFTER.md"),
                                       encoding="utf-8").read().split("\n"), 1) if ph in t]
    w("  \"%s\": committed paths holding it: %d; briefs/BRIEF_STEP9_DRAFTER.md lines: %s" % (
        ph, n, ", ".join(map(str, br)) or "none"))
for ph in PH[:1]:
    hs = [x[:8] for x in dgit("log", "--format=%H", "-S", ph, DC, "--", RES).decode("utf-8").split()]
    w("  results-file saves where the count of \"%s\" changed (git log -S), in branch order: %s" % (
        ph, ", ".join(cname(x) for x in sorted(hs, key=pos.index))))
w("")

# Q -------------------------------------------------------------------------------------------------------------------
w("Q. draft/ now: hidden names, *.bak, links")
hid, bak, lnk, n = [], [], [], 0
for root, dirs, files in os.walk(lib.DRAFT):
    for x in sorted(dirs + files):
        full = os.path.join(root, x)
        rel = os.path.relpath(full, lib.DRAFT)
        if x.startswith("."):
            hid.append(rel)
        if x.endswith(".bak"):
            bak.append(rel)
        if os.path.islink(full):
            lnk.append(rel)
    n += len(files)
w("  files: %d; hidden: %s; *.bak: %s; links: %s" % (n, ", ".join(sorted(hid)) or "none",
                                                    ", ".join(sorted(bak)) or "none", ", ".join(sorted(lnk)) or "none"))

w("")

# R -------------------------------------------------------------------------------------------------------------------
w("R. Time between consecutive saves (commit times, IST); gaps over 15 minutes marked")
for (a, at, al), (b, bt, bl) in zip(commits, commits[1:]):
    g = bt - at
    w("  %s -> %s: %d min %02d s%s" % (cname(a[:8]), cname(b[:8]), g // 60, g % 60,
                                     "  OVER 15 MINUTES" if g > 900 else ""))
w("")

# S -------------------------------------------------------------------------------------------------------------------
w("S. PROGRESS_LOG.md lines 1 to 55 that name a save: the line's time against the save's commit time (IST)")
for i, t in enumerate(pl, 1):
    m = re.match(r"^(\d\d)-([A-Za-z]{3})-2026 (\d\d):(\d\d) IST", t)
    ids = re.findall(r"@ ([0-9a-f]{8})", t)
    if not m or not ids:
        continue
    for x in ids:
        if x not in pos:
            w("  line %d: %s not a save under %s" % (i, x, STEP))
            continue
        h, ct, lab = commits[pos.index(x)]
        c_ist = ist(ct)
        w("  line %d: line time %s-%s %s:%s; save %s at %s" % (i, m.group(1), m.group(2), m.group(3), m.group(4), x,
                                                              c_ist))
w("")

# T -------------------------------------------------------------------------------------------------------------------
w("T. PROGRESS_LOG.md lines 1 to 55: each line as first saved, its stated time against the time of that save; lines "
  "whose stated minute is later than the save that first holds them")
first = {}
for h, ct, lab in commits:
    b = blob(h, STEP + "PROGRESS_LOG.md")
    if b is None:
        continue
    ls_ = b.decode("utf-8").split("\n")
    for i, t in enumerate(ls_[:55], 1):
        if t.strip():
            first.setdefault((i, t), (h, ct))
later = 0
for (i, t), (h, ct) in sorted(first.items()):
    m = re.match(r"^(\d\d)-[A-Za-z]{3}-2026 (\d\d):(\d\d) IST", t)
    if not m:
        continue
    c = datetime.datetime(1970, 1, 1) + datetime.timedelta(seconds=ct + 19800)
    stated = (int(m.group(1)), int(m.group(2)), int(m.group(3)))
    saved = (c.day, c.hour, c.minute)
    if stated > saved:
        later += 1
        w("  line %d as first saved in %s (%s): stated %02d:%02d; text now %s" % (
            i, h[:8], ist(ct), stated[1], stated[2], "the same" if t == fin[i - 1] else "different (%s)" % short(
                fin[i - 1], 40)))
w("  lines found: %d" % later)

lib.write_raw("V84_deviations.txt", OUT)
print("V84: %d lines" % len(OUT))
