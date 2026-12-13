"""Section A: recompute SHA-256 of every file listed in the start log and compare with the start values."""
import hashlib, re
F = '/home/user/a11_fieldwork/'
rows = []
for ln in open(F + 'ASSEMBLY_CHECK/A11_ASSEMBLY_CHECK_START_LOG.md', encoding='utf-8'):
    m = re.search(r'start: (\S+) SHA-256 (\w+) (MATCH|DIFFER) \(expected (\w+)\)', ln)
    if m:
        now = hashlib.sha256(open(F + m.group(1), 'rb').read()).hexdigest()
        rows.append((m.group(1), m.group(2), m.group(3), 'unchanged' if now == m.group(2) else 'CHANGED ' + now))
print('| # | File (relative to /home/user/a11_fieldwork/) | SHA-256 at start | Expected | Now |')
print('|---|---|---|---|---|')
for i, r in enumerate(rows, 1):
    print('| %d | %s | %s | %s | %s |' % (i, r[0], r[1], r[2], r[3]))
