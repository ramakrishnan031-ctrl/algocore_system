"""Checks of the built A14 reconciled record against the committed files at A14_BASE."""
import sys; sys.path[:0] = ['/home/user/a14/m5/tools', '/home/user/a14/m5/draft']
from tables import *
import glob, os
FN = sys.argv[1]
S = open(FN, encoding="utf-8").read(); LS = S.split("\n"); F_ = 0
D = '/home/user/a14/m5/draft/'
hand = open(D + 'tpl_a.md', encoding="utf-8").read() + open(D + 'tpl_b.md', encoding="utf-8").read() + open(D + 'ltr_rows.py', encoding="utf-8").read()
def ck(name, bad, info=""):
    global F_
    F_ += bool(bad); print("PASS" if not bad else "FAIL", name, info, "" if not bad else list(bad)[:12] if not isinstance(bad, bool) else "")
def cite(i): return re.escape(i) + r"(?!\d)"
# R1 template residue
ck("R1 no template or code residue", re.findall(r"@@|\{|\}|join\(|for x in|TODO|XXX|lorem", S))
# R2 IDs exist
ST = statements()
ids = set(re.findall(r"\b(?:NS|SW|CM|CS|SR|FI|PI)-S\d{3}\b", S)); ck("R2a statements exist", ids - set(ST), len(ids))
x = set(re.findall(r"\b(?:NS|SW|CM|CS|SR|FI|PI)-P\d\d\b", S)); ck("R2b the 52 points, all present", x ^ set(PT), len(x))
x = set(re.findall(r"\b(?:NS|SW|CM|CS|SR|FI|PI)-U\d\d\b", S)); ck("R2c the 16 UNKNOWN items, all present", x ^ set(UN), len(x))
recs = set(R) | set(M); x = set(re.findall(RX, S)); ck("R2d records exist", x - recs - {"JN-05"}, len(x)); ck("R2d every ISSUE and UNKNOWN record present", set(R) - x)
x = set(re.findall(r"\bIS-\d{3}\b", S)); ck("R2e intent rows exist", x - set(ISR), len(x))
own = re.sub(r"\b(?:A\d\d |A\d\d's |OIR )IC-\d\d\d?", "", S)
x = set(re.findall(r"\bIC-\d\d\b", own)); ck("R2f conflicts: the 20", x ^ set(IC), len(x))
x = set(re.findall(r"\bA14-\d\d\b", S)); ck("R2g A14 entries, and the options' range A14-05 to A14-15", x ^ set(ENT) ^ {"A14-05", "A14-15"}, len(x))
x = set(re.findall(r"\bG\d+\b", S)); ck("R2h groups G1 to G8", x ^ {f"G{n}" for n in range(1, 9)}, sorted(x))
x = set(re.findall(r"\bD-\d\d\b", hand + S)) - set(os.environ.get("A14_NEW_DECISIONS", "").split()); ck("R2i decisions exist", [d for d in x if not re.search(r"^#+ .*\b%s\b" % d, T['DR'], re.M)], sorted(x))
oth = set(re.findall(r"\bA(?:0\d|1[0-367]|20)-\d\d\b", S)); ck("R2j other register entries exist", [o for o in oth if f"### {o} " not in T['OIR']], sorted(oth))
# R3 refined markers against 6.2
C = {int(c[0]): c for c in (cells(l) for l in LS if re.match(r"^\| \d+ \| .* \| 4\.\d \|$", l)) if len(c) == 5}
ck("R3 rows of 6.2", set(C) ^ set(range(1, 41)))
seen, cur, nm = {}, None, 0
for l in LS:
    m = re.match(r"^### (4\.\d) ", l)
    if m: cur = m[1]
    elif l.startswith("## "): cur = None
    for b in re.findall(r"\[refined: ([^\]]*?)\.\]", l):
        if b == "..": continue
        m = re.search(r"section 6\.2, row (\d+), (.*)$", b); assert m, b
        seen.setdefault(int(m[1]), []).append((cur, m[2])); nm += 1
