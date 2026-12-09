# Assembly checker: KNOWN DEFECT statements per ISSUE/UNKNOWN record (result field), by the checker's own parse.
import re
A=open('/home/claude/a10_fieldwork/AUDIT_ASSEMBLY/A10_AUDIT_2026-12-09.md',encoding='utf-8').read().split('\n')
recs={}; cur=None
for i,l in enumerate(A):
    m=re.match(r'^##### ((?:AE|AS|AL|AX)-\d+) ',l)
    if m: cur=m.group(1); recs[cur]={'head':l,'start':i,'lines':[]}; continue
    if l.startswith('#'): cur=None; continue
    if cur: recs[cur]['lines'].append((i+1,l))
for k,v in recs.items():
    res=[(n,l) for n,l in v['lines'] if l.startswith('- **Result and classification')]
    if not res: print(k,'NO RESULT FIELD'); continue
    n,l=res[0]
    # strip quoted draft wordings and OPEN POINT parentheticals for classification of the writer/carried text
    body=l
    kd=[m.start() for m in re.finditer(r'KNOWN DEFECT',body)]
    sent=[]
    for s in kd:
        sent.append(body[max(0,s-40):s+110].replace('\n',' '))
    cls='?'
    b=body
    if re.search(r'KNOWN DEFECT \(provisional\) for part|KNOWN DEFECT \(provisional\)\. ',b) and k=='AL-04': cls='GIVEN(as carried)'
    elif re.search(r'KNOWN DEFECT[^.;]{0,30}considered[^.;]{0,40}not given|considered and not given|considered, contested, not given|considered for \([iv]+\)',b): cls='CONSIDERED-NOT-GIVEN'
    elif re.search(r'KNOWN DEFECT not considered|not considered',b): cls='NOT CONSIDERED'
    print(f'{k:6} L{n:<5} {cls:22} | ' + ' || '.join(x[:150] for x in sent[:3]))
