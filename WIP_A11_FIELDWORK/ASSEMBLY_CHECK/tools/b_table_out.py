"""Section B verdict table: one row per carried statement and added item (1,110 rows)."""
import sys, re
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
OVR = {  # verdicts from reading (section B text and section L)
 'P1-M01': ('CORRECTED', 'AC-01'), 'P4-M01': ('CORRECTED', 'AC-01'), 'P4-M02': ('CORRECTED', 'AC-01'),
 'P1-S123': ('MISSED', 'AC-02'), 'P2-S044': ('MISSED', 'AC-03'),
 'P6-S142': ('CORRECTED', 'AC-04'),
}
counts = {}
print('| ID | Evidence file:line | Form | Verdict | Source of any change |')
print('|---|---|---|---|---|')
for p in range(1, 8):
    V = check_verdicts(p)
    for id_, ln, blk in blocks(lines(PARTS[p][2]), p):
        fin, segs = split_ev(blk)
        marks = [norm(' '.join(s[1])).strip('()') for s in segs if s[0] == 'mark']
        hasres = any(s[0] == 'res' for s in segs)
        if '-M' in id_: form = 'added'
        elif marks or any(s[0] == 'dw' for s in segs): form = 'changed'
        else: form = 'unchanged'
        src = '; '.join(marks) if marks else ('—' if not hasres else 'Resolution line only, text unchanged')
        if form == 'added': src = src.replace('added at check: ', 'check section B; ').replace('P%d CHECK section B' % p, 'P%d CHECK B' % p)
        v, ref = OVR.get(id_, ('CONFIRMED', ''))
        if ref: v = '%s (%s)' % (v, ref)
        counts.setdefault(p, {}).setdefault(form, {}).setdefault(v.split(' ')[0], 0)
        counts[p][form][v.split(' ')[0]] += 1
        print('| %s | %s L%d | %s | %s | %s |' % (id_, EVSHORT[p], ln, form, v, src))
tot = 0
print()
for p in counts:
    n = sum(sum(x.values()) for x in counts[p].values()); tot += n
    print('- P%d: %d rows; %s' % (p, n, '; '.join('%s %s' % (f, ', '.join('%s %d' % kv for kv in d.items())) for f, d in counts[p].items())))
print('- Total rows: %d' % tot)
