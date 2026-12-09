import re, collections
E=open('/home/claude/a10_fieldwork/AUDIT_ASSEMBLY/evidence/A10_AUDIT_INTENT_SOURCES_2026-12-09.md',encoding='utf-8').read().split('\n')
A=open('/home/claude/a10_fieldwork/AUDIT_ASSEMBLY/A10_AUDIT_2026-12-09.md',encoding='utf-8').read().split('\n')
sec=None; first={}; cnt=collections.Counter(); sub=None
for i,l in enumerate(E,1):
    m=re.match(r'^### (2\.\d)',l)
    if m: sec=m.group(1); sub=None
    if l.startswith('(b) Sources a part'): sub='b'
    if l.startswith('## 3.'): sec=None
    m=re.match(r'^\| (IS-\d{3}) \|',l)
    if m and sec and sub!='b':
        if m.group(1) in first: print('TRUE DUP', m.group(1))
        first[m.group(1)]=(sec,[x.strip() for x in re.split(r'(?<!\\)\|',l)[1:-1]])
        cnt[sec]+=1
print('primary rows', len(first), dict(sorted(cnt.items())))
# n.9 tables in the AUDIT
def files(s): return set(re.findall(r'`([\w./-]+\.(?:py|yaml|yml|md|txt|sql))`',s))
bad=[]; n=0
part=None
for i,l in enumerate(A,1):
    if l.startswith('### 5.9'): part='AE'
    elif l.startswith('### 6.9'): part='AS'
    elif l.startswith('### 7.9'): part='AL'
    elif l.startswith('### 8.9'): part='AX'
    elif l.startswith('## '): part=None
    if part and l.startswith('| ') and not l.startswith('| #') and not l.startswith('|---'):
        cells=[x.strip() for x in re.split(r'(?<!\\)\|',l)[1:-1]]
        ids=re.findall(r'IS-\d{3}',cells[1]) if len(cells)>1 else []
        if not ids:
            if not re.search(r'A0\d IS-|IS-5\d\d', cells[1] if len(cells)>1 else ''):
                bad.append((i,part,'NO IS',cells[:3]))
            continue
        for k in ids:
            n+=1
            if k not in first: bad.append((i,part,'MISSING '+k)); continue
            fa=files(cells[2]); fe=files(first[k][1][2])
            if fa and fe and not (fa & fe):
                bad.append((i,part,k,'FILE MISMATCH', sorted(fa)[:2], sorted(fe)[:2]))
print('n.9 IS references', n, 'problems', len(bad))
for b in bad: print('  ',b)
