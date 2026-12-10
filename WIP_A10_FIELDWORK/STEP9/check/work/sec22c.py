import sys,re;sys.path.insert(0,'.')
from lib import lines,src
A=lines('AUDIT')
for n,q in [(105,'AE-01 (ISSUE, with MATCH parts)'),(610,'AE-01 (ISSUE, with MATCH parts)'),(682,'ISSUE (minor), with MATCH parts'),(116,'AE-11 (ISSUE, with MATCH parts)'),(619,'AE-11 (ISSUE, with MATCH parts)'),(824,'ISSUE, with MATCH parts and latent parts')]:
    print(n, q in A[n-1])
print('1.6 A09', [ (i, A[i-1][:300]) for i in range(56,65) if 'A09' in A[i-1]][:3])
for i in range(2398,2408): print(i+1, A[i][:700]); print()
print('13:'); 
for i in range(2323,2333): print(i+1, A[i][:400])
print('12 sha:', sum('to be computed at commit' in A[i] for i in range(2308,2323)), [A[i][:160] for i in range(2310,2322)])
# AX-04 in 8.4
s=[i for i,l in enumerate(A) if l.startswith('### 8.4')][0]; e=[i for i,l in enumerate(A) if i>s and l.startswith('### ')][0]
print('8.4', A[s], [A[i][:200] for i in range(s,e) if 'AX-04' in A[i]])
# handoffs AUDIT 10
for i in range(2201,2222): print(i+1, A[i][:140])
