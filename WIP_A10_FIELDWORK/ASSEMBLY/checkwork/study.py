import sys,re; sys.path.insert(0,'/home/claude/a10_fieldwork/ASSEMBLY/checkwork')
from ids import *
S=open('/home/claude/a10_fieldwork/ASSEMBLY/A10_STUDY_2026-12-09.md').read().split('\n')
allids=set()
for k in (1,2,3,4,5): allids|={x for x,_ in starts(EV[k])}
inv={'INV-S01','INV-S02','INV-S03','INV-S04'}
sec=None; nocite=[]; badid=[]; words=[]
for n,l in enumerate(S,1):
    if l.startswith('## '): sec=l[3:5].strip('. ')
    if n<12 or not l.strip() or l.startswith('#') or l.startswith('|---'): continue
    ids=re.findall(r'P\dA?-[SM]\d+|INV-S\d+',l)
    # expand ranges "P1-S005 to P1-S025" and "P3A-S013 to S019"
    for a,b in re.findall(r'(P\dA?-S\d+) to (?:P\dA?-)?(S\d+)',l):
        pre=a.split('-')[0]; lo=int(a.split('-S')[1]); hi=int(b[1:])
        for i in range(lo,hi+1): ids.append(f'{pre}-S{i:03d}')
    for i in ids:
        if i not in allids and i not in inv: badid.append((n,i))
    if sec in ('2','3','4','5','6','7','8','9','10','11','12') and not ids and not l.startswith('| Key') and not l.startswith('| File'):
        nocite.append((n,l[:140]))
    for w in re.findall(r'\b(ISSUE|MATCH|KNOWN DEFECT|defect|bug|wrong|should|must|recommend\w*|fix(?:ed)?)\b',l):
        words.append((n,w,l[max(0,l.find(w)-60):l.find(w)+60]))
print('bad ids',badid); print('lines without citation:'); [print(' ',x) for x in nocite]
print('words:'); [print(' ',x) for x in words]
