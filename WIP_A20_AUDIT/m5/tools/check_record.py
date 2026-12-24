"""Checks of the built A20 reconciled record against the committed files at A20_BASE."""
import sys; sys.path[:0] = ['/home/user/a20/m5/tools', '/home/user/a20/m5/draft']
from tables import *
import glob, os
FN = sys.argv[1]
S = open(FN, encoding="utf-8").read(); LS = S.split("\n"); F_ = 0
D = '/home/user/a20/m5/draft/'
hand = open(D + 'tpl_a.md', encoding="utf-8").read() + open(D + 'tpl_b.md', encoding="utf-8").read() + open(D + 'ltr_rows.py', encoding="utf-8").read()
def ck(name, bad, info=""):
    global F_
    F_ += bool(bad); print("PASS" if not bad else "FAIL", name, info, "" if not bad else list(bad)[:12] if not isinstance(bad, bool) else "")
def cite(i): return re.escape(i) + r"(?!\d)"
# R1 template residue
ck("R1 no template or code residue", re.findall(r"@@|\{|\}|join\(|for x in|TODO|XXX|lorem", S))
# R2 IDs exist
ST = statements()
ids = set(re.findall(r"\b(?:PF|RC|PD|FI|PI)-S\d{3}\b", S)); ck("R2a statements exist", ids - set(ST), len(ids))
x = set(re.findall(r"\b(?:PF|RC|PD|FI|PI)-P\d\d\b", S)); ck("R2b the 25 points, all present", x ^ set(PT), len(x))
x = set(re.findall(r"\b(?:PF|RC|PD|FI|PI)-U\d\d\b", S)); ck("R2c the nine UNKNOWN items, all present", x ^ set(UN), len(x))
recs = set(R) | set(M); x = set(re.findall(RX, S)); ck("R2d records exist", x - recs - {"CH-05", "FX-03"}, len(x)); ck("R2d every ISSUE and UNKNOWN record present", set(R) - x)
x = set(re.findall(r"\bIS-\d{3}\b", S)); ck("R2e intent rows exist", x - set(ISR), len(x))
own = re.sub(r"\b(?:A\d\d |A\d\d's |OIR )IC-\d\d\d", "", S)
x = set(re.findall(r"\bIC-\d\d\b", own)); ck("R2f conflicts: the nine", x ^ set(IC), len(x))
x = set(re.findall(r"\bA20-\d\d\b", S)); ck("R2g A20 entries", x ^ set(ENT), len(x))
x = set(re.findall(r"\bG\d+\b", S)); ck("R2h groups G1 to G6", x ^ {f"G{n}" for n in range(1, 7)}, sorted(x))
x = set(re.findall(r"\bD-\d\d\b", hand + S)) - set(os.environ.get("A20_NEW_DECISIONS", "").split()); ck("R2i decisions exist", [d for d in x if not re.search(r"^#+ .*\b%s\b" % d, T['DR'], re.M)], sorted(x))
oth = set(re.findall(r"\bA(?:0\d|1[0-367])-\d\d\b", S)); ck("R2j other register entries exist", [o for o in oth if f"### {o} " not in T['OIR']], sorted(oth))
# R3 refined markers against 6.2
C = {int(c[0]): c for c in (cells(l) for l in LS if re.match(r"^\| \d+ \| .* \| 4\.\d \|$", l)) if len(c) == 5}
ck("R3 rows of 6.2", set(C) ^ set(range(1, 33)))
seen, cur, nm = {}, None, 0
for l in LS:
    m = re.match(r"^### (4\.\d) ", l)
    if m: cur = m[1]
    elif l.startswith("## "): cur = None
    for b in re.findall(r"\[refined: ([^\]]*?)\.\]", l):
        if b == "..": continue
        m = re.search(r"section 6\.2, row (\d+), (.*)$", b); assert m, b
        seen.setdefault(int(m[1]), []).append((cur, m[2])); nm += 1
