"""C13 Counts and the Topic Completion Register entry (A11 step 9, drafting helper) - part B, the count table.

For each count stated in the Topic Completion Register entry A11, the Audit Findings Register A11 header lines and
"A11 counts", the Open Issues Register A11 "Source" line and "Discussion" note and Decision Register D-52 to D-56,
the stated value is read from the committed line by a pattern (so the table quotes what the line says) and set
against the value counted. Counted values: recounted here from the committed files with work/lib.py (the same rules
as the earlier checks) or read from the earlier checks' raw outputs (raw/C02_treatments.txt section B group rows,
raw/C03_severity.txt section A, raw/C04_questions.txt section A); the source of each is named in the table.
Writes raw/C13_table.txt. Deterministic; no timestamps.
"""
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

out = lib.Out("C13_table.txt")
W = out.w
WORDS = {"no": 0, "none": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8,
         "nine": 9, "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15,
         "sixteen": 16, "seventeen": 17, "eighteen": 18, "nineteen": 19, "twenty": 20, "a": 1, "an": 1}


def num(s):
    s = s.strip().lower().replace(",", "")
    if s.isdigit():
        return int(s)
    return WORDS.get(s)


def lines_of(path, commit=lib.COMMIT):
    ls = lib.show_lines(path, commit)
    if ls and ls[-1] == "":
        ls = ls[:-1]
    return ls


def clip(s, n=110):
    s = lib.norm_ws(s)
    return s if len(s) <= n else s[:n] + " [...]"


audit = lines_of(lib.AUDIT)
afr = lines_of(lib.AFR)
oir = lines_of(lib.OIR)
tcr = lines_of(lib.TCR)
dr = lines_of(lib.DR)

# ------------------------------------------------------------------ counted values
C = {}
SRC = {}


def setc(key, val, src):
    C[key] = val
    SRC[key] = src


recs = lib.parse_audit_records(audit)
ids = lib.audit_ids(audit, recs)
res = collections.Counter(v["result"] for v in ids.values())
SR = "c01 rule, recounted (lib.audit_ids)"
setc("records", len(ids), SR)
setc("ISSUE", res["ISSUE"], SR)
setc("UNKNOWN", res["UNKNOWN / NOT ESTABLISHED"], SR)
setc("MATCH", res["MATCH"], SR)
setc("blocks", len(recs), SR)
setc("ISSUE+UNKNOWN", res["ISSUE"] + res["UNKNOWN / NOT ESTABLISHED"], SR)
for part in lib.PARTS:
    setc("ISSUE " + part, sum(1 for v in ids.values() if v["part"] == part and v["result"] == "ISSUE"), SR)
    setc("UNKNOWN " + part, sum(1 for v in ids.values() if v["part"] == part and
                                v["result"] == "UNKNOWN / NOT ESTABLISHED"), SR)
unk_ids = sorted(k for k, v in ids.items() if v["result"] == "UNKNOWN / NOT ESTABLISHED")

# AFR A11 rows
fs, fe = lib.section_range(afr, "## A11 ")
afr_rows = [lib.split_row(afr[i]) for i in range(fs, fe)]
afr_rows = [c for c in afr_rows if c and re.fullmatch(lib.ID_RE, c[0])]
SA = "c01 rule, recounted (AFR A11 finding rows)"
setc("AFR rows", len(afr_rows), SA)
setc("AFR AGREED", sum(1 for c in afr_rows if c[-1].startswith("AGREED")), SA)
setc("AFR pending", sum(1 for c in afr_rows if "pending" in c[-1].lower()), SA)
setc("no evidence field", sum(1 for c in afr_rows if any("no separate evidence field" in x for x in c)), SA)

# KNOWN DEFECT classes (C03 raw, section A: one class per block)
kd = collections.Counter()
kd208 = collections.Counter()
for ln in open(os.path.join(lib.RAW, "C03_severity.txt"), encoding="utf-8"):
    m = re.match(r"^([A-Z]{2}-\d{2}) \| (AU\d) \| ([^|]+?) \| ([^|]+?) \|", ln)
    if m:
        kd[m.group(4)] += 1
        if m.group(3) != "MATCH":
            kd208[m.group(4)] += 1
S3 = "raw/C03_severity.txt section A (c03_severity.py), 212 blocks"
setc("KD blocks", sum(kd.values()), S3)
W("KNOWN DEFECT class names in raw/C03_severity.txt: %s" % sorted(kd))
for k, raw_k in (("given", "given"), ("contested", "contested"), ("considered and not given", "considered, not given"),
                 ("not considered", "not considered"), ("not stated", "not stated")):
    setc("KD " + k, kd.get(raw_k, 0), S3)
    setc("KD ISSUE+UNKNOWN " + k, kd208.get(raw_k, 0), S3)

# treatment groups (C02 raw, section B group rows)
g_part = collections.Counter()
g_batch = collections.Counter()
f_batch = collections.Counter()
for ln in open(os.path.join(lib.RAW, "C02_treatments.txt"), encoding="utf-8"):
    m = re.match(r"^(B\d\d)-TG\d+ \| (AU\d) \| (B\d\d) \| ([^|]+) \| (\d+) \|", ln)
    if m:
        g_part[m.group(2)] += 1
        g_batch[m.group(3)] += 1
        f_batch[m.group(3)] += int(m.group(5))
S2 = "raw/C02_treatments.txt section B (c02_treatments.py)"
for p in lib.PARTS:
    setc("groups " + p, g_part[p], S2)
