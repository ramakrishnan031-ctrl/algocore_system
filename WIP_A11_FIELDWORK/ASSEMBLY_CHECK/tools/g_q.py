"""Section G 1.8: for each question row, (1) every STUDY section listed exists; (2) each statement cited is cited in one of
the listed STUDY sections (or in the section 'inputs'); (3) each cited statement exists."""
import sys, re
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
S = lines('ASSEMBLY/A11_STUDY_2026-12-12.md')
EVI = set()
for p in PARTS:
    for i, l0, blk in blocks(lines(PARTS[p][2]), p): EVI.add(i)
def expand(s):
    out = []
    for a, b in re.findall(r'(P\d-S\d{3})(?:\s*(?:to|-)\s*(?:P\d-)?S?(\d{3}))?', s):
        if b: out += ['%sS%03d' % (a[:3], n) for n in range(int(a[4:]), int(b) + 1)]
        else: out.append(a)
    return out + re.findall(r'P\d-M\d\d', s)
# section spans
heads = []
for n, l in enumerate(S):
    m = re.match(r'^(##|###) (\d+(?:\.\d+)?)\.? ', l)
    if m: heads.append((m.group(2), n))
span = {}
for k, (h, n) in enumerate(heads):
    end = len(S)
    for h2, n2 in heads[k + 1:]:
        if '.' not in h or h2.split('.')[0] != h.split('.')[0] or '.' not in h2:
            if '.' not in h and '.' in h2 and h2.split('.')[0] == h: continue
            end = n2; break
    span[h] = (n, end)
def secs(cell):
    out = []
    for a, b in re.findall(r'(\d+(?:\.\d+)?)(?: to (\d+(?:\.\d+)?))?', cell):
        if b:
            maj = a.split('.')[0]; out += ['%s.%d' % (maj, x) for x in range(int(a.split('.')[1]), int(b.split('.')[1]) + 1)]
        else: out.append(a)
    return out
st = next(n for n, l in enumerate(S) if l.startswith('### 1.8'))
for l in S[st:st + 42]:
    if not re.match(r'^\| [A-H]\d', l): continue
    c = [x.strip() for x in l.strip().strip('|').split(' | ')]
    ss = secs(c[2]); miss_sec = [x for x in ss if x not in span]
    ids = expand(c[3]); noex = [i for i in ids if i not in EVI]
    txt = '\n'.join('\n'.join(S[span[x][0]:span[x][1]]) for x in ss if x in span)
    cited = set(expand(txt))
    notin = [i for i in ids if i not in cited]
    print('%s | sections %s missing %s | ids %d, not existing %s | not cited in listed sections %d: %s' % (c[0][:3], len(ss), miss_sec, len(ids), noex, len(notin), notin[:12]))
