"""Writes the exact list of the items that A14 inherits. Usage: python3 -I -B make_inherited.py CLONE OUTFILE HH:MM"""
import re, sys, textwrap
sys.path.insert(0, "/home/user/a14/open/tools"); root, OUT, HM = sys.argv[1:4]; sys.argv = ["x", root, "A14"]
import owntext, rows as R, final_c as F
R.root = root; owntext.root = root
R.TW = root + "/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"; R.REG = root + "/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
P = re.compile(r"\bA14\b"); A = R.afr(); W = owntext.run(); OWN = R.own("A14"); H = F.handed()
import glob
def audit_row(t, x):
    f = glob.glob(R.TW + f"*/{t}_AUDIT_20*.md")[0]
    for n, l in enumerate(open(f, encoding="utf-8"), 1):
        if l.startswith("|"):
            c = R.cells(l)
            if c and c[0].strip("`* ") == x and len(c) >= 5: return n, c
        m = re.match(rf"#+ +(?:\d[\d.]* +)?[`*]*{x}\b[^A-Za-z]*(.*)", l)
        if m: return n, [x, m.group(1)]
    return None
def result(t, x):
    a = A.get((t, x))
    if a:
        k = re.split(r"[;.,:(]| with ", a[10])[0].strip(); return k, a[14].split(";")[0].split("(")[0].strip()[:70], a[3]
    n, c = audit_row(t, x)
    res = next((y for y in c if re.match(r"\**(MATCH|ISSUE|UNKNOWN|MERGED[^|]*)", y)), "")
    return (re.match(r"\**(MATCH|ISSUE|UNKNOWN|MERGED[^|]*)", res).group(1) if res else "see AUDIT"), "not in the Audit Findings Register", c[1] if not re.match(r"\d", c[1]) or len(c) < 4 else c[2]
def part(t, x):
    if x not in W[t]: return "does not name A14 (only the " + ("handoff table" if t == "A11" else "owner row") + " does)"
    s = re.sub(r"^[-* ]*Owner:?\**:?\s*|^\[[^\]]*\] ", "", W[t][x][1])
    segs = [q.strip(" .") for q in re.split(r";|\. ", s) if P.search(q)]
    return "; ".join(segs)[:260]
def kind(t, x):
    if x not in W[t]: return "H"
    s = re.sub(r"^[-* ]*Owner:?\**:?\s*|^\[[^\]]*\] ", "", W[t][x][1])
    first = re.search(r"\bA\d\d\b", s).group(0)
    if first == "A14": return "D"
    return "P" if re.search(r"pointer|cross-reference only|cited|interfaces?\b|delivery, contract\)|\(contract\)|call side|unchanged\)|none here", part(t, x)) else "S"
def show(t, x):
    k, st, ti = result(t, x); w = W[t].get(x)
    ln = f"AUDIT L{w[0]}" if w else (f"AUDIT L{audit_row(t, x)[0]}" if audit_row(t, x) else "")
    out = textwrap.wrap(f"{x} [{kind(t, x)}] {k} | {st} | {ti}", 176, initial_indent="    ", subsequent_indent="        ")
    out += textwrap.wrap(f"A14's part in the Owner text: {part(t, x)} ({ln})", 176, initial_indent="        ", subsequent_indent="        ")
    return out
L = []; cnt = {}
for t, v in OWN.items():
    n = sum(len(re.findall(r"[A-Z]{1,3}-?\d+[a-z]?", (c[-1] if t in ("A12", "A13", "A16", "A17") else " ".join(c[1:])).split("; AUDIT")[0])) if t not in ("A09", "A10") else 4 for ln, c in v)
    cnt[t] = n; ids = sorted(H[t], key=lambda x: (x.split("-")[0], 0)) if 0 else None
    raw = " ".join(c[-1] if t in ("A12", "A13", "A16", "A17") else (c[1] if t == "A10" else " ".join(c[1:])) for ln, c in v)
    if t == "A20": raw = v[0][1][-1]
    order = list(dict.fromkeys(re.findall(r"[A-Z]{1,3}-?\d+[a-z]?", raw)))
    L += ["", f"  {t}: record line {v[0][0]}: {n} entries" + (" (13 AUDIT records: C23 stands twice, whole and for its parts (e) and (g))" if t == "A01" else "") + (" (and a pointer to AUDIT section 7.6)" if t == "A20" else "")]
    for x in order: L += show(t, x)
