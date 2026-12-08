import re,json,collections
p='/home/claude/algocore_system/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/AUDIT_FINDINGS_REGISTER_2026-11-06.md'
L=open(p,encoding='utf-8').read().split('\n')
s=L.index('### A09 findings'); e=L.index('### A09 counts')
rows={}
for l in L[s:e]:
    if re.match(r'\| [A-Z]{2}-\d+ \|',l):
        c=[x.strip() for x in re.split(r'(?<!\\)\|',l)[1:-1]]
        assert len(c)==15,(c[0],len(c))
        rows[c[0]]=dict(zip(['id','comp','area','finding','cat','rec','intent','path','actual','evid','cls','sev','raised','treat','status'],c))
json.dump(rows,open('afr.json','w'),ensure_ascii=False)
print(len(rows))
cnt=collections.Counter()
for r in rows.values():
    k='UNKNOWN' if r['cls'].startswith('UNKNOWN') else ('ISSUE' if r['cls'].startswith('ISSUE') else r['cls'][:20])
    cnt[k]+=1
print(cnt)
print(collections.Counter(r['status'][:60] for r in rows.values()))
print('KD in cls:',[r['id'] for r in rows.values() if 'KNOWN DEFECT (provisional)' in r['cls'][:80]])
unk=[r['id'] for r in rows.values() if r['cls'].startswith('UNKNOWN')]
print('UNK',unk)
for u in unk: print(u,'RAISED:',rows[u]['raised'][:260]); 
