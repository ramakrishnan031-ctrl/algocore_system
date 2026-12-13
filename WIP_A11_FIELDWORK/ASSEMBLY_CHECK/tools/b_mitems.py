"""Word diff of each adopted MISSED item: check section B text -> evidence final text."""
import sys, re, difflib
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
for p in [int(a) for a in sys.argv[1:]] or range(1, 8):
    CL = lines(PARTS[p][1])
    # check items: lines starting with optional bullet/heading and the M id
    items = {}
    rx = re.compile(r'^(?:- |#+ |\*\*|### )?\**(P%d-M\d{2})\b' % p)
    i = 0
    while i < len(CL):
        m = rx.match(CL[i])
        if m and m.group(1) not in items:
            j = i + 1
            while j < len(CL) and CL[j].strip() and not rx.match(CL[j]) and not CL[j].startswith('#') and not CL[j].startswith('STATUS'):
                j += 1
            items[m.group(1)] = (i + 1, norm(' '.join(CL[i:j])))
            i = j
        else:
            i += 1
    for id_, ln, blk in blocks(lines(PARTS[p][2]), p):
        if '-M' not in id_: continue
        fin, segs = split_ev(blk)
        ft = norm(' '.join(fin))
        if id_ not in items:
            print('##', id_, 'EV L%d: no check item found' % ln); continue
        cl, ct = items[id_]
        a, b = ct.split(' '), ft.split(' ')
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        print('## %s EV L%d <- check L%d; similarity %.3f' % (id_, ln, cl, sm.ratio()))
        for op, a1, a2, b1, b2 in sm.get_opcodes():
            if op != 'equal':
                print('   %s @..%s.. : [%s] -> [%s]' % (op, ' '.join(a[max(0,a1-5):a1]), ' '.join(a[a1:a2])[:600], ' '.join(b[b1:b2])[:600]))
        for s in segs:
            if s[0] in ('mark',): print('   MARK', norm(' '.join(s[1])))
