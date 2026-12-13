"""For pairs 'ID:keyword', print up to 3 contexts of the keyword in the statement's final text (or NONE)."""
import sys, re
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
EV = {}
for p in PARTS:
    for i, l0, blk in blocks(lines(PARTS[p][2]), p):
        fin, segs = split_ev(blk); EV[i] = (l0, norm(' '.join(fin)))
for a in sys.argv[1:]:
    id_, kw = a.split(':', 1)
    l0, t = EV[id_]
    hits = [t[max(0, m.start() - 90):m.end() + 60] for m in re.finditer(re.escape(kw), t)][:3]
    print('%s (L%d) [%s]: %s' % (id_, l0, kw, ' || '.join(hits) if hits else 'NONE'))
