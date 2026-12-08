import re,json
p='/home/claude/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A09_ENTRY_PRICE_RR_SIZING_RISK_AND_CAPITAL_ALLOCATION/A09_AUDIT_2026-12-06.md'
L=open(p,encoding='utf-8').read().split('\n')
s=next(i for i,l in enumerate(L) if l.startswith('## Appendix A'))
e=next(i for i,l in enumerate(L) if l.startswith('## Appendix B'))
rows=[]
secmap={'PD':'4.1','PS':'4.2','RE':'4.3','FL':'4.4','LR':'4.5','GA':'4.6','XC':'4.7 to 4.10'}
for l in L[s:e]:
    if not l.startswith('- **'): continue
    m=re.match(r'- \*\*(.+?)\*\* \(part (\w\w), section ([\d.]+); records (.*?)\): (.*)$',l)
    if not m:
        m2=re.match(r'- \*\*(.+?)\*\* \((.*?)\): (.*)$',l); print('NOMATCH',l[:200]); continue
    iid,part,sec,recs,disp=m.groups()
    ids=re.findall(r'\b(?:PD|PS|RE|FL|LR|GA|XC)-\d+\b',recs)
    seen=[];[seen.append(x) for x in ids if x not in seen]
    kw=[]
    for w in re.findall(r'NOT CONFIRMED|CONFIRMED|EXTENDED|NARROWED|SPLIT|WIDENED|widened|narrowed|extended',disp):
        w=w.upper()
        if w not in kw: kw.append(w)
    rows.append((iid,part,sec,', '.join(seen),'; '.join(kw)))
print(len(rows))
json.dump(rows,open('appA.json','w'))
import collections
print(collections.Counter(r[1] for r in rows))
print(collections.Counter(k for r in rows for k in r[4].split('; ')))
for r in rows[:6]: print(r)
print([r for r in rows if not r[3]])
