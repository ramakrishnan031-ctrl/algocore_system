import re
p='/home/claude/algocore_system/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md'
L=open(p,encoding='utf-8').read().split('\n')
start=next(i for i,l in enumerate(L) if l.startswith('## A09 '))
ents={};cur=None
for l in L[start:]:
    m=re.match(r'### (A09-\d+) — (.*)',l)
    if m: cur=m.group(1); ents[cur]={'title':m.group(2)}; continue
    if cur and l.startswith('| ') and not l.startswith('| Field'):
        c=l.split(' | ',1)
        if len(c)==2: ents[cur][c[0].strip('| ').strip()]=c[1].rstrip(' |')
import json,sys
json.dump(ents,open('oir.json','w'),indent=0,ensure_ascii=False)
print(len(ents))
stale=[k for k,v in ents.items() if 'not yet raised' in v.get('Status','')]
print('status says not yet raised:',len(stale),stale)
for k,v in ents.items():
    if int(k[4:])<=36:
        q=v.get('Question or discrepancy','')
        print(k,'|',v['title'],'|NEXT:',v.get('Next action','')[:160])