setc("groups", sum(g_part.values()), S2)
for b in sorted(g_batch):
    setc("groups " + b, g_batch[b], S2)
    setc("findings " + b, f_batch[b], S2)

# questions (C04 raw, section A rows)
q_batch = collections.defaultdict(collections.Counter)
q_kind = collections.Counter()
for ln in open(os.path.join(lib.RAW, "C04_questions.txt"), encoding="utf-8"):
    m = re.match(r"^(A11-\d\d) \| ([^|]+?) \| ([^|]+?) \| ([^|]+?) \| ([^|]+?) \| (B\d\d) / (B\d\d) \|", ln)
    if m:
        kind = m.group(3)
        q_batch[m.group(6)][kind] += 1
        q_kind[kind] += 1
S4 = "raw/C04_questions.txt section A (c04_questions.py)"
QK = ("intent question", "confirmation question", "recall question")
for b, cn in q_batch.items():
    setc("questions " + b, sum(cn[k] for k in QK), S4)
    setc("readings " + b, cn["contested KNOWN DEFECT reading"], S4)
    setc("items " + b, cn["STUDY item (B00)"], S4)
    setc("confirmation " + b, cn["confirmation question"], S4)
    setc("recall " + b, cn["recall question"], S4)
    setc("intent " + b, cn["intent question"], S4)
setc("draft questions", sum(q_kind[k] for k in QK), S4)
setc("confirmation", q_kind["confirmation question"], S4)
setc("recall", q_kind["recall question"], S4)
PARTB = {"AU1": ["B01", "B02"], "AU2": ["B03", "B04", "B05"], "AU3": ["B06", "B07", "B08"],
         "AU4": ["B09", "B10", "B11", "B12"], "AU5": ["B13", "B14", "B15"], "AU6": ["B16", "B17", "B18", "B19"],
         "AU7": ["B20", "B21"]}
for p, bs in PARTB.items():
    for k in ("questions", "readings", "confirmation", "recall", "intent"):
        setc("%s %s" % (k, p), sum(C.get("%s %s" % (k, b), 0) for b in bs), S4 + ", by the batches of the part")

# OIR entries
summ, ents = lib.parse_oir_a11(oir)
SO = "recounted (lib.parse_oir_a11)"
setc("OIR entries", len(ents), SO)
parent = lib.git("log", "--format=%P", "-1", lib.COMMIT).decode().split()[0]
oir_par = lines_of(lib.OIR, parent)
setc("OIR entries before", sum(1 for x in oir_par if re.match(r"^### A11-\d\d — ", x)),
     "recounted at the parent commit %s (git log --format=%%P; git show %s:<OIR>)" % (parent[:7], parent[:7]))
b22 = collections.Counter()
for k, (cells, ln) in summ.items():
    t = cells[1] if len(cells) > 1 else ""
    if "batch B22" not in t:
        continue
    m = re.search(r"item ([A-F])(\d+)", t)
    if "B8 to B20" in t:
        b22["B8-B20 group"] += 1
    elif m:
        b22[m.group(1)] += 1
    elif "section D" in t:
        b22["D"] += 1
    else:
        b22["other"] += 1
SB = "recounted (OIR A11 summary rows of batch B22, 'item <letter><n>')"
setc("B22 A", b22["A"], SB)
setc("B22 B", b22["B"], SB)
setc("B22 C", b22["C"], SB)
setc("B22 entries", sum(b22.values()), SB)
W("B22 summary rows by kind: %s" % dict(sorted(b22.items())))

# AUDIT section 2 keys
s22 = lib.section_range(audit, "### 2.2 ")[0]
s3 = lib.section_range(audit, "## 3. ")[0]
pref = collections.Counter()
sub_rows = collections.Counter()
for ln_no, c in lib.table_rows(audit, s22, s3):
    m = re.match(r"^([A-Z]+)-(?:U-)?[0-9a-z]+$", c[0])
    if m:
        pref[m.group(1)] += 1
SK = "recounted (AUDIT 2.2 to 2.9 table rows, first cell a key)"
W("AUDIT section 2 key rows by prefix: %s" % dict(sorted(pref.items())))
setc("keys", sum(pref.values()), SK)
setc("keys A", pref["A"], SK)
setc("keys E", pref["E"], SK)
setc("keys FH", pref["FH"], SK)

# 2.4 inherited items
r24 = lib.section_range(audit, "### 2.4 ")
kinds = collections.Counter()
l1_topic = collections.Counter()
m1_topic = collections.Counter()
m1_iu = m1_match = 0
for ln_no, c in lib.table_rows(audit, r24[0], r24[1]):
    if not re.fullmatch(r"B-\d{3}", c[0]):
        continue
    k = c[2].split(" / ")[0].strip()
    kinds[k] += 1
    tm = re.search(r"/ (A\d\d) ", c[2])
    if k == "L1" and tm:
        l1_topic[tm.group(1)] += 1
    if k == "M1":
        if tm:
            m1_topic[tm.group(1)] += 1
        if "not in AFR" in c[2]:
            m1_match += 1
        else:
            m1_iu += 1
S24 = "recounted (AUDIT 2.4 rows, kind and topic from the manifest-line cell)"
W("AUDIT 2.4 kinds: %s; L1 by topic: %s; M1 by topic: %s; M1 in the AFR %d, not in the AFR %d" % (
    dict(sorted(kinds.items())), dict(sorted(l1_topic.items())), dict(sorted(m1_topic.items())), m1_iu, m1_match))
