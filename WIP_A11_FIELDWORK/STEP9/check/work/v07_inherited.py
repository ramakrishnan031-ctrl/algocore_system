#!/usr/bin/env python3
"""C07 (step9-checker): inherited items and earlier topics.

A. The five project registers compared between 7b83e37 (before A11) and 35a0516: every changed line is tagged as
   the revision-history line (line 5), a line inside an A11 part, or other; other lines are listed with the commit
   that made them. Each commit in between is classified the same way (a change made and later undone shows there).
   All files changed in the repository between the two commits are listed by area.
B. The 29 Open Issues Register entries of AUDIT 2.5 / 4.2: each entry found at both commits and compared; the line
   the manifest gives; the quoted heading, Owner and Status fragments of 4.2 found in the entry.
C. The 169 inherited items of AUDIT 2.4 / 4.1: topic and ID from the manifest line; the Audit Findings Register row
   in that topic's findings table and the Open Issues Register entries naming the ID, at both commits, compared;
   the AFR line given by M1 items; 4.1's quoted Classification, Status and Treatment fragments found in the row.
D. Where A11 says it records its own side only (AUDIT section 4, D-52), and what the A11 parts hold.
Writes raw/V07_inherited.txt. Register texts of statuses and treatments are not printed (hashes and equality only).
"""
import collections
import difflib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

OLD = "7b83e37"
NEW = lib.COMMIT
REGS = [("AFR", lib.AFR), ("OIR", lib.OIR), ("TCR", lib.TCR), ("DR", lib.DR), ("SI", lib.SI)]
out = []


def w(s=""):
    out.append(s)


def cut(s, n=140):
    s = lib.norm(s)
    return s if len(s) <= n else s[:n] + " [...]"


def full(c):
    return lib.git("rev-parse", c).decode().strip()


# ------------------------------------------------------------------ A. register differences
def a11_ranges(name, ls):
    """Line ranges (1-based, inclusive) of the A11 parts: the '## A11 — ' section (AFR, OIR, TCR) or the DR entries
    whose title begins 'A11 '; each range extended back over the blank lines just before its heading."""
    rs = []
    s = None
    for i, l in enumerate(ls, 1):
        if l.startswith("## "):
            if s is not None:
                rs.append((s, i - 1))
                s = None
            if name in ("AFR", "OIR", "TCR") and l.startswith("## A11 — "):
                s = i
            m = re.match(r"^## (D-\d+) — (.*)$", l)
            if name == "DR" and m and m.group(2).startswith("A11 "):
                s = i
    if s is not None:
        rs.append((s, len(ls)))
    ext = []
    for s, e in rs:
        floor = ext[-1][1] + 1 if ext else 1
        while s > floor and ls[s - 2].strip() == "":
            s -= 1
        ext.append((s, e))
    return ext


def tag(ls, n, rs):
    if n == 5 and ls[n - 1].startswith("**Revision history:**"):
        return "revision-history"
    for s, e in rs:
        if s <= n <= e:
            return "A11 part"
    return "other"


def changes(name, a, b):
    ra, rb = a11_ranges(name, a), a11_ranges(name, b)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    res = []
    ops = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        ops.append((op, i1 + 1, i2, j1 + 1, j2))
        for n in range(i1 + 1, i2 + 1):
            res.append(("-", n, tag(a, n, ra), a[n - 1]))
        for n in range(j1 + 1, j2 + 1):
            res.append(("+", n, tag(b, n, rb), b[n - 1]))
    return res, ops


_commits = {}


def commits(path):
    if path not in _commits:
        _commits[path] = lib.git("rev-list", "--reverse", "%s..%s" % (OLD, NEW), "--", path).decode().split()
    return _commits[path]


def first_commit(path, text, side):
    for c in commits(path):
        cur = lib.lines(path, c)
        par = lib.lines(path, c + "^")
        if side == "+" and text in cur and text not in par:
            return c
        if side == "-" and text not in cur and text in par:
            return c
    return None


