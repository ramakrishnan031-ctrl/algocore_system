"""C07: inherited items and earlier topics.

Reads (git): the five registers at 7b83e37 (the commit before A11 opened), at each A11 commit (1c164c9 to 35a0516)
and at 35a0516; `git diff --name-status 7b83e37 35a0516`; the AUDIT at 35a0516 (sections 2.4, 2.5, 4.1, 4.2, 4.3).
Writes raw/C07_inherited.txt.

Reading rules:
- Register parts: each line of a register belongs to the last level-2 heading ("## ") at or before it; lines before
  the first such heading are the preamble. The A11 parts are the sections "## A11 — ..." (Audit Findings, Open
  Issues and Topic Completion Registers) and "## D-52" to "## D-56" (Decision Register). The revision-history line
  is the preamble line starting "**Revision history:**". Every other changed line is listed in full context.
- Changes are found with difflib (line by line) between each commit and its parent, and between 7b83e37 and
  35a0516; an inserted or replaced line is placed by its line in the newer file, a deleted line by its line in the
  older file.
- Revision-history line: the newer text must begin with the older text (only appended).
- Inherited items (2.4): the earlier topic and record ID are taken from the manifest cell ("<topic> <ID>" after the
  "also: ... /" part; for an M2 line, the topic is the second field and the ID starts the fifth); the ID is looked
  up as the first cell of a table row inside that topic's "## A0n" section of the Audit Findings Register, at
  7b83e37 and at 35a0516, and the two row texts are compared. A manifest cell that says "not in AFR" is expected
  not to be found there.
- Open Issues Register entries (4.2): the entry ID follows the key ("C-01 A03-03"); the entry is the block from its
  "### <ID> — " heading to the line before the next heading of level 1 to 3, compared at 7b83e37 and at 35a0516;
  where 4.2 cites "OIR L<n>", that line must be the entry's heading.
"""
import difflib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

out = lib.Out("C07_inherited.txt")
BASE = "7b83e37"
REGS = [("AFR", lib.AFR), ("OIR", lib.OIR), ("TCR", lib.TCR), ("DR", lib.DR), ("SI", lib.SI)]


def lines_at(path, commit):
    if not lib.exists(path, commit):
        return None
    return lib.show_lines(path, commit)


def labels(lines):
    lab = []
    cur = "(preamble)"
    for ln in lines:
        if ln.startswith("## "):
            cur = ln[:60]
        lab.append(cur)
    return lab


def cls(label, text):
    if label == "(preamble)" and text.startswith("**Revision history:**"):
        return "revision-history line"
    if label.startswith("## A11 ") or re.match(r"## D-5[2-6] ", label):
        return "A11 part"
    return "OTHER"


def changes(old, new):
    """[(class, side, line, label, text)] for every changed line."""
    res = []
    lo, ln_ = labels(old), labels(new)
    sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        for i in range(i1, i2):
            res.append((cls(lo[i], old[i]), "-", i + 1, lo[i], old[i]))
        for j in range(j1, j2):
            res.append((cls(ln_[j], new[j]), "+", j + 1, ln_[j], new[j]))
    return res


out.w("# C07 inherited items and earlier topics (registers at %s and 35a0516; AUDIT at 35a0516)" % BASE)

# ---------------------------------------------------------------- A. every file changed between the two commits
out.w("")
out.w("## A. Files changed between %s and %s (git diff --name-status)" % (BASE, lib.COMMIT))
ns = lib.git("diff", "--name-status", BASE, lib.COMMIT).decode().strip().split("\n")
cnt = {"A11 topic folder": 0, "registers": 0, "other": 0}
for x in ns:
    st, path = x.split("\t", 1)
    if path.startswith(lib.A11DIR):
        k = "A11 topic folder"
    elif path.startswith(lib.REGDIR):
        k = "registers"
    else:
        k = "other"
    cnt[k] += 1
    out.w(st, path, "|", k)
out.w("counts:", cnt)

