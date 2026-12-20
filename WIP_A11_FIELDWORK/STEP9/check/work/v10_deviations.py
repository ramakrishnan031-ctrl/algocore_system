#!/usr/bin/env python3
"""C10 (step9-checker): process deviations, each group kept distinct.

A. Every mention of a deviation number C-1 to C-39 in the committed A11 files and in the registers' A11 parts and
   revision-history lines at 35a0516 (the AUDIT's 2.5 / 4.2 / 4.3 keys C-01 to C-25 and C-b1 to C-b4 set aside):
   where, singly or inside a range "C-n to C-m"; the defining record of each number.
B. The tokens C-40, C-41, C-42 and C-99 anywhere in the commit 35a0516 (git grep).
C. The times of the events reported after 35a0516 (19:51, 21:42, 22:06; 21:53, 22:10, 22:28, 22:40) anywhere in the
   commit (git grep), with context.
D. The three events noted but not numbered (prewrap_lines.py, show_changes.py, splice_c15.py): where noted.
E. The status each group's record gives: D-55 (3), A11-82, A11-84; Rama's words against the provenance copies
   (used only to confirm that the entries carry his answer or decision as he gave it).
F. The deviation table.
Writes raw/V10_deviations.txt.
"""
import bisect
import collections
import hashlib
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

out = []


def w(s=""):
    out.append(s)


def cut(s, n=160):
    s = lib.norm(s)
    return s if len(s) <= n else s[:n] + " [...]"


TOK = re.compile(r"(?<![A-Za-z0-9-])C-(\d{1,2})(?![0-9A-Za-z])")
RNG = re.compile(r"(?<![A-Za-z0-9-])C-(\d{1,2}) to C-(\d{1,2})(?![0-9])")

# ------------------------------------------------------------------ files and regions
tree = lib.git("ls-tree", "-r", "--name-only", lib.COMMIT, "--", lib.TOPIC).decode().split("\n")
a11_files = sorted(p for p in tree if p.strip())
w("V10 process deviations (step9-checker, own script work/v10_deviations.py)")
w("A11 topic folder files at %s: %d" % (lib.COMMIT, len(a11_files)))
w("")
A = lib.lines(lib.AUDIT)
_AH = [(i, m.group(1)) for i, l in enumerate(A, 1) for m in [re.match(r"^#{2,3} (\d+(?:\.\d+)*)[ .]", l)] if m]
_AH_LINES = [x[0] for x in _AH]


def audit_sub(n):
    k = bisect.bisect_right(_AH_LINES, n) - 1
    return _AH[k][1] if k >= 0 else "?"


_RH = {}


def reg_region(ls, n):
    if n == 5:
        return "revision-history line"
    key = id(ls)
    if key not in _RH:
        hs = []
        for i, l in enumerate(ls, 1):
            if re.match(r"^### A11-\d{2} — ", l):
                hs.append((i, l[4:10]))
            elif l.startswith("## "):
                hs.append((i, l[3:].split(" — ")[0]))
        _RH[key] = (hs, [x[0] for x in hs])
    hs, hl = _RH[key]
    k = bisect.bisect_right(hl, n) - 1
    return hs[k][1] if k >= 0 else "?"


occ = collections.defaultdict(list)     # n -> [(file, line, region, how)]
keys25 = 0
# AUDIT places where "C-nn" is AU7's key for an Open Issues Register entry (11.2.3, as 2.5's C-01 to C-25) or an AU7
# check item; listed in section A with their context, not counted as deviation numbers
AU7_KEYS = ("11.2", "11.4", "11.5", "11.6", "13.1")
scan = [(p, "A11") for p in a11_files] + [(lib.AFR, "REG"), (lib.OIR, "REG"), (lib.TCR, "REG"), (lib.DR, "REG"),
                                          (lib.SI, "REG")]
