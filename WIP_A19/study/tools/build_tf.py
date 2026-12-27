#!/usr/bin/env python3
"""build_tf.py: writes the table part of the unit-test evidence file from the reading notes (N4_area*.md), the inventory and the
Audit Findings Register. Lines F|finding|verdict|tests|reason and T|file|n|real or replaced|remarks. Checks the counts first."""
import sys, re, glob, json, collections
sys.path.insert(0, 'tools')
from afr import rows
NAMES = ["Order placement and order states","Reconciliation and broker state","Capital, sizing and risk limits","Protection and exits","Kill switch, circuit breakers and recovery","End of day and square-off","Broker adapter and login","Startup, restart and market time","Signal intake","Strategy screening and hard gate","Database and migrations","The tests that keep a test run away from the network and from real data"]
WHY = {
'S': "A03 R-04;A04 MO-03;A10 AE-16;A12 AR-44;A09 RE-03;A11 RQ-13;A13 KE-16;A03 P-01;A12 AM-06;A14 DV-01;A12 EQ-09;A01 C10g;A06 PQ-07;A08 FC-07;A08 RT-01;A07 RP-09;A12 EQ-13",
'W': "A13 KE-04;A01 C1;A01 C2;A01 C3;A12 AR-23;A02 T-02;A07 EG-01;A02 K-29;A03 J-06;A03 Z-02",
'A': "A10 AS-08;A12 AR-16;A11 RQ-26;A11 XF-22;A12 EQ-28;A12 AM-05;A04 OA-08;A01 C17;A01 C18;A03 U-07;A03 R-07;A11 XF-30",
'N': "A09 FL-01;A11 FP-36;A11 RQ-20;A13 KE-08;A12 EQ-21;A14 NC-01;A06 WI-03;A03 J-12;A03 Q-08;A03 R-05",
}
WHY = {f: k for k, v in WHY.items() for f in v.split(';')}
R = {(r['topic'] + ' ' + r['id']): r for r in rows()}
inv = {r['path'].split('/')[-1]: r for r in json.load(open('/home/user/a19out/inventory.json'))}
man = open('ev/A19_MANIFEST_TWELVE_AREAS_2026-12-27.md', encoding='utf-8').read()
def cls(f):
    r = R[f]
    m = re.search(r'^- ' + re.escape(f) + r'(?: \[(\d)\])?: ', man, re.M)
    assert m, f
    if m.group(1): return 'ISSUE [%s]' % m.group(1)
    before = man[:m.start()]
    return 'KNOWN DEFECT, ' + ('given' if before.rfind('KNOWN DEFECT, given') > before.rfind('KNOWN DEFECT, contested') else 'contested')
def cut(t, n=170):
    t = t.replace('\n', ' ')
    if len(t) <= n: return t
    t = t[:n].rsplit(' ', 1)[0]
    if t.count('`') % 2: t = t.rsplit('`', 1)[0].rstrip()
    return t.rstrip(' ,;:') + ' (…)'
out = []; tot = collections.Counter(); why = collections.Counter(); kd = collections.Counter(); nf = nt = 0; fi = 0; ti = 0; used = set()
for a, name in enumerate(NAMES, 1):
    p = glob.glob('notes/N4_area%02d*' % a)[0]
    L = [l.rstrip('\n') for l in open(p, encoding='utf-8')]
    F = [l.split('|', 4)[1:] for l in L if l.startswith('F|')]; T = [l.split('|', 4)[1:] for l in L if l.startswith('T|')]
    n = 0; tb = []
    for t in T:
        k = int(re.match(r'\d+', t[1]).group()); n += k; ti += 1
        r = inv[t[0]]; al = len(r['tests'])
        tb.append('| UT-F%03d | `%s` | %s of %d | %s | %s |' % (ti, t[0], k, al, t[2], (t[3].strip() or '—')))
    nf += len(T); nt += n
    out += ['### Area %d. %s' % (a, name), '', '%d files, %d test functions read.' % (len(T), n), '', '| ID | File | Read | Real or replaced | Remarks |', '|---|---|---|---|---|'] + tb + ['']
    if not F: out += ['No finding of the approved records was chosen for this area.', '']; continue
    out += ['| ID | Finding | What the finding says | Class | Answer | Tests | Why |', '|---|---|---|---|---|---|---|']
    for f, v, tests, reason in F:
        fi += 1; c = cls(f); used.add(f)
        w = 'P' if v == 'PINS' else WHY.get(f, 'B')
        assert not (v == 'PINS' and f in WHY), f
        assert v in ('NO', 'PINS')
        why[w] += 1; kd[(c.split(',')[0].split(' [')[0], c.split(', ')[1] if ', ' in c else '', w == 'P')] += 1
        out.append('| TF-%03d | %s | %s | %s | %s | %s | %s |' % (fi, f, cut(R[f]['finding']), c, w, tests, reason))
    out.append('')
assert set(WHY) <= used, set(WHY) - used
open('out/tf_table.md', 'w', encoding='utf-8').write('\n'.join(out))
print(nf, nt, fi, dict(why), dict(kd))
