"""Writes the complete inherited list in parts that stay under a reading limit. Usage: python3 -I -B make_inherited_rev1.py CLONE OUTDIR HH:MM"""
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
    return (re.match(r"\**(MATCH|ISSUE|UNKNOWN|MERGED[^|]*)", res).group(1) if res else "see AUDIT"), "no register row", c[1] if not re.match(r"\d", c[1]) or len(c) < 4 else c[2]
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

import collections
LIM = 11450
def clean(q):
    q = q.strip(" .,")
    if q.count("(") > q.count(")"): q += ")"
    if q.count(")") > q.count("(") and q.endswith(")"): q = q[:-1]
    return q
def short_part(t, x):
    s0 = re.sub(r"^[-* ]*Owner:?\**:?\s*|^\[[^\]]*\] ", "", W[t][x][1]); out = []
    for q in re.split(r";|\. ", s0):
        if P.search(q): out += [clean(z) for z in re.split(r", (?=A\d\d\b)", q) if P.search(z)]
    return "; ".join(dict.fromkeys(out))
lines = {}; sec = None
for n, l in enumerate(open(R.REG + "AUDIT_FINDINGS_REGISTER_2026-11-06.md", encoding="utf-8"), 1):
    m = re.match(r"## (A\d\d) ", l); sec = m.group(1) if m else sec
    if l.startswith("|"):
        c = R.cells(l)
        if len(c) == 15 and (sec, c[0]) in A: lines[(sec, c[0])] = n
def show(t, x):
    k, st, ti = result(t, x); w = W[t].get(x); n = w[0] if w else audit_row(t, x)[0]
    p = "A14 not named" if kind(t, x) == "H" else short_part(t, x)
    return f"{x} [{kind(t, x)}] {k} | {st} | {ti.replace(" (ISSUE)", "")} | {p} | AUDIT L{n}"
B = []   # blocks: (section title, [lines])
total = 0; ID = r"[A-Z]{1,3}-?\d+[a-z]?"
for t, v in OWN.items():
    raw = " ".join(c[-1] if t in ("A12", "A13", "A16", "A17") else (c[1] if t == "A10" else " ".join(c[1:])) for ln, c in v)
    if t == "A20": raw = v[0][1][-1].split("; AUDIT")[0]
    allx = re.findall(ID, raw); order = list(dict.fromkeys(allx)); n = len(allx); total += n
    note = " (C23 stands twice in the row, whole and for its parts (e) and (g): 13 AUDIT records)" if t == "A01" else " (the row also points to AUDIT section 7.6)" if t == "A20" else ""
    B.append(("a", f"{t}, record line {v[0][0]}: {n} entries{note}", [show(t, x) for x in order]))
assert total == 104, total
a11 = "FP-13 RQ-22 RQ-48 SB-16 SB-01 SB-27 SB-45 XF-10 XF-32 XF-51 XF-60 XF-61 GT-40 GT-50 GT-13 GT-16 GT-21 GT-24 SH-15 LC-08".split(); assert len(set(a11)) == 20
B.append(("a11", "A11 AUDIT, section 13.1 (its lines 12140 to 12146): 20 records", [show("A11", x) for x in a11]))
oir = open(R.REG + "OPEN_ISSUES_REGISTER_2026-11-05.md", encoding="utf-8").read()
short = {R.cells(l)[0]: R.cells(l)[3] for l in oir.split("\n") if l.startswith("| A") and len(R.cells(l)) == 4}
O = []
for b in re.findall(r"### (A\d\d-\d+ — .*?)(?=\n### |\n## |\Z)", oir, re.S):
    f = {R.cells(l)[0]: R.cells(l)[1] for l in b.split("\n") if l.startswith("|") and len(R.cells(l)) == 2}
    if P.search(f.get("Owner", "")):
        i = f["Issue ID"]; ow = f["Owner"]; q = f.get("Question or discrepancy", "")
        ow = ow.replace("Rama answers; Claude records. ", ""); st = short[i]
        if len(ow) > 600: ow = "J-18 part: A03 (parts D and N for the mechanism); A16 (heartbeat helper); A14 (sentinel delivery); the other seven records' parts name no A14."; assert i == "A03-11"
        st = "S" if st.startswith("History: OPEN QUESTION (Rama answered OPEN") and st.endswith("treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details)") else st
        O.append((i, f"{b.split(chr(10))[0]} | Question: {q} | Status: {st} | Owner: {ow}"))
