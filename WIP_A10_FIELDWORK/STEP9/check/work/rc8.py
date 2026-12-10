# Checker's re-check of step-9 C8, C9 counts, C10 and points R1 to R11 (where scriptable).
import sys,re,collections;sys.path.insert(0,'.')
import lib
A=lib.lines('AUDIT'); F=lib.lines('AFR'); O=lib.lines('OIR'); T=lib.lines('TCR'); E=lib.oir_entries(); IS=lib.src('IS')
st=T[186]
print('C8 status end', st.rstrip(' |').endswith('batch 8 recorded, the last; the RECONCILED TOPIC RECORD (steps 9 and 10) follows.'))
print('C8 0899107 in TCR', '0899107' in lib.src('TCR'), '60550d9' in lib.src('TCR'))
print('C8 issues end', T[190].rstrip(' |').endswith("All 40 ISSUE findings and the AUDIT's twelve intent questions have now been raised."))
print('C8 AUDIT field end', T[188].rstrip(' |')[-120:])
print('C8 TCR AUDIT field passed+push', 'its check of the push of `c1785df`' in T[188] or 'c1785df' in T[188], T[188][T[188].find('passed Revision 4'):][:200])
# OIR stale markers
stale=['not yet','continues','later batch','to be raised','will be raised','Not yet raised']
hits=[(e,f,m) for e,d in E.items() for f,(n,t) in d.items() if f!='_head' for m in stale if m in t]
print('C8 OIR stale markers',hits[:10])
na=collections.Counter()
for e,d in E.items():
    t=d['Next action'][1]
    na['none-in-intent']+= t.startswith('None in the intent discussion')
    na['carried']+= 'carried into the RECONCILED TOPIC RECORD (step 10) as unresolved' in t
print('C8 next action',dict(na))
print('C8 discussion end', O[5910].rstrip()[-140:])
afr_st=[(i+1) for i in range(1767,1900) for m in stale if m in F[i]]
print('C8 AFR A10 stale', afr_st)
# R6: A09 section's Source line
a9=[i for i,l in enumerate(F) if l.startswith('## A09')]
print('R6 A09 source', [F[i][:400] for i in range(a9[0],a9[0]+4) if F[i].startswith('**Source')] if a9 else None)
o9=[i for i,l in enumerate(O) if l.startswith('## A09')]
print('R6 OIR A09 source', [O[i][:300] for i in range(o9[0],o9[0]+4) if O[i].startswith('**Source')] if o9 else None)
# C10 markers
au=lib.src('AUDIT')
pfc=[m.start() for m in re.finditer(r'POINT FOR CLAUDE',au)]
conf=[m.start() for m in re.finditer(r'\(CONFLICT',au)]
res_p=sum(1 for p in pfc if au[p:p+120].startswith("POINT FOR CLAUDE, resolved at Claude's independent check, section 15.2"))
res_c=sum(1 for p in conf if "resolved at Claude's independent check, section 15.2" in au[p:p+200])
print('C10 POINT FOR CLAUDE',len(pfc),'resolved',res_p,'| (CONFLICT',len(conf),'resolved',res_c)
op=[i+1 for i,l in enumerate(A) if 'OPEN POINT' in l]
s154=[i for i,l in enumerate(A) if l.startswith('### 15.4')][0]
r154=[i+1 for i in range(s154,len(A)) if re.match(r'\| \d+ \|',A[i])]
print('C10 OPEN POINT lines',len(op),'all in 15.4:',all(n in r154 for n in op))
kinds=collections.Counter(A[n-1].split('|')[2].strip() for n in r154)
print('C10 15.4 rows',len(r154),dict(kinds),'Resolved cells',sum('**Resolved:**' in A[n-1] for n in r154))
cds=sorted(set(re.findall(r'CD-(\d+)',' '.join(A[n-1] for n in r154))),key=int); print('C10 CDs named in 15.4',cds)
print('C10 12 sha', [n for n in range(2312,2320) if 'to be computed at commit' in A[n-1]])
# R9 / R10
print('R9 2095', A[2094].startswith('| AX-04 |'))
print('R10 IC-011', 'AE-36 (added at check: AE-M01): ISSUE (latent) proposed' in IS)
# C9 marking counts in OIR Resolutions
mk='CARRIED FORWARD — NOT APPROVED; Phase 2 consideration only.'
print('C9 entries with marking in Resolution', sum(mk in d['Resolution'][1] for d in E.values()))
