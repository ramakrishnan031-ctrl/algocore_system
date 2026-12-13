"""List statements per part with E4/BC markers and with Resolution lines (for the header revision histories)."""
import sys
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
for p in range(1, 8):
    e4 = []; res = []; chk_only = []
    for id_, ln, blk in blocks(lines(PARTS[p][2]), p):
        fin, segs = split_ev(blk)
        m = [norm(' '.join(s[1])) for s in segs if s[0] == 'mark']
        if any('E4' in x or 'binding' in x for x in m): e4.append(id_)
        if any(s[0] == 'res' for s in segs): res.append(id_)
    print('P%d E4/BC-marked (%d): %s' % (p, len(e4), ' '.join(e4)))
    print('P%d with Resolution (%d): %s' % (p, len(res), ' '.join(res)))