w("V07 inherited items and earlier topics (step9-checker, own script work/v07_inherited.py)")
w("commits: OLD %s = %s ; NEW %s = %s" % (OLD, full(OLD), NEW, full(NEW)))
w("")
w("A. REGISTERS, OLD -> NEW")
other_total = []
for name, path in REGS:
    a, b = lib.lines(path, OLD), lib.lines(path, NEW)
    ch, ops = changes(name, a, b)
    cnt = collections.Counter((s, k) for s, _, k, _ in ch)
    w("A.%s %s: lines %d -> %d; sha %s -> %s; commits touching it in OLD..NEW: %d" % (
        name, path.split("/")[-1], len(a), len(b), lib.sha8(lib.show_bytes(path, OLD)),
        lib.sha8(lib.show_bytes(path, NEW)), len(commits(path))))
    w("  A11 ranges at NEW: %s" % (", ".join("%d-%d" % r for r in a11_ranges(name, b)) or "none"))
    for op, i1, i2, j1, j2 in ops:
        w("  opcode %s old %d-%d new %d-%d" % (op, i1, i2, j1, j2))
    for key in sorted(cnt):
        w("  changed lines %s %s: %d" % (key[0], key[1], cnt[key]))
    for s, n, k, t in ch:
        if k == "revision-history" and s == "+":
            old5 = a[4]
            w("  revision-history line 5: OLD length %d, NEW length %d, OLD line is the start of NEW line: %s" % (
                len(old5), len(t), "yes" if t.startswith(old5) else "no"))
        if k == "other":
            c = first_commit(path, t, s)
            other_total.append((name, s, n, c, t))
            w("  OTHER %s line %d (commit %s): %s" % (s, n, c[:8] if c else "not found", cut(t, 200)))
w("A. other changed lines in total: %d" % len(other_total))
w("")
w("A2. EACH COMMIT IN OLD..NEW, ITS OWN CHANGES TO EACH REGISTER (parent -> commit)")
transient = []
for name, path in REGS:
    for c in commits(path):
        a, b = lib.lines(path, c + "^"), lib.lines(path, c)
        ch, _ops = changes(name, a, b)
        cnt = collections.Counter((s, k) for s, _, k, _ in ch)
        rh = [t for s, n, k, t in ch if k == "revision-history" and s == "+"]
        pref = "-"
        if rh:
            pref = "yes" if rh[0].startswith(a[4]) else "no"
        w("A2.%s %s: %s ; revision-history line extended only: %s" % (
            name, c[:8], " ".join("%s%s=%d" % (s, k.replace(" ", "_"), cnt[(s, k)]) for s, k in sorted(cnt)), pref))
        for s, n, k, t in ch:
            if k == "other":
                transient.append((name, c, s, n, t))
                w("  OTHER %s line %d: %s" % (s, n, cut(t, 200)))
w("A2. other changed lines over all commits: %d" % len(transient))
w("")
w("A3. ALL FILES CHANGED IN THE REPOSITORY, OLD -> NEW (git diff --name-status)")
ns = lib.git("diff", "--name-status", OLD, NEW).decode().split("\n")
area = collections.Counter()
for l in sorted(x for x in ns if x.strip()):
    st, p = l.split("\t", 1)
    if p.startswith(lib.TOPIC):
        ar = "A11 topic folder"
    elif p.startswith(lib.REG):
        ar = "project registers"
    else:
        ar = "OTHER"
    area[ar] += 1
    w("  %s %s [%s]" % (st, p if ar != "A11 topic folder" else p[len(lib.TOPIC):], ar))
w("A3. files by area: %s" % ", ".join("%s %d" % (k, area[k]) for k in sorted(area)))
w("")

# ------------------------------------------------------------------ AUDIT structure
A = lib.lines(lib.AUDIT)


def sub_range(prefix):
    s = None
    for i, l in enumerate(A, 1):
        if s is None and l.startswith(prefix):
            s = i
        elif s is not None and (l.startswith("### ") or l.startswith("## ")):
            return s, i - 1
    return s, len(A)


def oir_entry(ls, oid):
    for i, l in enumerate(ls, 1):
        if l.startswith("### %s — " % oid):
            j = i
            while j < len(ls) and not (ls[j].startswith("### ") or ls[j].startswith("## ")):
                j += 1
            return i, ls[i - 1:j]
    return None, None


def entry_fields(block):
    f = {}
    for l in block or []:
        if l.startswith("| ") and not l.startswith("|---"):
            c = lib.split_row(l)
            if len(c) >= 2 and c[0] != "Field":
                f[c[0]] = c[1]
    return f


def frags_found(quote, text):
    fr = [x.strip() for x in quote.split("…") if x.strip()]
    t = lib.norm(text)
    pos = 0
    for x in fr:
        k = t.find(lib.norm(x), pos)
        if k < 0:
            return False, len(fr)
        pos = k + len(lib.norm(x))
    return True, len(fr)


