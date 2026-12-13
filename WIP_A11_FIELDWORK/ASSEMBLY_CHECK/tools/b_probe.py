import sys; sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
from collections import Counter
for p in range(1, 8):
    D = blocks(lines(PARTS[p][0]), p); E = blocks(lines(PARTS[p][2]), p)
    c = Counter()
    for id_, ln, b in E:
        fin, segs = split_ev(b)
        c[tuple(s[0] for s in segs if s[0] != 'q')] += 1
    print('P%d draft %d ev %d' % (p, len(D), len(E)))
    for k, v in c.most_common(): print('   ', v, k)
