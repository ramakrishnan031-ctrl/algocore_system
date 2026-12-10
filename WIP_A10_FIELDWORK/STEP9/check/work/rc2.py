# Checker's independent re-check of step-9 C2 and C3.
import sys,re,collections;sys.path.insert(0,'.')
import lib
A=lib.lines('AUDIT'); F=lib.lines('AFR'); O=lib.lines('OIR'); E=lib.oir_entries()
rows={}
for i in range(1846,1891):
    cs=[x.strip() for x in re.split(r'(?<!\\)\|',F[i])[1:-1]]; rows[cs[0]]=cs
mp={}; bad=[]
for k,c in rows.items():
    if c[14]!='OPEN QUESTION': continue
    m=re.match(r'A10 batch (\d), item (\d), T3: treatment OPEN \(Open Issues Register (A10-\d\d)\)',c[13])
    if not m: bad.append((k,'treat',c[13][:80])); continue
    b,it,e=m.groups()
    m2=re.search(r'batch (\d), item (\d)',c[12]); e2=re.findall(r'A10-\d\d',c[12])
    if not m2 or m2.groups()!=(b,it) or e not in e2: bad.append((k,'raised',c[12][:120]))
    mp[k]=(int(b),int(it),e)
print('treatment/raised consistent', 40-len(bad), 'bad', bad)
print(sorted(mp.items(), key=lambda x:x[1][2]))
# OIR summary rows 5915-5955
summ={}
for i in range(5912,5960):
    m=re.match(r'\| (A10-\d\d) \|',O[i])
    if m: summ[m.group(1)]=[x.strip() for x in O[i].split(' | ')]
print('summary rows',len(summ),'entries',len(E), sorted(summ)==sorted(E))
# entry heading names its row
inv={v[2]:k for k,v in mp.items()}; hb=[]
for e,(b_,it_,k_) in [(v[2],v) for v in mp.values()]:
    pass
for e in sorted(E):
    head=E[e]['_head'][1]; q=E[e].get('Question or discrepancy',(0,''))[1]
    if e in inv:
        k=inv[e]; b,it,_=mp[k]
        if k not in head or f'batch {b}' not in head.replace('Batch','batch'): hb.append((e,k,head[:120]))
        others=[x for x in inv.values() if x!=k and re.search(r'\b'+x+r'\b',head)]
        if others: hb.append((e,'other ids in head',others))
    sr=' | '.join(summ[e])
    if e in inv and inv[e] not in sr: hb.append((e,'summary lacks',inv[e]))
print('heading/summary issues',hb)
print('A10-41 head',E['A10-41']['_head'][1][:200]); print('A10-41 status',E['A10-41']['Status'][1][:300])
print('A10-41 in AFR rows', any('A10-41' in ' '.join(c) for c in rows.values()))
# statuses in summary rows
st=collections.Counter()
for e,c in summ.items():
    s=' | '.join(c)
    st['T3']+= 'Treatment: OPEN QUESTION (T3)' in s
    st['P2c']+= 'Phase 2 consideration: carried forward, not approved' in s
print('summary status counts',dict(st), [e for e,c in summ.items() if 'Treatment: OPEN QUESTION (T3)' not in ' | '.join(c)])
for e in ('A10-01','A10-28'): print(e, [x for x in summ[e] if 'KNOWN DEFECT' in x][:1])
# Source line batch ranges
print(O[5908][-700:])
# C3
print('AFR 1823', 'The AUDIT\'s provisional KNOWN DEFECT for part (i) was kept OPEN (A10-28): neither confirmed nor withdrawn, it stays provisional, as the AUDIT gives it (section 1.6)' in F[1822])
print('OIR 6374', 'KNOWN DEFECT (part (i)): OPEN QUESTION (Rama kept it OPEN on 10-Dec-2026; it stays provisional, as the AUDIT gives it)' in O[6373])
print('A10-28 res quote','The provisional KNOWN DEFECT is not confirmed or rejected at this stage. It remains provisional, as provided by the AUDIT\'s rule.' in E['A10-28']['Resolution'][1])
print('AFR 1781', 'its KNOWN DEFECT stays a contested reading, none given (CD-5)' in F[1780])
print('A10-01 status', 'KNOWN DEFECT reading: OPEN QUESTION (Rama answered OPEN on 10-Dec-2026: neither reading selected; no KNOWN DEFECT given)' in E['A10-01']['Status'][1])
print('AFR 1771 provisional', 'KNOWN DEFECT given 1, provisional (AS-08 part (i); CD-7), which Rama kept OPEN' in F[1770])
# 24 considered in AUDIT 14
s=[i for i,l in enumerate(A) if l.startswith('## 14')][0]
for i in range(s,s+26):
    if 'considered' in A[i].lower() and ('AE-02' in A[i] or 'not given' in A[i]): print(i+1,A[i][:900]);break
# AFR bullets: per finding KD wording
bul={}
for i in range(1774,1842):
    m=re.match(r'\s*- \*\*((?:AE|AS|AL|AX)-\d+)\b',F[i])
    if m: bul[m.group(1)]=(i+1,F[i])
print('bullets',len(bul))
kd=collections.Counter(); det={}
for k,(n,l) in bul.items():
    if 'stays considered and not given' in l: t='considered'
    elif 'contested reading' in l: t='contested'
    elif 'not considered' in l: t='not considered'
    elif 'provisional KNOWN DEFECT' in l: t='given-prov'
    elif "A03 R-04's KNOWN DEFECT" in l: t='A03 carried'
    else: t='?'
    kd[t]+=1; det[k]=t
print(dict(kd)); print([k for k,t in det.items() if t=='?'])
print('considered list',sorted(k for k,t in det.items() if t in('considered','contested')))
# summary rows: record, batch and item
bad=[]
for k,(b,it,e) in mp.items():
    s=' | '.join(summ[e])
    if not (re.search(r'\b'+k+r'\b',s) and f'batch-{b} item {it}' in s): bad.append((e,k,b,it,s[:160]))
print('summary row record/batch/item mismatches',bad)
