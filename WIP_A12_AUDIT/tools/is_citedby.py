"""Rewrite the 'Cited by' cell of each IS row from the records that actually cite it."""
import re, sys
draft = sys.argv[1]
names = ['part_AM.md', 'part_EQ.md', 'part_AR.md', 'part_EJ.md', 'part_S4.md']
sec = {'part_AM.md': '5', 'part_EQ.md': '6', 'part_AR.md': '7', 'part_EJ.md': '8', 'part_S4.md': '4'}
cites = {}
for p in names:
    t = open(f'{draft}/{p}', encoding='utf-8').read()
    for ch in re.split(r'(?=^##### [A-Z]{2}-\d+ )|(?=^\| [A-Z]{2}-\d+ \|)|(?=^### )', t, flags=re.M):
        m = re.match(r'^(?:##### |\| )([A-Z]{2}-\d+)', ch)
        rid = m.group(1) if m else f'section {sec[p]}.1'
        for a, b in re.findall(r'IS-(\d{3})(?: to IS-(\d{3}))?', ch):
            for n in range(int(a), int(b or a) + 1):
                cites.setdefault(n, set()).add(rid)
def key(r):
    m = re.match(r'([A-Z]{2})-(\d+)', r)
    return (0, m.group(1), int(m.group(2))) if m else (1, r, 0)
path = f'{draft}/IS_file.md'
s = open(path, encoding='utf-8').read()
def fix(m):
    n = int(m.group(1)); cells = m.group(0).rstrip().rstrip('|').split('|')
    got = sorted(cites.get(n, []), key=key)
    cells[-1] = ' ' + (', '.join(got) if got else '(searched; no record relies on it)') + ' '
    return '|'.join(cells) + '|'
s2 = re.sub(r'^\| IS-(\d{3}) \|.*$', fix, s, flags=re.M)
open(path, 'w', encoding='utf-8').write(s2)
print('rows', len(re.findall(r'^\| IS-\d{3} \|', s2, re.M)), 'uncited', sum(1 for n in set(int(x) for x in re.findall(r'^\| IS-(\d{3}) \|', s2, re.M)) if n not in cites))
