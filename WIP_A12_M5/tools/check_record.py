"""Checks of the built A12 reconciled record against the committed files at 6a25b997."""
import sys; sys.path.insert(0, '/home/user/a12_work/m5/tools'); sys.path.insert(0, '/home/user/a12_work/m5/draft')
from tables import *
FN = sys.argv[1]
S = open(FN, encoding="utf-8").read(); LS = S.split("\n"); F_ = 0
src = open('/home/user/a12_work/m5/tools/build_record.py').read()
APPLIED = eval(re.search(r"^APPLIED = (\{.*?\]\}\})$|^APPLIED = (\{.*?for n in list\(range\(17, 28\)\) \+ \[29\]\}\})", src, re.S | re.M)[0].split("=", 1)[1])
def ck(name, bad, info=""):
    global F_
    F_ += bool(bad); print("PASS" if not bad else "FAIL", name, info, "" if not bad else list(bad)[:12] if not isinstance(bad, bool) else "")
def sec(h, lev):
    i = next(k for k, l in enumerate(LS) if l.startswith("#" * lev + " " + h + " ")); o = []
    for l in LS[i + 1:]:
        if re.match(r"^#{1,%d} " % lev, l): break
        o.append(l)
    return "\n".join(o)
# R1 template residue
ck("R1 no template or code residue", [m for m in re.findall(r"@@|\{|\}|join\(|for x in|TODO|XXX|lorem", S) if m not in ()])
# R2 IDs exist
ST = statements()
ids = set(re.findall(r"\b(?:EM|RC|SN|INV|HO)-S\d{3}\b", S)); ck("R2a statements exist", ids - set(ST), len(ids))
ids |= set(); x = set(re.findall(r"\b(?:EM|RC|SN|HO)-P\d\d\b", S)); ck("R2b points exist", x - set(PT), len(x)); ck("R2b all 72 present", set(PT) - x)
x = set(re.findall(r"\b(?:EM|RC|SN|HO)-U\d\d\b", S)); ck("R2c unknown items", (x - set(UN)) | (set(UN) - x), len(x))
recs = set(R) | set(M); x = set(re.findall(r"\b(?:AM|EQ|AR|EJ)-\d\d\b", S)); ck("R2d records exist", x - recs, len(x)); ck("R2d every ISSUE and UNKNOWN record present", set(R) - x)
x = set(re.findall(r"\bIS-\d{3}\b", S)); ck("R2e intent rows exist", x - set(ISR), len(x)); x = set(re.findall(r"\bIC-\d\d\b", S)); ck("R2f conflicts", x ^ set(IC), len(x))
x = set(re.findall(r"\bA12-\d\d\b", S)); ck("R2g A12 entries", x ^ set(ENT), len(x))
x = set(re.findall(r"\bTG\d+\b", S)); ck("R2h groups", x ^ {g['id'] for g in G})
x = set(re.findall(r"\bD-\d\d\b", S)); ck("R2i decisions exist", [d for d in x if not re.search(r"^#+ .*\b%s\b" % d, T['DR'], re.M)], sorted(x))
oth = set(re.findall(r"\bA(?:0\d|1[01])-\d\d\b", S)); ck("R2j other OIR entries exist", [o for o in oth if f"### {o} " not in T['OIR']], sorted(oth))
# R3 refined markers against AUDIT 13
C = {int(c[0]): c for c in corr()}; seen = {}
cur = None
for l in LS:
    m = re.match(r"^### (4\.\d) ", l)
    if m: cur = m[1]
    elif l.startswith("## "): cur = None
    for a, b in re.findall(r"\[refined: (?:(?!\[refined).)*?AUDIT 13 row (\d+), ([^\]]*?)\.\]", l):
        seen.setdefault(int(a), []).append((cur, b))
