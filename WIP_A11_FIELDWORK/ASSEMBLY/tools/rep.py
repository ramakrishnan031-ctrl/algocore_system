"""Exact replacement helper for evidence files: apply edits listed in a Python file of (old, new[, nth]) tuples.
Usage: rep.py <evidence file> <edits file>. Each old must occur; nth (default: must be unique) picks the occurrence
(1-based); the statement text precedes its quoted draft wording, so nth=1 targets the statement."""
import sys
p, ef = sys.argv[1], sys.argv[2]
s = open(p, encoding='utf-8').read()
ns = {}
exec(open(ef, encoding='utf-8').read(), ns)
for e in ns['EDITS']:
    old, new = e[0], e[1]
    nth = e[2] if len(e) > 2 else None
    n = s.count(old)
    if nth is None:
        assert n == 1, ('count %d' % n, old[:80])
        s = s.replace(old, new)
    else:
        assert n >= nth, ('count %d' % n, old[:80])
        i = -1
        for _ in range(nth):
            i = s.index(old, i + 1)
        s = s[:i] + new + s[i + len(old):]
open(p, 'w', encoding='utf-8').write(s)
print('applied', len(ns['EDITS']))
