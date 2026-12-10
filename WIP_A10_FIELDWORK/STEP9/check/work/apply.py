# Apply one exact replacement to the checked record: python3 apply.py <old-file> <new-file>; old must occur exactly once.
import sys
sys.path.insert(0, '/home/claude/a10_fieldwork/STEP9/check/work'); import lib
old = open(sys.argv[1], encoding='utf-8').read().rstrip('\n'); new = open(sys.argv[2], encoding='utf-8').read().rstrip('\n')
t = open(lib.REC, encoding='utf-8').read()
n = t.count(old)
if n != 1: sys.exit(f'FAIL: old text occurs {n} times')
t = t.replace(old, new)
open(lib.REC, 'w', encoding='utf-8').write(t)
print('applied; line', t[:t.index(new)].count('\n')+1)
