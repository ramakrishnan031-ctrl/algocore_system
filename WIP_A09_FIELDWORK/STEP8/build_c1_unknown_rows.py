"""C1: the 13 unraised A09 UNKNOWN / NOT ESTABLISHED rows' "Raised with Rama" wording. Working file; never committed (D-17).
Usage: python3 -I build_c1_unknown_rows.py <algocore_repo_root>. Base: registers at 9509fe7."""
import re
import sys

AFR = sys.argv[1] + '/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/AUDIT_FINDINGS_REGISTER_2026-11-06.md'
OLD = 'Not yet raised (A09\'s issue discussion continues)'
GEN = ('Not raised: an UNKNOWN / NOT ESTABLISHED audit item, with no treatment (not an omitted question or treatment); Rama was not asked '
       'to decide it; the issue discussion ended on 08-Dec-2026 without an intent question on it')
NQ = 'No question of its own: an UNKNOWN / NOT ESTABLISHED audit item, with no treatment; Rama was not asked to decide it; '
END = '; the issue discussion ended on 08-Dec-2026'
B23 = 'B23 (the open-position limit\'s value), was put in batch 1 (07-Dec-2026) and answered OPEN (Open Issues Register A09-35)'
NEW = {
    'PD-13': GEN, 'PS-29': GEN, 'RE-05': GEN, 'RE-12': GEN, 'RE-13': GEN, 'FL-21': GEN, 'LR-18': GEN, 'GA-08': GEN,
    'PD-16': NQ + 'the question whose entry names its point A09-U-01, ' + B23 + END,
    'PS-15': NQ + ('the questions whose entries name its point (2), A09-U-10, and A09-U-01, which it cites, B21 (the delivery book) and '
                   'B23 (the open-position limit\'s value), were put in batch 1 (07-Dec-2026) and answered OPEN (Open Issues Register A09-33 '
                   'and A09-35)') + END,
    'RE-09': NQ + ('the question that bears on its intended recording, A09-Q-05 (B5), was put in batch 1 (07-Dec-2026) and answered OPEN '
                   '(Open Issues Register A09-17); A09-Q-04, on where the routing point is examined, was not asked (settled by D-44, P1 and '
                   'P5)') + END,
    'RE-14': NQ + 'the question whose entry names A09-U-01, which its point (1) cites, ' + B23 + END,
    'XC-03': NQ + 'the question whose entry names A09-U-01, which its points 2 and 4 cite, ' + B23 + END,
}
assert len(NEW) == 13

t = open(AFR, encoding='utf-8').read()
old_tail = ('previously read "every other entry is not yet raised", which did not fit those six); no result, classification, severity, latent '
            'label, count, batch-1 to batch-7 row or UNKNOWN / NOT ESTABLISHED row changed; no entry of A01 to A08 changed.')
assert t.count(old_tail) == 1
t = t.replace(old_tail, old_tail + (
    ' Fifty-seventh version, 2026-12-08: the "Raised with Rama" cells of the 13 A09 UNKNOWN / NOT ESTABLISHED rows not raised with Rama '
    '(PD-13, PD-16, PS-15, PS-29, RE-05, RE-09, RE-12, RE-13, RE-14, FL-21, LR-18, GA-08, XC-03), which read "Not yet raised (A09\'s issue '
    'discussion continues)", now state that the issue discussion ended on 08-Dec-2026 without raising them, in the A08 section\'s wording '
    'for the same case: eight with no related question; PD-16, PS-15, RE-09, RE-14 and XC-03 naming the batch-1 question that bears on '
    'them or whose entry names a point they record or cite (Open Issues Register A09-17, A09-33, A09-35); no classification, treatment, '
    'status or count changed; the six batch-1 UNKNOWN / NOT ESTABLISHED rows and every other entry unchanged.'))
lines = t.split('\n')
a09 = next(i for i, l in enumerate(lines) if l.startswith('## A09 '))
done = set()
for i in range(a09, len(lines)):
    m = re.match(r'\| ([A-Z]{2}-\d\d) \|', lines[i])
    if not m or m.group(1) not in NEW:
        continue
    c = lines[i].rsplit(' | ', 3)
    assert c[1].strip() == OLD, (m.group(1), c[1])
    assert c[2] == 'None (UNKNOWN / NOT ESTABLISHED items receive no treatment)', (m.group(1), c[2])
    assert c[3] == 'UNKNOWN / NOT ESTABLISHED (no treatment) |', (m.group(1), c[3])
    c[1] = NEW[m.group(1)]
    lines[i] = ' | '.join(c)
    done.add(m.group(1))
assert done == set(NEW), set(NEW) - done
t = '\n'.join(lines)
assert t[t.index('\n## A09 '):].count(OLD) == 0
open(AFR, 'w', encoding='utf-8').write(t)
print('OK: 13 rows (8 generic, 5 tailored)')
