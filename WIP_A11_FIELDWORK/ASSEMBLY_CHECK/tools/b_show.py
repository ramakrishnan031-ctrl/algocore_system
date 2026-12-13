"""Show changed and added statements of a part for reading: markers, word diff draft->final, check note, Resolution lines.
Usage: b_show.py <part> [first_index last_index] [--ids ID ...]"""
import sys, difflib
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
p = int(sys.argv[1])
ids = sys.argv[sys.argv.index('--ids')+1:] if '--ids' in sys.argv else None
D = {b[0]: b for b in blocks(lines(PARTS[p][0]), p)}
V = check_verdicts(p)
items = []
for id_, ln, blk in blocks(lines(PARTS[p][2]), p):
    fin, segs = split_ev(blk)
    if any(s[0] in ('mark', 'dw') for s in segs) or '-M' in id_:
        items.append((id_, ln, fin, segs))
if ids: items = [x for x in items if x[0] in ids]
elif len(sys.argv) > 3 and sys.argv[2].isdigit():
    items = items[int(sys.argv[2]):int(sys.argv[3])]
for id_, ln, fin, segs in items:
    print('#### %s  EV L%d' % (id_, ln))
    for s in segs:
        if s[0] == 'mark': print('  MARK', norm(' '.join(s[1])))
    ft = norm(' '.join(fin))
    if id_ in D:
        dt = norm(' '.join(D[id_][2]))
        a, b = dt.split(' '), ft.split(' ')
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        for op, a1, a2, b1, b2 in sm.get_opcodes():
            if op != 'equal':
                ctx = ' '.join(a[max(0, a1-6):a1])
                print('  DIFF %s @..%s.. : [%s] -> [%s]' % (op, ctx, ' '.join(a[a1:a2]), ' '.join(b[b1:b2])))
        print('  CHECK %s (check L%d): %s' % (V[id_][0], V[id_][2], V[id_][1]))
    else:
        print('  FINAL:', ft)
    for s in segs:
        if s[0] == 'res': print('  RES', norm(' '.join(s[1])))
        if s[0] == 'dw': print('  DW-HEAD', norm(' '.join(s[1])))
    print()