assert sum(cnt.values()) == 104, cnt
S1 = "\n".join(L)
a11 = "FP-13 RQ-22 RQ-48 SB-16 SB-01 SB-27 SB-45 XF-10 XF-32 XF-51 XF-60 XF-61 GT-40 GT-50 GT-13 GT-16 GT-21 GT-24 SH-15 LC-08".split()
S11 = "\n".join(y for x in a11 for y in show("A11", x))
fal = {"Q23", "B-34", "B-093"}; C = {t: [x for x in r if x not in H.get(t, set()) and x not in fal] for t, r in W.items()}
nC = sum(map(len, C.values())); assert nC == 46, nC
SC = "\n".join([f"\n  {t}: {len(v)}\n" + "\n".join(y for x in v for y in show(t, x)) for t, v in C.items() if v])
oir = open(R.REG + "OPEN_ISSUES_REGISTER_2026-11-05.md", encoding="utf-8").read(); O, OM = [], []
for b in re.findall(r"### (A\d\d-\d+ — .*?)(?=\n### |\n## |\Z)", oir, re.S):
    f = {R.cells(l)[0]: R.cells(l)[1] for l in b.split("\n") if l.startswith("|") and len(R.cells(l)) == 2}
    if P.search(f.get("Owner", "")): O.append((b.split("\n")[0], f))
assert len(O) == 15, len(O); SO = []
for h, f in O:
    SO += textwrap.wrap(h, 176, initial_indent="    ", subsequent_indent="        ")
    q = f.get("Question or discrepancy", ""); st = re.sub(r"\s*\((?:Rama|10-|11-|06-).*?\)", "", f["Status"])
    SO += textwrap.wrap("Question: " + q, 176, initial_indent="        ", subsequent_indent="        ")
    SO += textwrap.wrap("Status: " + f["Status"], 176, initial_indent="        ", subsequent_indent="        ")
    SO += textwrap.wrap("Owner: " + f["Owner"], 176, initial_indent="        ", subsequent_indent="        ")
AF = [(k, c) for k, c in A.items() if any(P.search(x) for x in c)]; assert len(AF) == 15, len(AF)
HD = "Finding ID,Component,Area and flow,Finding,Issue category,AUDIT record,Intended behaviour,Code path,Actual behaviour,Evidence,Classification,Severity or impact,Raised with Rama,Treatment,Status".split(",")
lines = {}; sec = None
for n, l in enumerate(open(R.REG + "AUDIT_FINDINGS_REGISTER_2026-11-06.md", encoding="utf-8"), 1):
    m = re.match(r"## (A\d\d) ", l); sec = m.group(1) if m else sec
    if l.startswith("|") and (sec, R.cells(l)[0]) in A and len(R.cells(l)) == 15: lines[(sec, R.cells(l)[0])] = n
SA = []
for k, c in AF:
    w = "; ".join(HD[i] for i, x in enumerate(c) if P.search(x)); g = "group (a)" if k[1] in H.get(k[0], ()) and k[0] != "A11" else "A11 handoff" if k[1] in H["A11"] and k[0] == "A11" else "group (d)"
    SA += textwrap.wrap(f"{k[0]} {k[1]} (register line {lines[k]}; also in {g}) | A14 stands in: {w} | status: {c[14][:80]} | {c[3]}", 176, initial_indent="    ", subsequent_indent="        ")