OIR_OLD, OIR_NEW = lib.lines(lib.OIR, OLD), lib.lines(lib.OIR, NEW)
AFR_OLD, AFR_NEW = lib.lines(lib.AFR, OLD), lib.lines(lib.AFR, NEW)

# ------------------------------------------------------------------ B. the 29 OIR entries
s25, e25 = sub_range("### 2.5 ")
s42, e42 = sub_range("### 4.2 ")
w("B. THE OPEN ISSUES REGISTER ENTRIES (AUDIT 2.5 lines %d-%d; 4.2 lines %d-%d)" % (s25, e25, s42, e42))
rows25 = []
for i in range(s25, e25 + 1):
    l = A[i - 1]
    if re.match(r"^\| C-(\d{2}|b\d) \|", l):
        rows25.append((i, lib.split_row(l)))
b42 = {}
for i in range(s42, e42 + 1):
    m = re.match(r"^- (C-(?:\d{2}|b\d)) \(([^)]*)\): (.*)$", A[i - 1])
    if m:
        b42.setdefault(m.group(1), []).append((i, m.group(2), m.group(3)))
treat = collections.Counter()
bres = collections.Counter()
for ln, c in rows25:
    key, man, disp = c[0], c[2], c[3]
    oid = re.match(r"(A\d{2}-\d{2})", man).group(1)
    m = re.search(r"\(OIR L(\d+)\)", man)
    oirl = int(m.group(1)) if m else None
    tr = "reference only" if "reference only" in man or "false match" in man else (
        "stays as recorded" if "stays as recorded" in disp else "?")
    treat[tr] += 1
    lo, bo = oir_entry(OIR_OLD, oid)
    ln_, bn = oir_entry(OIR_NEW, oid)
    same = bo is not None and bo == bn
    fo = entry_fields(bn)
    topic_ok = fo.get("Topic") == oid[:3] and fo.get("Issue ID") == oid
    lref = "-" if oirl is None else ("yes" if oirl == lo == ln_ else "no (%s/%s/%s)" % (oirl, lo, ln_))
    bres["found at both" if bo is not None and bn is not None else "NOT FOUND"] += 1
    bres["entry identical OLD/NEW" if same else "entry DIFFERENT"] += 1
    bres["Topic and Issue ID fields as the ID" if topic_ok else "Topic/Issue ID NOT as the ID"] += 1
    if oirl is not None:
        bres["manifest OIR line = heading line at both" if lref == "yes" else "manifest OIR line DIFFERENT"] += 1
    q = ""
    for bl, bpart, btxt in b42.get(key, []):
        cells = btxt.split(" ‖ ")
        hq = re.search(r'OIR L(\d+) "(.*?)"\. Owner field', cells[1] if len(cells) > 1 else "")
        mq = re.search(r'Owner field: "(.*?)"(?: \([^)]*\))?\.? Status: "(.*)"$', cells[1] if len(cells) > 1 else "")
        parts = []
        if hq:
            hl, ht = int(hq.group(1)), hq.group(2)
            okh, _n = frags_found(ht, bn[0][4:] if bn else "")
            parts.append("4.2 heading quote L%d %s, text %s" % (hl, "= heading line" if hl == ln_ else "!= heading line",
                                                                 "found" if okh else "NOT FOUND"))
            bres["4.2 heading quote found" if okh and hl == ln_ else "4.2 heading quote NOT as entry"] += 1
        if mq:
            oko, no = frags_found(mq.group(1), fo.get("Owner", ""))
            oks, nst = frags_found(mq.group(2), fo.get("Status", ""))
            parts.append("Owner fragments %d %s; Status fragments %d %s" % (
                no, "found" if oko else "NOT FOUND", nst, "found" if oks else "NOT FOUND"))
            bres["4.2 Owner quote found" if oko else "4.2 Owner quote NOT FOUND"] += 1
            bres["4.2 Status quote found" if oks else "4.2 Status quote NOT FOUND"] += 1
        if not hq and not mq:
            parts.append("4.2 bullet without quoted fields: %s" % cut(cells[1] if len(cells) > 1 else btxt, 90))
        q += " | 4.2 line %d: %s" % (bl, "; ".join(parts))
    if key not in b42:
        q = " | NO 4.2 BULLET"
        bres["no 4.2 bullet"] += 1
    w("  %s (2.5 line %d) %s [%s]: OIR heading OLD L%s NEW L%s; manifest line %s; identical %s; fields Topic %s "
      "Issue ID %s; Owner sha %s Status sha %s%s" % (
          key, ln, oid, tr, lo, ln_, lref, "yes" if same else "NO", fo.get("Topic"), fo.get("Issue ID"),
          lib.sha8(fo.get("Owner", "").encode()), lib.sha8(fo.get("Status", "").encode()), q))