setc("B keys", sum(kinds.values()), S24)
for k in ("L1", "L2", "M1", "M2"):
    setc(k, kinds[k], S24)
setc("L1+L2", kinds["L1"] + kinds["L2"], S24)
setc("M1 ISSUE/UNKNOWN", m1_iu, S24 + " ('AFR L' in the cell)")
setc("M1 MATCH", m1_match, S24 + " ('not in AFR' in the cell)")
TOP = ["A01", "A02", "A03", "A04", "A05", "A06", "A07", "A08", "A09", "A10"]
setc("L1 by topic", tuple(l1_topic.get(t, 0) for t in TOP), S24)
setc("M1 by topic", tuple(m1_topic.get(t, 0) for t in TOP if t != "A06"), S24)

# 2.3 UNKNOWN items and 2.5 OIR entries
r23 = lib.section_range(audit, "### 2.3 ")
u_rows = [c[0] for _, c in lib.table_rows(audit, r23[0], r23[1]) if re.match(r"^D-U-\d+$", c[0])]
W("AUDIT 2.3 key rows: %d (%s ... %s)" % (len(u_rows), u_rows[:1], u_rows[-1:]))
setc("UNKNOWN items", len(u_rows), "recounted (AUDIT 2.3 key rows)")
r25 = lib.section_range(audit, "### 2.5 ")
c_owner = []
c_ref = []
c_false = []
for _, c in lib.table_rows(audit, r25[0], r25[1]):
    if not re.match(r"^C-", c[0]):
        continue
    oid = re.match(r"^(A\d\d-\d\d)", c[2])
    if "false match" in c[2]:
        c_false.append(oid.group(1) if oid else c[2][:10])
    elif "reference only" in c[2]:
        c_ref.append(oid.group(1) if oid else c[2][:10])
    else:
        c_owner.append(oid.group(1) if oid else c[2][:10])
S25 = "recounted (AUDIT 2.5 rows C-01 to C-25 and C-b1 to C-b4)"
W("AUDIT 2.5: owner entries %d %s; references %d %s; false match %d %s" % (len(c_owner), c_owner, len(c_ref), c_ref,
                                                                         len(c_false), c_false))
setc("OIR owner", len(c_owner), S25)
setc("OIR mention", len(c_ref), S25)
setc("OIR false", len(c_false), S25)
setc("allocated", C["keys A"] + C["B keys"] + len(c_owner) + len(u_rows),
     "recounted: AUDIT 2.2 + 2.4 + 2.5 owner entries + 2.3")

# STUDY statements and intent rows
DEF_ST = re.compile(r"^(?:> )?- (?:\*\*)?(P[1-7]-(?:S\d{3}|M\d{2}|AP\d{2})|INV-S\d{2})(?!\d)")
evd = lib.A11DIR + "evidence/"
stc = collections.Counter()
for fn in ("A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md",
           "A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md",
           "A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md",
           "A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md",
           "A11_CNC_GTT_PROTECTION_2026-12-12.md", "A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md",
           "A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md"):
    seen = set()
    for x in lines_of(evd + fn):
        m = DEF_ST.match(x)
        if m and m.group(1) not in seen:
            seen.add(m.group(1))
            stc[re.sub(r"P\d-|\d+$", "", m.group(1))] += 1
SS = "c12 rule, recounted (statement lines of the seven part files)"
setc("statements", stc["S"] + stc["M"], SS)
setc("S statements", stc["S"], SS)
setc("M statements", stc["M"], SS)
intent = lines_of(lib.INTENT)
isrows = [x for x in intent if re.match(r"^\| IS-\d{3} \|", x)]
setc("IS rows", len(isrows), "c12 rule, recounted (intent-sources rows)")
setc("IS added", sum(1 for x in isrows if int(x[5:8]) >= 505), "recounted (rows IS-505 to IS-587)")

# 15.4 rows, Depends on, safeguards
r154 = lib.section_range(audit, "### 15.4 ")
rows154 = [c for _, c in lib.table_rows(audit, r154[0], r154[1]) if c and re.fullmatch(r"\d+", c[0])]
setc("15.4 rows", len(rows154), "recounted (AUDIT 15.4 table rows numbered in the first cell)")
dep_any = sorted(r["id"] for r in recs if "Depends on" in r["fields"] and
                 re.search(r"P7-S1(?:29|30|32)", r["fields"]["Depends on"][1]))
dep_blocks = sorted(r["id"] for r in recs if "Depends on" in r["fields"] and
                    re.match(r"^(?:[*][*])?P7-S1(?:29|30|32)\b", r["fields"]["Depends on"][1]))
dep_rows = sorted(k for k, v in ids.items() if v["kind"] == "row" and
                  re.search(r"Depends on: P7-S1(?:29|30|32)\b", audit[v["line"] - 1]))
dep = sorted(dep_blocks + dep_rows)
W("Record blocks whose 'Depends on' field mentions P7-S129, P7-S130 or P7-S132: %d %s" % (len(dep_any), dep_any))
W("  of these, the field begins with the item (the item is the dependency): %d %s" % (len(dep_blocks), dep_blocks))
W("  the others (the field begins 'none' and says why the item does not apply): %s" % sorted(set(dep_any) -
                                                                                           set(dep_blocks)))
W("MATCH table rows with 'Depends on: P7-S129/P7-S130/P7-S132': %d %s" % (len(dep_rows), dep_rows))
setc("depends", len(dep), "recounted (blocks whose 'Depends on' field begins with P7-S129, P7-S130 or P7-S132, and "
                          "MATCH rows with 'Depends on: P7-S1..')")
