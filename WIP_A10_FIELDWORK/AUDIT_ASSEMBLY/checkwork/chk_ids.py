# Assembly checker: record IDs defined in drafts vs AUDIT (headings and MATCH rows), each exactly once.
import re, collections
F='/home/claude/a10_fieldwork'
AUD=F+'/AUDIT_ASSEMBLY/A10_AUDIT_2026-12-09.md'
def defs(path, part=None):
    out=collections.defaultdict(list)
    for i,l in enumerate(open(path,encoding='utf-8').read().split('\n'),1):
        m=re.match(r'^#{3,6} +((?:AE|AS|AL|AX)-\d+)\b',l)
        if m: out[m.group(1)].append(('H',i)); continue
        m=re.match(r'^\| *\**((?:AE|AS|AL|AX)-\d+)\**\s*\|',l)
        if m: out[m.group(1)].append(('R',i))
    return out
A=defs(AUD)
tot=set()
for p in ['AE','AS','AL','AX']:
    D=defs(F+f'/AUDIT_{p}/A10_AUDIT_{p}_DRAFT.md')
    dids=sorted(k for k in D if k.startswith(p))
    tot|=set(dids)
    aids=sorted(k for k in A if k.startswith(p))
    print(p,'draft IDs',len(dids),'AUDIT IDs',len(aids))
    print('  in draft not AUDIT', sorted(set(dids)-set(aids)))
    print('  in AUDIT not draft', sorted(set(aids)-set(dids)))
    print('  multiple in AUDIT', {k:A[k] for k in aids if len(A[k])>1})
    print('  multiple in draft', {k:D[k] for k in dids if len(D[k])>1})
print('AUDIT total IDs', len([k for k in A]))