w("B. rows: %d ; by treatment: %s" % (len(rows25), ", ".join("%s %d" % (k, treat[k]) for k in sorted(treat))))
w("B. 4.2 bullets: %d (keys %d)" % (sum(len(v) for v in b42.values()), len(b42)))
for k in sorted(bres):
    w("B. %s: %d" % (k, bres[k]))
w("")

# ------------------------------------------------------------------ C. the 169 inherited items
s24, e24 = sub_range("### 2.4 ")
s41, e41 = sub_range("### 4.1 ")
# 4.1 runs over '#### Part' sub-headings: extend to the 4.2 heading
e41 = s42 - 1
w("C. THE INHERITED ITEMS (AUDIT 2.4 lines %d-%d; 4.1 lines %d-%d)" % (s24, e24, s41, e41))


def afr_tables(ls):
    """topic -> {'header': cells, 'rows': {first cell: [(line, cells, text)]}} of each '### Ann findings' table."""
    t = {}
    cur = None
    for i, l in enumerate(ls, 1):
        m = re.match(r"^### (A\d{2}) findings", l)
        if m:
            cur = m.group(1)
            t[cur] = {"header": None, "rows": collections.defaultdict(list)}
            continue
        if l.startswith("#"):
            cur = None
            continue
        if cur and l.startswith("| ") and not l.startswith("|---"):
            c = lib.split_row(l)
            if c[0] == "Finding ID":
                t[cur]["header"] = c
            else:
                t[cur]["rows"][c[0]].append((i, c, l))
    return t


def oir_topic_entries(ls):
    """topic -> [(heading line, entry id, heading text, block)]."""
    t = collections.defaultdict(list)
    for i, l in enumerate(ls, 1):
        m = re.match(r"^### ((A\d{2})-\d{2}) — (.*)$", l)
        if m:
            j = i
            while j < len(ls) and not (ls[j].startswith("### ") or ls[j].startswith("## ")):
                j += 1
            t[m.group(2)].append((i, m.group(1), m.group(3), ls[i - 1:j]))
    return t


AT_OLD, AT_NEW = afr_tables(AFR_OLD), afr_tables(AFR_NEW)
OT_OLD, OT_NEW = oir_topic_entries(OIR_OLD), oir_topic_entries(OIR_NEW)


def col(header, name):
    if not header:
        return None
    for k, h in enumerate(header):
        if h == name or h.startswith(name):
            return k
    return None


def tokre(rid):
    return re.compile(r"(?<![A-Za-z0-9-])" + re.escape(rid) + r"(?![A-Za-z0-9])")


items = []
for i in range(s24, e24 + 1):
    l = A[i - 1]
    if re.match(r"^\| B-\d{3} \|", l):
        c = lib.split_row(l)
        p = c[2].split(" / ")
        form = p[0]
        if form in ("L1", "L2"):
            lid, part, also, rest = p[1], p[2], p[3], " / ".join(p[4:])
            topic, rid = rest.split()[0], rest.split()[1]
        elif form == "M1":
            lid, part, also, rest = p[1], p[2], p[3], " / ".join(p[4:])
            topic, rid = rest.split()[0], rest.split()[1]
        else:
            lid, part, also, rest = p[1], p[2], p[3], " / ".join(p[4:])
            topic, rid = p[1], rest.split()[0]
        rid = rid.rstrip(",;:")
        afrl = re.search(r"AFR L(\d+)", rest)
        items.append({"key": c[0], "line": i, "form": form, "lid": lid, "part": part, "also": also, "topic": topic,
                      "rid": rid, "afrl": int(afrl.group(1)) if afrl else None, "notafr": "not in AFR" in rest,
                      "recs": c[4]})
b41 = collections.defaultdict(list)
for i in range(s41, e41 + 1):
    m = re.match(r"^- (B-\d{3}) \(([^)]*)\): (.*)$", A[i - 1])
    if m:
        b41[m.group(1)].append((i, m.group(2), m.group(3)))
forms = collections.Counter(x["form"] for x in items)
topics = collections.Counter(x["topic"] for x in items)
w("C. items: %d ; forms: %s ; topics: %s" % (len(items), ", ".join("%s %d" % (k, forms[k]) for k in sorted(forms)),
                                             ", ".join("%s %d" % (k, topics[k]) for k in sorted(topics))))