summ0, _ents0 = lib.parse_oir_a11(oir)
listed = {}
for k in ("A11-01", "A11-02", "A11-03", "A11-04", "A11-05"):
    cell = summ0[k][0][1]
    for rid in re.findall(lib.ID_RE, cell.split("records:", 1)[1] if "records:" in cell else ""):
        listed.setdefault(rid, []).append(k)
W("Records listed in the summary rows of A11-01 to A11-05: %d (each under one entry: %s) %s" % (
    len(listed), all(len(v) == 1 for v in listed.values()), sorted(listed)))
W("  listed and a 'Depends on' block naming an item: %s" % sorted(set(listed) & set(dep)))
W("  listed, not such a block: %s (results: %s)" % (sorted(set(listed) - set(dep)),
                                                    {k: ids.get(k, {}).get("result") for k in
                                                     sorted(set(listed) - set(dep))}))
W("  such a block, not listed: %s" % sorted(set(dep) - set(listed)))
for r in recs:
    if r["id"] in dep:
        ln_, txt = r["fields"]["Depends on"]
        W("  Depends on of %s (AUDIT line %d): %s" % (r["id"], ln_, clip(txt, 230)))
for k in sorted(set(listed) - set(dep)):
    v = ids.get(k)
    if v:
        W("  %s (%s, AUDIT line %d): %s" % (k, v["kind"], v["line"], clip(audit[v["line"] - 1], 230)))
setc("listed B00", len(listed), "recounted (record IDs in the summary rows of A11-01 to A11-05, after 'records:')")
sg = 0
for i in range(fs, fe):
    if "The twelve safeguards" in afr[i]:
        sg = len(re.findall(r"\"(\d{1,2})\. [A-Z]", afr[i]))
        W("B05 safeguards paragraph: AFR line %d, numbered titles %d" % (i + 1, sg))
setc("safeguards", sg, "recounted (numbered titles in the AFR B05 paragraph)")

# runs and rounds (D-53 text for the STUDY; D-54 text for the AUDIT)
d53 = "\n".join(dr[lib.section_range(dr, "## D-53 ")[0]:lib.section_range(dr, "## D-53 ")[1]])
runs = [int(x) for x in re.findall(r"\bruns? (\d+)(?: to | and )?(\d+)?", d53) for x in x if x]
rounds = [int(x) for x in re.findall(r"\bRounds? (\d+)(?: to (\d+))?", d53) for x in x if x]
setc("STUDY runs", max(runs), "D-53 text: highest run number named")
setc("STUDY rounds", max(rounds), "D-53 text: highest round number named")

W("")
W("COUNTED VALUES")
for k in sorted(C):
    W("  %s = %s [%s]" % (k, C[k], SRC[k]))
W("")

# ------------------------------------------------------------------ the table
T = []


def stated(where, line, pattern, keys, flags=0):
    """Find pattern on the line; each group is a stated value set against the counted value C[key]."""
    m = re.search(pattern, line, flags)
    if not m:
        T.append((where, "PATTERN NOT FOUND: " + pattern, "-", "-", "-", "NOT FOUND"))
        return
    for g, key in enumerate(keys, start=1):
        if key is None:
            continue
        sv = m.group(g)
        v = num(sv) if sv is not None else None
        cv = C.get(key, "?")
        if isinstance(cv, tuple):
            v = tuple(num(x) for x in m.group(g).split("|"))
        T.append((where, clip(m.group(0), 100), sv, cv, SRC.get(key, "?"), "EQUAL" if v == cv else "DIFFERENT"))


def tl(n):
    return tcr[n - 1]


def al(n):
    return afr[n - 1]


def ol(n):
    return oir[n - 1]


def dl(n):
    return dr[n - 1]


def find(lines, s, e, start_text):
    for i in range(s, e):
        if lines[i].startswith(start_text):
            return i + 1
    return None


ts, te = lib.section_range(tcr, "## A11 ")
L_SCOPE = find(tcr, ts, te, "| Scope |")
L_STATUS = find(tcr, ts, te, "| Status |")
L_STUDY = find(tcr, ts, te, "| STUDY |")
L_AUDIT = find(tcr, ts, te, "| AUDIT |")
L_ISSUES = find(tcr, ts, te, "| Issues raised with Rama |")
L_OPEN = find(tcr, ts, te, "| Open issues |")
L_ENTRIES = find(afr, fs, fe, "**Entries:")
L_BUILT = find(afr, fs, fe, "**How this section is built:")
cs_, ce_ = lib.section_range(afr, "### A11 counts")
os_, oe_ = lib.section_range(oir, "## A11 ")
L_OSRC = find(oir, os_, oe_, "**Source:")
L_ODISC = find(oir, os_, oe_, "**Discussion:")
d52 = lib.section_range(dr, "## D-52 ")
L_D52 = find(dr, d52[0], d52[1], "| Exact decision |")
L_D52R = find(dr, d52[0], d52[1], "| Rationale |")
d54 = lib.section_range(dr, "## D-54 ")
L_D54 = find(dr, d54[0], d54[1], "| Exact decision |")
d55 = lib.section_range(dr, "## D-55 ")
L_D55 = find(dr, d55[0], d55[1], "| Exact decision |")
d56 = lib.section_range(dr, "## D-56 ")
L_D56 = find(dr, d56[0], d56[1], "| Exact decision |")
L_D56R = find(dr, d56[0], d56[1], "| Rationale |")
W("Lines: TCR Scope %s, Status %s, STUDY %s, AUDIT %s, Issues raised %s, Open issues %s; AFR Entries %s, built %s, "
  "counts %d-%d; OIR Source %s, Discussion %s; DR D-52 %s/%s, D-54 %s, D-55 %s, D-56 %s/%s" % (
      L_SCOPE, L_STATUS, L_STUDY, L_AUDIT, L_ISSUES, L_OPEN, L_ENTRIES, L_BUILT, cs_ + 1, ce_, L_OSRC, L_ODISC,
      L_D52, L_D52R, L_D54, L_D55, L_D56, L_D56R))
