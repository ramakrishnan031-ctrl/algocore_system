# Assembly checker: every "Draft wording" quote must occur verbatim in the part's draft; every "corrected at check" needs one.
import re
F='/home/claude/a10_fieldwork'
A=open(F+'/AUDIT_ASSEMBLY/A10_AUDIT_2026-12-09.md',encoding='utf-8').read().split('\n')
drafts={p:open(F+f'/AUDIT_{p}/A10_AUDIT_{p}_DRAFT.md',encoding='utf-8').read() for p in ['AE','AS','AL','AX']}
def nz(s): return re.sub(r'\s+',' ',s.replace('\\|','|')).strip()
dn={p:nz(d) for p,d in drafts.items()}
# part by line
part=None; parts=[]
for l in A:
    if l.startswith('## 5.'): part='AE'
    elif l.startswith('## 6.'): part='AS'
    elif l.startswith('## 7.'): part='AL'
    elif l.startswith('## 8.'): part='AX'
    elif l.startswith('## 9.') or l.startswith('## 4.') or l.startswith('## 1') or l.startswith('## 2') or l.startswith('## 3'): part=None
    parts.append(part)
bad=0; tot=0
for i,l in enumerate(A):
    for m in re.finditer(r'[Dd]raft wording[^«]*«(.*?)»',l):
        q=nz(m.group(1)); tot+=1
        p=parts[i]
        cands=[p] if p else ['AE','AS','AL','AX']
        ok=[c for c in cands if q in dn[c]]
        if not ok:
            # try trimming ellipses
            q2=q.replace('…','').replace('...','')
            ok=[c for c in cands if all(seg.strip() in dn[c] for seg in re.split(r'\s*(?:…|\.\.\.)\s*',q) if seg.strip())]
            if not ok:
                bad+=1; print('NOT IN DRAFT', i+1, p, q[:160])
print('draft-wording quotes', tot, 'not found', bad)
# corrected markers without draft wording nearby
miss=0
for i,l in enumerate(A):
    for m in re.finditer(r'corrected at check',l):
        window=' '.join(A[i:i+4])
        if 'raft wording' not in window:
            miss+=1; print('NO DRAFT WORDING near', i+1, parts[i], l[max(0,m.start()-80):m.start()+120])
print('corrected markers lacking draft wording within 3 lines:', miss)
