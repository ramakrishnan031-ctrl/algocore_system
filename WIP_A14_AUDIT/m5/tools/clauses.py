"""Part A: every statement cited, in full, by section, for reading each clause against its source."""
import sys; sys.path.insert(0, '/home/user/a14/m5/tools')
from m5lib import *
ST = statements(); S = open(sys.argv[1], encoding='utf-8').read(); A = S[S.index("## 3. A14 in brief"):S.index("## 6. Refinements")]
a, b = sys.argv[2], sys.argv[3]
A = A[A.index(a):A.index(b)] if b in A else A[A.index(a):]
seen = set()
for l in A.split("\n"):
    for k in sorted(expand(l, r"(?:NS|SW|CM|CS|SR|FI|PI)-S")):
        if k in seen: continue
        seen.add(k); print(L[ST[k][0]][ST[k][1] - 1])