ck("R3a all 29 rows applied", set(range(1, 30)) ^ set(seen)); ck("R3b sections as in 6.2", [(n, sorted({s for s, _ in v}), APPLIED[n]) for n, v in seen.items() if sorted({s for s, _ in v}) != APPLIED[n]])
ck("R3c IDs belong to the row", [(n, i) for n, v in seen.items() for _, b in v for i in re.findall(r"\b(?:AM|EQ|AR|EJ)-\d\d\b", b) if i not in C[n][3]])
ck("R3d every record of a row named", [(n, i) for n, c in C.items() for i in re.findall(r"\b(?:AM|EQ|AR|EJ)-\d\d\b", c[3]) if not any(i in b for _, b in seen.get(n, []))])
ck("R3e number of markers", S.count("[refined:") - 2 != sum(map(len, seen.values())) and [S.count("[refined:"), sum(map(len, seen.values()))], sum(map(len, seen.values())))
# R4 internal section references
heads = set(re.findall(r"^#{2,3} (\d+(?:\.\d+)?)[. ]", S, re.M))
body = re.sub(r"\((?:[^()]*)?AUDIT[^)]*\)", "", S)
bad = []
for l in LS:
    if l.startswith("| ") and re.match(r"^\| (?:AM|EQ|AR|EJ)-", l): continue
    for m in re.finditer(r"(?<![A-Z] )(?<!Document \d\d, )\bsections? (\d+(?:\.\d+)?)", l):
        pre = l[max(0, m.start() - 60):m.start()]
        if re.search(r"(Document \d\d,? ?|AUDIT'?s?,? ?\(?|STUDY[ ,(]*|file[^.]{0,12}, ?|record 0\d, ?|A01 AUDIT's, )$", pre): continue
        if m[1] not in heads: bad.append((m[0], pre[-40:]))
ck("R4 internal section references exist", bad, len(heads))
# R5 STUDY and AUDIT section references
for d in ("STUDY", "AUDIT"):
    hs = set(re.findall(r"^#{2,5} (\d+(?:\.\d+)*)[. ]", T[d], re.M))
    x = set()
    for m in re.finditer(d + r" ((?:\d+(?:\.\d+)*(?:, | and )?)+)", S): x |= set(re.findall(r"\d+(?:\.\d+)*", m[1]))
    ck(f"R5 {d} sections exist", x - hs, sorted(x))
# R6 tables verbatim
for i in R:
    t, r = split_title(R[i]['title'])
    if r.startswith("UNKNOWN"): continue
    want = row(i, t, r, R[i]['f']['Severity or impact'][1])[:-1]
    if want not in S: ck("R6 " + i, True)
ck("R6 findings, results, severities verbatim", False, sum(1 for l in LS if re.match(r"^\| (AM|EQ|AR|EJ)-\d\d \|", l)))
ck("R7 considerations verbatim in the AFR", [g['id'] for g in G if g['id'] != 'TG14' and not any(l.startswith(f"| {g['id']} |") and f'"{cells(l)[4]}"' in g['text'] for l in LS)])
# R8 hashes
ck("R8 hashes", [k for k in SHA if SHA[k] not in S])
# R9 quotations of the hand-written text exist in some committed source or legacy record
import glob, subprocess
allsrc = "\n".join(T.values()) + "\n".join(open(f, encoding="utf-8").read() for f in glob.glob('/home/user/algocore_system/doc/02*/00_EX*/*.md'))
allsrc += "\n".join(open(f, encoding="utf-8").read() for f in glob.glob('/home/user/algocore_system/doc/0*/**/0[1-9]_*.md', recursive=True))
hand = open('/home/user/a12_work/m5/draft/tpl_a.md').read() + open('/home/user/a12_work/m5/draft/tpl_b.md').read()
q = set(re.findall(r'"([^"\n]{4,}?)"', hand)); n = lambda s: re.sub(r"[\s*`]+", " ", s)
an = n(allsrc); ck("R9 quotations found in the sources", [x for x in q if n(x).rstrip(".,") not in an and x not in ('STUDY 3.4', '[refined: ...]')], len(q))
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
ck("R12 gendered pronouns in hand text", re.findall(r"\b(?:he|his|him|she|her)\b", hand))
ck("R13 no session link, address or machine path", re.findall(r"claude\.ai|https?://\S+|\b\d{1,3}(?:\.\d{1,3}){3}\b|/home/\S+|C:\\\S+|\S+@\S+\.\w+", S))
print("FAILS", F_)
