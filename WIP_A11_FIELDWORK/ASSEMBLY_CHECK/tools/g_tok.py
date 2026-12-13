"""Section G item 4 aid: for each bullet/paragraph in the given STUDY line range, check that every line reference (Lnnn),
backticked name and number-with-unit it carries appears in the final text of the statements it cites (ranges expanded).
Prints the bullets with tokens not found, for reading."""
import sys, re
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
S = lines('ASSEMBLY/A11_STUDY_2026-12-12.md')
a, b = int(sys.argv[1]), int(sys.argv[2])
EV = {}
for p in PARTS:
    for i, l0, blk in blocks(lines(PARTS[p][2]), p):
        fin, segs = split_ev(blk); EV[i] = norm(' '.join(fin))
# P3 AP and ledger/inv texts are also citable; include EV-P3 11.2 lines
L3 = lines(PARTS[3][2])
for l in L3:
    m = re.match(r'^- (P3-AP\d\d) (.*)', l)
    if m: EV[m.group(1)] = m.group(2)
def expand(s):
    out = []
    for x, y in re.findall(r'(P\d-S\d{3})(?:\s*(?:to|-)\s*(?:P\d-)?S?(\d{3}))?', s):
        if y: out += ['%sS%03d' % (x[:3], n) for n in range(int(x[4:]), int(y) + 1)]
        else: out.append(x)
    return out + re.findall(r'P\d-M\d\d|P3-AP\d\d', s)
tot = 0; flagged = 0
for n in range(a - 1, b):
    l = S[n]
    if not l.startswith('- ') and not (l and l[0].isalpha()): continue
    tot += 1
    ids = expand(l)
    txt = ' '.join(EV.get(i, '') for i in ids)
    toks = set(re.findall(r'(?<![\w-])L\d{2,4}(?:-\d{2,4})?', l)) | set(re.findall(r'`([^`]+)`', l)) | set(re.findall(r'\b\d+(?:\.\d+)? ?(?:s|ms|%)\b', l))
    miss = []
    for t in sorted(toks):
        if t.startswith('L') and '-' in t:
            x, y = t[1:].split('-')
            if ('L%s-%s' % (x, y)) in txt or (('L' + x) in txt and (y in txt)): continue
        if t in txt: continue
        miss.append(t)
    if miss:
        flagged += 1
        print('L%d [%s] missing: %s' % (n + 1, ','.join(ids)[:80], miss[:10]))
print('items', tot, 'flagged', flagged)
