import re,collections
from src import *
res=audit_records(); mr=match_rows()
kinds=collections.Counter(); per=collections.defaultdict(collections.Counter)
for k,v in res.items():
    rc=v['rc']
    if rc is None: kd='NC'
    elif rc.startswith('ISSUE'): kd='ISSUE'
    elif rc.startswith('UNKNOWN'): kd='UNKNOWN'
    else: kd='OTHER:'+rc[:50]
    v['kind']=kd; kinds[kd]+=1; per[k[:2]][kd]+=1
print('blocks',len(res),kinds)
print('NC',[ (k,v['title'][:40]) for k,v in res.items() if v['kind']=='NC'])
chg=[k for k,l in mr.items() if 'RESULT CHANGED' in l]
print('match rows',len(mr),'changed',chg)
mt=[k for k in mr if k not in chg]
for k in mt: per[k[:2]]['MATCH']+=1
print('overlap block/match', set(res)&set(mt))
ids=set(res)|set(mr)
print('IDs',len(ids))
for p in ['PD','PS','RE','FL','LR','GA','XC']:
    nums=sorted(int(x[3:]) for x in ids if x[:2]==p)
    print(p,dict(per[p]),'n',len(nums),'contig',nums==list(range(1,len(nums)+1)))
# AFR
rows,hdr,blk=afr_rows()
print('AFR rows',len(rows)); print(hdr[:300])
iss={k for k,v in res.items() if v['kind']=='ISSUE'}; unk={k for k,v in res.items() if v['kind']=='UNKNOWN'}
print('AFR == ISSUE|UNK',set(rows)==iss|unk)
ncol=collections.Counter(len(c) for c in rows.values()); print('cols',ncol)
st=collections.Counter(c[-1] for c in rows.values()); print('status',st)
print('KD anywhere in cls col', [k for k,c in rows.items() if 'KNOWN DEFECT (provisional)' in c[10]])
# classification agreement
bad=[k for k,c in rows.items() if (k in iss and not c[10].startswith('ISSUE')) or (k in unk and not c[10].startswith('UNKNOWN'))]
print('cls disagree',bad)
