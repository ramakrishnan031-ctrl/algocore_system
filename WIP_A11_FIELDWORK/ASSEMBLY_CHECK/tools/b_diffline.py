"""Word diff of an evidence statement's Check line against the check's verdict and note."""
import sys, difflib
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
p = int(sys.argv[1]); ids = sys.argv[2:]
V = check_verdicts(p); E = {b[0]: b for b in blocks(lines(PARTS[p][2]), p)}
for i in ids:
    fin, segs = split_ev(E[i][2])
    got = ' '.join(x.strip() for s in segs if s[0]=='check' for x in s[1]).split()
    exp = ('Check (P%d CHECK A): %s — %s' % (p, V[i][0], V[i][1])).split()
    sm = difflib.SequenceMatcher(None, exp, got, autojunk=False)
    for op,a1,a2,b1,b2 in sm.get_opcodes():
        if op != 'equal': print(i, op, 'CHECK[', ' '.join(exp[a1:a2]), '] EV[', ' '.join(got[b1:b2]), ']')
    for s in segs:
        if s[0]=='res': print(i, 'RES:', norm(' '.join(s[1])))