assert len(O) == 15; tcr = open(R.REG + "TOPIC_COMPLETION_REGISTER_2026-11-04.md", encoding="utf-8").read() if 0 else open("/home/user/a14/open/built/TOPIC_COMPLETION_REGISTER_2026-11-04.md", encoding="utf-8").read()
e = tcr[tcr.index("## A14 "):]; e = e[:e.index("\n## ", 5)]; names = re.findall(r"A\d\d-\d+", next(l for l in e.split("\n") if l.startswith("| Open issues")))
assert sorted(names) == sorted(i for i, _ in O), "OIR ids differ from the TCR entry"
B.append(("b", "Open Issues Register, Owner field names A14: 15 entries", [x for _, x in O]))
HD = "Finding ID,Component,Area and flow,Finding,Issue category,AUDIT record,Intended behaviour,Code path,Actual behaviour,Evidence,Classification,Severity or impact,Raised with Rama,Treatment,Status".split(",")
AF = [(k, c) for k, c in A.items() if any(P.search(x) for x in c)]; assert len(AF) == 15
SA = []
for k, c in AF:
    g = "the A11 handoffs" if k[0] == "A11" and k[1] in a11 else "group (a)" if k[1] in H.get(k[0], ()) else "group (d)"
    SA.append(f"{k[0]} {k[1]} | {re.split('[;.,:(]| with ', c[10])[0].strip()} | {c[14][:60]} | A14 stands in: {'; '.join(HD[i] for i, x in enumerate(c) if P.search(x))} | {c[3].replace(' (ISSUE)', '')} | register line {lines[k]} | also in {g}"); assert len(c[14]) <= 60
B.append(("c", "Audit Findings Register rows that name A14: 15 rows", SA))
fal = {"Q23", "B-34", "B-093"}; C = {t: [x for x in r if x not in H.get(t, set()) and x not in fal] for t, r in W.items()}
nC = sum(map(len, C.values())); assert nC == 46
for t, v in C.items():
    if v: B.append(("d", f"{t}: {len(v)}", [show(t, x) for x in v]))
T = {"a": "GROUP (a): THE A14 OWNER ROWS OF THE APPROVED RECORDS: 104 ENTRIES IN 14 RECORDS (A08's record leaves nothing to A14)", "a11": "GROUP (a), A11: THE HANDOFFS OF THE A11 AUDIT: 20 RECORDS",
     "b": "GROUP (b): THE 15 OPEN ISSUES REGISTER ENTRIES WHOSE OWNER FIELD NAMES A14 (Status S = the register's words: \"History: OPEN QUESTION (Rama answered OPEN); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details)\"; every Owner field begins: Rama answers or decides, Claude records)", "c": "GROUP (c): THE 15 AUDIT FINDINGS REGISTER ROWS THAT NAME A14",
     "d": "GROUP (d): THE 46 AUDIT RECORDS WHOSE OWNER TEXT NAMES A14, WITH NO SUCH HANDOFF"}
KEY = """Line: ID [kind] result | treatment status | title | what the AUDIT's Owner text gives A14 | line in that topic's AUDIT. [kind], from the wording only: D = A14
first or alone; S = shared; P = pointer, contract or interface only; H = only the owner row or handoff table names A14. "no register row" = a MATCH or merged
row, not in the Audit Findings Register. Every item keeps its owner, ID, classification, status and treatment."""
END6 = """OTHER MENTIONS OF A14 (CROSS-REFERENCES ONLY)
Open Issues Register, other fields: A09-62, A09-63, A11-58 (Evidence); A03-45 also in Next action and Resolution; A13-01 to A13-06 only by the range "A01 to A20".
Not mentions of the topic: A08-36 does not name A14; in A09-12 "item A14" is a batch item. Left out of (d): A01 B-34 and A11 B-093, whose Owner text is not theirs.
A03-45: Rama's agreed Phase 2 input on an end-of-day operational report is carried to A16 and A14, "not to be raised again" (A03 record).
The register's treatment-decision paragraphs and the records' running text also name A14; the STUDY's ledger lists them."""
def build(lim):
    parts, cur, last = [], [], None
    size = lambda c: sum(len(x) + 1 for x in c)
    for g, h, ls in B:
        for j, l in enumerate(ls):
            add = ([] if (g == last and cur) else ["", T[g]]) + ([f"-- {h}" + ("" if j == 0 else " (continued)")] if j == 0 or not cur else []) + [l]
            if cur and size(cur) + size(add) > lim:
                parts.append(cur); cur = []; add = ["", T[g] + ("" if j == 0 else " (continued)"), f"-- {h}" + ("" if j == 0 else " (continued)"), l]
            cur += add; last = g
    cur += ["", END6]; parts.append(cur); return parts
if __name__ == "__main__":
    P_ = build(LIM - 950); N = len(P_); import os
    cnt = lambda ps: sum(bool(re.match(rf"({ID} \[|A\d\d-\d+ — |A\d\d {ID} \| )", l)) for l in ps)
    tot = 0
    for i, ps in enumerate(P_, 1):
        k = cnt(ps); tot += k
        txt = f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A14 OPENING: THE COMPLETE LIST OF INHERITED ITEMS, REVISION 1, PART {i} OF {N}
Date: 24-Dec-2026, {HM} IST. From Claude (Opus 5.6), for ChatGPT (through Rama). Source: the approved records, AUDITs and registers at
3bca834781b41ec4bb2bbf5c31d18292a0b0c551. This part holds {k} item lines and ends with "END OF PART {i} OF {N}".
{KEY}
""" + "\n".join(ps) + f"\n\nEND OF PART {i} OF {N}\n"
        open(f"{OUT}/A14_OPENING_INHERITED_ITEMS_LIST_REV1_PART_{i}_OF_{N}_2026-12-24.txt", "w", encoding="utf-8").write(txt); print(i, len(txt), len(txt.encode()), txt.count("\n"), k)
    print("item lines", tot, "= 103 + 20 + 15 + 15 + 46 =", 103 + 20 + 15 + 15 + 46)
