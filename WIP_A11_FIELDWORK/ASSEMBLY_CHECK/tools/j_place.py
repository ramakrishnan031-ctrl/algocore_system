"""Section J, N-01/N-10/N-14/N-17: the section heading under which each adopted M item sits, and the next block after it."""
import sys, re
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
for p in PARTS:
    L = lines(PARTS[p][2]); head = ''
    bl = blocks(L, p)
    starts = {l0: i for i, l0, b in bl}
    for n, l in enumerate(L, 1):
        if l.startswith('#'): head = l.strip('# ')[:60]
        if n in starts and '-M' in starts[n]:
            # next heading or block after this item
            nxt = next((L[k][:40] for k in range(n, len(L)) if L[k].startswith('#') or (re.match(r'^- P\d-(S|M)', L[k]) and k + 1 != n)), '')
            print('%s L%d under "%s" | next: %s' % (starts[n], n, head, nxt))