W("")

# inherited items (TCR Scope and D-52 D2, D3)
TOPRX = (r"A01 (\d+), A02 (\d+), A03 (\d+), A04 (\d+), A05 (\d+), A06 (\d+), A07 none, A08 (\d+), A09 (\d+), "
         r"A10 (\d+)\)")
M1RX = r"\((\d+) ISSUE or UNKNOWN and (\d+) MATCH: A01 (\d+), A02 (\d+), A03 (\d+), A04 (\d+), A05 (\d+), A07 (\d+), " \
       r"A08 (\d+), A09 (\d+), A10 (\d+)\)"
for where, n in (("TCR %d Scope" % L_SCOPE, L_SCOPE), ("DR %d D-52" % L_D52, L_D52)):
    line = tcr[n - 1] if where.startswith("TCR") else dr[n - 1]
    stated(where, line, r"own side of (\d+) inherited items", ["L1+L2"])
    stated(where, line, r"the (\d+) items of the A11 owner rows", ["L1"])
    m = re.search(TOPRX, line)
    if m:
        sv = tuple(int(x) for x in m.groups())
        cv = tuple(v for t, v in zip(TOP, C["L1 by topic"]) if t != "A07")
        T.append((where, clip(m.group(0), 100), "A01..A10 (A07 none)", "%s / A07 %d" % (cv, C["L1 by topic"][6]),
                  SRC["L1 by topic"], "EQUAL" if sv == cv and C["L1 by topic"][6] == 0 else "DIFFERENT"))
    stated(where, line, r"and (nine) items that A10 disposed of as pointers", ["L2"])
    stated(where, line, r"own side of the (\d+) AUDIT records of A01 to A10", ["M1"])
    m = re.search(M1RX, line)
    if m:
        sv = tuple(int(x) for x in m.groups()[2:])
        cv = tuple(v for t, v in zip([t for t in TOP if t != "A06"], C["M1 by topic"]))
        T.append((where, clip(m.group(0), 100), "%s ISSUE/UNKNOWN, %s MATCH" % (m.group(1), m.group(2)),
                  "%d, %d" % (C["M1 ISSUE/UNKNOWN"], C["M1 MATCH"]), SRC["M1 ISSUE/UNKNOWN"],
                  "EQUAL" if (int(m.group(1)), int(m.group(2))) == (C["M1 ISSUE/UNKNOWN"], C["M1 MATCH"])
                  else "DIFFERENT"))
        T.append((where, "M1 by topic (A06 not named)", str(sv), str(cv), SRC["M1 by topic"],
                  "EQUAL" if sv == cv else "DIFFERENT"))
    stated(where, line, r"the (six) Audit Findings Register rows that name A11", ["M2"])

# TCR Status
s = tl(L_STATUS)
w = "TCR %d Status" % L_STATUS
stated(w, s, r"the (\d+) ISSUE findings in the themed batches", ["ISSUE"])
stated(w, s, r"Audit Findings Register, A11 section, (\d+) entries, every ISSUE entry pending", ["AFR rows"])
stated(w, s, r"all (five) OPEN", ["items B00"])
for p, qrx, qkeys in (
        ("AU1", r"the (eight) intent questions of part AU1 answered OPEN", ["questions AU1"]),
        ("AU2", r"the (six) intent questions of part AU2 and its (two) contested KNOWN DEFECT readings",
         ["questions AU2", "readings AU2"]),
        ("AU3", r"the (nine) questions of part AU3 answered OPEN", ["questions AU3"]),
        ("AU4", r"the (five) questions of part AU4 and the contested KNOWN DEFECT reading R-3", ["questions AU4"]),
        ("AU5", r"the (seven) questions of part AU5 and the contested KNOWN DEFECT readings", ["questions AU5"]),
        ("AU6", r"the (four) intent questions of part AU6 and its (three) recall questions",
         ["intent AU6", "recall AU6"]),
        ("AU7", r"the (eight) intent questions of part AU7 and, beside AU7-Q4, part AU1's recall question",
         ["intent AU7"])):
    stated(w, s, qrx, qkeys)
    stated(w, s, r"the (\d+) %s ISSUE findings given T1 in (\w+) treatment groups" % p, ["ISSUE " + p, "groups " + p])
stated(w, s, r"the (twelve) safeguards of its B05 briefing", ["safeguards"])

# TCR STUDY and AUDIT fields
s = tl(L_STUDY)
w = "TCR %d STUDY" % L_STUDY
stated(w, s, r"(\d+) helper runs in (\d+) rounds", ["STUDY runs", "STUDY rounds"])
stated(w, s, r"([\d,]+) statements \((\d+) carried as written, (\d+) in corrected form, (\d+) added at check\)",
       ["statements", None, None, "M statements"])
