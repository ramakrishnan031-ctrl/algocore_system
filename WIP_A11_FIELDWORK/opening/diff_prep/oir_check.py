import re, sys
p = sys.argv[1]
txt = open(p, encoding='utf-8').read().split('\n')
entries = []
cur = None
for i, line in enumerate(txt, 1):
    m = re.match(r'^### (A\d\d-\d+) — ', line)
    if m:
        cur = {'id': m.group(1), 'line': i, 'fields': {}}
        entries.append(cur)
        continue
    if line.startswith('## '):
        cur = None
        continue
    if cur is not None:
        fm = re.match(r'^\| ([^|]+?) \| (.*) \|$', line)
        if fm:
            cur['fields'][fm.group(1)] = fm.group(2)
pat = re.compile(r'(?<![A-Za-z0-9-])A11(?![0-9])')
owner, other = [], []
for e in entries:
    if pat.search(e['fields'].get('Owner', '')):
        owner.append(e['id'])
    else:
        hits = [k for k, v in e['fields'].items() if pat.search(v)]
        head_hit = False
        if hits:
            other.append((e['id'], hits))
print('entries', len(entries))
print('OWNER', len(owner), ', '.join(owner))
print('OTHER', len(other), other)