ck("R3a all 40 rows applied", set(range(1, 41)) ^ set(seen)); ck("R3b sections as in 6.2", [n for n, v in seen.items() if {s for s, _ in v} != {C[n][4]}])
ck("R3c record IDs = those of the row", [(n, v, C[n][2]) for n, v in seen.items() if {i for _, b in v for i in re.findall(RX, b)} != set(re.findall(RX, C[n][2]))])
ck("R3e number of markers", S.count("[refined:") - nm != 2 and [S.count("[refined:"), nm], nm)
# R4 internal section references
heads = set(re.findall(r"^#{2,3} (\d+(?:\.\d+)?)[. ]", S, re.M)); bad = []
for l in hand.split("\n"):
    for m in re.finditer(r"\bsections? ((?:\d+(?:\.\d+)?(?:, | and | to )?)+)", l):
        pre = l[max(0, m.start() - 70):m.start()]
        if re.search(r"(Document \d\d,? ?|Document \d\d, section \d+, |AUDIT,? ?\(?|STUDY,? ?\(?|file,? ?|record 0\d, ?|record, ?|AUDIT's, |ledger, )$", pre): continue
        for h in re.findall(r"\d+(?:\.\d+)?", m[1]):
            if h not in heads and not (h == "8.1" and pre.endswith('unchanged; "')) and (h, pre[-5:]) not in (("1.7", " (its"), ("2.1", " (02,")) and not pre.endswith((" (its ", " (02, ")): bad.append((m[0], pre[-40:]))
ck("R4 internal section references exist", bad, len(heads))
# R5 STUDY and AUDIT section references of the hand-written text
for d in ("STUDY", "AUDIT"):
    hs = set(re.findall(r"^#{2,5} (\d+(?:\.\d+)*)[. ]", T[d], re.M)); x = set()
    for m in re.finditer(d + r" ((?:\d+(?:\.\d+)*(?:, | and | to )?)+)", hand): x |= set(re.findall(r"\d+(?:\.\d+)*", m[1]))
    ck(f"R5 {d} sections exist", x - hs, sorted(x))
# R6 tables verbatim
bad = []
for i in R:
    t, r = split_title(R[i]['title'])
    if r.startswith("UNKNOWN"): continue
    if row(i, t, r, R[i]['f']['Severity or impact'][1])[:-1] not in S: bad.append(i)
ck("R6 findings, results, severities word for word", bad, sum(1 for l in LS if re.match(r"^\| (SV|DV|WT|OW|NC|JN|TE)-\d\d \|", l)))
ck("R6b owners word for word, 47 records", [i for i in R if not any(l.startswith(f"| {i} |") and "| " + esc(R[i]['f']['Owner'][1]) + " |" in l for l in LS)])
ck("R7 considerations word for word in the register", [g['id'] for g in G if not any(l.startswith(f"| {g['id']} |") and (f'"{re.sub(r" [(]for [^()]* only[)]$", "", cells(l)[4])}"' in g['text']) for l in LS)])
ck("R8 hashes", [k for k in SHA if SHA[k] not in S])
# R9 quotations of the hand-written text
allsrc = "\n".join(T.values()) + "\n".join(open(f, encoding="utf-8").read() for f in glob.glob('/home/user/algocore_system/doc/02*/00_EX*/*.md'))
allsrc += "\n".join(open(f, encoding="utf-8").read() for f in glob.glob('/home/user/algocore_system/doc/0*/**/0[1-9]_*.md', recursive=True))
n = lambda s: re.sub(r"[\s*`]+", " ", s).strip()
from ltr_rows import LTR
CARDQ = {n(x) for x in ("Do not create or omit separate conflict entries yet. Keep the eleven conflicts visible under their associated findings with their source references and", "wording. I will decide the register treatment after reviewing this point; do not assume the A20 treatment automatically applies.")}  # Rama's answer file of 26-Dec-2026, compared below
q = set()
for l in hand.split('"""Section 7 rows')[0].split("\n") + [" ".join(r) for r in LTR]:
    assert l.count('"') % 2 == 0, l[:120]
    q |= set(re.findall(r'"([^"]{4,}?)"', re.sub(r'"([^"]{0,3})"', " ", l)))
