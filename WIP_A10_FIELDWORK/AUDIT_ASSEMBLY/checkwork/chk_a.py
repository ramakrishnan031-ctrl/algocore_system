# Assembly checker's own script (section A): dispositions vs manifest. Reads only the AUDIT and the manifest.
import csv, re, sys, collections
AUD = '/home/claude/a10_fieldwork/AUDIT_ASSEMBLY/A10_AUDIT_2026-12-09.md'
MAN = '/home/claude/a10_fieldwork/AUDIT_PLAN/A10_AUDIT_ALLOCATION_MANIFEST.tsv'
lines = open(AUD, encoding='utf-8').read().split('\n')
man = list(csv.DictReader(open(MAN, encoding='utf-8'), delimiter='\t'))
mitems = {r['item'].strip(): r for r in man}
# section boundaries
def find(prefix):
    for i, l in enumerate(lines):
        if l.startswith(prefix): return i
    raise SystemExit('no ' + prefix)
parts = {'AE': ('### 5.2 ', '### 5.3 '), 'AS': ('### 6.2 ', '### 6.3 '), 'AL': ('### 7.2 ', '### 7.3 '), 'AX': ('### 8.2 ', '#### 8.2.4 ')}
TOP = {'A01','A02','A03','A04','A05','A06','A07','A08','A09'}
def norm(cell):
    c = cell.strip().strip('*').strip()
    c = re.sub(r'`', '', c)
    m = re.match(r'^(A10-(?:AP|U)-\d+)\b', c)
    if m: return m.group(1)
    m = re.match(r'^(A0\d)\s+([A-Z0-9]+-[0-9]+[a-z]?|C36a)\b', c)
    if m: return m.group(1) + ' ' + m.group(2)
    m = re.match(r'^([A-Z0-9]+-[0-9]+[a-z]?|C36a)\s*\((A0\d)\b', c)
    if m: return m.group(2) + ' ' + m.group(1)
    return None
found = collections.defaultdict(list)
for p, (a, b) in parts.items():
    s, e = find(a), find(b)
    for i in range(s, e):
        l = lines[i]
        if not l.startswith('|') or l.startswith('|---'): continue
        cells = re.split(r'(?<!\\)\|', l)
        if len(cells) < 3: continue
        k = norm(cells[1])
        if k is None:
            if cells[1].strip() not in ('Item','Prior item (owner)','Prior item','Item (owner)'):
                print('UNPARSED', p, i+1, cells[1][:60])
            continue
        found[k].append((p, i+1))
missing = [k for k in mitems if k not in found]
extra = [k for k in found if k not in mitems]
dups = {k: v for k, v in found.items() if len(v) > 1}
wrongpart = {k: (mitems[k]['part'], v) for k, v in found.items() if k in mitems and any(pp != mitems[k]['part'] for pp, _ in v)}
print('manifest', len(mitems), 'disposed keys', len(found), 'rows', sum(len(v) for v in found.values()))
print('missing', missing); print('extra', extra); print('dups', dups); print('wrongpart', wrongpart)
c = collections.Counter(v[0][0] for v in found.values())
print('by part', dict(c))
