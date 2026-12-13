import sys, re, hashlib; sys.path.insert(0, '/home/user/a11_lead/round10/final_check')
from fc_lib import *
S = 'STUDY'
replace_once(S, "Of the draft statements, 156 are carried in corrected form (P1 31, P2 17, P3 12, P4 12, P5 20, P6 13, P7 51);",
 "Of the draft statements, 164 are carried in corrected form (P1 31, P2 20, P3 12, P4 15, P5 21, P6 13, P7 52), 8 of them corrected first at Claude's final check (P2-S143, P2-S161, P2-S164, P4-S191, P4-S192, P4-S193, P5-S119, P7-S133);", 'F-20')
replace_once(S, "lines and SHA-256 as assembled at Round 9.", "lines and SHA-256 of the files as corrected at Claude's final check (13-Dec-2026).", 'F-20')
t = rd(S); lines = t.split('\n'); n = 0
for k in ['P1','P2','P3','P4','P5','P6','P7','INV','HO']:
    p = FILES[k]; data = p.read_bytes(); h = hashlib.sha256(data).hexdigest(); nl = data.count(b'\n') + (0 if data.endswith(b'\n') else 1)
    nl = len(p.read_text().split('\n')) if not data.endswith(b'\n') else data.count(b'\n')
    for i, l in enumerate(lines):
        if l.startswith(f'| `{p.name}` |'):
            cells = l.split(' | '); cells[-2] = str(nl); cells[-1] = h + ' |'
            lines[i] = ' | '.join(cells); n += 1
wr(S, '\n'.join(lines)); print('rows updated', n); print('\n'.join(LOG))