for path, kind in scan:
    ls = lib.lines(path)
    if kind == "REG":
        name = path.split("/")[-1].split("_2026")[0]
        a11 = []
        s = None
        for i, l in enumerate(ls, 1):
            if l.startswith("## "):
                if s is not None:
                    a11.append((s, i - 1))
                    s = None
                if l.startswith("## A11 — ") or re.match(r"^## D-5[2-9] — A11", l):
                    s = i
        if s is not None:
            a11.append((s, len(ls)))
        allowed = lambda n: n == 5 or any(a <= n <= b for a, b in a11)  # noqa: E731
    else:
        name = path[len(lib.TOPIC):]
        allowed = lambda n: True  # noqa: E731
    for i, l in enumerate(ls, 1):
        if "C-" not in l or not TOK.search(l):
            continue
        if not allowed(i):
            if kind == "REG":
                occ["outside"].append((name, i, reg_region(ls, i), "outside the A11 parts (not counted)"))
            continue
        region = audit_sub(i) if path == lib.AUDIT else (reg_region(ls, i) if kind == "REG" else "-")
        if path == lib.AUDIT and region in ("2.5", "4.2", "4.3"):
            keys25 += len(TOK.findall(l))
            continue
        if path == lib.AUDIT and region in AU7_KEYS:
            for m in TOK.finditer(l):
                occ["au7keys"].append((name, i, region, cut(l[max(0, m.start() - 40):m.end() + 30], 90)))
            continue
        if kind == "A11" and path != lib.AUDIT and re.search(r"section 11, C-1\)", l):
            occ["round2"].append((name, i, region, cut(l[max(0, l.find("C-1") - 50):l.find("C-1") + 10], 70)))
            continue
        spans = []
        for m in RNG.finditer(l):
            a_, b_ = int(m.group(1)), int(m.group(2))
            spans.append((m.start(), m.end()))
            if m.group(1).startswith("0"):
                occ["padded"].append((name, i, region, m.group(0)))
                continue
            for n in range(a_, b_ + 1):
                occ[n].append((name, i, region, "range C-%d to C-%d" % (a_, b_)))
        for m in TOK.finditer(l):
            if any(a <= m.start() < b for a, b in spans):
                continue
            g = m.group(1)
            if len(g) == 2 and g.startswith("0"):
                occ["padded"].append((name, i, region, "C-" + g))
                continue
            occ[int(g)].append((name, i, region, "single"))
w("A. AUDIT 2.5 / 4.2 / 4.3 key tokens set aside: %d" % keys25)
w("A. AUDIT 11.2, 11.4, 11.5, 11.6 and 13.1 tokens set aside (AU7's keys of the Open Issues Register entries, as "
  "2.5's, and AU7 check items), with context: %d" % len(occ["au7keys"]))
for f, l, r, h in occ["au7keys"]:
    w("    L%d (%s): %s" % (l, r, h))
w("A. evidence-file tokens 'section 11, C-1' (a Round 2 record's item) set aside: %d" % len(occ["round2"]))
for f, l, r, h in occ["round2"]:
    w("    %s L%d: %s" % (f.split("/")[-1], l, h))
w("A. zero-padded tokens C-0n elsewhere: %d %s" % (len(occ["padded"]), "; ".join(
    "%s L%d %s" % (f, l, h) for f, l, r, h in occ["padded"][:10])))
w("A. register lines with a C-token outside the A11 parts and line 5 (other topics' own IDs; not counted): %d" % len(
    occ["outside"]))
for f, l, r, h in occ["outside"]:
    w("    %s L%d (%s)" % (f, l, r))
w("")
w("A2. EACH NUMBER: MENTIONS SINGLY / INSIDE A RANGE 'C-n to C-m' (one per occurrence), BY PLACE")
for n in range(1, 40):
    o = occ.get(n, [])
    single = [x for x in o if x[3] == "single"]
    rng = [x for x in o if x[3] != "single"]
    places = collections.Counter("%s %s" % (x[0].split("/")[-1][:22], x[2]) for x in single)
    w("  C-%-2d single %2d, in ranges %2d ; single by place: %s" % (n, len(single), len(rng), "; ".join(
        "%s x%d" % (k, places[k]) for k in sorted(places))))
others = sorted(k for k in occ if isinstance(k, int) and k > 39)
w("A2. numbers above 39 found: %s" % (", ".join("C-%d" % k for k in others) or "none"))
alines = sorted(set(x[1] for n in range(1, 40) for x in occ.get(n, []) if x[0] == lib.AUDIT[len(lib.TOPIC):]))
w("A2. AUDIT lines with a deviation mention: %d (%s)" % (len(alines), ", ".join(str(x) for x in alines)))
p_ = subprocess.run(["git", "-C", lib.REPO, "grep", "-c", "-E", r"(^|[^A-Za-z0-9-])C-[0-9]{1,2}([^0-9]|$)", lib.COMMIT,
                     "--", lib.AUDIT], capture_output=True)
