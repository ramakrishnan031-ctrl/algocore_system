"""For pairs 'ID:keyword', print up to 3 contexts of the keyword in the WHOLE evidence block (final text, Check, Resolution lines)."""
import sys, re
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
W = int(sys.argv[1]); EV = {}
for p in PARTS:
    for i, l0, blk in blocks(lines(PARTS[p][2]), p): EV[i] = (l0, norm(' '.join(blk)))
for a in sys.argv[2:]:
    id_, kw = a.split(':', 1)
    l0, t = EV[id_]
    hits = [t[max(0, m.start() - W):m.end() + W] for m in re.finditer(re.escape(kw), t)][:3]
    print('%s (L%d) [%s]: %s' % (id_, l0, kw, ' || '.join(hits) if hits else 'NONE'))
