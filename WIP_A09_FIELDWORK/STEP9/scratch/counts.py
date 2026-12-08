import re,collections,json
p='/home/claude/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A09_ENTRY_PRICE_RR_SIZING_RISK_AND_CAPITAL_ALLOCATION/A09_AUDIT_2026-12-06.md'
L=open(p,encoding='utf-8').read().split('\n')
parts={'PD':5,'PS':6,'RE':7,'FL':8,'LR':9,'GA':10,'XC':11}
res={}
cur=None
for i,l in enumerate(L):
    m=re.match(r'##### ([A-Z]{2}-\d+) — (.*)',l)
    if m: cur=m.group(1); res[cur]={'title':m.group(2),'kind':None}; continue
    if cur and l.startswith('- **Result and classification:**'):
        v=l.split(':**',1)[1].strip()
        res[cur]['kind']=('ISSUE' if v.startswith('ISSUE') else 'UNKNOWN' if v.startswith('UNKNOWN') else 'OTHER:'+v[:60])
    if l.startswith('## 12.'): break
# not counted: pointer/records observation/records point by title
for k,v in res.items():
    if v['kind'] is None:
        t=v['title']
        v['kind']='NC:'+('pointer' if t.startswith('Pointer') else 'records observation' if t.startswith('Records observation') else 'records point' if t.startswith('Records point') else '?')
# match rows
match=set()
for n,sec in parts.items():
    s=next(i for i,l in enumerate(L) if l.startswith(f'### {sec}.4 Match records'))
    e=next(i for i,l in enumerate(L) if i>s and l.startswith(f'### {sec}.5'))
    for l in L[s:e]:
        m=re.match(r'\| ([A-Z]{2}-\d+) \|',l)
        if m:
            if 'RESULT CHANGED' in l: continue
            match.add(m.group(1))
c=collections.Counter(v['kind'] for v in res.values())
print(c, 'MATCH rows',len(match))
per=collections.defaultdict(collections.Counter)
for k,v in res.items(): per[k[:2]][v['kind'].split(':')[0]]+=1
for k in match: per[k[:2]]['MATCH']+=1
for p in parts: print(p,dict(per[p]), 'IDs', sum(per[p].values()))
ids=set(res)|match; print('IDs',len(ids))
nc=sorted(k for k,v in res.items() if v['kind'].startswith('NC'))
print('not counted', [(k,res[k]['kind']) for k in nc])
# contiguity
for p in parts:
    nums=sorted(int(x[3:]) for x in ids if x.startswith(p))
    print(p, nums[0], nums[-1], len(nums), nums==list(range(1,len(nums)+1)))
json.dump({'res':res,'match':sorted(match)},open('counts.json','w'))