w("A2. AUDIT lines with any C-token (git grep -c): %s" % p_.stdout.decode().strip().split(":")[-1])
w("")
w("A4. CONTEXT OF EVERY MENTION (singly: per number; ranges: once per line)")
_lines = {}


def line_of(name, ln):
    for path, kind in scan:
        nm = path.split("/")[-1].split("_2026")[0] if kind == "REG" else path[len(lib.TOPIC):]
        if nm == name:
            if path not in _lines:
                _lines[path] = lib.lines(path)
            return _lines[path][ln - 1]
    return ""


for n in range(1, 40):
    done = set()
    for f, ln, region, how in occ.get(n, []):
        if how != "single" or (f, ln) in done:
            continue
        done.add((f, ln))
        l = line_of(f, ln)
        for m in TOK.finditer(l):
            if int(m.group(1)) == n:
                w("  C-%-2d %s L%d (%s): %s" % (n, f.split("/")[-1][:30], ln, region,
                                               cut(l[max(0, m.start() - 90):m.end() + 70], 175)))
seen = set()
for n in range(1, 40):
    for f, ln, region, how in occ.get(n, []):
        if how == "single" or (f, ln, how) in seen:
            continue
        seen.add((f, ln, how))
        l = line_of(f, ln)
        k = l.find(how.replace("range ", ""))
        w("  %s: %s L%d (%s): %s" % (how, f.split("/")[-1][:30], ln, region,
                                     cut(l[max(0, k - 90):k + len(how) + 60], 185)))
w("")

# definitions
w("A3. DEFINING RECORDS")
d111 = collections.defaultdict(list)
s111 = next(i for i, l in enumerate(A, 1) if l.startswith("### 1.11 "))
e111 = next(i for i in range(s111 + 1, len(A) + 1) if A[i - 1].startswith("## ")) - 1
for i in range(s111, e111 + 1):
    for m in re.finditer(r"(?<![A-Za-z0-9-])C-(\d{1,2})(?:,| \(|[:] | about| 1\d[:]\d\d)", A[i - 1]):
        d111[int(m.group(1))].append(i)
w("A3. AUDIT 1.11 (lines %d-%d): numbers named as an item ('C-n,' / 'C-n (' / 'C-n about'): %s" % (
    s111, e111, ", ".join("C-%d L%s" % (k, "/".join(str(x) for x in d111[k])) for k in sorted(d111))))
ents, summ, _b = lib.oir_a11_entries(lib.lines(lib.OIR))
ev82 = ents["A11-82"]["fields"]["Evidence"][1]
ev84 = ents["A11-84"]["fields"]["Evidence"][1]
d82 = re.findall(r"(?<![A-Za-z0-9-])C-(\d{1,2}) (1[789]-Dec-2026)[, ]+((?:about |between )?[0-9:]+(?: (?:to|and) "
                 r"[0-9:]+)?)", ev82)
d84 = re.findall(r"(?<![A-Za-z0-9-])C-(\d{1,2}), (1[789]-Dec-2026), (about [0-9:]+)", ev84)
c82 = collections.Counter(int(x[0]) for x in d82)
w("A3. A11-82 Evidence items 'C-n <date> <time>': %d ; numbers %s ; each once: %s" % (
    len(d82), ", ".join(sorted(set("C-%d" % int(x[0]) for x in d82), key=lambda s: int(s[2:]))),
    "yes" if all(v == 1 for v in c82.values()) and sorted(c82) == list(range(19, 38)) else "NO"))
for n, d, t in d82:
    w("    C-%s %s %s" % (n, d, t))
w("A3. A11-84 Evidence items 'C-n, <date>, <time>': %s" % "; ".join("C-%s %s %s" % x for x in d84))
imp82 = ents["A11-82"]["fields"]["Impact"][1]
m = re.search(r"Record IDs covered by this answer: (.*?)\.\s*$", imp82)
ids82 = [int(x) for x in re.findall(r"C-(\d+)", m.group(1))] if m else []
w("A3. A11-82 Impact 'Record IDs covered': %d IDs, C-19 to C-37 each once: %s" % (
    len(ids82), "yes" if ids82 == list(range(19, 38)) else "NO"))
