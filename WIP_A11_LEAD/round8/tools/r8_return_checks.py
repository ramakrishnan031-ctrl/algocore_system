import re, sys, hashlib, os, subprocess
F='/home/user/a11_fieldwork'
draft=open(F+'/P7/A11_P7_CROSS_PART_SYNTHESIS_DRAFT.md').read().split('\n')
# table rows per statement
rows={}; cur=None
for ln in draft:
    m=re.match(r'^- (P7-S\d{3}) ',ln)
    if m: cur=m.group(1); rows.setdefault(cur,0); continue
    if cur and re.match(r'^\s+\| *\d+ *\|',ln): rows[cur]+=1
    if re.match(r'^#',ln): cur=None
tabs={k:v for k,v in rows.items() if v}
print('tables',len(tabs),'rows',sum(tabs.values()))
# batches from progress log
log=open(F+'/P7/PROGRESS_LOG.md').read().split('\n')
for ln in log:
    m=re.search(r'checker statements P7-S(\d{3})-P7-S(\d{3}) done',ln)
    if m:
        a,b=int(m.group(1)),int(m.group(2)); n=0
        for i in range(a,b+1):
            k='P7-S%03d'%i; n+= tabs.get(k,1)
        print(ln[:22].strip(), f'S{a:03d}-S{b:03d}', 'units',n, 'OVER' if n>25 else '')
