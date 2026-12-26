"""A15 opening: the complete inherited list in parts under a reading limit.
Usage: python3 -I -B make_inherited_a15.py OUTDIR HH:MM"""
import re, sys, glob, collections
sys.path.insert(0, "/tmp/w/tools")
OUT, HM = sys.argv[1:3]
import common15 as C
R = C.R; ID = C.ID; P = re.compile(r"\bA15\b")
A = R.afr(); OR = C.owner_rows(); H = C.handed(); D, W = C.group_d()
def audit_file(t): return glob.glob(R.TW + f"*/{t}_AUDIT_20*.md")[0]
_cache = {}
def lines(t):
    if t not in _cache: _cache[t] = open(audit_file(t), encoding="utf-8").read().split("\n")
    return _cache[t]
def audit_row(t, x):
    L = lines(t)
    for n, l in enumerate(L, 1):
        if l.startswith("|"):
            c = R.cells(l)
            if c and len(c) >= 4:
                c0 = c[0].strip("`* ")
                if c0 == x or c0.startswith(x + " "): return n, c
        m = re.match(rf"#+ +(?:\d[\d.]* +)?[`*]*{re.escape(x)}\b[`*]*[^A-Za-z(]*(.*)", l)
        if m: return n, [x, m.group(1)]
    return None
RES = r"\**(NO MATCH PART[^|;]*|MATCH|ISSUE|UNKNOWN|MERGED[^|;]*|NARROWED|WITHDRAWN|SUPERSEDED)"
def result(t, x):
    a = A.get((t, x))
    if a:
        k = re.split(r"[;.,:(]| with ", a[10])[0].strip(); return k, a[14].split(";")[0].split("(")[0].strip()[:70], a[3]
    r = audit_row(t, x)
    if not r: return "NOT FOUND", "", ""
    n, c = r
    if len(c) == 2:  # heading form: find the result line in the block
        L = lines(t); res = ""
        for l in L[n:n + 60]:
            if l.startswith("#"): break
            m = re.search(r"\*\*Result[^*]*\*\*:?\s*" + RES, l)
            if m: res = m.group(1); break
        return (res or "see AUDIT"), "no register row", c[1]
    res = next((y for y in c[1:] if re.match(RES, y)), "")
    title = c[1] if (not re.match(r"\d", c[1]) or len(c) < 4) else c[2]
    return (re.match(RES, res).group(1).strip() if res else "see AUDIT"), "no register row", title
def clean(q):
    q = q.strip(" .,")
    if q.count("(") > q.count(")"): q += ")"
    if q.count(")") > q.count("(") and q.endswith(")"): q = q[:-1]
    return q
def wkey(t, x):
    return "IS-9" if (t, x) == ("A01", "IS-9.14") else x
def cut(s, n):
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0].rstrip(",;:") + " …"
def owner_txt(t, x):
    x = wkey(t, x)
    return re.sub(r"^[-* ]*Owner:?\**:?\s*|^\[[^\]]*\] ", "", W[t][x][1])
def dsplit(s, pat):
    out, depth, cur, i = [], 0, "", 0
    while i < len(s):
        ch = s[i]
        if ch in "([": depth += 1
        elif ch in ")]": depth = max(0, depth - 1)
        m = re.match(pat, s[i:]) if depth == 0 else None
        if m: out.append(cur); cur = ""; i += len(m.group(0)); continue
        cur += ch; i += 1
    out.append(cur); return out
def short_part(t, x):
    s0 = owner_txt(t, x); out = []
    for q in dsplit(s0, r";|\. "):
        if P.search(q): out += [clean(z) for z in dsplit(q, r", (?=A\d\d\b)") if P.search(z)]
    return cut("; ".join(dict.fromkeys(out)), 150)
def kind(t, x):
    if wkey(t, x) not in W.get(t, {}): return "H"
    s = owner_txt(t, x); m = re.search(r"\bA\d\d\b", s)
    if m and m.group(0) == "A15": return "D"
    return "P" if re.search(r"pointer|cross-reference only|cited|interface|reader|display|caller|consumer|\(contract\)", short_part(t, x)) else "S"
