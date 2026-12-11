"""For every statement with a 'Draft wording:' quote, report whether the current text still equals the quote
(normalised whitespace) -> UNCHANGED means a correction was not applied. Trimmed table quotes: each quoted row
must be absent from the current table. Usage: verify_changed.py <evidence file> <Pn>"""
import re, sys
p, part = sys.argv[1], sys.argv[2]
L = open(p, encoding='utf-8').read().split('\n')
SID = re.compile(r'^- (%s-[SM]\d{2,3})\b' % part)
blocks = []; cur = None
for l in L:
    m = SID.match(l)
    if m: cur = [m.group(1), []]; blocks.append(cur)
    elif l.startswith('#') or l.startswith('**'): cur = None
    if cur: cur[1].append(l)
norm = lambda s: ' '.join(s.split())
bad = 0
for sid, b in blocks:
    dws = [i for i, l in enumerate(b) if l.strip().startswith('Draft wording')]
    if not dws: continue
    end = min([i for i, l in enumerate(b) if l.strip().startswith(('(corrected at', '(binding correction', '(added at check', 'Check (', 'Resolution ('))] + [dws[0]])
    cur_txt = [x for x in b[:end]]
    for d in dws:
        q = []; k = d + 1
        while k < len(b) and b[k].startswith('  >'):
            q.append(b[k][3:].strip()); k += 1
        if '(row' in b[d]:
            for r in q:
                if any(norm(r) == norm(x) for x in cur_txt):
                    print(sid, 'ROW UNCHANGED:', r[:100]); bad += 1
        elif b[d].strip() == 'Draft wording:':
            if norm(' '.join(q)) == norm(' '.join(x.strip() for x in cur_txt)):
                print(sid, 'UNCHANGED'); bad += 1
print('checked; problems:', bad)