# ---------------------------------------------------------------- B. per commit, per register
commits = lib.git("rev-list", "--reverse", "%s..%s" % (BASE, lib.COMMIT)).decode().split()
out.w("")
out.w("## B. Register changes per A11 commit (%d commits), classified" % len(commits))
other_all = []
rh_problems = []
for c in commits:
    short = c[:7]
    parent = lib.git("rev-parse", c + "^").decode().strip()
    subj = lib.git("log", "-1", "--format=%s", c).decode().strip()
    out.w("commit", short, "|", subj)
    for name, path in REGS:
        old = lines_at(path, parent)
        new = lines_at(path, c)
        if old is None or new is None:
            out.w("   ", name, "file missing at one side:", old is None, new is None)
            continue
        ch = changes(old, new)
        if not ch:
            continue
        k = {}
        for x in ch:
            k[x[0]] = k.get(x[0], 0) + 1
        out.w("   ", name, "changed lines (- old, + new) by class:", k)
        # revision-history line: only appended
        o_rh = [x for x in ch if x[0] == "revision-history line" and x[1] == "-"]
        n_rh = [x for x in ch if x[0] == "revision-history line" and x[1] == "+"]
        if o_rh or n_rh:
            ok = len(o_rh) == 1 and len(n_rh) == 1 and n_rh[0][4].startswith(o_rh[0][4])
            out.w("       revision-history line (old line %s, new line %s): newer text begins with the older text:"
                  % (o_rh[0][2] if o_rh else "-", n_rh[0][2] if n_rh else "-"), ok,
                  "| appended characters:", (len(n_rh[0][4]) - len(o_rh[0][4])) if ok else "n/a")
            if not ok:
                rh_problems.append((short, name))
        for x in ch:
            if x[0] == "OTHER":
                other_all.append((short, name) + x[1:])
                out.w("       OTHER", x[1], "line", x[2], "| section:", x[3], "|", x[4][:150])

# ---------------------------------------------------------------- C. overall, 7b83e37 -> 35a0516
out.w("")
out.w("## C. Register changes %s -> %s, classified" % (BASE, lib.COMMIT))
other_total = []
for name, path in REGS:
    old = lines_at(path, BASE)
    new = lines_at(path, lib.COMMIT)
    ch = changes(old, new)
    k = {}
    for x in ch:
        k[x[0]] = k.get(x[0], 0) + 1
    nl = lambda x: len(x) - 1 if x and x[-1] == "" else len(x)  # noqa: E731 (lines as wc -l counts them)
    out.w(name, "| lines (as wc -l counts them)", nl(old), "->", nl(new), "| changed lines by class:", k or "none")
    for x in ch:
        if x[0] == "OTHER":
            other_total.append((name,) + x[1:])
            out.w("    OTHER", x[1], "line", x[2], "| section:", x[3], "|", x[4][:150])
    a11 = [x for x in ch if x[0] == "A11 part"]
    if a11:
        secs = []
        for x in a11:
            if x[3] not in secs:
                secs.append(x[3])
        out.w("    A11 sections touched:", secs)
out.w("")
out.w("OTHER changed lines, per commit (B):", len(other_all))
out.w("OTHER changed lines, overall (C):", len(other_total))
out.w("revision-history lines not simply appended:", rh_problems or "none")

# ---------------------------------------------------------------- D. the 169 inherited items in the AFR
A = lib.show_lines(lib.AUDIT)
s24, e24 = lib.section_range(A, "### 2.4 ")
rows = lib.table_rows(A, s24, e24)
afr_old = lines_at(lib.AFR, BASE)
afr_new = lines_at(lib.AFR, lib.COMMIT)


def topic_rows(lines):
    """{(topic, first cell): (line, text)} for table rows inside each '## A0n' / '## A10' section."""
    res = {}
    topic = None
    for i, ln in enumerate(lines):
        m = re.match(r"^## (A\d\d) ", ln)
        if m:
            topic = m.group(1)
            continue
        if ln.startswith("## "):
            topic = None
            continue
        if topic:
            c = lib.split_row(ln)
            if c and c[0] and not set(c[0]) <= set("-: "):
                res.setdefault((topic, c[0]), (i + 1, ln))
    return res


tro = topic_rows(afr_old)
trn = topic_rows(afr_new)
MATCH_NOTE = "MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)"
s41, e41_ = lib.section_range(A, "### 4.1 ")
e41 = {}
for i in range(s41, e41_):
    m41 = re.match(r"^- (B-\d{3}) \(", A[i])
    if m41:
        # a key named by two or three parts has one entry per part: all are kept
        e41[m41.group(1)] = e41.get(m41.group(1), "") + "\n" + A[i]
n41 = sum(v.count("\n") for v in e41.values())
out.w("")
out.w("AUDIT 4.1 (lines %d-%d): entries %d, for %d distinct keys" % (s41 + 1, e41_, n41, len(e41)))
out.w("")
out.w("## D. AUDIT 2.4 (lines %d-%d): %d data rows; each earlier record looked up in the Audit Findings Register"
      % (s24 + 1, e24, len(rows)))
out.w("key | manifest form | topic ID | AFR line at 35a0516 (at %s) | row text equal at both commits | stated"
      " register place" % BASE)
