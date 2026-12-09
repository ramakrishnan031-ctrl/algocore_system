import re,json,glob,sys
R='/home/claude/algocore_system/'
afr=open(R+'doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/AUDIT_FINDINGS_REGISTER_2026-11-06.md',encoding='utf-8').read()
secs=re.split(r'\n(?=## A\d\d — )',afr)
tab={}
for s in secs[1:]:
    top=s[3:6]
    for l in s.splitlines():
        if l.startswith('| ') and not l.startswith(('| Finding ID','|---')):
            c=[x.strip() for x in l.strip()[1:-1].split(' | ')]
            if len(c)==15: tab.setdefault(top,{})[c[0]]=c
recs={f.split('/')[-1][:3]:(f,open(f,encoding='utf-8').read()) for f in glob.glob(R+'doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/*/*RECONCILED_TOPIC_RECORD*.md')}
out=[]
for top in sorted(recs):
    f,t=recs[top]
    row=[l for l in t.splitlines() if re.match(r'\|\s*A10\s*\|',l)]
    assert len(row)==1,(top,len(row))
    ids=[x.strip() for x in re.split(r'[,;]',row[0].split('|')[2])]
    ids=[i for i in ids if i]
    # section heading containing the row
    ln=t.splitlines().index(row[0]); sec=[h for h in t.splitlines()[:ln] if h.startswith('#')][-1]
    for i in ids:
        c=tab.get(top,{}).get(i)
        out.append(dict(topic=top,id=i,record=f.split('/')[-1],section=sec.strip('# '),
            in_afr=bool(c),component=c[1] if c else '',finding=c[3] if c else '',classification=c[10] if c else '',
            raised=c[12] if c else '',treatment=c[13] if c else '',status=c[14] if c else ''))
json.dump(out,open('/home/claude/a10_fieldwork/opening/handoffs.json','w'),indent=1,ensure_ascii=False)
from collections import Counter
print(len(out),Counter(o['topic'] for o in out))
print('not in AFR:',[(o['topic'],o['id']) for o in out if not o['in_afr']])
print(Counter(o['status'][:40] for o in out))
