"""Section F: EV-HO's copied check rows against the checks' section C table lines (each cell's text present)."""
import sys, re
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
E = lines('ASSEMBLY/evidence/A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md')
CK = {p: lines(PARTS[p][1]) for p in PARTS}
n = 0; bad = 0
for k, l in enumerate(E, 1):
    m = re.search(r'Check \(P(\d) CHECK section C\): row "([^"]*)" \(check L(\d+)\): (.*)$', l)
    if not m: continue
    p, rowid, ln, rest = int(m.group(1)), m.group(2), int(m.group(3)), norm(m.group(4))
    src = CK[p][ln - 1]
    cells = [norm(c) for c in src.strip().strip('|').split('|')]
    n += 1
    miss = [c for c in cells[1:] if c and c not in rest]
    if not src.startswith('|') or norm(rowid.split(' ')[0]) not in cells[0] or miss:
        bad += 1; print('L%d P%d check L%d %s: missing cells %s' % (k, p, ln, rowid, [x[:60] for x in miss]), '| source starts', src[:60])
print('copied rows', n, 'with a difference', bad)
