import re,json
p='/home/claude/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A09_ENTRY_PRICE_RR_SIZING_RISK_AND_CAPITAL_ALLOCATION/A09_AUDIT_2026-12-06.md'
L=open(p,encoding='utf-8').read().split('\n')
s=next(i for i,l in enumerate(L) if l.startswith('(a) **Established by evidence'))
m=next(i for i,l in enumerate(L) if l.startswith('(b) **Not established'))
c=next(i for i,l in enumerate(L) if l.startswith('(c) **Contested'))
def parse(lines):
    out={}
    for l in lines:
        mm=re.match(r'- \*\*([A-Z]{2}-\d+)\*\* \((.*?)\): (.*)',l)
        if not mm: continue
        # headline parenthetical: balanced parens
        rest=l[l.index('** (')+3:]
        depth=0
        for j,ch in enumerate(rest):
            if ch=='(': depth+=1
            elif ch==')':
                depth-=1
                if depth==0: break
        head=rest[1:j]; after=rest[j+3:]
        sev=''
        k=after.find(' Severity or impact: ')
        title=after[:k] if k>=0 else after
        sev=after[k+len(' Severity or impact: '):] if k>=0 else ''
        out[mm.group(1)]={'head':head,'title':title,'sev':sev}
    return out
I=parse(L[s:m]); U=parse(L[m:c])
print(len(I),len(U))
json.dump({'I':I,'U':U},open('issues.json','w'),ensure_ascii=False)
afr=json.load(open('afr.json'))
assert set(I)|set(U)==set(afr), (set(afr)-set(I)-set(U))
for k in I: assert afr[k]['cls'].startswith('ISSUE'),k
for k in U: assert afr[k]['cls'].startswith('UNKNOWN'),k
print('ok matches AFR')
for k,v in list(I.items())[:5]: print(k,'|',v['head'],'|',v['title'][:120])
