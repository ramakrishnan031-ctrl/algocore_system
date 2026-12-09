# Assembly checker: IS catalogue parse; duplicates by (file, line set); n.9 rows vs IS rows.
import re, collections
E=open('/home/claude/a10_fieldwork/AUDIT_ASSEMBLY/evidence/A10_AUDIT_INTENT_SOURCES_2026-12-09.md',encoding='utf-8').read().split('\n')
A=open('/home/claude/a10_fieldwork/AUDIT_ASSEMBLY/A10_AUDIT_2026-12-09.md',encoding='utf-8').read().split('\n')
IS={}; sec=None
for i,l in enumerate(E,1):
    m=re.match(r'^### (2\.\d)',l)
    if m: sec=m.group(1)
    if l.startswith('## 3.'): sec=None
    m=re.match(r'^\| (IS-\d{3}) \|',l)
    if m and sec:
        cells=[x.strip() for x in re.split(r'(?<!\\)\|',l)[1:-1]]
        if m.group(1) in IS: print('DUP IS NUMBER', m.group(1), i, IS[m.group(1)]['line'])
        IS[m.group(1)]={'sec':sec,'line':i,'cells':cells}
print('IS rows', len(IS), 'by section', collections.Counter(v['sec'] for v in IS.values()))
nums=sorted(int(k[3:]) for k in IS); print('range', nums[0], nums[-1], 'missing', [n for n in range(1,nums[-1]+1) if n not in nums])
# header of the IS table
for i,l in enumerate(E,1):
    if l.startswith('| IS |') or l.startswith('| IS-no') or l.startswith('| IS '):
        print('HEADER', i, l[:300]); break
# duplicates: same file and overlapping text in the "file:line" cell
def fileline(c):
    s=c
    files=re.findall(r'`([^`]+\.(?:py|yaml|yml|md|txt|sql|csv|json))`',s)
    return files
keymap=collections.defaultdict(list)
for k,v in IS.items():
    c=v['cells']
    src=c[2] if len(c)>2 else ''
    keymap[re.sub(r'\s+',' ',src)].append(k)
d=[(s,ks) for s,ks in keymap.items() if len(ks)>1]
print('identical source cells under two IS numbers:', len(d))
for s,ks in d: print('  ',ks, s[:160])