w("C. 4.1 bullets: %d ; keys %d ; keys of 2.4 without a 4.1 bullet: %s" % (
    sum(len(v) for v in b41.values()), len(b41),
    ", ".join(x["key"] for x in items if x["key"] not in b41) or "none"))
cres = collections.Counter()
for x in items:
    t, rid = x["topic"], x["rid"]
    ro = AT_OLD.get(t, {"rows": {}})["rows"].get(rid, [])
    rn = AT_NEW.get(t, {"rows": {}})["rows"].get(rid, [])
    how = "exact"
    if not rn:
        rx = tokre(rid)
        ro = [r for k, v in AT_OLD.get(t, {"rows": {}})["rows"].items() if rx.search(k) for r in v]
        rn = [r for k, v in AT_NEW.get(t, {"rows": {}})["rows"].items() if rx.search(k) for r in v]
        how = "token" if rn else "none"
    afr_same = [r[2] for r in ro] == [r[2] for r in rn]
    afr_lines = [r[0] for r in rn]
    rx = tokre(rid)
    eo = [(e[0], e[1], e[3]) for e in OT_OLD.get(t, []) if rx.search(e[2])]
    en = [(e[0], e[1], e[3]) for e in OT_NEW.get(t, []) if rx.search(e[2])]
    oir_same = eo == en
    cres["AFR row found (%s)" % how] += 1
    if rn:
        cres["AFR row identical OLD/NEW" if afr_same else "AFR row DIFFERENT"] += 1
    if en:
        cres["OIR entries naming the ID: found"] += 1
        cres["OIR entries identical OLD/NEW" if oir_same else "OIR entries DIFFERENT"] += 1
    named = "-"
    if not rn and not en:
        cres["neither AFR row nor OIR entry heading names the ID"] += 1
        cnt_named = 0
        for ls_, head in ((AFR_NEW, "## %s — " % t), (OIR_NEW, "## %s — " % t)):
            ss, ee = lib.section_bounds(ls_, head)
            if ss:
                cnt_named += sum(1 for l in ls_[ss - 1:ee] if rx.search(l))
        named = str(cnt_named)
        cres["of these, ID named on some line of the topic's AFR or OIR section" if cnt_named else
             "of these, ID named nowhere in the topic's AFR and OIR sections"] += 1
    aref = "-"
    if x["afrl"] is not None:
        aref = "yes" if x["afrl"] in afr_lines and x["afrl"] in [r[0] for r in ro] else "NO (%s vs %s)" % (
            x["afrl"], afr_lines)
        cres["M1 AFR line = row line at both" if aref == "yes" else "M1 AFR line DIFFERENT"] += 1
    if x["notafr"]:
        cres["M1 'not in AFR' and no AFR row" if not rn else "M1 'not in AFR' but AFR row found"] += 1
    if not rn and not x["notafr"]:
        bl_ = b41.get(x["key"], [])
        has = any("MATCH (an AUDIT MATCH record" in btxt for _bl, _bp, btxt in bl_)
        allm = bool(bl_) and all("MATCH" in btxt for _bl, _bp, btxt in bl_)
        cres["no AFR row, not M1-stated: a 4.1 bullet gives 'MATCH (an AUDIT MATCH record ...'" if has else
             "no AFR row, not M1-stated: NO 4.1 bullet with that MATCH wording"] += 1
        cres["no AFR row, not M1-stated: every 4.1 bullet names MATCH" if allm else
             "no AFR row, not M1-stated: a 4.1 bullet NOT naming MATCH"] += 1
        if len(bl_) > 1:
            cres["no AFR row, not M1-stated: items with two or more 4.1 bullets"] += 1
    # 4.1 quotes against the AFR row's cells
    qres = []
    if rn:
        hdr = AT_NEW[t]["header"]
        cells = rn[0][1]
        ci = {"Classification": col(hdr, "Classification"), "Status": col(hdr, "Status"),
              "Treatment": col(hdr, "Agreed treatment")}
        for bl, bpart, btxt in b41.get(x["key"], []):
            mq = re.search(r'Classification: "(.*?)"\. Status: "(.*?)"\. Treatment: "(.*?)"(?: ‖|$)', btxt)
            if not mq:
                mq = re.search(r'Classification: ([^"].*?)\. Status: ([^"].*?)\. Treatment: ([^"].*?)\.?(?: ‖|$)', btxt)
                if mq:
                    cres["4.1 bullets with the three fields unquoted"] += 1
            else:
                cres["4.1 bullets with the three fields quoted"] += 1
            if not mq:
                cres["4.1 bullets of items with an AFR row, without the three fields"] += 1
                continue
            for fname, qv in (("Classification", mq.group(1)), ("Status", mq.group(2)),
                              ("Treatment", mq.group(3))):
                k = ci[fname]
                ok = k is not None and k < len(cells) and frags_found(qv, cells[k])[0]
                cres["4.1 %s quote found in the AFR row" % fname if ok else
                     "4.1 %s quote NOT found in the AFR row" % fname] += 1
                if not ok:
                    qres.append("4.1 line %d %s quote not found" % (bl, fname))
    w("  %s (2.4 line %d) %s %s %s [%s; %s] %s%s: AFR %s lines %s identical %s; M1 AFR line %s; OIR entries %s "
      "identical %s; other lines naming it %s%s" % (
          x["key"], x["line"], x["form"], x["lid"], x["part"], x["topic"], x["also"], x["rid"],
          " (not in AFR stated)" if x["notafr"] else "", how, ",".join(str(v) for v in afr_lines) or "-",
          "yes" if afr_same else "NO", aref, ",".join("%s L%d" % (e[1], e[0]) for e in en) or "-",
          "yes" if oir_same else "NO", named, (" ; " + "; ".join(qres)) if qres else ""))
