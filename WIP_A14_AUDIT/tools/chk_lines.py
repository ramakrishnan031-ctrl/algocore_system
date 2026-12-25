# chk_lines.py OUTFILE CLONE : every "SHORT Lnnn[-nnn][, Lnnn...]" stands inside the named file
import re,sys
t=open(sys.argv[1],encoding='utf-8').read(); C=sys.argv[2]
sn=dict(re.findall(r'\b([A-Z][A-Z0-9]{1,4}) `([^`]+)`',t[t.index('- Short names are'):t.index('### 1.8')]))
n=bad=0; ln={}
for m in re.finditer(r'\b([A-Z][A-Z0-9]{1,4}) (L\d+(?:-\d+)?(?:(?:, | and |; )L\d+(?:-\d+)?)*)',t):
    f=sn.get(m.group(1))
    if not f:
        if not re.fullmatch(r'AUDIT|A\d\d',m.group(1)): print('NO SHORT NAME',m.group(0)[:60])
        continue
    if f not in ln: ln[f]=len(open(C+'/'+f,encoding='utf-8',errors='replace').read().split('\n'))
    for x in re.findall(r'\d+',m.group(2)):
        n+=1
        if int(x)>ln[f]: bad+=1; print('OUT OF RANGE',m.group(0),ln[f])
    for a,b in re.findall(r'L(\d+)-(\d+)',m.group(2)):
        if int(b)<int(a): bad+=1; print('ORDER',m.group(0))
import os
for m in re.finditer(r'`([A-Za-z0-9_./-]+\.[a-z]+)` (L\d+(?:-\d+)?(?:(?:, | and |; )L\d+(?:-\d+)?)*)',t):
    f=m.group(1)
    if '/' not in f and os.path.exists(C+'/scripts/'+f): f='scripts/'+f
    if not os.path.exists(C+'/'+f): print('NO FILE',m.group(0)[:90]); bad+=1; continue
    if f not in ln: ln[f]=len(open(C+'/'+f,encoding='utf-8',errors='replace').read().split('\n'))
    for x in re.findall(r'\d+',m.group(2)):
        n+=1
        if int(x)>ln[f]: bad+=1; print('OUT OF RANGE',m.group(0)[:90],ln[f])
for f in set(re.findall(r'`((?:alerts|scripts|core|config|orders|capital|broker|signals|data|deploy|docs|tests|ops|ops_dashboard|utils)/[A-Za-z0-9_./-]+\.[a-z]+)`',t)):
    if f not in ('config/accounts.csv','docs/web_claude/05_deployment/step2_cleanup_env_files.txt') and not os.path.exists(C+'/'+f): print('PATH DOES NOT EXIST',f); bad+=1
print('LINE NUMBERS',n,'BAD',bad,'FILES',len(ln))