m = re.search(r"\((\d+) carried as written, (\d+) in corrected form", s)
if m:
    T.append((w, "carried as written + in corrected form", "%s + %s = %d" % (m.group(1), m.group(2),
                                                                          int(m.group(1)) + int(m.group(2))),
              C["S statements"], SS + " (S statements; 164 not counted apart)",
              "EQUAL" if int(m.group(1)) + int(m.group(2)) == C["S statements"] else "DIFFERENT"))
s = tl(L_AUDIT)
w = "TCR %d AUDIT" % L_AUDIT
stated(w, s, r"(\d+) allocated items in (seven) parts", ["allocated", None])
stated(w, s, r"Results: (\d+) records \(ISSUE (\d+), UNKNOWN / NOT ESTABLISHED (\d+), MATCH (\d+)\)",
       ["records", "ISSUE", "UNKNOWN", "MATCH"])
stated(w, s, r"KNOWN DEFECT given (\d+), contested (\d+) \([^)]*\), considered and not given (\d+)",
       ["KD given", "KD contested", "KD considered and not given"])
stated(w, s, r"every one of the (\d+) coverage keys", ["keys"])
stated(w, s, r"the (\d+) conflicts and open points", ["15.4 rows"])
stated(w, s, r"(\d+) intent-source rows added", ["IS added"])

# TCR Issues raised with Rama: per batch
s = tl(L_ISSUES)
w = "TCR %d Issues raised" % L_ISSUES
stated(w, s, r"Step 8, batch B00, 17-Dec-2026: the (five) sub-questions of the STUDY's (three) items",
       ["items B00", None])
BRX = re.compile(r"batch (B\d\d) \(([^()]*?); (\d+) findings in (\w+) treatment groups?([^()]*)\)")
for m in BRX.finditer(s):
    b = m.group(1)
    tail = m.group(5)
    q = 0
    for x in re.finditer(r"\b(\w+) (?:intent |recall )?questions?\b", tail):
        if num(x.group(1)) is not None and x.group(1).lower() not in ("a", "an"):
            q += num(x.group(1))
    if "part AU1's recall question" in tail:
        q += 1
    rd = 0
    mm = re.search(r"(\w+) contested KNOWN DEFECT readings", tail)
    if mm and num(mm.group(1)):
        rd = num(mm.group(1))
    elif "contested KNOWN DEFECT reading" in tail:
        rd = len(re.findall(r"R-\d of", tail))
    for label, sv, key in (("findings", m.group(3), "findings " + b), ("groups", m.group(4), "groups " + b),
                           ("questions", str(q), "questions " + b), ("readings", str(rd), "readings " + b)):
        cv = C.get(key, 0)
        T.append((w + " " + b, "%s: %s" % (label, clip(m.group(0), 80) if label == "findings" else "(same)"),
                  sv, cv, SRC.get(key, S4), "EQUAL" if num(sv) == cv else "DIFFERENT"))
for p, rx, keys in (("AU1", r"Rama answered the (eight) intent questions OPEN and chose T1 for the (nine) groups",
                     ["questions AU1", "groups AU1"]),
                    ("AU2", r"Rama answered the (six) intent questions and the (two) readings OPEN and chose T1 for "
                            r"the (thirteen) groups", ["questions AU2", "readings AU2", "groups AU2"]),
                    ("AU3", r"Rama answered the (nine) questions OPEN and chose T1 for the (thirteen) groups",
                     ["questions AU3", "groups AU3"]),
                    ("AU4", r"Rama answered the (five) questions and the reading OPEN and chose T1 for the "
                            r"(thirteen) groups", ["questions AU4", "groups AU4"]),
                    ("AU5", r"Rama answered the (seven) questions and the (two) readings OPEN and chose T1 for the "
                            r"(twelve) groups", ["questions AU5", "readings AU5", "groups AU5"]),
                    ("AU6", r"Rama answered the (seven) questions OPEN and chose T1 for the (twelve) groups",
                     ["questions AU6", "groups AU6"]),
                    ("AU7", r"Rama answered the (nine) questions OPEN and chose T1 for the (eight) groups",
                     ["questions AU7", "groups AU7"])):
    stated(w + " " + p, s, rx, keys)
agreed = re.findall(r"Audit Findings Register, A11 section, (\d+) entries AGREED", s)
T.append((w, "'Audit Findings Register, A11 section, <n> entries AGREED', per part in order",
          ", ".join(agreed), ", ".join(str(C["ISSUE " + p]) for p in lib.PARTS), SR,
          "EQUAL" if [int(x) for x in agreed] == [C["ISSUE " + p] for p in lib.PARTS] else "DIFFERENT"))
stated(w, s, r"the (seven) records observations of D-55 \(2\), (seven) further records observations",
       ["B22 A", "B22 B"])

# TCR Open issues
s = tl(L_OPEN)
w = "TCR %d Open issues" % L_OPEN
stated(w, s, r"the (five) sub-questions of the STUDY's (three) items", ["items B00", None])
stated(w, s, r"the (eight) intent questions of part AU1", ["questions AU1"])
stated(w, s, r"the (six) intent questions of part AU2 and the (two) contested", ["questions AU2", "readings AU2"])
stated(w, s, r"the (nine) questions of part AU3, (five) of them confirmation questions",
       ["questions AU3", "confirmation AU3"])