an = n(allsrc)
ck("R9 quotations found in the sources", [x for x in q if n(x).rstrip(".,") not in an and x not in ('section 8.1', '[refined: ...]', 'AUDIT 5.2', 'Section 6.2, row N', 'sentinel the failed-alerts log') and n(x) not in CARDQ], len(q))
# R10 table shape
bad = []; k = 0
while k < len(LS):
    if LS[k].startswith("|"):
        w = len(cells(LS[k])); j = k
        while j < len(LS) and LS[j].startswith("|"):
            if len(cells(LS[j])) != w: bad.append((j + 1, w, len(cells(LS[j]))))
            j += 1
        k = j
    else: k += 1
ck("R10 tables rectangular", bad)
ck("R11 no trailing blanks, tabs, CR", [i + 1 for i, l in enumerate(LS) if l != l.rstrip() or "\t" in l or "\r" in l]); ck("R11 final newline", not S.endswith("\n") or S.endswith("\n\n"))
ck("R12 gendered pronouns in hand text", re.findall(r"\b(?:he|his|him|she|her)\b", hand, re.I))
ck("R13 no session link, address or machine path", re.findall(r"claude\.ai|https?://\S+|\b\d{1,3}(?:\.\d{1,3}){3}\b|/home/\S+|[A-Z]:[\\/]\S+|\S+@\S+\.\w+", S))
# R14 every statement cited in Part A exists with the label the clause gives: labels.py
# R15 numbers
ANSF = [f for f in glob.glob('/mnt/project-files/a14/issue_sheet/answers/**/*.txt', recursive=True)]
ans = n("\n".join(open(f, encoding="utf-8").read() for f in ANSF))
ck("R9b Rama's words on R-1, R-2 and T1 stand in Rama's answer file", [x[:60] for x in ("Do not create or omit separate conflict entries yet. Keep the eleven conflicts visible under their associated findings with their source references and \"Left open\" wording. I will decide the register treatment after reviewing this point; do not assume the A20 treatment automatically applies.", "Do not amend A06's approved record yet. Retain the cross-topic discrepancy in the A14 record, and present the proposed A06 note and exact diff separately for my decision and approval.", "Do not choose Reading 1 or Reading 2. Keep both readings unresolved.") if n(x) not in ans or n(x) not in n(S)], len(ANSF))
for a, b in (("222 numbered statements (NS 54, SW 47, CM 34, CS 28, SR 28, FI 17, PI 14)", [sum(k[:2] == p for k in ST) for p in ("NS", "SW", "CM", "CS", "SR", "FI", "PI")] == [54, 47, 34, 28, 28, 17, 14]), ("332 intent-source rows", len(ISR) == 332), ("20 conflicts between sources", len(IC) == 20), ("97 records: ISSUE 42, UNKNOWN / NOT ESTABLISHED 5, MATCH 50", (len(R), len(M)) == (47, 50)), ("52 points, its 16 UNKNOWN items", (len(PT), len(UN)) == (52, 16))):
    ck("R15 " + a, not (a in S and b))
ck("R16 the 15 entries of the ledger, section 3", [k for k in ("A01-05","A01-10","A02-14","A03-04","A03-08","A03-11","A03-45","A03-49","A04-23","A05-03","A05-09","A05-46","A05-50","A05-51","A05-53") if not any(l.startswith(f"| {k} |") for _, l in section("PI", "## 3. ")) or k not in S])
ck("R17 T1 wording", [w for w in ("agree to carry the finding forward as a Phase 2 input for examination and resolution; this is agreement to the treatment only and does not finally accept the underlying finding or its interpretation", "T1 AGREED — CARRIED FORWARD TO PHASE 2", "It does NOT finally approve the underlying findings, interpretations, proposed future-system recommendations, requirements or design.") if S.count(w) != 1])
E11 = ["IC-01","IC-02","IC-05","IC-07","IC-08","IC-10","IC-12","IC-13","IC-17","IC-18","IC-19"]
ck("R18 the eleven conflicts: 'Left open' with their finding", [k for k in E11 if not any(l.startswith(f"| {k} |") and "Left open; its finding: " in l for l in LS)] or sum("Left open; its finding: " in l for l in LS) != 11)
print("FAILS", F_)
