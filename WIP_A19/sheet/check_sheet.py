"""Second check, apart from the builder: the sheet as text against the committed AUDIT."""
import re
A=open('/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A19_TESTING_TEST_INFRASTRUCTURE_AND_VALIDATION/A19_AUDIT_2026-12-28.md',encoding='utf-8').read()
import sys; S=open(sys.argv[1],encoding='utf-8').read()
fl=lambda s: re.sub(r'\s+',' ',s)
f=S[S.index('\n2. THE 52'):S.index('\n3. NINETEEN')]
b=re.split(r'\n  (?=[A-Z]{2}-\d\d  )',f)[1:]; ids=[x[:5] for x in b]
heads=dict(re.findall(r'^#### ([A-Z]{2}-\d\d) — .*\(((?:ISSUE|UNKNOWN).*)\)$',A,re.M)); print(len(heads),'records in the AUDIT')
assert len(ids)==52==len(set(ids)) and set(ids)=={k for k,v in heads.items() if v.startswith('ISSUE')}
R={i:fl(re.split(r'\n#### |\n### ',A[A.index('#### '+i+' '):][5:])[0]) for i in heads}
W={'two':2,'three':3,'four':4,'five':5,'six':6,'seven':7,'eight':8,'nine':9,'ten':10}
n=0
for x in b:
    i=x[:5]; t=fl(x.split("  Claude's recommendation")[0]); rec=R[i]
    res=re.search(r'AUDIT result: (.*?)(?: \[L-\d+\])?\.(?: |$)',t)[1]; assert res==heads[i],(i,res,heads[i]); n+=1
    body=t.split('AUDIT result')[0][5:]
    num=[z for z in re.findall(r'\d+(?::\d\d)?',re.sub(r'(IC|GU)-\d+','',body)) if z not in rec]
    q=[z for z in re.findall(r'"([^"]+)"',body) if z not in rec]
    w=[z for z in re.findall(r'\b('+'|'.join(W)+r')\b',body,re.I) if not re.search(rf'\b({z}|{W[z.lower()]})\b',rec,re.I)]
    if num or q or w: print(i,'| numbers not in the record:',num,'| quotes:',q,'| number words:',w)
print('results equal',n)
L=S[S.index('\n3. NINETEEN'):S.index('\n4. TWO POINTS')]; ll=re.split(r'\n(?=L-\d+ )',L)[1:]; assert len(ll)==19
for x in ll:
    k=re.match(r'(L-\d+)\s+([A-Z]{2}-\d\d) \((G\d)\)',x); assert 'KNOWN DEFECT' in heads[k[2]] and f'[{k[1]}]' in next(y for y in b if y[:5]==k[2])
    body=fl(x)[len(k[0]):]; bad=[z for z in re.findall(r'\b\d+\b|"[^"]+"',re.sub(r'[A-Z]{2}-\d\d','',body)) if z.strip('"') not in R[k[2]] and z.strip('"') not in A]
    if bad: print(k[1],k[2],bad)
u={k for k,v in heads.items() if v.startswith('UNKNOWN')}; assert all(k in S[S.index('5. NOTHING'):] for k in u)
print('19 labels, unknown',sorted(u),'IC',sorted(set(re.findall(r'IC-0\d',f))),'parts XT-05',re.findall(r'\n {11}([A-H]|--quick)  ',f),'parts XT-17',re.findall(r'\n {11}([a-h])  ',f))
print('blank fields: groups',S.count('______    Treated'),'labels',len(re.findall(r'REJECT / OPEN\): ______\n',S)))