imp84 = ents["A11-84"]["fields"]["Impact"][1]
m = re.search(r"Record IDs covered: (.*?)\.\s*(?:\||$)", imp84)
w("A3. A11-84 Impact 'Record IDs covered': %s" % (m.group(1) if m else "-"))
w("")

# ------------------------------------------------------------------ B. C-40, C-41, C-42, C-99
w("B. C-40, C-41, C-42, C-99 ANYWHERE IN THE COMMIT %s" % lib.COMMIT)
for tok in ("C-40", "C-41", "C-42", "C-99"):
    p = subprocess.run(["git", "-C", lib.REPO, "grep", "-n", "-I", "-E", r"(^|[^A-Za-z0-9-])" + tok + r"([^0-9]|$)",
                        lib.COMMIT, "--", "."], capture_output=True)
    hits = [x for x in p.stdout.decode("utf-8", "replace").split("\n") if x.strip()]
    w("  %s: %d line(s)%s" % (tok, len(hits), "".join("\n    " + cut(h, 150) for h in hits[:5])))
w("")

# ------------------------------------------------------------------ C. the times
w("C. THE TIMES OF THE EVENTS REPORTED AFTER 35a0516, ANYWHERE IN THE COMMIT (git grep)")
for t, what in (("19:51", "event 4"), ("21:42", "event 5"), ("22:06", "event 6"), ("21:53", "event 7a"),
                ("22:10", "event 7b"), ("22:28", "event 7c"), ("22:40", "event 7d")):
    p = subprocess.run(["git", "-C", lib.REPO, "grep", "-n", "-I", "-F", t, lib.COMMIT, "--", "."],
                       capture_output=True)
    hits = [x for x in p.stdout.decode("utf-8", "replace").split("\n") if x.strip()]
    nocc = 0
    rows_ = []
    for h in hits:
        h2 = h[len(lib.COMMIT) + 1:] if h.startswith(lib.COMMIT + ":") else h
        f, ln, txt = h2.split(":", 2)
        for m in re.finditer(re.escape(t), txt):
            nocc += 1
            rows_.append("    %s L%s: %s" % (f.split("/")[-1], ln, cut(txt[max(0, m.start() - 70):m.end() + 50],
                                                                     130)))
    w("  %s (%s): %d line(s), %d occurrence(s)" % (t, what, len(hits), nocc))
    out.extend(rows_)
w("")

# ------------------------------------------------------------------ D. the three noted events
w("D. THE THREE EVENTS NOTED BUT NOT NUMBERED")
for tool in ("prewrap_lines", "show_changes", "splice_c15"):
    for path, kind in scan:
        ls = lib.lines(path)
        for i, l in enumerate(ls, 1):
            k = l.find(tool)
            if k < 0:
                continue
            name = path.split("/")[-1]
            ctx = l[max(0, k - 260):k + 240]
            # the sentence around the mention
            sent_s = max(l.rfind(". ", 0, k), l.rfind("; ", 0, k), l.rfind("(", 0, k) - 1, 0)
            sent_e = min([x for x in (l.find(". ", k), l.find("; ", k)) if x > 0] + [len(l)])
            sent = l[sent_s:sent_e]
            region = audit_sub(i) if path == lib.AUDIT else (reg_region(ls, i) if kind == "REG" else "-")
            w("  %s: %s L%d (%s); a C-number in the same sentence: %s" % (
                tool, name, i, region, ", ".join("C-" + x for x in TOK.findall(sent)) or "none"))
            w("    context: %s" % cut(ctx, 480))
w("")

# ------------------------------------------------------------------ E. statuses and provenance
w("E. THE STATUS EACH GROUP'S RECORD GIVES")
DRN = lib.lines(lib.DR)
d55 = next(i for i, l in enumerate(DRN, 1) if l.startswith("## D-55 — "))
j = d55
while j < len(DRN) and not DRN[j].startswith("## "):
    j += 1
body = " ".join(DRN[d55 - 1:j])
k = body.find("(3) Process deviations")
k2 = body.find("(4)", k)
c3 = body[k:k2 if k2 > 0 else k + 3000]
for pat in ("C-1 to C-18", "accept", "complian", "completed deviation"):
    for m in re.finditer(re.escape(pat), c3):
        w("  D-55 (3) '%s' at offset %d: %s" % (pat, m.start(), cut(c3[max(0, m.start() - 160):m.start() + 200],
                                                                    360)))
        break
