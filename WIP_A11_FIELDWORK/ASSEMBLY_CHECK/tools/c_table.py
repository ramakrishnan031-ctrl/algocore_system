"""Section C verdict table: one line per ledger row."""
import sys, re
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
OVR = {'C032': ('CORRECTED', 'AC-01'), 'C094': ('CORRECTED', 'AC-01'), 'C095': ('CORRECTED', 'AC-01'),
       'C041': ('CORRECTED', 'AC-03'), 'C147': ('CORRECTED', 'AC-04'), 'C018': ('CONFIRMED', 'target text right; Resolution line missing, AC-02')}
L = lines('ASSEMBLY/A11_ASSEMBLY_LOG.md')
print('| Row | Log line | Target | Verdict | Note |')
print('|---|---|---|---|---|')
n = 0; cnt = {}
for i, ln in enumerate(L, 1):
    if re.match(r'^\| C\d{3} \|', ln):
        c = [x.strip() for x in ln.strip().strip('|').split(' | ')]
        v, note = OVR.get(c[0], ('CONFIRMED', ''))
        cnt[v] = cnt.get(v, 0) + 1
        print('| %s | L%d | %s | %s | %s |' % (c[0], i, c[2], v, note or '-'))
print()
print('Counts: ' + ', '.join('%s %d' % kv for kv in sorted(cnt.items())) + '; rows %d' % sum(cnt.values()))
