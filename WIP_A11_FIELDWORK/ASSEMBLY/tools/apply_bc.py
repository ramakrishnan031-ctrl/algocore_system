"""Apply a binding correction (BC-01 or BC-02) exactly as the binding record's "as it must read" text.
Usage: apply_bc.py <BC-01|BC-02> <evidence file> <statement ID> <statement prefix in the file, e.g. '- P3-S033 '>
Replaces the statement text (the lines from the statement line up to its first marker / Check line) with the
record's text, [[ ]] markers removed, keeping the record's line breaks (continuation lines indented two spaces);
replaces the '(corrected at E4: TODO)' marker with the binding-correction marker. Prints the applied text."""
import sys
bc, p, sid, prefix = sys.argv[1:5]
R = open('/home/user/a11_fieldwork/inputs/assembly/A11_ASSEMBLY_BINDING_CORRECTIONS_RECORD_REV1.md', encoding='utf-8').read().split('\n')
start_key = {'BC-01': 'P3-S033 as it must read after the change', 'BC-02': 'P4-S145 as it must read after the change'}[bc]
i = [k for k, l in enumerate(R) if l.startswith(start_key)][0] + 1
lines = []
while R[i].startswith('  '):
    lines.append(R[i][2:]); i += 1
text = '\n'.join(lines)
assert text.startswith('"') and text.endswith('"'), (text[:5], text[-5:])
text = text[1:-1].replace('[[', '').replace(']]', '')
tl = text.split('\n')
L = open(p, encoding='utf-8').read().split('\n')
s0 = [k for k, l in enumerate(L) if l.startswith(prefix)]
assert len(s0) == 1, s0
s0 = s0[0]
e = s0 + 1
while not L[e].strip().startswith(('(corrected at', 'Check (', '(binding')):
    e += 1
new = [prefix + tl[0]] + ['  ' + x for x in tl[1:]]
L[s0:e] = new
# marker
m = [k for k in range(s0, s0 + len(new) + 4) if L[k] == '  (corrected at E4: TODO)']
assert len(m) == 1, m
L[m[0]] = '  (binding correction %s, binding record Rev 1)' % bc
open(p, 'w', encoding='utf-8').write('\n'.join(L))
print('APPLIED TEXT:')
print(text)
