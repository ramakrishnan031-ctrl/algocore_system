"""Section E.2: EV-INV section 2 FH rows against ledger Revision 3 section 4 (fixed-width columns)."""
import sys, re
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
G = lines('inputs/A11_INHERITED_HANDOFF_LEDGER_REV3_2026-12-11.txt')
first = next(l for l in G if l.startswith('FH-01 '))
c2 = first.index('P5-S001'); c3 = first.index('P1', c2 + 18)
fh = {}; cur = None
start = next(i for i, l in enumerate(G) if l.startswith('FH-01 '))
for l in G[start:]:
    m = re.match(r'^(FH-\d\d)  ', l)
    if m:
        cur = m.group(1); fh[cur] = [[], [], []]; body = l[7:]
        off = 7
    elif cur and l.startswith('       ') and l.strip():
        off = 0; body = l
    else:
        if cur and not l.strip(): break
        if cur and not l.startswith(' '): break
        continue
    full = l
    fh[cur][0].append(full[7:c2].strip()); fh[cur][1].append(full[c2:c3].strip()); fh[cur][2].append(full[c3:].strip())
E = lines('ASSEMBLY/evidence/A11_SOURCE_FILE_INVENTORY_2026-12-12.md')
ev = {}
for n, l in enumerate(E, 1):
    m = re.match(r'^\| (FH-\d\d) \| (.*)$', l)
    if m:
        c = [x.strip() for x in l.strip().strip('|').split(' | ')]
        ev.setdefault(m.group(1), (n, c))
bad = 0
for k in sorted(fh):
    code, src, part = (norm(' '.join(x for x in col if x)) for col in fh[k])
    n, c = ev[k]
    res = [norm(c[1]) == code, norm(c[2]) == src, norm(c[3] if len(c) > 3 else '') == part]
    if not all(res):
        bad += 1
        print(k, 'EV-INV L%d' % n, res)
        for i, (a, b) in enumerate(((c[1], code), (c[2], src), (c[3] if len(c) > 3 else '', part))):
            if norm(a) != b: print('   col%d EV : %s\n        LED: %s' % (i + 1, norm(a)[:400], b[:400]))
print('ledger FH rows', len(fh), 'EV-INV FH rows', len(ev), 'rows with a difference', bad)