stated(w, s, r"the (five) intent questions of part AU4", ["questions AU4"])
stated(w, s, r"the (seven) intent questions of part AU5", ["questions AU5"])
stated(w, s, r"the (four) intent questions of part AU6", ["intent AU6"])
stated(w, s, r"its (three) recall questions on the UNKNOWN", ["recall AU6"])
stated(w, s, r"the (eight) intent questions of part AU7", ["intent AU7"])
m = re.search(r"Owner field names A11 \(([^)]*)\), and the (three) that mention A11 in other fields \(([^)]*)\)", s)
if m:
    lst = re.findall(r"A\d\d-\d\d", m.group(1))
    lst2 = re.findall(r"A\d\d-\d\d", m.group(3))
    T.append((w, "earlier topics' entries whose Owner field names A11 (listed)", str(len(lst)), len(c_owner), S25,
              "EQUAL" if lst == c_owner else "DIFFERENT (lists: %s)" % sorted(set(lst) ^ set(c_owner))))
    T.append((w, "the three that mention A11 in other fields (listed)", "%s (%d listed)" % (m.group(2), len(lst2)),
              len(c_ref), S25, "EQUAL" if lst2 == c_ref and num(m.group(2)) == len(c_ref) else "DIFFERENT"))

# AFR header and counts
s = al(L_ENTRIES)
w = "AFR %d Entries" % L_ENTRIES
stated(w, s, r"Entries[:][*][*] (\d+), proposed: (\d+) ISSUE-category items and (\d+) UNKNOWN",
       ["AFR rows", "ISSUE", "UNKNOWN"])
m = re.search(r"ISSUE (\d+), (\d+), (\d+), (\d+), (\d+), (\d+) and (\d+); UNKNOWN / NOT ESTABLISHED (\d+), (\d+), "
              r"(\d+), (\d+), (\d+), (\d+) and (\d+)\)", s)
if m:
    sv = tuple(int(x) for x in m.groups())
    cv = tuple(C["ISSUE " + p] for p in lib.PARTS) + tuple(C["UNKNOWN " + p] for p in lib.PARTS)
    T.append((w, clip(m.group(0), 100), str(sv), str(cv), SR, "EQUAL" if sv == cv else "DIFFERENT"))
m = re.search(r"\(((?:[A-Z]{2}-\d{2}, )+[A-Z]{2}-\d{2} and [A-Z]{2}-\d{2})\), as classified", s)
if m:
    lst = re.findall(r"[A-Z]{2}-\d{2}", m.group(1))
    T.append((w, "UNKNOWN IDs listed", "%d" % len(lst), len(unk_ids), SR,
              "EQUAL" if sorted(lst) == unk_ids else "DIFFERENT"))
stated(w, s, r"contested readings: (\d+)", ["KD contested"])
stated(w, s, r"Not entered: the (\d+) MATCH items", ["MATCH"])
s = al(L_BUILT)
w = "AFR %d built" % L_BUILT
per = re.findall(r"the (\d+) (AU\d) ISSUE entries", s)
T.append((w, "'the <n> AU<k> ISSUE entries', per part", ", ".join("%s %s" % (p, n) for n, p in per),
          ", ".join("%s %d" % (p, C["ISSUE " + p]) for p in lib.PARTS), SR,
          "EQUAL" if [(p, int(n)) for n, p in per] == [(p, C["ISSUE " + p]) for p in lib.PARTS] else "DIFFERENT"))
stated(w, s, r"(three) records give no separate evidence field", ["no evidence field"])
for i in range(cs_, ce_):
    s = afr[i]
    w = "AFR %d counts" % (i + 1)
    if s.startswith("| ISSUE |"):
        stated(w, s, r"\| ISSUE \| (\d+) \(KNOWN DEFECT: none given; (\d+) contested readings", ["ISSUE",
                                                                                            "KD contested"])
        stated(w, s, r"treatment AGREED for (\d+)", ["AFR AGREED"])
        stated(w, s, r"pending for (\d+)", ["AFR pending"])
    elif s.startswith("| UNKNOWN"):
        stated(w, s, r"\| UNKNOWN / NOT ESTABLISHED \| (\d+)", ["UNKNOWN"])
    elif s.startswith("| **Entries**"):
        stated(w, s, r"[*][*](\d+)[*][*]", ["AFR rows"])

# OIR Source and Discussion
s = ol(L_OSRC)
w = "OIR %d Source" % L_OSRC
stated(w, s, r"(\d+) entries: A11-01 to A11-05", ["OIR entries"])
src_batch = {}
for m in re.finditer(r"((?:A11-\d\d(?: to A11-\d\d)?(?:,? and |, )?)+) \((?:batch (B\d\d)|Claude's process)", s):
    b = m.group(2) or "after B22"
    for a, z in re.findall(r"A11-(\d\d)(?: to A11-(\d\d))?", m.group(1)):
        for x in range(int(a), int(z or a) + 1):
            src_batch["A11-%02d" % x] = b
reg_batch = {}
for k, (cells, ln) in summ.items():
    mm = re.search(r"batch (B\d\d)", cells[2] if len(cells) > 2 else "")
    reg_batch[k] = mm.group(1) if mm else "-"
diff = sorted(k for k in summ if src_batch.get(k) != reg_batch.get(k) and not (k == "A11-84"))
T.append((w, "entries per batch in the Source line, against each entry's summary row", "%d entries named" %
          len(src_batch), "%d summary rows" % len(summ), "recounted (OIR A11 summary 'Raised with Rama' cell)",
          "EQUAL" if not diff and len(src_batch) == len(summ) else "DIFFERENT %s" % diff[:10]))
