"""Part A clause by clause, with the full text of each cited statement not yet shown."""
import sys; sys.path.insert(0, '/home/user/a13_work/m5/tools')
from m5lib import *
ST = statements(); S = open(sys.argv[1], encoding='utf-8').read(); a, b = sys.argv[2], sys.argv[3]
A = S[S.index(a):S.index(b)]; ids = sorted(expand(A, r"(?:KW|TB|RR|IV)-S"))
skip = set(open('/tmp/shown').read().split()) if len(sys.argv) > 4 else set()
for k in ids:
    if k in skip: continue
    print(L[ST[k][0]][ST[k][1] - 1])
open('/tmp/shown', 'w').write("\n".join(skip | set(ids)))