def show(t, x):
    k, st, ti = result(t, x); w = W.get(t, {}).get(wkey(t, x)); r = audit_row(t, x)
    if (t, x) == ("A01", "IS-9.14"):
        k, st, ti = "handoff row, no result", "no register row", "the kill routes in the April operations documents (intent source IS-9.14, in the AUDIT's section 8 handoff table)"
    n = w[0] if w else (r[0] if r else "?")
    p = "A15 not named in the Owner text" if kind(t, x) == "H" else short_part(t, x)
    ti = cut(ti.replace(" (ISSUE)", ""), 125)
    return f"{x} [{kind(t, x)}] {k} | {st} | {ti} | {p} | AUDIT L{n}"
B = []; total = 0
for t, (ln, c, ids) in OR.items():
    total += len(ids)
    note = {"A01": " (IS-9.14 is an intent source named in a row of the AUDIT's section 8 handoff table)", "A12": " (the row's text also names A01, which is not an item)",
            "A14": " (the row also points to AUDIT sections 11.1 and 11.4)", "A10": " (in part AS, by the row)"}.get(t, "")
    B.append(("a", f"{t}, record line {ln}: {len(ids)} entries{note}", [show(t, x) for x in ids]))
assert total == 269, total
B.append(("a11", "A11 AUDIT, section 13.1, \"Owner topic A15\" (its lines 12148 to 12158): 7 rows naming 14 A11 records",
          [f"Row L{n} ({part}): " + "; ".join(show("A11", x) for x in recs) for n, part, recs in C.A11H]))
oir = open(R.REG + "OPEN_ISSUES_REGISTER_2026-11-05.md", encoding="utf-8").read()
short = {R.cells(l)[0]: R.cells(l)[3] for l in oir.split("\n") if l.startswith("| A") and len(R.cells(l)) == 4}
O = []
for b in re.findall(r"### (A\d\d-\d+ — .*?)(?=\n### |\n## |\Z)", oir, re.S):
    f = {R.cells(l)[0]: R.cells(l)[1] for l in b.split("\n") if l.startswith("|") and len(R.cells(l)) == 2}
    if P.search(f.get("Owner", "")):
        i = f["Issue ID"]; ow = re.sub(r"\s+", " ", f["Owner"].replace("Rama answers; Claude records. ", ""))
        segs = [clean(q) for q in re.split(r";|\. ", ow) if P.search(q)]
        st = short.get(i, "?")
        O.append((i, f"{b.split(chr(10))[0][:200]} | Status: {st[:160]} | Owner, A15's part: {'; '.join(segs)[:260]}"))
assert len(O) == 31, len(O)
B.append(("b", "Open Issues Register, Owner field names A15: 31 entries", [x for _, x in O]))
HD = "Finding ID,Component,Area and flow,Finding,Issue category,AUDIT record,Intended behaviour,Code path,Actual behaviour,Evidence,Classification,Severity or impact,Raised with Rama,Treatment,Status".split(",")
reglines = {}; sec = None
for n, l in enumerate(open(R.REG + "AUDIT_FINDINGS_REGISTER_2026-11-06.md", encoding="utf-8"), 1):
    m = re.match(r"## (A\d\d) ", l); sec = m.group(1) if m else sec
    if l.startswith("|"):
        c = R.cells(l)
        if len(c) == 15 and (sec, c[0]) in A: reglines[(sec, c[0])] = n
AF = [(k, c) for k, c in A.items() if any(P.search(x) for x in c)]; assert len(AF) == 60
SA = []; gc = collections.Counter()
for k, c in AF:
    t, x = k
    g = "the A11 handoffs" if t == "A11" and x in H["A11"] else "group (a)" if x in H.get(t, ()) else "group (d)" if x in D.get(t, ()) else "no other group"
    gc[g] += 1
    SA.append(f"{t} {x} | {re.split('[;.,:(]| with ', c[10])[0].strip()} | {c[14][:60]} | A15 stands in: {'; '.join(HD[i] for i, y in enumerate(c) if P.search(y))} | {cut(c[3].replace(' (ISSUE)', ''), 110)} | register line {reglines[k]} | also in {g}")
B.append(("c", f"Audit Findings Register rows that name A15: 60 rows (also in group (a) {gc['group (a)']}, in the A11 handoffs {gc['the A11 handoffs']}, in group (d) {gc['group (d)']}, in no other group {gc['no other group']})", SA))
nD = sum(map(len, D.values())); assert nD == 114, nD
for t, v in D.items():
    if v: B.append(("d", f"{t}: {len(v)}", [show(t, x) for x in v]))
