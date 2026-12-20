#!/usr/bin/env python3
"""C09 (step9-checker): records observations, B22 and AUDIT 15.4.

A. The B22 sheet (provenance): its items (A1-A7, B1-B7, B8 to B20, C1-C4, D, E, F1, F2) and each item's
   "Record IDs covered" field.
B. Rama's B22 answers, the read-back and its confirmation (provenance; used only to confirm that the register
   entries carry Rama's answer as he gave it).
C. The Open Issues Register entries A11-62 to A11-83: item named in the title, Status, Resolution (2), summary row;
   the B22 item -> entry table.
D. AUDIT 15.4 rows 1 to 18 (kind, status) and where rows 1-4, 5-9/16/17 and 10-15/18 are carried; D-55 (3).
E. AUDIT 13.2: RESOLUTION section 10 items 1 to 8 and the part-level observation IDs the sheet's B items name.
Writes raw/V09_records_obs.txt.
"""
import collections
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

PROV = lib.F + "/inputs/provenance/step8/b22/"
SHEET = PROV + "A11_STEP8_BATCH_B22_SHEET_FOR_RAMA_REV1_2026-12-19.txt"
READBACK = PROV + "A11_STEP8_BATCH_B22_READBACK_FOR_RAMA_2026-12-19.txt"
ANSWERS = PROV + "rama/REPLY_TO_CLAUDE_A11_STEP8_B22_RAMA_ANSWERS_2026-12-19.txt"
CONFIRM = PROV + "rama/REPLY_TO_CLAUDE_A11_STEP8_B22_READBACK_CONFIRMED_2026-12-19.txt"
out = []


def w(s=""):
    out.append(s)


def cut(s, n=120):
    s = lib.norm(s)
    return s if len(s) <= n else s[:n] + " [...]"


def prov_pins():
    p = {}
    with open(lib.F + "/inputs/PROVENANCE_PINS.tsv", encoding="utf-8") as fh:
        for ln in fh.read().split("\n"):
            if ln and not ln.startswith("#"):
                c = ln.split("\t")
                p[lib.F + "/inputs/" + c[0]] = c[1]
    return p


PP = prov_pins()


def read(path):
    with open(path, "rb") as fh:
        b = fh.read()
    ok = hashlib.sha256(b).hexdigest() == PP.get(path)
    w("provenance %s: sha %s, pin %s" % (path[len(PROV):], lib.sha8(b), "MATCH" if ok else "MISMATCH"))
    t = b.decode("utf-8")
    ls = t.split("\n")
    if t.endswith("\n"):
        ls = ls[:-1]
    return ls


w("V09 records observations, B22 and AUDIT 15.4 (step9-checker, own script work/v09_records_obs.py)")
w("")
S = read(SHEET)
RB = read(READBACK)
AN = read(ANSWERS)
CF = read(CONFIRM)
w("")

# ------------------------------------------------------------------ A. the sheet
w("A. THE B22 SHEET: ITEMS AND 'RECORD IDS COVERED'")
heads = []
for i, l in enumerate(S, 1):
    m = re.match(r"^([A-F]\d+|B8 to B20) - (.*)$", l)
    if m:
        heads.append((i, m.group(1), m.group(2)))
        continue
    m = re.match(r"^SECTION ([A-F]) - (.*)$", l)
    if m:
        heads.append((i, "SECTION " + m.group(1), m.group(2)))
items = collections.OrderedDict()
for k, (i, lab, title) in enumerate(heads):
    end = heads[k + 1][0] - 1 if k + 1 < len(heads) else len(S)
    rec = None
    for j in range(i, end + 1):
        m = re.match(r"^\s+Record IDs covered(?: by this answer| \(no answer\))?: (.*)$", S[j - 1])
        if m:
            parts = [m.group(1)]
            q = j + 1
            while q <= end and S[q - 1].startswith("  ") and not re.match(
                    r"^\s+(Answer|Any item|Claude's view|ChatGPT|Record IDs)", S[q - 1]) and S[q - 1].strip():
                parts.append(S[q - 1].strip())
                q += 1
            rec = " ".join(x.strip() for x in parts)
            break
    if lab.startswith("SECTION ") and lab[-1] not in "DE":
        continue
    key = {"SECTION D": "D", "SECTION E": "E"}.get(lab, lab)
    items[key] = {"line": i, "title": title, "records": rec}
