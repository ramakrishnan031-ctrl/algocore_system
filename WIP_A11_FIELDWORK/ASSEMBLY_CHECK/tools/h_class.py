"""Section H: ISSUE / MATCH words in the ten files outside (a) the inherited-item sections of the part files and EV-HO,
(b) negations ('no ISSUE or MATCH' and the like), (c) checksum or start-log MATCH words. Prints the rest."""
import sys, re, glob
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
files = ['ASSEMBLY/A11_STUDY_2026-12-12.md'] + sorted(x.replace(F + '/', '') for x in glob.glob(F + '/ASSEMBLY/evidence/*.md'))
neg = re.compile(r'(no|No|never as|without|nor|not an?|reclassifies nothing: no statement carries)\s+(an? )?(finding classification \(no )?(ISSUE|MATCH)|ISSUE (or|/|,) ?MATCH classification|ISSUE/MATCH classification|MATCH, 0 DIFFER|SHA-256[^|]*MATCH|\d+ MATCH|\(no ISSUE / MATCH\)')
for f in files:
    L = lines(f); sec = ''
    for n, l in enumerate(L, 1):
        if l.startswith('## '): sec = l
        if not re.search(r'\b(ISSUE|MATCH)(ES|S)?\b', l): continue
        if 'PRIOR_TOPIC' in f: continue
        if re.search(r'inherit|Inherit|prior-topic|handoff|Handoff|ledger', sec, re.I) and 'STUDY' not in f: continue
        if neg.search(l): continue
        print('%s L%d [%s]: %s' % (f.split('/')[-1][:26], n, sec[:40], l.strip()[:200]))
