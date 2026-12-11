"""Rule 4 trim for table statements: in the 'Draft wording:' quote of statement <ID>, keep only the
quoted table rows that differ from the corrected table (rows numbered among data rows, from 1) and any
quoted non-table line that no longer appears in the statement; heading becomes 'Draft wording (rows n, m):'.
Usage: trim_draft.py <file> <ID>[,<ID>...] [--dry]"""
import re, sys
p = sys.argv[1]; ids = sys.argv[2].split(','); dry = '--dry' in sys.argv
L = open(p, encoding='utf-8').read().split('\n')
STMT = re.compile(r'^- (P\d-[SM]\d{3})\b')
def block(i0):
    j = i0 + 1
    while j < len(L) and not STMT.match(L[j]) and not L[j].startswith('#') and not L[j].startswith('**'):
        j += 1
    return j
for sid in ids:
    starts = [i for i, l in enumerate(L) if STMT.match(l) and STMT.match(l).group(1) == sid]
    assert len(starts) == 1, (sid, starts)
    i0 = starts[0]; i1 = block(i0)
    dw = [k for k in range(i0, i1) if L[k] == '  Draft wording:']
    assert len(dw) == 1, (sid, 'Draft wording lines', dw)
    d = dw[0]
    cur = [l.strip() for l in L[i0:d]]
    cur_rows = [l for l in cur if l.startswith('|') and not l.startswith('|---')]
    cur_data = cur_rows[1:]
    q = []; k = d + 1
    while k < i1 and L[k].startswith('  >'):
        q.append(L[k][3:].lstrip(' ') if L[k] != '  >' else ''); k += 1
    rest = L[k:i1]
    q_rows = [x for x in q if x.startswith('|') and not x.startswith('|---')]
    q_data = q_rows[1:]
    keep = []; rows = []
    if len(q_data) != len(cur_data):
        print(sid, 'ROW COUNT DIFFERS', len(q_data), len(cur_data)); continue
    for n, (a, b) in enumerate(zip(q_data, cur_data), 1):
        if a != b:
            rows.append(n); keep.append(a)
    curset = set(cur)
    other = [x for x in q if not x.startswith('|') and x.strip() != '' and x.lstrip('- ').strip() not in curset and x not in curset]
    # first quoted line is the statement head "- Pn-Snnn ..."; compare without "- "
    other = [x for x in other if not (x.startswith('- ' + sid) and x[2:] in ' '.join(cur))]
    head = '  Draft wording (rows %s):' % ', '.join(map(str, rows)) if rows else '  Draft wording:'
    newq = [head] + ['  > ' + x for x in keep]
    if other:
        newq += ['  Draft wording (other lines):'] + ['  > ' + x for x in other]
    print(sid, 'rows', rows, 'other', len(other))
    for x in other: print('   OTHER:', x[:110])
    if not dry:
        L[d:k] = newq
if not dry:
    open(p, 'w', encoding='utf-8').write('\n'.join(L))