for oid in ("A11-82", "A11-84"):
    e = ents[oid]
    w("  %s Status (line %d): %s" % (oid, e["fields"]["Status"][0], cut(e["fields"]["Status"][1], 400)))
    sm = summ.get(oid)
    w("  %s summary row line %d status: %s" % (oid, sm[0], cut(sm[1][3], 300)))
PROV = lib.F + "/inputs/provenance/step8/b22/"
pins = {}
with open(lib.F + "/inputs/PROVENANCE_PINS.tsv", encoding="utf-8") as fh:
    for ln in fh.read().split("\n"):
        if ln and not ln.startswith("#"):
            c = ln.split("\t")
            pins[c[0]] = c[1]


def prov(rel):
    with open(lib.F + "/inputs/" + rel, "rb") as fh:
        b = fh.read()
    ok = hashlib.sha256(b).hexdigest() == pins.get(rel)
    w("  provenance %s: sha %s, pin %s" % (rel.split("/")[-1], lib.sha8(b), "MATCH" if ok else "MISMATCH"))
    return lib.norm(b.decode("utf-8"))


ANS = prov("provenance/step8/b22/rama/REPLY_TO_CLAUDE_A11_STEP8_B22_RAMA_ANSWERS_2026-12-19.txt")
DEC = prov("provenance/step8/b22/tcr142/rama/A11_STEP8_STRAY_COMMAND_EVENTS_RAMA_DECISION_2026-12-19.txt")
for oid, src, nm in (("A11-82", ANS, "B22 answers"), ("A11-84", DEC, "stray-command decision")):
    rs = ents[oid]["fields"]["Resolution"][1]
    seg = rs[rs.find("(2)"):]
    k3 = seg.find("(3)")
    seg = seg[:k3] if k3 > 0 else seg
    kv = seg.find("The views put to him")
    seg = seg[:kv] if kv > 0 else seg
    qs = re.findall(r'"([^"]+)"', seg)
    found = [q for q in qs if lib.norm(q) in src]
    w("  %s Resolution (2): quoted strings %d, found in the %s file: %d (%s)" % (
        oid, len(qs), nm, len(found), " | ".join(cut(q, 70) for q in qs)))
for t in ("17:18", "18:23"):
    w("  time %s in A11-84 Evidence: %s ; in the decision file: %s" % (t, "yes" if t in ev84 else "NO",
                                                                     "yes" if t in DEC else "NO"))
w("")

# ------------------------------------------------------------------ F. the table
w("F. THE DEVIATION TABLE (C-number | group | defining record | status as that record gives it)")
for n in range(1, 40):
    if n <= 18:
        g, rec, st = ("C-1 to C-18", "AUDIT 1.11 (line %s); D-55 (3)" % "/".join(str(x) for x in d111.get(n, [])),
                      "recorded under D-55 (3): completed deviations accepted with the AUDIT commit, not compliance")
    elif n <= 37:
        where = "A11-82 Evidence"
        if n in d111:
            where = "AUDIT 1.11 Revision 1 (line %s); A11-82 Evidence" % "/".join(str(x) for x in d111[n])
        g, rec, st = "C-19 to C-37", where, "OPEN in A11-82 (Rama answered OPEN, 19-Dec-2026)"
    else:
        g, rec, st = ("C-38 and C-39", "A11-84 Evidence",
                      "A11-84: numbered by Rama's decision; Claude-reported, not independently verified; neither "
                      "accepted nor rejected")
    w("  C-%-2d | %-13s | %s | %s" % (n, g, rec, st))
w("  events 1 to 3 (noted, not numbered) | no C-number | where noted: section D | no status")
w("  events 4 to 6 (about 19:51, 21:42, 22:06 IST, 19-Dec) | own group: Claude-reported, unnumbered candidates "
  "pending Rama's decision | source: the brief only; in no committed file (sections B, C) | no C-number, no status")
w("  event group 7 (7a to 7d, about 21:53, 22:10, 22:28, 22:40 IST) | own entry: Claude-reported events, pending "
  "Rama's decision on whether they should be recorded | source: the brief only | no C-number, no status")

lib.write_raw("V10_deviations.txt", out)
print("V10 written")