ck("R3a all 32 rows applied", set(range(1, 33)) ^ set(seen)); ck("R3b sections as in 6.2", [n for n, v in seen.items() if {s for s, _ in v} != {C[n][4]}])
ck("R3c record IDs = those of the row", [(n, v, C[n][2]) for n, v in seen.items() if {i for _, b in v for i in re.findall(RX, b)} != set(re.findall(RX, C[n][2]))])
ck("R3e number of markers", S.count("[refined:") - nm != 2 and [S.count("[refined:"), nm], nm)
# R4 internal section references
heads = set(re.findall(r"^#{2,3} (\d+(?:\.\d+)?)[. ]", S, re.M)); bad = []
for l in hand.split("\n"):
    for m in re.finditer(r"\bsections? ((?:\d+(?:\.\d+)?(?:, | and | to )?)+)", l):
        pre = l[max(0, m.start() - 70):m.start()]
        if re.search(r"(Document \d\d,? ?|Document \d\d, section \d+, |AUDIT,? ?\(?|STUDY,? ?\(?|file,? ?|record 0\d, ?|record, ?|AUDIT's, |ledger, )$", pre): continue
        for h in re.findall(r"\d+(?:\.\d+)?", m[1]):
            if h not in heads and (h, pre[-5:]) not in (("1.7", " (its"), ("2.1", " (02,")) and not pre.endswith((" (its ", " (02, ")): bad.append((m[0], pre[-40:]))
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
ck("R6 findings, results, severities word for word", bad, sum(1 for l in LS if re.match(r"^\| (TR|NT|CH|FX|LG)-\d\d \|", l)))
ck("R6b owners word for word, 22 records", [i for i in R if not any(l.startswith(f"| {i} |") and "| " + esc(R[i]['f']['Owner'][1]) + " |" in l for l in LS)])
ck("R7 considerations word for word in the register", [g['id'] for g in G if not any(l.startswith(f"| {g['id']} |") and (f'"{re.sub(r" [(]for [^()]* only[)]$", "", cells(l)[4])}"' in g['text']) for l in LS)])
ck("R8 hashes", [k for k in SHA if SHA[k] not in S])
# R9 quotations of the hand-written text
allsrc = "\n".join(T.values()) + "\n".join(open(f, encoding="utf-8").read() for f in glob.glob('/home/user/algocore_system/doc/02*/00_EX*/*.md'))
allsrc += "\n".join(open(f, encoding="utf-8").read() for f in glob.glob('/home/user/algocore_system/doc/0*/**/0[1-9]_*.md', recursive=True))
n = lambda s: re.sub(r"[\s*`]+", " ", s).strip()
from ltr_rows import LTR
CARDQ = {n(x) for x in ("OPTION A — NO SEPARATE ENTRIES", "No separate entries, as you said before", "They count as part of their findings, which have your T1, not as separate issues. They stay shown as unresolved.")}  # Rama's direction of 24-Dec-2026, the card's words
q = set()
for l in hand.split('"""Section 7 rows')[0].split("\n") + [" ".join(r) for r in LTR]:
    assert l.count('"') % 2 == 0, l[:120]
    q |= set(re.findall(r'"([^"]{4,}?)"', re.sub(r'"([^"]{0,3})"', " ", l)))
an = n(allsrc)
ck("R9 quotations found in the sources", [x for x in q if n(x).rstrip(".,") not in an and x not in ('STUDY 3.3', '[refined: ...]', 'AUDIT 5.2', 'section 6.2, row N') and n(x) not in CARDQ], len(q))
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
for a, b in (("155 numbered statements (PF 54, RC 47, PD 31, FI 13, PI 10)", [sum(k[:2] == p for k in ST) for p in ("PF", "RC", "PD", "FI", "PI")] == [54, 47, 31, 13, 10]), ("200 intent-source rows", len(ISR) == 200), ("nine conflicts between sources", len(IC) == 9), ("64 records: ISSUE 19, UNKNOWN / NOT ESTABLISHED 3, MATCH 42", (len(R), len(M)) == (22, 42)), ("25 points, its nine UNKNOWN items", (len(PT), len(UN)) == (25, 9))):
    ck("R15 " + a, not (a in S and b))
ck("R16 the ten entries of the ledger, section 3", [k for k in ("A01-15","A01-22","A03-10","A03-11","A03-17","A04-11","A04-13","A04-28","A05-23","A06-10") if not any(l.startswith(f"| {k} |") for _, l in section("PI", "## 3. ")) or k not in S])
ck("R17 T1 wording", [w for w in ("agree to carry the finding forward as a Phase 2 input for examination and resolution; this is agreement to the treatment only and does not finally accept the underlying finding or its interpretation", "T1 AGREED — CARRIED FORWARD TO PHASE 2", "This does not mean that the underlying findings, interpretations or proposed future-system treatments are finally accepted or approved.") if S.count(w) != 1])
print("FAILS", F_)
