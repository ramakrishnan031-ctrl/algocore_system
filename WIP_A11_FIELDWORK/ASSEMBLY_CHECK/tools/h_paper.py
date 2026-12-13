"""Section H: every occurrence of 'paper' (any case) in the ten assembled files, with the statement or line it sits in and
whether it is in final text, a Check line, a Resolution line or a quoted draft wording."""
import sys, re, glob
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
files = ['ASSEMBLY/A11_STUDY_2026-12-12.md'] + sorted(x.replace(F + '/', '') for x in glob.glob(F + '/ASSEMBLY/evidence/*.md'))
W = int(sys.argv[1]) if len(sys.argv) > 1 else 90
tot = 0
for f in files:
    L = lines(f)
    cur = None; seg = 'text'
    for n, l in enumerate(L, 1):
        m = re.match(r'^- (P\d-(?:S\d{3}|M\d\d)|INV-S\d\d)\b', l)
        if m: cur = m.group(1); seg = 'final'
        elif l.startswith('#'): cur = None; seg = 'text'
        if re.match(r'^\s+Check \(', l): seg = 'check'
        elif re.match(r'^\s+Resolution \(', l): seg = 'res'
        elif re.match(r'^\s+Draft wording', l) or re.match(r'^\s+Check wording', l): seg = 'draft'
        for mm in re.finditer(r'paper', l, re.I):
            tot += 1
            print('%s L%d [%s %s]: %s' % (f.split('/')[-1][:22], n, cur or '-', seg, l[max(0, mm.start() - W):mm.end() + W].strip()))
print('total', tot)