import collections
K = collections.Counter(kind(t, x) for t in OWN for x in H[t]); KA = collections.Counter(kind("A11", x) for x in a11); KC = collections.Counter(kind(t, x) for t, v in C.items() for x in v)
print("kinds", K, KA, KC, cnt, nC)
open(OUT, "w", encoding="utf-8").write(f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A14 OPENING: THE EXACT LIST OF INHERITED ITEMS, FOR CHATGPT
Date: 24-Dec-2026, {HM} IST
From: Claude (Opus 5.6), for ChatGPT (through Rama)
Source: the approved RECONCILED TOPIC RECORDS, AUDITs and registers of algocore_system at main = 3bca834781b41ec4bb2bbf5c31d18292a0b0c551, read by
program and checked with a second, independent program and by hand. No old-system file was read for it.

HOW TO READ IT
- The groups overlap. They are not added into a grand total.
- Every item keeps its owner, ID, classification, status and treatment. Nothing is reopened, answered, re-classified or transferred.
- Each line: ID [kind] result | treatment status | title. Then what the AUDIT's own Owner text gives A14, and its line in the AUDIT.
- [kind] is read from the Owner text's wording only and decides nothing:
    D  A14 is named first or alone: A14 owns a part directly.
    S  A14 is named after another topic, with a part of its own: shared; A14 examines its part.
    P  A14 is named as a pointer, a contract or an interface: a cross-reference only.
    H  The Owner text does not name A14; only the record's owner row or handoff table does.

1. GROUP (a): THE A14 OWNER ROWS OF THE APPROVED RECORDS: 104 ENTRIES IN 14 RECORDS
The start count of 93 was too low. The program behind it did not read the A09 and A10 rows, whose IDs stand in another layout, and missed three IDs of
A01 (C5, C10e, C36d). So the A09 and A10 rows are NOT empty: they hold four entries each. A08 leaves nothing to A14 (its AUDIT, section 12, says so).
A11 has no owner row of this form; its handoffs are in section 2.
{S1}

2. GROUP (a), A11: THE HANDOFFS OF THE A11 AUDIT, SECTION 13.1: 20 RECORDS
{S11}

3. GROUP (b): THE 15 OPEN ISSUES REGISTER ENTRIES WHOSE OWNER FIELD NAMES A14
All 15 IDs of the request are confirmed. In all 15 the history question is OPEN, by Rama's own answer or for want of one; the treatment is agreed in
three (A01-05, A01-10 and A02-14) and agreed in part in the other twelve. None is asked again.
{chr(10).join(SO)}

4. GROUP (c): THE 15 AUDIT FINDINGS REGISTER ROWS THAT NAME A14
{chr(10).join(SA)}
    Besides these rows, the register's treatment-decision paragraphs name A14 in several places; the STUDY's ledger lists them.

5. GROUP (d): AUDIT RECORDS WHOSE OWNER TEXT NAMES A14, WITH NO SUCH HANDOFF: {nC} ON THE COUNT AT THIS OPENING
{SC}
    Checked and left out, because the Owner text is not theirs: A01 B-34 (a limits paragraph near it), A11 B-093 (a quotation of A10 AS-11).

6. OTHER MENTIONS OF A14 (CROSS-REFERENCES ONLY)
    - Open Issues Register, fields other than Owner: A09-62, A09-63 and A11-58 (Evidence); A03-45, already in section 3 (Next action and Resolution too);
      A13-01 to A13-06 only by the range "A01 to A20".
    - Two of the five mentions that the start count gave are not mentions of the topic: A08-36 does not name A14, and in A09-12 "item A14" is an item of a
      question batch.
    - A03-45: Rama's agreed Phase 2 input on an end-of-day operational report is carried to A16 and A14 and is "not to be raised again" (A03 record).
    - A03 record: the question on Telegram and the alert files is A14's (P08a-S177 of the A03 STUDY). A05 record: the notifier belongs to A14, not to A15.
    - The STUDY's inherited-items ledger completes this section by reading every line of the approved records that names A14 or its files.

END
""")