for k, v in items.items():
    w("  %-10s sheet line %4d: %s | records: %s" % (k, v["line"], cut(v["title"], 70), cut(v["records"] or "-", 150)))
w("A. items: %d (%s)" % (len(items), ", ".join(items)))
sub = []
b8s = items["B8 to B20"]["line"]
b8e = items["C1"]["line"] - 1
for i in range(b8s, b8e + 1):
    m = re.match(r"^  (B(?:[89]|1\d|20))\s+(.*)$", S[i - 1])
    if m:
        sub.append((m.group(1), i, m.group(2)))
w("A. B8 to B20 sub-items listed: %d (%s)" % (len(sub), ", ".join(s[0] for s in sub)))
w("")

# ------------------------------------------------------------------ B. answers, read-back, confirmation
w("B. RAMA'S B22 ANSWERS (provenance), THE READ-BACK AND ITS CONFIRMATION")
ans = {}
sec = None
for i, l in enumerate(AN, 1):
    m = re.match(r"^(\d)\. SECTION ([A-F])\b", l)
    if m:
        sec = m.group(2)
    m = re.match(r"^- ([A-F]\d+): (OPEN)\b(.*)$", l)
    if m:
        ans[m.group(1)] = (i, m.group(2), l.strip())
    m = re.match(r"^- (B8 to B20): (OPEN)\b(.*)$", l)
    if m:
        ans[m.group(1)] = (i, m.group(2), l.strip())
    if sec == "D" and l.strip() == "Please record OPEN.":
        ans["D"] = (i, "OPEN", l.strip())
    if sec == "E" and l.strip().startswith("No answer is required."):
        ans["E"] = (i, "no answer required", l.strip())
for k in items:
    a = ans.get(k)
    w("  %-10s answer file line %s: %s" % (k, a[0] if a else "-", a[2] if a else "NONE"))
w("B. items with an answer line: %d of %d" % (sum(1 for k in items if k in ans), len(items)))
rb = {}
for i, l in enumerate(RB, 1):
    m = re.match(r"^  (A1 to A7|B1 to B7|B8 to B20|C1 to C4|D|E|F1|F2)\b[^:]*: (.*)$", l)
    if m and m.group(1) not in rb:
        rb[m.group(1)] = (i, m.group(2))
for k in ("A1 to A7", "B1 to B7", "B8 to B20", "C1 to C4", "D", "E", "F1", "F2"):
    v = rb.get(k)
    w("  read-back %-9s line %s: %s" % (k, v[0] if v else "-", cut(v[1], 100) if v else "NONE"))
conf = [(i, l) for i, l in enumerate(CF, 1) if "Confirmed as written" in l or "all answers recorded as OPEN" in l]
for i, l in conf:
    w("  confirmation line %d: %s" % (i, cut(l, 100)))
w("")

