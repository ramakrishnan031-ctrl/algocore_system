"""Print final texts of given statement IDs (any part), whitespace-joined, optionally cut to N chars and filtered by keywords."""
import sys, re
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
args = sys.argv[1:]
cut = int(args.pop(0)) if args and args[0].isdigit() else 100000
for id_ in args:
    p = int(id_[1])
    for i, l0, blk in blocks(lines(PARTS[p][2]), p):
        if i == id_:
            fin, segs = split_ev(blk)
            print('%s (L%d): %s\n' % (id_, l0, norm(' '.join(fin))[:cut]))
