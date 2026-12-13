"""Section G: each map assignment (part list item -> A11-U item) is matched by a citation in that A11-U item's text."""
import sys, re
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
S = lines('ASSEMBLY/A11_STUDY_2026-12-12.md')
s17 = next(n for n, l in enumerate(S) if l.startswith('## 17.')); s18 = next(n for n, l in enumerate(S) if l.startswith('## 18.'))
U = {}
for l in S[s17:s18]:
    m = re.match(r'^- \*\*A11-U-(\d\d)\*\* — (.*)', l)
    if m: U[m.group(1)] = m.group(2)
print('A11-U items:', len(U), sorted(U)[0], sorted(U)[-1])
bad = []; n = 0
for l in S[s17:s18]:
    m = re.match(r'^\| (P\d-S\d{3})[^|]* \| (.*) \|$', l)
    if not m: continue
    lst = m.group(1); row = m.group(2)
    for seg in row.split('; '):
        mm = re.match(r'^(\([^)]+\)(?: to \([^)]+\))?|S\d{3}|HISTORICAL legacy texts:) (.*)$', seg)
        if not mm: bad.append(('unparsed', lst, seg)); continue
        it, us = mm.group(1), re.findall(r'U-(\d\d)', mm.group(2))
        for u in us:
            n += 1
            t = U[u]
            if it.startswith('S'): ok = (lst[:3] + it) in t
            elif it.startswith('HIST'): ok = 'P2-S207' in t
            elif ' to ' in it:
                a, b = re.findall(r'\(([a-z])\)', it); ok = all(re.search(re.escape(lst) + r' \(' + c + r'\)', t) or ('%s (%s) to (%s)' % (lst, a, b)) in t for c in [chr(x) for x in range(ord(a), ord(b) + 1)])
            else:
                src = lst if not (lst == 'P4-S135' and it.startswith('(')) else 'P4-S185'
                ok = re.search(re.escape(src) + r' ' + re.escape(it) + r'(?!\d)', t) is not None or re.search(re.escape(src) + r' \([^)]*\) to ' + re.escape(it), t) is not None
            if not ok: bad.append((lst, it, 'U-' + u))
print('assignments tested:', n, '| without a matching citation in the U item:', len(bad))
for b in bad: print('  ', b)
