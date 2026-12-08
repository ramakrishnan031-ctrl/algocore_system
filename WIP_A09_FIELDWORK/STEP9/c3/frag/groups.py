import re,sys
p='/home/claude/algocore_system/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/AUDIT_FINDINGS_REGISTER_2026-11-06.md'
L=open(p,encoding='utf-8').read().split('\n')
blk=L[1605:1654]
tot=0;groups=[]
for l in blk:
    m=re.match(r'- \*\*Group ([A-Z]{2}-[A-Z]) — (.*?) \((\d+) findings?: (.*?)\)\.\*\* Rama\'s choice: (.*?)\(Open Issues Register (A09-\d+)\)',l)
    if m:
        g,t,n,ids,ch,oi=m.groups(); idl=[x.strip() for x in ids.split(',')]
        assert len(idl)==int(n),(g,idl)
        groups.append((g,t,int(n),idl,ch.strip(),oi)); tot+=int(n)
    elif l.startswith('Batch '):
        print('BATCH:',l[:200])
for g in groups: print(g[0],'|',g[1],'|',g[2],'|',', '.join(g[3]),'|',g[4],'|',g[5])
print('groups',len(groups),'findings',tot,'distinct',len({i for g in groups for i in g[3]}))