T = {"a": "GROUP (a): THE A15 OWNER ROWS OF THE APPROVED RECORDS: 269 ENTRIES IN 16 RECORDS (the A11 record points instead to the 7 handoff rows of its AUDIT, which follow)",
     "a11": "GROUP (a), A11: THE HANDOFFS OF THE A11 AUDIT: 7 ROWS",
     "b": "GROUP (b): THE 31 OPEN ISSUES REGISTER ENTRIES WHOSE OWNER FIELD NAMES A15 (status as in the register's index table)",
     "c": "GROUP (c): THE 60 AUDIT FINDINGS REGISTER ROWS THAT NAME A15",
     "d": "GROUP (d): THE 114 AUDIT RECORDS WHOSE OWNER TEXT NAMES A15, WITH NO OWNER-ROW ENTRY OR HANDOFF"}
KEY = """Line: ID [kind] result | treatment status | title | what the AUDIT's Owner text gives A15 | line in that topic's AUDIT. [kind], from the wording only:
D = A15 first or alone; S = shared; P = pointer, reader, display, caller or interface; H = only the owner row or handoff table names A15.
"no register row" = a MATCH, merged or other row that is not in the Audit Findings Register. Every item keeps its owner, ID, classification,
status and treatment. The groups overlap and are not added together."""
FALSE = "; ".join(f"{t} {x} ({why})" for (t, x), why in C.FALSE_D.items())
END = f"""OTHER MENTIONS OF A15 (CROSS-REFERENCES ONLY, NOT IN THE GROUPS)
Open Issues Register, other fields: A03-33, A09-42, A10-24, A11-76 (Evidence); A07-12 and A16-15 (Impact); A16-11 (Evidence and Impact).
Entries that name A15 only by a range such as "A01 to A20" are not listed. The register's treatment-decision paragraphs and the records'
running text also name A15; the STUDY's ledger lists them.
Left out of group (d), with the reason: {FALSE}.
In the A11 AUDIT's A15 rows, SH-24 is named only (the IS-367 note is cited as consistent with it; counted among the 14 records), and OIR
A03-36 and A03-37 are named as pointers."""
def build(lim):
    parts, cur, last = [], [], None
    size = lambda c: sum(len(x) + 1 for x in c)
    for g, h, ls in B:
        for j, l in enumerate(ls):
            add = ([] if (g == last and cur) else ["", T[g]]) + ([f"-- {h}" + ("" if j == 0 else " (continued)")] if j == 0 or not cur else []) + [l]
            if cur and size(cur) + size(add) > lim:
                parts.append(cur); cur = []
                add = ["", T[g] + ("" if j == 0 else " (continued)"), f"-- {h}" + ("" if j == 0 else " (continued)"), l]
            cur += add; last = g
    endl = ["", *END.split("\n")]
    if size(cur) + size(endl) > lim: parts.append(cur); cur = []
    cur += endl; parts.append(cur); return parts
if __name__ == "__main__":
    LIM = 11450
    PS = build(LIM - 1150); N = len(PS)
    cnt = lambda ps: sum(bool(re.match(rf"({ID} \[|A\d\d-\d+ — |A\d\d {ID} \| |Row L\d+ )", l)) for l in ps)
    tot = 0
    for i, ps in enumerate(PS, 1):
        k = cnt(ps); tot += k
        txt = (f"TRADING_SYSTEM-v2_redesign (algocore_system)\nA15 OPENING: THE COMPLETE LIST OF INHERITED ITEMS, PART {i} OF {N}\n"
               f"Date: 26-Dec-2026, {HM} IST. From Claude (Opus 5.5), for ChatGPT (through Rama). Source: the approved records, AUDITs and registers at\n"
               f"9a5c4ca3cb1c973f3ec0cf4971b55cd19fe5b7e8. This part holds {k} item lines and ends with \"END OF PART {i} OF {N}\".\n{KEY}\n"
               + "\n".join(ps) + f"\n\nEND OF PART {i} OF {N}\n")
        fn = f"{OUT}/A15_OPENING_INHERITED_ITEMS_LIST_PART_{i}_OF_{N}_2026-12-26.txt"
        open(fn, "w", encoding="utf-8").write(txt); print(i, len(txt), txt.count("\n"), k)
    print("item lines", tot, "= 269 + 7 + 31 + 60 + 114 =", 269 + 7 + 31 + 60 + 114)
