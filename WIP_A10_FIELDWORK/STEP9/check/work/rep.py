# Insert text at the end of a numbered report section (before the next section heading), replacing its STATUS line.
# usage: rep.py <section number 1-5> <file with text> [STATUS text]
import sys, re
P='/home/claude/a10_fieldwork/STEP9/check/A10_RTR_CHECK_REPORT_2026-12-10.txt'
n=int(sys.argv[1]); add=open(sys.argv[2],encoding='utf-8').read().rstrip('\n')
status = sys.argv[3] if len(sys.argv)>3 else None
L=open(P,encoding='utf-8').read().split('\n')
start=[i for i,l in enumerate(L) if re.match(rf'^{n}\. [A-Z]',l)][0]
nxt=[i for i,l in enumerate(L) if i>start and re.match(r'^\d\. [A-Z]',l)]
end = nxt[0] if nxt else len(L)
# find STATUS line in section
st=[i for i in range(start,end) if L[i].startswith('STATUS:')]
si = st[-1] if st else end
body = L[:si] + add.split('\n') + [ 'STATUS: ' + (status or L[si][8:] if st else 'IN PROGRESS') ] + L[si+1:] if st else L[:end]+add.split('\n')+L[end:]
open(P,'w',encoding='utf-8').write('\n'.join(body))
print('ok')
