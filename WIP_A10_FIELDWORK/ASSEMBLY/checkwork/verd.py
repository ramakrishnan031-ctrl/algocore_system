import sys,re; sys.path.insert(0,'/home/claude/a10_fieldwork/ASSEMBLY/checkwork')
from ids import *; from text import blocks
W='/home/claude/a10_fieldwork/'
CK={'P1':W+'P1/A10_P1_CHECK.md','P2':W+'P2/A10_P2_CHECK.md','P3':W+'P3/A10_P3_CHECK.md','P3A':W+'P3/A10_P3_CHECK.md','P5':W+'P5/A10_P5_CHECK.md'}
ver={}
for p,f in CK.items():
    for l in open(f):
        m=re.match(r'^\| (P\dA?-S\d+) \| ([^|]+?) \| (.*) \|\s*$',l)
        if m: ver[m.group(1)]=(m.group(2).strip(),m.group(3).strip())
print('verdict rows',len(ver))
m={'P1':1,'P2':2,'P3':3,'P3A':3,'P5':4}
bad=[];nocheck=[];cnt={}
for k in (1,2,3,4,5):
    b=blocks(EV[k],True)
    for sid,lines in b.items():
        if '-M' in sid: 
            if not any('added at check' in l for l in lines): bad.append((sid,'no added marker'))
            continue
        cl=[l for l in lines if l.strip().startswith('Check (')]
        if not cl: nocheck.append(sid); continue
        mm=re.match(r'\s*Check \(([^)]*)\): (.+?) — (.*)$',cl[0])
        if not mm: bad.append((sid,'unparsed',cl[0][:80])); continue
        v,n=ver.get(sid,(None,None))
        if v is None: bad.append((sid,'no verdict in check')); continue
        if mm.group(2).strip()!=v: bad.append((sid,'verdict',mm.group(2),v))
        if ' '.join(mm.group(3).split())!=' '.join(n.split()): bad.append((sid,'note differs'))
        cnt[v.split()[0]]=cnt.get(v.split()[0],0)+1
        if v.startswith('CORRECTED') and not any('(corrected at check' in l for l in lines): bad.append((sid,'no corrected marker'))
        if v.startswith('CORRECTED') and not any(l.strip().startswith('Draft wording') for l in lines): bad.append((sid,'no draft wording'))
        if v.startswith('SUPERSEDED') and not any('(superseded by D-49)' in l for l in lines): bad.append((sid,'no superseded marker'))
        if not v.startswith('CORRECTED') and any('(corrected at check' in l for l in lines): bad.append((sid,'spurious corrected marker'))
print('counts',cnt); print('nocheck',nocheck); print('bad',bad)
