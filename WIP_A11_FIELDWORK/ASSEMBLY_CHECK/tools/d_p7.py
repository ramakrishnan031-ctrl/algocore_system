"""Section D: P-6, P-7, P-8 texts (addendum Rev 1) against EV-P7, built from the draft; STUDY 19.1-19.3 lists."""
import sys, re
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
A = norm(' '.join(lines('inputs/assembly/A11_ROUND8_E4_ADDENDUM_SCOPE_QUESTIONS_FOR_ASSEMBLY_REV1_2026-12-12.txt')))
exp = {}
exp['P7-S131'] = re.search(r'Its last sentence is replaced by: "(.*?)" Mark it', A).group(1)
for s in ('P7-S119', 'P7-S120'):
    exp[s] = re.search(s + r': "(Allocation note.*?)"', A).group(1)
tmpl = re.search(r'sentence with "(Allocation note \(Claude.*?)", with <treatment>', A).group(1)
for k in range(121, 129):
    s = 'P7-S%03d' % k
    t = re.search(s + r' \([^)]*\): "(.*?)"', A).group(1)
    exp[s] = tmpl.replace('<treatment>', t)
D = {b[0]: b for b in blocks(lines(PARTS[7][0]), 7)}
E = {b[0]: b for b in blocks(lines(PARTS[7][2]), 7)}
for s in sorted(exp):
    dt = norm(' '.join(D[s][2]))
    fin, segs = split_ev(E[s][2])
    ft = norm(' '.join(fin))
    i = dt.rfind('OPEN FOR RAMA:')
    built = dt[:i] + exp[s]
    built = built.replace('- %s OPEN QUESTION' % s, '- %s FACT' % s, 1)
    mk = [norm(' '.join(x[1])) for x in segs if x[0] == 'mark']
    print(s, 'draft label OQ:', dt.startswith('- %s OPEN QUESTION' % s), '| final == draft with only the last sentence replaced and label FACT:', ft == built,
          '| OPEN FOR RAMA left:', 'OPEN FOR RAMA' in ft, '| inline labels kept:', [w for w in ('INTERPRETATION', 'UNKNOWN / NOT ESTABLISHED') if w in dt and w in ft], '| marker:', mk)
    if ft != built:
        a, b = ft, built
        k = next((j for j in range(min(len(a), len(b))) if a[j] != b[j]), min(len(a), len(b)))
        print('   diff at', k, repr(a[k-60:k+80]), '||', repr(b[k-60:k+80]))
S = lines('ASSEMBLY/A11_STUDY_2026-12-12.md')
for n, l in enumerate(S, 1):
    if re.match(r'^#+ 19', l): print('STUDY L%d %s' % (n, l))
