"""Section E: EV-INV tables. Modes: paths (print every path of sections 1 and 3); compare (stdin: 'path<TAB>lines<TAB>bytes<TAB>tracked'); owners."""
import sys, re
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
L = lines('ASSEMBLY/evidence/A11_SOURCE_FILE_INVENTORY_2026-12-12.md')
sec = None; rows = []
for n, l in enumerate(L, 1):
    m = re.match(r'^## (\d+)\.', l)
    if m: sec = int(m.group(1))
    if sec in (1, 3) and l.startswith('| `'):
        c = [x.strip() for x in l.strip().strip('|').split(' | ')]
        rows.append((sec, n, c[0].strip('`'), c[1], c[2], c[3] if len(c) > 3 else '', c))
mode = sys.argv[1]
if mode == 'paths':
    for r in rows: print(r[2])
elif mode == 'compare':
    got = {}
    for l in sys.stdin:
        p, a, b, t = l.rstrip('\n').split('\t'); got[p] = (a, b, t)
    bad = 0
    for sec, n, p, a, b, own, c in rows:
        g = got[p]
        if g[2] != 'tracked' or g[0] != a or g[1] != b:
            bad += 1; print('DIFF s.%d L%d %s: table %s/%s, baseline %s/%s %s' % (sec, n, p, a, b, g[0], g[1], g[2]))
    print('rows', len(rows), '(s.1 %d, s.3 %d); differences %d' % (sum(1 for r in rows if r[0] == 1), sum(1 for r in rows if r[0] == 3), bad))
    print('s.1 totals: lines %d bytes %d' % (sum(int(r[3]) for r in rows if r[0] == 1), sum(int(r[4]) for r in rows if r[0] == 1)))
elif mode == 'owners':
    for sec, n, p, a, b, own, c in rows:
        if sec == 3: print('L%d | %s | %s' % (n, p, own))