stat = {}
probs = []
for ln, c in rows:
    key, man = c[0], c[2]
    parts = [x.strip() for x in man.split(" / ")]
    form = parts[0]
    topic = rid = None
    if form == "M2" and len(parts) >= 5:
        topic = parts[1]
        m = re.match(r"([A-Z]+-?\d+[a-z]?)", parts[4])
        rid = m.group(1) if m else None
    else:
        tail = " / ".join(parts[4:]) if len(parts) > 4 else man
        m = re.match(r"(A\d\d) ([A-Z]+-?\d+[a-z]?)", tail)
        if m:
            topic, rid = m.group(1), m.group(2)
    stated = "-"
    m2 = re.search(r"\[(record L\d+; AFR L(\d+)|table L\d+; not in AFR)\]", man)
    if m2:
        stated = m2.group(1)
    if not topic or not rid:
        stat["ID not parsed"] = stat.get("ID not parsed", 0) + 1
        probs.append((key, ln, "topic or ID not parsed from the manifest cell"))
        out.w(key, "|", form, "| ? |", man[:80])
        continue
    fo = tro.get((topic, rid))
    fn = trn.get((topic, rid))
    if fn is None and fo is None:
        if "not in AFR" in stated:
            k = "not in the AFR: the manifest cell says '[table L..; not in AFR]' (MATCH record of the earlier AUDIT)"
        elif MATCH_NOTE in e41.get(key, ""):
            k = "not in the AFR: 4.1 gives the classification '%s'" % MATCH_NOTE
        else:
            k = "NOT FOUND in the AFR"
            probs.append((key, ln, "%s %s not found in the AFR topic section" % (topic, rid)))
        stat[k] = stat.get(k, 0) + 1
        out.w(key, "|", form, "|", topic, rid, "| - | - |", stated)
        continue
    same = fo is not None and fn is not None and fo[1] == fn[1] and fo[0] == fn[0]
    k = "in the AFR, row unchanged" if same else "in the AFR, row CHANGED or missing at one commit"
    if not same:
        probs.append((key, ln, "%s %s row differs between the commits" % (topic, rid)))
    if m2 and m2.group(2) and fn and int(m2.group(2)) != fn[0]:
        probs.append((key, ln, "stated AFR L%s, row found at line %d" % (m2.group(2), fn[0])))
        k += "; stated line differs"
    if "not in AFR" in stated:
        probs.append((key, ln, "manifest says not in AFR, but %s %s is in the AFR" % (topic, rid)))
    stat[k] = stat.get(k, 0) + 1
    out.w(key, "|", form, "|", topic, rid, "|", fn[0] if fn else "-", "(%s)" % (fo[0] if fo else "-"), "|", same,
          "|", stated)
out.w("summary:", stat)
forms = {}
for ln, c in rows:
    f = c[2].split(" / ")[0].strip()
    forms[f] = forms.get(f, 0) + 1
out.w("manifest forms:", forms)
out.w("problems:", probs or "none")

# ---------------------------------------------------------------- E. the 29 OIR entries
s42, e42 = lib.section_range(A, "### 4.2 ")
oir_old = lines_at(lib.OIR, BASE)
oir_new = lines_at(lib.OIR, lib.COMMIT)


def entry_block(lines, eid):
    for i, ln in enumerate(lines):
        if ln.startswith("### %s — " % eid):
            j = i + 1
            while j < len(lines) and not re.match(r"^#{1,3} ", lines[j]):
                j += 1
            return i + 1, lines[i:j]
    return None, None


out.w("")
out.w("## E. AUDIT 4.2 (lines %d-%d): the Open Issues Register entries of earlier topics" % (s42 + 1, e42))
out.w("key | entry | cited OIR line | heading line at 35a0516 (at %s) | entry block equal at both commits | lines"
      % BASE)
n = 0
eprobs = []
for i in range(s42, e42):
    m = re.match(r"^- (C-\w+) \(AU\d, [\d.]+\): (C-\w+) (A\d\d-\d\d)\b(.*)$", A[i])
    if not m:
        continue
    n += 1
    key, eid, rest = m.group(1), m.group(3), m.group(4)
    cm = re.search(r"OIR L(\d+)", rest)
    cited = int(cm.group(1)) if cm else None
    lo_, bo = entry_block(oir_old, eid)
    ln_, bn = entry_block(oir_new, eid)
    eq = bo is not None and bn is not None and bo == bn
    if not eq:
        eprobs.append((key, eid, "block differs or missing"))
    if cited is not None and cited != ln_:
        eprobs.append((key, eid, "cited L%d, heading at %s" % (cited, ln_)))
    out.w(key, "|", eid, "|", cited if cited else "-", "|", ln_, "(%s)" % lo_, "|", eq, "|",
          len(bn) if bn else "-")
out.w("entries listed in 4.2:", n)
out.w("problems:", eprobs or "none")

# ---------------------------------------------------------------- F. 4.3 statement
s43, e43 = lib.section_range(A, "### 4.3 ")
out.w("")
out.w("## F. AUDIT 4.3 (lines %d-%d), first sentence:" % (s43 + 1, e43), A[s43 + 2][:300])
out.close()
print("files", len(ns), cnt, "other(B)", len(other_all), "other(C)", len(other_total), "items", len(rows), stat,
      "entries", n, "eprobs", len(eprobs))