s = ol(L_ODISC)
w = "OIR %d Discussion" % L_ODISC
stated(w, s, r"raise the AUDIT's (\d+) ISSUE findings by theme, with the AUDIT's (\d+) draft questions",
       ["ISSUE", "draft questions"])
stated(w, s, r"The (\d+) UNKNOWN / NOT ESTABLISHED records are kept apart", ["UNKNOWN"])
stated(w, s, r"the (\d+) records whose \"Depends on\" field names one of the items", ["depends"])
for m in re.finditer(r"each of (\w+) treatment groups of the (\d+) (AU\d) ISSUE findings", s):
    p = m.group(3)
    for sv, key in ((m.group(1), "groups " + p), (m.group(2), "ISSUE " + p)):
        T.append((w + " " + p, clip(m.group(0), 100), sv, C[key], SRC[key],
                  "EQUAL" if num(sv) == C[key] else "DIFFERENT"))
stated(w, s, r"the (seven) records observations of D-55 \(2\) \(AUDIT 13.2", ["B22 A"])
stated(w, s, r"(seven) further records observations held during the discussion", ["B22 B"])
stated(w, s, r"the (four) Revision 1 resolutions of AUDIT 15.4 rows 1 to 4", ["B22 C"])

# Decision Register
s = dl(L_D52)
w = "DR %d D-52" % L_D52
stated(w, s, r"\((\d+) helper runs in (\d+) rounds\)", ["STUDY runs", "STUDY rounds"])
m = re.search(r"seven of D-49's eleven items \(([^)]*)\)", s)
if m:
    n_ = len(re.findall(r"\b[A-Z]{2}-\d{2}\b", m.group(1)))
    T.append((w, "seven of D-49's eleven items (listed)", "seven", n_, "counted here (IDs listed in the brackets)",
              "EQUAL" if n_ == 7 else "DIFFERENT"))
s = dl(L_D52R)
w = "DR %d D-52 Rationale" % L_D52R
stated(w, s, r"and (\d+) AUDIT records whose Owner text names A11", ["M1"])
s = dl(L_D54)
w = "DR %d D-54" % L_D54
stated(w, s, r"Before the fieldwork, (\d+) items", ["allocated"])
stated(w, s, r"the (\d+) points for the AUDIT of the STUDY", ["keys A"])
stated(w, s, r"the (\d+) inherited items and records of D-52 D2 and D3 \((\d+) L1, (\d+) L2, (\d+) M1 and (\d+) M2\)",
       ["B keys", "L1", "L2", "M1", "M2"])
stated(w, s, r"the (\d+) UNKNOWN items A11-U-01 to A11-U-18", ["UNKNOWN items"])
stated(w, s, r"the (\d+) Open Issues Register entries whose Owner field names A11, in part AU7, the (\d+) entries that "
             r"mention A11 in another field and (\d+) false match", ["OIR owner", "OIR mention", "OIR false"])
stated(w, s, r"Every one of the (\d+) functions and methods", ["keys E"])
m = re.search(r"(Sixteen) runs in (ten) rounds of read-only helpers[^:]*: (.*?); each checker", s)
if m:
    rnds = [x.strip() for x in m.group(3).split(";")]
    nruns = sum(2 if re.search(r"\b(?:writers|checkers)\b", x) else 1 for x in rnds)
    T.append((w, "Sixteen runs in ten rounds (the rounds listed after the colon)", "%s / %s" % (m.group(1), m.group(2)),
              "%d / %d" % (nruns, len(rnds)), "counted here (the rounds listed in D-54 (1); 'writers'/'checkers' = 2)",
              "EQUAL" if (nruns, len(rnds)) == (16, 10) else "DIFFERENT"))
    for where, line in (("TCR %d AUDIT" % L_AUDIT, tl(L_AUDIT)),):
        mm = re.search(r"All (sixteen) helper runs", line)
        if mm:
            T.append((where, "All sixteen helper runs", mm.group(1), nruns, "D-54 (1) rounds as above",
                      "EQUAL" if num(mm.group(1)) == nruns else "DIFFERENT"))
stated(w, s, r"every one of the STUDY's ([\d,]+) statements", ["statements"])
s = dl(L_D55)
w = "DR %d D-55" % L_D55
stated(w, s, r"Records observations: the (seven) observation", ["B22 A"])
s = dl(L_D56)
w = "DR %d D-56" % L_D56
stated(w, s, r"the (\d+) KNOWN DEFECT category occurrences of the AUDIT's section 14.2 with its (\d+) ISSUE and "
             r"UNKNOWN", ["KD blocks", "ISSUE+UNKNOWN"])
s = dl(L_D56R)
w = "DR %d D-56 Rationale" % L_D56R
stated(w, s, r"\((\d+) AUDIT records, (\d+) Audit Findings Register entries, (\d+) A11 entries of the Open Issues "
             r"Register before this commit, (\d+) inherited items\)", ["records", "AFR rows", "OIR entries before",
                                                                      "B keys"])

W("COUNT TABLE: where stated | stated text | stated value | counted value | source of the count | result")
for t in T:
    W("  %s | %s | %s | %s | %s | %s" % t)
W("")
res_c = collections.Counter(t[5].split()[0] for t in T)
W("Rows: %d; %s" % (len(T), dict(sorted(res_c.items()))))
W("KNOWN DEFECT classes over the 208 ISSUE and UNKNOWN blocks (for C15): %s" % dict(sorted(kd208.items())))
W("KNOWN DEFECT classes over all 212 blocks: %s" % dict(sorted(kd.items())))
p = out.close()
print("wrote", p)
