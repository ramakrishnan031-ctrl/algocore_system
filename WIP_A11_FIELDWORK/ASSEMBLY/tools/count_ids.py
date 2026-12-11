"""Count statement IDs in an evidence file against its draft.
Usage: count_ids.py <evidence file> <draft file> <Pn> <adopted MISSED IDs comma-separated or ->"""
import re, sys
ev, dr, part, extra = sys.argv[1:5]
extra = [] if extra == '-' else extra.split(',')
SID = re.compile(r'^- (%s-[SM]\d{2,3})\b' % part)
def ids(path):
    out = []
    for l in open(path, encoding='utf-8'):
        m = SID.match(l)
        if m: out.append(m.group(1))
    return out
E = ids(ev); D = ids(dr)
L = open(ev, encoding='utf-8').read().split('\n')
blocks = {}
cur = None
for l in L:
    m = SID.match(l)
    if m: cur = m.group(1); blocks[cur] = []
    elif l.startswith('#') or l.startswith('**'): cur = None
    if cur: blocks[cur].append(l)
dups = sorted({x for x in E if E.count(x) > 1})
drafts_in_ev = [x for x in E if '-S' in x]
missing = [x for x in D if x not in E]
order_ok = drafts_in_ev == D
added = [x for x in E if '-M' in x]
corr = [x for x in drafts_in_ev if any(t.strip().startswith(('(corrected at', '(binding correction')) for t in blocks[x])]
dw = [x for x in drafts_in_ev if any(t.strip().startswith('Draft wording') for t in blocks[x])]
nocheck = [x for x in drafts_in_ev if not any(t.strip().startswith('Check (%s CHECK A)' % part) for t in blocks[x])]
print('draft statements: %d; in evidence: %d; order same: %s; duplicates: %s; missing: %s' % (len(D), len(drafts_in_ev), order_ok, dups, missing))
print('added at check (in file): %d %s; expected %s; equal: %s' % (len(added), added, extra, sorted(added) == sorted(extra)))
print('corrected (marker): %d; with Draft wording: %d; as written: %d' % (len(corr), len(dw), len(drafts_in_ev) - len(corr)))
print('marker without Draft wording:', [x for x in corr if x not in dw]); print('Draft wording without marker:', [x for x in dw if x not in corr])
print('no Check line:', nocheck)
print('total statements:', len(E))
print('corrected IDs:', ','.join(corr))
