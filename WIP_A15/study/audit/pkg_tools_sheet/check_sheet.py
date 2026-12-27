"""Second check, apart from the builder: the sheet as text against the committed AUDIT."""
import re
A=open('/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A15_REPORTS_LOGS_MONITORING_AND_EVIDENCE/A15_AUDIT_2026-12-27.md',encoding='utf-8').read()
S=open('out/A15_COMBINED_ISSUE_SHEET_REV1_2026-12-27.txt',encoding='utf-8').read()
f=S[S.index('\n2. THE 35'):S.index('\n3. FOUR LABELS')]
b=re.split(r'\n  (?=[A-Z]{2}-\d\d  )',f)[1:]; ids=[x[:5] for x in b]; n=0
heads=dict(re.findall(r'^#### ([A-Z]{2}-\d\d) — .*\(((?:ISSUE|UNKNOWN).*)\)$',A,re.M))
assert len(ids)==35==len(set(ids)) and set(ids)=={k for k,v in heads.items() if v.startswith('ISSUE')}
fl=lambda s: re.sub(r'\s+',' ',s)
for x in b:
    i=x[:5]; t=fl(x.split("  Claude's recommendation")[0]); rec=fl(re.split(r'\n#### |\n### ',A[A.index('#### '+i+' '):][5:])[0]); 
    res=re.search(r'AUDIT result: (.*?)(?: \[[A-Z0-9-]+\])?\.(?: |$)',t)[1]; assert res==heads[i].replace('KNOWN DEFECT (provisional), memory','KNOWN DEFECT (provisional), memory'),(i,res,heads[i]); n+=1
    body=t.split('AUDIT result')[0]
    num=[z for z in re.findall(r'\d+(?::\d\d)?',re.sub(r'(IC|A\d\d|BK|KD|Q|E)-?[\w-]*\d+|topics? A\d\d( and A\d\d)?','',body[5:])) if z not in rec]
    q=[z for z in re.findall(r'"([^"]+)"',body) if z not in rec]
    if num or q: print(i,'numbers not in the record:',num,'quotes not in the record:',q)
print('results equal',n,'| unknown items',all(k in S[S.index('6. NOTHING'):] for k,v in heads.items() if v.startswith('UNKNOWN')),'| IC in section 2',sorted(set(re.findall(r'IC-0\d',f))),'| labels',sorted(re.findall(r'\[(?:L-\d|KD-1)\]',f)))
g=fl(open('gpt_review.txt',encoding='utf-8').read()); s=fl(S); import json
c=json.load(open('chatgpt.json')); assert all(fl(v) in g and s.count(fl(v))==1 for k,v in c.items() if k!='head')
req=['T1 - Agree to carry the finding forward as an input for Phase 2 examination and resolution.','T1 is agreement to the treatment only. It does not finally accept the underlying finding or its interpretation, approve the recommendation, or make it a requirement. Any carried-forward item remains subject to Phase 2 investigation and the normal design and approval gates.','OPEN means neither reading is selected; the KNOWN DEFECT label remains contested and provisional, with no final disposition.','OPEN means no decision is made now about separate register entries. All six conflicts remain visible in the AUDIT under their linked findings; no conflict is treated as resolved.','The fetch mechanism exists, but it does not enumerate or check the intermediate trading days. The issue may therefore be viewed as an omitted coverage step rather than a failed step.']
assert all(r in g and s.count(r)==1 for r in req); print('ChatGPT texts word for word: 7 recommendations, 1 advice, 5 wordings; answer fields blank',S.count('______    Treated')==7, 'added after' not in S)
