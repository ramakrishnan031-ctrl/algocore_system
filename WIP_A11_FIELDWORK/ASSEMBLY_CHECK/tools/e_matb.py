"""Section E.4: coverage matrix B (EV-INV section 5): 38 rows once, IDs exist, each cited statement names the row ID, a
name the row's code text gives, or a line in one of the row's ranges with the row's file abbreviation."""
import sys, re
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
E = lines('ASSEMBLY/evidence/A11_SOURCE_FILE_INVENTORY_2026-12-12.md')
code = {}; mat = []
sec = None
for n, l in enumerate(E, 1):
    m = re.match(r'^## (\d+)\.', l)
    if m: sec = int(m.group(1))
    m = re.match(r'^\| (FH-\d\d) \| ', l)
    if m:
        c = [x.strip() for x in l.strip().strip('|').split(' | ')]
        if sec == 2: code[c[0]] = c[1]
        if sec == 5: mat.append((n, c))
EV = {}
for p in PARTS:
    for i, l0, blk in blocks(lines(PARTS[p][2]), p):
        fin, segs = split_ev(blk); EV[i] = norm(' '.join(fin))
print('matrix B rows', len(mat), 'distinct', len(set(c[0] for n, c in mat)), sorted(set(code) - set(c[0] for n, c in mat)))
bad = []; total = 0
for n, c in mat:
    fh = c[0]; ct = code[fh]
    names = set(re.findall(r'[A-Za-z_]+\.[A-Za-z_]+|_[a-z_]+[a-z]', ct))
    names |= set(x.split('.')[-1] for x in names if '.' in x)
    rngs = []
    for ab, body in re.findall(r'\b([A-Z]{2,4}):((?:\d+(?:[-/]\d+)?(?:, )?)+)', ct):
        for a, b in re.findall(r'(\d+)(?:-(\d+))?', body): rngs.append((ab, int(a), int(b or a)))
    ids = [x.strip() for x in c[2].split(',') if x.strip()]
    for id_ in ids:
        total += 1
        if id_ not in EV: bad.append((n, fh, id_, 'not in evidence')); continue
        t = EV[id_]
        ok = fh in t or any(re.search(r'(?<![\w])%s(?![\w])' % re.escape(x), t) for x in names if len(x) > 3)
        if not ok:
            for ab, a, b in rngs:
                for m in re.finditer(r'\b%s ((?:L\d+(?:-\d+)?(?:,? (?:and )?)?)+)' % ab, t):
                    for x, y in re.findall(r'L(\d+)(?:-(\d+))?', m.group(1)):
                        if int(x) <= b and int(y or x) >= a: ok = True
        if not ok: bad.append((n, fh, id_, ''))
print('pairs', total, 'not matched', len(bad))
for b in bad: print('  L%d %s %s %s' % b)
