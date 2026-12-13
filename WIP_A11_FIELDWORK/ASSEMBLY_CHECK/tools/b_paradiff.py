"""Word diff of a draft paragraph (by start line) against the evidence text around its first words."""
import sys, re, difflib
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
p = int(sys.argv[1]); starts = [int(x) for x in sys.argv[2:]]
DL = lines(PARTS[p][0]); EL = lines(PARTS[p][2])
def para(L, i):
    out = [L[i]]; j = i + 1
    while j < len(L) and L[j].strip() and not L[j].startswith('- ') and not L[j].startswith('#') and not L[j].startswith('STATUS'):
        out.append(L[j]); j += 1
    return norm(' '.join(out)), j
for s in starts:
    dt, _ = para(DL, s - 1)
    key = dt[:40]
    cand = [i for i, l in enumerate(EL) if norm(l)[:25] == key[:25]]
    if not cand:
        key2 = ' '.join(dt.split()[:4]); cand = [i for i, l in enumerate(EL) if norm(l).startswith(key2)]
    if not cand: print('draft L%d: no evidence paragraph found: %s' % (s, dt[:100])); continue
    et, _ = para(EL, cand[0])
    a, b = dt.split(' '), et.split(' ')
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    print('## draft L%d -> EV L%d (ratio %.3f)' % (s, cand[0] + 1, sm.ratio()))
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        if op != 'equal': print('   %s @..%s.. [%s] -> [%s]' % (op, ' '.join(a[max(0,a1-4):a1]), ' '.join(a[a1:a2])[:400], ' '.join(b[b1:b2])[:600]))