for k in sorted(cres):
    w("C. %s: %d" % (k, cres[k]))
w("")

# ------------------------------------------------------------------ D. A11 records its own side only
w("D. A11 RECORDS ITS OWN SIDE ONLY")
for i, l in enumerate(A, 1):
    if "No other topic's record or register entry is changed" in l:
        w("  AUDIT line %d (section 4 lead): %s" % (i, cut(l[l.find("No other topic"):], 140)))
    if l.startswith("Treatment as the manifest states it") or "A11 records its side only" in l:
        if 600 < i < 700:
            w("  AUDIT line %d (2.5 lead) holds 'A11 records its side only': %s" % (
                i, "yes" if "A11 records its side only" in l else "no"))
DRN = lib.lines(lib.DR, NEW)
d52 = None
for i, l in enumerate(DRN, 1):
    if l.startswith("## D-52 — "):
        d52 = i
        break
if d52:
    j = d52
    while j < len(DRN) and not DRN[j].startswith("## "):
        j += 1
    body = " ".join(DRN[d52 - 1:j])
    for tok in ("D1", "D2", "D3", "D4", "D5"):
        for m in re.finditer(r"\(?\b%s\b\)?[:.]? " % tok, body):
            w("  DR D-52 (line %d): %s at offset %d: %s" % (d52, tok, m.start(), cut(body[m.start():m.start() + 260],
                                                                                    240)))
            break
# A11 parts hold only A11's own records
rows, s_, e_ = lib.afr_a11_rows(AFR_NEW)
ids = collections.Counter(re.fullmatch(r"(FP|RQ|SB|XF|GT|SH|LC)-\d{2}", c[0]) is not None for _, c in rows)
w("  AFR A11 findings rows (lines %d-%d): %d; first cell an A11 record ID: %d; other: %d" % (
    s_, e_, len(rows), ids[True], ids[False]))
ents, summ, (so, eo_) = lib.oir_a11_entries(OIR_NEW)
heads = [l for l in OIR_NEW[so - 1:eo_] if l.startswith("### ")]
oth = [h for h in heads if not re.match(r"^### A11-\d{2} — ", h)]
w("  OIR A11 section (lines %d-%d): entry headings %d; headings not 'A11-nn': %d; summary rows %d" % (
    so, eo_, len(heads), len(oth), len(summ)))
for name, path in (("AFR", lib.AFR), ("OIR", lib.OIR)):
    ls = lib.lines(path, NEW)
    rs = a11_ranges(name, ls)
    lo = lib.lines(path, OLD)
    w("  %s: lines before the A11 part at NEW (1-%d) equal OLD lines 1-%d apart from line 5: %s" % (
        name, rs[0][0] - 1, rs[0][0] - 1,
        "yes" if [x for k, x in enumerate(ls[:rs[0][0] - 1]) if k != 4] ==
        [x for k, x in enumerate(lo[:rs[0][0] - 1]) if k != 4] and len(lo) == rs[0][0] - 1 else "no"))

lib.write_raw("V07_inherited.txt", out)
print("V07: registers other changed lines %d (all commits %d); OIR entries %d; items %d" % (
    len(other_total), len(transient), len(rows25), len(items)))
