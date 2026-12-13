"""B7: every draft table line is in the evidence file; unchanged rows equal; changed rows quoted in Draft wording."""
import sys, re
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
def strip_q(ln): return re.sub(r'^\s*>( |$)', '', ln)
for p in (1, 2, 3, 4, 5, 6, 7):
    DL = lines(PARTS[p][0]); EL = lines(PARTS[p][2])
    dtab = [(i+1, l) for i, l in enumerate(DL) if re.match(r'^\s*\|', l)]
    if not dtab: continue
    D = blocks(DL, p); E = {b[0]: b for b in blocks(EL, p)}
    owner = {}
    for id_, ln, blk in D:
        for k in range(len(blk)): owner[ln + k] = id_
    evall = set(l.strip() for l in EL)
    same = changed = missing = outside = 0; notes = []
    for n, l in dtab:
        id_ = owner.get(n)
        if not id_:
            outside += 1
            if l.strip() not in evall: notes.append('draft L%d (no statement) not in evidence: %s' % (n, l[:100]))
            continue
        fin, segs = split_ev(E[id_][2])
        fl = set(x.strip() for x in fin)
        if l.strip() in fl: same += 1; continue
        changed += 1
        quoted = set(strip_q(x).strip() for s in segs if s[0] == 'q' for x in s[1])
        if l.strip() not in quoted:
            missing += 1; notes.append('%s draft L%d changed row NOT quoted: %s' % (id_, n, l[:120]))
    print('P%d: draft table lines %d (in statements %d, outside %d); unchanged %d; changed %d; changed-but-unquoted %d' % (p, len(dtab), len(dtab)-outside, outside, same, changed, missing))
    for x in notes: print('   ', x)
    # changed rows per statement
    per = {}
    for n, l in dtab:
        id_ = owner.get(n)
        if id_:
            fin, segs = split_ev(E[id_][2])
            if l.strip() not in set(x.strip() for x in fin): per.setdefault(id_, []).append(n)
    print('   changed rows by statement:', {k: len(v) for k, v in per.items()})