# ------------------------------------------------------------------ C. the entries
w("C. OPEN ISSUES REGISTER ENTRIES A11-62 TO A11-83 (35a0516)")
ents, summ, _b = lib.oir_a11_entries(lib.lines(lib.OIR))
AN_T = lib.norm(" ".join(AN))
table = []
cnt = collections.Counter()
for n in range(62, 84):
    oid = "A11-%02d" % n
    e = ents[oid]
    m = re.match(r"^Batch B22, items? (.+?): (.*)$", e["title"])
    lab = m.group(1) if m else "?"
    st = e["fields"].get("Status", (None, ""))
    rs = e["fields"].get("Resolution", (None, ""))
    rw = e["fields"].get("Raised with Rama", (None, ""))
    sm = summ.get(oid, (None, ["", "", "", ""]))
    scell = sm[1][3] if len(sm[1]) > 3 else ""
    recs = re.search(r"records?: (.*)$", sm[1][1]) if len(sm[1]) > 1 else None
    srec = recs.group(1) if recs else ""
    item = items.get(lab)
    rec_eq = item is not None and lib.norm(item["records"] or "") == lib.norm(srec)
    a = ans.get(lab)
    st_open = st[1].startswith("OPEN (Rama answered OPEN, 19-Dec-2026)")
    sc_open = scell.startswith("OPEN (Rama answered OPEN, 19-Dec-2026)")
    q2 = re.search(r"\(2\) Rama's answer: (\w+)", rs[1])
    seg = ""
    if "(2)" in rs[1]:
        seg = rs[1][rs[1].find("(2)"):]
        k3 = seg.find("(3)")
        seg = seg[:k3] if k3 > 0 else seg
        kw = seg.find("in his file's words")
        seg = seg[kw:] if kw >= 0 else ""
        kv = seg.find("The views put to him")
        seg = seg[:kv] if kv > 0 else seg
    quoted = re.findall(r'"([^"]+)"', seg)
    qfound = [q for q in quoted if lib.norm(q) in AN_T]
    cnt["Status begins 'OPEN (Rama answered OPEN, 19-Dec-2026)'" if st_open else "Status other"] += 1
    cnt["summary status begins the same" if sc_open else "summary status other"] += 1
    cnt["sheet records = summary records" if rec_eq else "sheet records DIFFER from summary records"] += 1
    cnt["Rama's answer line OPEN for the item" if a and a[1] == "OPEN" else "no OPEN answer line"] += 1
    cnt["Resolution (2) says OPEN" if q2 and q2.group(1) == "OPEN" else "Resolution (2) other"] += 1
    cnt["Resolution (2): every quoted string found in Rama's answer file" if quoted and len(qfound) == len(quoted)
        else "Resolution (2): a quoted string NOT found (or none quoted)"] += 1
    cnt["Raised with Rama names 19-Dec-2026 and batch B22" if "19-Dec-2026" in rw[1] and "B22" in rw[1] else
        "Raised with Rama other"] += 1
    table.append((lab, oid))
    w("  %s (line %d) item %s: %s" % (oid, e["line"], lab, cut(m.group(2) if m else e["title"], 80)))
    w("    Status (line %s): %s" % (st[0], cut(st[1], 170)))
    w("    summary row line %s status: %s" % (sm[0], cut(scell, 120)))
    w("    Rama's answer (provenance) line %s: %s ; Resolution (2) answer word: %s ; quoted strings in (2): %d, "
      "found in his answer file: %d" % (a[0] if a else "-", a[2] if a else "NONE", q2.group(1) if q2 else "-",
                                        len(quoted), len(qfound)))
    w("    records: summary %r ; sheet %r ; equal: %s" % (cut(srec, 90), cut(item["records"] if item else "-", 90),
                                                         "yes" if rec_eq else "NO"))
for k in sorted(cnt):
    w("C. %s: %d" % (k, cnt[k]))
w("")
w("C2. THE B22 ITEM -> ENTRY TABLE")
mapped = dict(table)
for k in items:
    a = ans.get(k)
    w("  %-10s -> %-6s ; Rama's answer: %s" % (k, mapped.get(k, "no entry"), a[1] if a else "-"))
e_mentions = []
s_, e_ = _b
OIRL = lib.lines(lib.OIR)
for i in range(s_, e_ + 1):
    l = OIRL[i - 1]
    if "rows 10 to 15 and 18" in l or "Section E" in l or "section E" in l:
        e_mentions.append(i)
w("C2. OIR A11 section lines naming 'rows 10 to 15 and 18' or section E: %s" % (
    ", ".join(str(i) for i in e_mentions) or "none"))
for i in e_mentions:
    l = OIRL[i - 1]
    k = l.find("rows 10 to 15 and 18")
    w("    line %d at the words: %s" % (i, cut(l[max(0, k - 160):k + 160], 330)))
