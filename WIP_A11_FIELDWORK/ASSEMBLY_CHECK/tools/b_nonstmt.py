"""B8: draft content outside statement blocks (headings, lists, notes) kept in the evidence file."""
import sys, re
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
verbose = '-v' in sys.argv
for p in range(1, 8):
    DL = lines(PARTS[p][0]); EL = lines(PARTS[p][2])
    inblk = set()
    for id_, ln, blk in blocks(DL, p):
        for k in range(len(blk)): inblk.add(ln + k)
    first = next(i for i, l in enumerate(DL) if l.startswith('## '))
    evtext = norm(' '.join(EL))
    evlines = set(norm(l) for l in EL)
    miss = []; status = 0; total = 0
    # paragraphs outside blocks
    para = []; pstart = None
    def flush():
        global para, pstart
        if para:
            t = norm(' '.join(para))
            if t not in evtext: miss.append((pstart, t))
        para = []; pstart = None
    for i in range(first, len(DL)):
        n = i + 1; l = DL[i]
        if n in inblk or not l.strip():
            flush(); continue
        if l.startswith('STATUS:'):
            flush(); status += 1
            continue
        if l.startswith('#'):
            flush(); total += 1
            if norm(l) not in evlines: miss.append((n, l))
            continue
        total += 1
        if l.startswith("- ") or re.match(r"^\d+\. ", l): flush()
        if pstart is None: pstart = n
        para.append(l)
    flush()
    print('P%d: non-statement lines checked %d, draft STATUS lines %d, not found verbatim in evidence: %d' % (p, total, status, len(miss)))
    for n, t in miss: print('    draft L%d: %s' % (n, t[:260]))
