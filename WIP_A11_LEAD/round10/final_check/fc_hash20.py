import sys, re, hashlib; sys.path.insert(0, '/home/user/a11_lead/round10/final_check')
from fc_lib import *
S = 'STUDY'
t = rd(S); lines = t.split('\n'); n = 0
for k in ['P1','P2','P3','P4','P5','P6','P7','INV','HO']:
    p = FILES[k]; data = p.read_bytes(); h = hashlib.sha256(data).hexdigest(); nl = data.count(b'\n') + (0 if data.endswith(b'\n') else 1)
    nl = len(p.read_text().split('\n')) if not data.endswith(b'\n') else data.count(b'\n')
    for i, l in enumerate(lines):
        if l.startswith(f'| `{p.name}` |'):
            cells = l.split(' | '); cells[-2] = str(nl); cells[-1] = h + ' |'
            lines[i] = ' | '.join(cells); n += 1
wr(S, '\n'.join(lines)); print('rows updated', n); print('\n'.join(LOG))
