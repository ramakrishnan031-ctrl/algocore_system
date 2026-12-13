"""P7-M01/P7-M02: compare the check's multi-paragraph item text with the evidence final text."""
import sys, re, difflib
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
CL = lines(PARTS[7][1])
def item(start_rx, stop_rx):
    out = []; on = False
    for ln in CL:
        if re.match(start_rx, ln): on = True
        elif on and re.match(stop_rx, ln): break
        if on: out.append(ln)
    return norm(' '.join(out))
chk = {'P7-M01': item(r'^- P7-M01', r'^- P7-M02'), 'P7-M02': item(r'^- P7-M02', r'^## C\.')}
for id_, ln, blk in blocks(lines(PARTS[7][2]), 7):
    if id_ not in chk: continue
    fin, segs = split_ev(blk)
    a = chk[id_].split(' '); b = norm(' '.join(fin)).split(' ')
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    print('##', id_, 'EV L%d similarity %.3f' % (ln, sm.ratio()))
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        if op != 'equal': print('   %s @..%s.. [%s] -> [%s]' % (op, ' '.join(a[max(0,a1-5):a1]), ' '.join(a[a1:a2]), ' '.join(b[b1:b2])))
