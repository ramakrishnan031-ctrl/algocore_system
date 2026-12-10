# Checker's re-check of C6 (140 inherited items; 26 + 6 entries' summary-row references).
import sys,re,collections,subprocess;sys.path.insert(0,'.')
import lib
A=lib.lines('AUDIT'); O=lib.lines('OIR')
names=subprocess.run(['git','-C',lib.REPO,'ls-tree','-r','--name-only',lib.C,'--','doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/'],capture_output=True,text=True).stdout.split()
AUD={n.split('/')[-1][:3]:lib.src(n) for n in names if re.match(r'A0\d_AUDIT_\d',n.split('/')[-1])}
rows=[]
for i in range(186,327):
    m=re.match(r'\| (A\d\d) (\S+) \| (A\d\d) \| (A[ESLX]) \([\d.]+\) \| (.*) \|$',A[i])
    if m: rows.append(m.groups())
print('rows',len(rows),'distinct',len(set((r[0],r[1]) for r in rows)))
print('owner',dict(collections.Counter(r[2] for r in rows)))
def kind(d): return 'pointer' if d.startswith('pointer') else ('inline' if d.startswith('inline') else 'record')
print('kind',dict(collections.Counter(kind(r[4]) for r in rows)))
print('by part',{p:dict(collections.Counter(kind(r[4]) for r in rows if r[3]==p)) for p in ('AE','AS','AL','AX')})
print('owner==item topic', all(r[0]==r[2] for r in rows))
miss=[(r[0],r[1]) for r in rows if not re.search(r'(?<![\w-])'+re.escape(r[1])+r'(?![\w])',AUD[r[0]])]
print('not found in owner AUDIT',miss)
# 26 + 6 entries
ent=[]
for i in range(519,560):
    m=re.match(r'\| (A\d\d-\d+) \(L(\d+)\) \|',A[i])
    if m: ent.append((m.group(1),int(m.group(2))))
bad=[(e,n,O[n-1][:40]) for e,n in ent if not O[n-1].startswith('| '+e+' |')]
print('entries',len(ent),'summary-row refs not matching at 0899107',bad)