rx_rows = re.compile(r"15\.4 rows? ((?:\d+(?:, | and | to |, and ))*\d+)")
E_ROWS = {10, 11, 12, 13, 14, 15, 18}


def rows_named(t):
    got = set()
    for m in rx_rows.finditer(t):
        s = m.group(1)
        for a_, b_ in re.findall(r"(\d+) to (\d+)", s):
            got |= set(range(int(a_), int(b_) + 1))
        got |= set(int(x) for x in re.findall(r"\d+", s))
    return got


named = []
for oid, e in sorted(ents.items()):
    for fname, (fl, ftxt) in e["fields"].items():
        if rows_named(ftxt) & E_ROWS:
            named.append("%s %s line %d" % (oid, fname, fl))
    sm = summ.get(oid)
    if sm and rows_named(" ".join(sm[1])) & E_ROWS:
        named.append("%s summary line %d" % (oid, sm[0]))
w("C2. A11 entries or summary rows naming 15.4 rows 10 to 15 or 18: %s" % ("; ".join(named) or "none"))
TCRL = lib.lines(lib.TCR)
for i, l in enumerate(TCRL, 1):
    if "rows 10 to 15 and 18" in l:
        k = l.find("rows 10 to 15 and 18")
        w("C2. TCR line %d at the words: %s" % (i, cut(l[max(0, k - 120):k + 120], 250)))
stw = collections.Counter()
for n in range(62, 84):
    oid = "A11-%02d" % n
    st = ents[oid]["fields"]["Status"][1]
    stw[(st.split(":", 1)[1].strip() if ":" in st else st)[:90]] += 1
    w("C2. %s Status after the colon: %s" % (oid, cut(st.split(":", 1)[1] if ":" in st else st, 150)))
w("")

# ------------------------------------------------------------------ D. 15.4 and D-55 (3)
A = lib.lines(lib.AUDIT)
w("D. AUDIT 15.4 ROWS AND D-55 (3)")
s154 = next(i for i, l in enumerate(A, 1) if l.startswith("### 15.4 "))
rows = []
for i in range(s154, len(A) + 1):
    l = A[i - 1]
    if i > s154 and (l.startswith("### ") or l.startswith("## ")):
        break
    if re.match(r"^\| \d+ \|", l):
        c = lib.split_row(l)
        rows.append((i, c))
kinds = collections.Counter()
for i, c in rows:
    kinds[c[1]] += 1
    w("  row %-2s (line %d): kind %r ; status %r" % (c[0], i, c[1], cut(c[-1], 40)))
    if int(c[0]) <= 4:
        w("     status in full: %s ; holds 'not approved by Rama': %s" % (cut(c[-1], 200),
                                                                         "yes" if "not approved by Rama" in c[-1]
                                                                         else "NO"))
lead = " ".join(A[s154:s154 + 3])
w("D. 15.4 lead holds 'every row stays open': %s" % ("yes" if "every row stays open" in lead else "no"))
w("D. rows: %d ; kinds: %s" % (len(rows), "; ".join("%s %d" % (k, kinds[k]) for k in sorted(kinds))))
groups = {"rows 1-4": [1, 2, 3, 4], "rows 5-9, 16, 17": [5, 6, 7, 8, 9, 16, 17],
          "rows 10-15, 18": [10, 11, 12, 13, 14, 15, 18]}
for g, ns in groups.items():
    ks = collections.Counter(c[1] for i, c in rows if int(c[0]) in ns)
    w("D. %s: kinds %s" % (g, "; ".join("%s %d" % (k, ks[k]) for k in sorted(ks))))
for n, oid in ((1, "A11-77"), (2, "A11-78"), (3, "A11-79"), (4, "A11-80")):
    t = ents[oid]["title"]
    st = ents[oid]["fields"]["Status"][1]
    w("D. 15.4 row %d -> %s: title names 'AUDIT 15.4 row %d': %s; Status says the resolution is neither approved nor "
      "rejected: %s" % (n, oid, n, "yes" if ("AUDIT 15.4 row %d:" % n) in t else "NO",
                        "yes" if "neither approved nor rejected" in st else "NO"))
