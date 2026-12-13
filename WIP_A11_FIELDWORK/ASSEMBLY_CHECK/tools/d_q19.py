"""Section D/G: STUDY 19.1 and 19.2 quotes against EV-P7 final texts."""
import sys, re
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
E = {b[0]: b for b in blocks(lines(PARTS[7][2]), 7)}
S = lines('ASSEMBLY/A11_STUDY_2026-12-12.md')
for n in range(964, 980):
    l = S[n - 1]
    m = re.match(r'^- (P7-S\d{3}) ', l)
    if not m: continue
    s = m.group(1)
    fin, segs = split_ev(E[s][2])
    ft = norm(' '.join(fin))[2:]
    st = norm(l[2:])
    print(s, 'STUDY L%d' % n, 'equal:', st == ft, '| STUDY starts with final text:', st.startswith(ft), '| final in STUDY:', ft in st)
    if ft not in st:
        k = next((j for j in range(min(len(st), len(ft))) if st[j] != ft[j]), None)
        print('   ', repr(st[k-60:k+60]), '||', repr(ft[k-60:k+60]))
