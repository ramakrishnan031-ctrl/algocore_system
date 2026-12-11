"""Mark correction-ledger rows DONE with the evidence file, section and statement where each now stands.
Usage: mark_done.py <EV code, e.g. EV-P1> <evidence file> <first row> <last row> [override 'Cnnn=text' ...]
The section is the nearest '## ' / '### ' heading number above the first target ID found in the file."""
import re, sys
ev, evf, a, b = sys.argv[1:5]
over = dict(x.split('=', 1) for x in sys.argv[5:])
LOG = '/home/user/a11_fieldwork/ASSEMBLY/A11_ASSEMBLY_LOG.md'
E = open(evf, encoding='utf-8').read().split('\n')
sec = {}; cur = '0'
for l in E:
    m = re.match(r'^#{2,4} (\d+(?:\.\d+)*)\.? ', l)
    if m: cur = m.group(1)
    m = re.match(r'^- (P\d-[SM]\d{2,3})\b', l)
    if m: sec.setdefault(m.group(1), cur)
    m = re.match(r'^\*\*(L1-\d{3}|L2-\d{2}|R-\d{2})', l)
    if m: sec.setdefault(m.group(1), cur)
L = open(LOG, encoding='utf-8').read().split('\n')
lo, hi = int(a[1:]), int(b[1:])
for i, l in enumerate(L):
    m = re.match(r'^\| (C\d{3}) \| ', l)
    if not m: continue
    n = int(m.group(1)[1:])
    if not lo <= n <= hi: continue
    cells = l.split(' | ')
    target = cells[2]
    if m.group(1) in over:
        st = over[m.group(1)]
    else:
        ids = re.findall(r'P\d-[SM]\d{2,3}|L1-\d{3}|L2-\d{2}|R-\d{2}', target)
        locs = ['s.%s %s' % (sec[x], x) for x in ids if x in sec]
        if not locs:
            print('NO LOCATION', m.group(1), target); continue
        st = 'DONE — %s %s' % (ev, '; '.join(locs))
    assert cells[-1].endswith('|')
    cells[-1] = st + ' |'
    L[i] = ' | '.join(cells)
    print(m.group(1), st)
open(LOG, 'w', encoding='utf-8').write('\n'.join(L))