t81 = ents["A11-81"]["title"]
w("D. rows 5 to 9, 16 and 17 -> A11-81: title %r" % cut(t81, 100))
DRN = lib.lines(lib.DR)
d55 = next(i for i, l in enumerate(DRN, 1) if l.startswith("## D-55 — "))
j = d55
while j < len(DRN) and not DRN[j].startswith("## "):
    j += 1
body = " ".join(DRN[d55 - 1:j])
m3 = re.search(r"\(3\)", body)
if m3:
    w("D. DR D-55 (line %d) (3) at offset %d: %s" % (d55, m3.start(), cut(body[m3.start():m3.start() + 700], 600)))
for tok in ("(1)", "(2)"):
    k = body.find(tok)
    if k >= 0:
        w("D. DR D-55 %s at offset %d: %s" % (tok, k, cut(body[k:k + 420], 400)))
for i in range(d55, j + 1):
    if "(1)" in DRN[i - 1] and "(3)" in DRN[i - 1]:
        w("D. DR line %d holds clauses (1) to (3)" % i)
for i, l in enumerate(RB, 1):
    if l.startswith("So, per item"):
        w("D. read-back line %d: %s" % (i, cut(l, 60)))
for tok in ("A-1", "A-5", "C-1 to C-18", "C-18", "assembler"):
    w("D. D-55 names %r: %s" % (tok, "yes" if tok in body else "no"))
w("")

# ------------------------------------------------------------------ E. 13.2
w("E. AUDIT 13.2: RESOLUTION SECTION 10 AND THE OBSERVATION IDs OF THE B ITEMS")
s132 = next(i for i, l in enumerate(A, 1) if l.startswith("### 13.2 "))
e132 = next(i for i in range(s132 + 1, len(A) + 1) if A[i - 1].startswith("### ") or A[i - 1].startswith("## ")) - 1
w("E. 13.2 lines %d-%d" % (s132, e132))
r10 = [(i, A[i - 1]) for i in range(s132, e132 + 1) if re.match(r"^> \d\. ", A[i - 1])]
r10s = next(i for i in range(s132, e132 + 1) if A[i - 1].startswith("#### RESOLUTION section 10"))
r10 = [(i, l) for i, l in r10 if i > r10s]
for i, l in r10:
    w("  RESOLUTION 10 item %s at line %d: %s" % (l[2], i, cut(l[5:], 90)))
part_sub = []
for i in range(s132, e132 + 1):
    m = re.match(r"^#### Part (AU\d)", A[i - 1])
    if m:
        part_sub.append((m.group(1), i))
bounds = {}
for k, (p, i) in enumerate(part_sub):
    bounds[p] = (i, part_sub[k + 1][1] - 1 if k + 1 < len(part_sub) else r10s - 1)
for p, (a_, b_) in bounds.items():
    w("  part %s: lines %d-%d" % (p, a_, b_))
for tok, p in (("RO-01", "AU1"), ("RO-02", "AU1"), ("RO-03", "AU1"), ("RO-04", "AU1"), ("CI-01", "AU1"),
               ("CI-02", "AU1"), ("CI-03", "AU1"), ("CI-06", "AU1"), ("O-03", "AU7"), ("O-04", "AU7"),
               ("I-06", "AU7")):
    a_, b_ = bounds[p]
    rx = re.compile(r"(?<![A-Za-z0-9-])" + re.escape(tok) + r"(?![0-9])")
    hits = [i for i in range(a_, b_ + 1) if rx.search(A[i - 1])]
    w("  %s in part %s's 13.2 subsection: %d line(s)%s" % (tok, p, len(hits),
                                                          (" (first %d)" % hits[0]) if hits else ""))

lib.write_raw("V09_records_obs.txt", out)
print("V09: sheet items %d; entries %d; 15.4 rows %d" % (len(items), len(table), len(rows)))
