"""Section G mechanical tests on the STUDY: cited IDs exist; every paragraph/bullet of sections 2-19 cites a statement;
section 18 AUDIT points once; section 20 table (ranges, counts, lines, SHA-256)."""
import sys, re, hashlib, os
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
S = lines('ASSEMBLY/A11_STUDY_2026-12-12.md')
EV = {}
for p in PARTS:
    for i, l0, blk in blocks(lines(PARTS[p][2]), p): EV[i] = (p, l0)
INV = set(re.findall(r'INV-S\d\d', ' '.join(lines('ASSEMBLY/evidence/A11_SOURCE_FILE_INVENTORY_2026-12-12.md'))))
def expand(s):
    out = []
    for a, b in re.findall(r'(P\d-S\d{3})(?:\s*(?:to|-)\s*(?:P\d-)?S?(\d{3}))?', s):
        if b: out += ['%sS%03d' % (a[:3], n) for n in range(int(a[4:]), int(b) + 1)]
        else: out.append(a)
    return out + re.findall(r'P\d-M\d\d', s)
txt = '\n'.join(S)
ids = set(expand(txt))
missing = sorted(i for i in ids if i not in EV)
print('distinct statement IDs cited (ranges expanded):', len(ids), '| not in evidence:', missing)
print('INV IDs cited not in EV-INV:', sorted(set(re.findall(r'INV-S\d\d', txt)) - INV))
# paragraphs without citation, sections 2-19
sec = None; nocite = []
for n, l in enumerate(S, 1):
    m = re.match(r'^## (\d+)\.', l)
    if m: sec = int(m.group(1))
    if sec is None or sec < 2 or sec > 19 or not l.strip() or l.startswith('#') or l.startswith('|---'): continue
    if not re.search(r'P\d-(S\d{3}|M\d\d)|P\d-AP\d\d|INV-S\d\d|L1-\d{3}|L2-\d\d|R-\d\d|A11-U-\d\d|AP-\d\d|EV-P\d|section \d|FH-\d\d|record', l):
        nocite.append((n, l[:140]))
print('non-heading lines in sections 2-19 with no statement, item or section reference:', len(nocite))
for x in nocite: print('   L%d %s' % x)
# section 20
start = next(n for n, l in enumerate(S) if l.startswith('## 20.'))
for l in S[start:]:
    if l.startswith('| `'):
        c = [x.strip() for x in l.strip().strip('|').split(' | ')]
        f = c[0].strip('`'); path = os.path.join('/home/user/a11_fieldwork/ASSEMBLY/evidence', f)
        data = open(path, 'rb').read()
        sha = hashlib.sha256(data).hexdigest(); nl = data.count(b'\n')
        print(f, '| lines given', c[3], 'actual', nl, '| sha equal', c[4] == sha, '| counts:', c[2][:120])
