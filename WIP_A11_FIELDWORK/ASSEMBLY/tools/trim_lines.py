"""Trim a list statement's 'Draft wording:' quote to the quoted lines that no longer appear in the statement
(heading becomes 'Draft wording (changed lines):'). Usage: trim_lines.py <file> <ID>[,<ID>...] [--dry]"""
import re, sys
p = sys.argv[1]; ids = sys.argv[2].split(','); dry = '--dry' in sys.argv
L = open(p, encoding='utf-8').read().split('\n')
STMT = re.compile(r'^- (P\d-[SM]\d{2,3})\b')
for sid in ids:
    i0 = [i for i, l in enumerate(L) if STMT.match(l) and STMT.match(l).group(1) == sid]
    assert len(i0) == 1, sid
    i0 = i0[0]; i1 = i0 + 1
    while i1 < len(L) and not STMT.match(L[i1]) and not L[i1].startswith('#'):
        i1 += 1
    d = [k for k in range(i0, i1) if L[k] == '  Draft wording:']
    assert len(d) == 1, sid
    d = d[0]
    stop = min(k for k in range(i0, i1) if L[k].strip().startswith(('(corrected at', '(binding', 'Check (')))
    cur = set(x.strip() for x in L[i0:stop])
    k = d + 1; q = []
    while k < i1 and L[k].startswith('  >'):
        q.append(L[k]); k += 1
    keep = [x for x in q if x[3:].strip() and x[3:].strip() not in cur and x[3:].strip().lstrip('- ') not in cur]
    print(sid, len(q), '->', len(keep))
    for x in keep: print('   ', x[:120])
    if not dry:
        L[d:k] = ['  Draft wording (changed lines):'] + keep
if not dry:
    open(p, 'w', encoding='utf-8').write('\n'.join(L))
