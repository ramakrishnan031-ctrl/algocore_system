#!/usr/bin/env python3
"""V84 — part F: the drafting helper's recorded deviations, checked against its files and the branch history
(step9-checker's own script).

Reads only: draft/ (its START_LOG.md and scripts), PROGRESS_LOG.md lines 1 to 55, the hand-back (data), and DWIP at
5e0d9262 through read-only git (log, show, diff, ls-tree). No author names or addresses are read or written.
A. Every path that any save put under WIP_A11_FIELDWORK/STEP9/ (hidden files, *.bak, .tmp files, paths outside draft/).
B. draft/work/lib.py and every draft/raw/ file: SHA-256 at each save where it changed.
C. PROGRESS_LOG.md lines 16 and 17 at the save of 10:03 (8e3cf365) and at the next save.
D. The C10 fix (c10_deviations.py and raw/C10 at 8cfd142e) and the C13 fix (c13_table.py, raw/C13_table.txt and
   PROGRESS_LOG.md line 24 at 35a9cc31).
E. c99_selfcheck.py's kept raw-file hashes against the raw files.
F. The git subcommands each final script uses; lib.exists users.
G. The results file between consecutive saves from 2397883d (11:25:07, before the self-check) to 5e0d9262: every
   changed line, with the numbers and the result and status words of the old and new text.
H. Where START_LOG.md and PROGRESS_LOG.md lines 1 to 55 record the hand-back's items (search words per item).
Output: raw/V84_deviations.txt. Deterministic.
"""
import collections
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

DC = "5e0d9262f7a4ddace35dc4b15785561f46bf2e26"
STEP = "WIP_A11_FIELDWORK/STEP9/"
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


log = dgit("log", "--format=%H%x09%ct%x09%s", DC, "--", STEP).decode("utf-8")
commits = []
for ln in log.split("\n"):
    if ln.strip():
        h, ct, s = ln.split("\t", 2)
        lab = re.sub(r"^WIP A11 step 9: | \(temporary branch; never merged into main\)$", "", s)
        commits.append((h, int(ct), lab))
commits.reverse()


def ist(ts):
    import datetime
    return (datetime.datetime(1970, 1, 1) + datetime.timedelta(seconds=ts + 19800)).strftime("%d-%b %H:%M:%S")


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

# B -------------------------------------------------------------------------------------------------------------------
w("B. draft/work/lib.py and every draft/raw/ file: SHA-256 (first 8) at each save where it changed")
track = ["draft/work/lib.py"] + sorted(p for p in ever if p.startswith("draft/raw/"))
for p in track:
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
c13 = blob("35a9cc31", STEP + "draft/work/c13_table.py").decode("utf-8")
w("  c13_table.py at 35a9cc31: holds \"KD ISSUE+UNKNOWN\": %s; a two-capitals-and-three-digits token: %s" % (
    "YES" if "KD ISSUE+UNKNOWN" in c13 else "NO", "YES" if re.search(r"\b[A-Z]{2}[0-9]{3}\b", c13) else "NO"))
w("  raw/C13_table.txt at 35a9cc31: %s; final: %s" % (
    sha(blob("35a9cc31", STEP + "draft/raw/C13_table.txt"))[:8], sha(blob(DC, STEP + "draft/raw/C13_table.txt"))[:8]))
p24 = blob("35a9cc31", STEP + "PROGRESS_LOG.md").decode("utf-8").split("\n")
w("  PROGRESS_LOG.md at 35a9cc31: %d lines; line 24: %s" % (len(p24) - 1, short(p24[23], 200)))
pos = [h[:8] for h, ct, lab in commits]
i0, i1 = pos.index("fda9202b"), pos.index("35a9cc31")
w("  saves between fda9202b (%s) and 35a9cc31 (%s), in branch order: %s" % (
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
RES = STEP + "draft/A11_STEP9_RESULTS_2026-12-19.txt"
WORDS = r"\b(PASS|DISCREPANCY|POINT|AGREED|OPEN|DONE|IN PROGRESS|ISSUE|MATCH|UNKNOWN|CONFIRMED|EXTENDED|NARROWED|CORRECTED)\b"
seq = [c for c in commits if c[0][:8] in ("2397883d", "5ef93dc9", "2cd87980", "f22e38ec", "5e0d9262")]
for (a, at, al), (b, bt, bl) in zip(seq, seq[1:]):
    d = dgit("diff", "-U0", a, b, "--", RES).decode("utf-8").split("\n")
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
    nm = sum(len(x["minus"]) for x in hunks)
    npl = sum(len(x["plus"]) for x in hunks)
    w("  %s (%s) -> %s (%s): %d hunks, %d lines removed, %d added" % (a[:8], ist(at), b[:8], ist(bt), len(hunks), nm,
                                                                   npl))
    for x in hunks:
        old = " ".join(x["minus"])
        new = " ".join(x["plus"])
        no = sorted(re.findall(r"\b\d[\d,]*\b", old))
        nn = sorted(re.findall(r"\b\d[\d,]*\b", new))
        wo = sorted(re.findall(WORDS, old))
        wn = sorted(re.findall(WORDS, new))
        w("    old line %d (%d lines) -> new line %d (%d lines); numbers %s; result and status words %s" % (
            x["old"], len(x["minus"]), x["new"], len(x["plus"]),
            "the same" if no == nn else "DIFFER: removed %s; added %s" % (
                sorted((collections.Counter(no) - collections.Counter(nn)).elements()),
                sorted((collections.Counter(nn) - collections.Counter(no)).elements())),
            "the same" if wo == wn else "DIFFER: removed %s; added %s" % (
                sorted((collections.Counter(wo) - collections.Counter(wn)).elements()),
                sorted((collections.Counter(wn) - collections.Counter(wo)).elements()))))
        if x["minus"]:
            w("      old: %s" % short(old, 230))
        if x["plus"]:
            w("      new: %s" % short(new, 230))
w("")

# H -------------------------------------------------------------------------------------------------------------------
w("H. Where START_LOG.md and PROGRESS_LOG.md lines 1 to 55 record each hand-back item (search words)")
sl = open(os.path.join(lib.DRAFT, "START_LOG.md"), encoding="utf-8").read().split("\n")
pl = open(os.path.join(lib.F, "PROGRESS_LOG.md"), encoding="utf-8").read().split("\n")[:55]
items = [("1 skeleton backup 403", r"403|BACKUP FAILED"), ("2 time typos 10:04", r"10:04"),
         ("3 lib.py helpers", r"lib\.py"), ("4 .tmp_audit_check", r"tmp_audit_check"),
         ("5 C10 windows_path", r"windows_path"), ("6 sed -i.bak", r"sed -i"),
         ("7 C13 client_id", r"client_id"), ("8 rev-list / cat-file / ls-tree / git grep", r"rev-list|cat-file|ls-tree|git grep"),
         ("9 /tmp", r"/tmp"), ("10 S9-P01 provenance quotation", r"S9-P01.{0,80}provenance|provenance.{0,80}S9-P01|plan's"),
         ("11 c13_table reads raw; c15 reuses C03", r"c13_table.{0,60}(C02|C03|C04|raw)|reuses|C03's rule")]
for name, rx in items:
    a = [i for i, t in enumerate(sl, 1) if re.search(rx, t)]
    b = [i for i, t in enumerate(pl, 1) if re.search(rx, t)]
    w("  item %s: START_LOG.md lines %s; PROGRESS_LOG.md lines %s" % (
        name, ", ".join(map(str, a)) or "none", ", ".join(map(str, b)) or "none"))

lib.write_raw("V84_deviations.txt", OUT)
print("V84: %d lines" % len(OUT))
