import re
A=open('/home/claude/a10_fieldwork/AUDIT_ASSEMBLY/A10_AUDIT_2026-12-09.md',encoding='utf-8').read().split('\n')
need=['Area and flow','Issue category','Intended behaviour','Actual code path','Actual behaviour','Evidence','Result and classification','Severity','Owner','Cross-reference','Rama']
recs={}; cur=None
for i,l in enumerate(A):
    m=re.match(r'^##### ((?:AE|AS|AL|AX)-\d+) ',l)
    if m: cur=m.group(1); recs[cur]=[]; continue
    if l.startswith('#'): cur=None; continue
    if cur and l.startswith('- **'): recs[cur].append(l[4:60])
cats=['intended against actual','logic and calculation','flow and state','failure handling','consistency across components','weakness']
for k,f in recs.items():
    miss=[n for n in need if not any(x.lower().startswith(n.lower()) or (n=='Actual code path' and x.lower().startswith('actual code path and behaviour')) or (n=='Actual behaviour' and x.lower().startswith('actual code path and behaviour')) for x in f)]
    if miss: print(k,'MISSING',miss, '| fields:', [x.split(':**')[0] for x in f])
# categories named in Issue category field per record
for k in recs:
    pass
# MATCH tables: header columns per part
for start in ['### 5.4','### 6.4','### 7.4','### 8.4']:
    s=next(i for i,l in enumerate(A) if l.startswith(start))
    for j in range(s,s+12):
        if A[j].startswith('| ') and 'ID' in A[j][:12] or A[j].startswith('| Record') or A[j].startswith('| #'):
            print(start, A[j][:400]); break
