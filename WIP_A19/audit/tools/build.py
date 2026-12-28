"""build.py: makes the AUDIT and its two evidence files from the records; checks cross-references, IDs, fields and table widths."""
import re,sys,collections,os
A='/home/user/a19/WIP_A19/audit/'; S='/home/user/a19/WIP_A19/study/pub/'; D='2026-12-28'
sys.path.insert(0,A+'tools'); import check_intent
FL=['flow','cat','intent','path','actual','evid','result','impact','owner','xref']
NM=dict(flow='Area and flow',cat='Issue category',intent='Intended behaviour and source',path='Actual code path',actual='Actual behaviour',evid='Evidence',result='Result and classification',impact='Severity or impact',owner='Owner',xref='Cross-reference')
U=[];err=[]
for f in ['rec_ru_gu','rec_ee','rec_un','rec_xt','rec_xs','rec_ts']:
    r=None
    for n,l in enumerate(open(A+f'asm/{f}.txt',encoding='utf-8').read().split('\n'),1):
        l=l.rstrip()
        if not l: continue
        if l.startswith('%% '): p,no,t,fi,ex=l[3:].split(' | '); U.append(dict(p=p,no=int(no),t=t,fi=fi,ex=ex,R=[],M=[])); continue
        if l.startswith('@@ '): i,c,t=l[3:].split(' | ',2); r=dict(id=i,cls=c,t=t); U[-1]['R'].append(r); m=False; continue
        if l=='## MATCH': m=True; continue
        if m: c=l.split(' | '); assert len(c)==6,(f,n,len(c)); U[-1]['M'].append(c); continue
        if l.startswith('- ') and r and not m: r[k]+='\n  '+l; continue   # a lettered part of the field before it
        k,_,v=l.partition(': '); assert k in FL and k not in r,(f,n,l[:60]); r[k]=v
R=[r for u in U for r in u['R']]; M=[m for u in U for m in u['M']]
for r in R:
    for k in FL:
        if k not in r: err.append((r['id'],'no',k))
    if r['cls'].startswith('ISSUE'):
        kd='KNOWN DEFECT (provisional)' in r['cls']
        if kd and not all(f'({x})' in r['result'] for x in 'abcd'): err.append((r['id'],'KD without four grounds'))
        if not kd and 'KNOWN DEFECT considered:' not in r['result']: err.append((r['id'],'KD not considered'))
        if kd!=r['result'].startswith('ISSUE; KNOWN DEFECT'): err.append((r['id'],'result against class'))
ids=[r['id'] for r in R]+[m[0] for m in M]; assert len(ids)==len(set(ids)),[k for k,v in collections.Counter(ids).items() if v>1]
IS=list(check_intent.rows()); isid=[x[0] for x in IS]
def exp(t):   # IS ids of a text, ranges included
    o=[]
    for m in re.finditer(r'IS-(\d{3})(?: to (?:IS-)?(\d{3}))?',t): o+=[f'IS-{i:03d}' for i in range(int(m[1]),int(m[2] or m[1])+1)]
    return o
use=collections.defaultdict(list)
for r in R:
    for i in exp(' '.join(r[k] for k in FL)): 
        if r['id'] not in use[i]: use[i].append(r['id'])
for m in M:
    for i in exp(' '.join(m)):
        if m[0] not in use[i]: use[i].append(m[0])
T=open(A+'asm/audit_text.md',encoding='utf-8').read(); H,TA=T.split('@@TAIL\n'); H=H.replace('@@HEAD\n','')
for i in isid:
    if i not in use and i in exp(TA+H): use[i].append('AUDIT text')
print('unused IS',[i for i in isid if i not in use],'unknown IS',[i for i in use if i not in isid])
tb=lambda h,rows:'\n'.join(['| '+' | '.join(h)+' |','|'+'---|'*len(h)]+['| '+' | '.join(map(str,x))+' |' for x in rows])
isi=lambda u:[r for r in u['R'] if r['cls'].startswith('ISSUE')]; unk=lambda u:[r for r in u['R'] if r['cls'].startswith('UNK')]
kd=[r for r in R if 'KNOWN DEFECT' in r['cls']]
FN={'RU':(5,'–'),'GU':0,'EE':0}
# files of the units: 448 less 34
led=open(S+'evidence/A19_SOURCE_INVENTORY_AND_COVERAGE_LEDGER_2026-12-27.md',encoding='utf-8').read(); G={};g=None;fold=''
for l in led.split('\n'):
    x=re.match(r'### Group (\d)',l)
    if x: g=int(x[1]); fold=''
    if l.startswith('## 5'): g=None
    x=re.match(r'Folder: `([^`]+)`',l)
    if x: fold=x[1]
    if g and l.startswith('| `'):
        c=[y.strip() for y in l.strip('|').split('|')]; p=c[0].strip('` ').strip('`'); G[(p if p.startswith(('tests/','scripts/')) or g in(1,) else fold+p)]=(g,int(c[1].replace(',','').split()[0]),c[-1])
assert len(G)==448,len(G); assert sum(v[1] for v in G.values())==145134
def unit(p):
    g=G[p][0]
    if G[p][2]=='names only': return '-'
    if p in('run_tests.py','requirements-dev.txt'): return 'RU'
    if p=='tests/conftest.py': return 'GU'
    return {1:'EE',2:'TS',3:'XT',4:'XS',5:'EE',6:'UN',7:'UN',8:'UN'}[g]
cn=collections.Counter(); ln=collections.Counter()
for p in G: cn[unit(p)]+=1; ln[unit(p)]+=G[p][1]
c0=lambda x:f'{x:,}'
rows=[(f"{u['no']} (section {u['no']+3})",u['t'],c0(cn[u['p']]) if cn[u['p']] else '–',c0(ln[u['p']]) if ln[u['p']] else '–',len(isi(u)),len(unk(u)),len(u['M'])) for u in U]
tot=(len([r for r in R if r['cls'].startswith('ISSUE')]),len([r for r in R if r['cls'].startswith('UNK')]),len(M))
rows+=[('Set aside','34 unit test files of A18 and D-77, names only',cn['-'],c0(ln['-']),'–','–','–'),('**Total**','',f'**{len(G)}**',f"**{sum(v[1] for v in G.values()):,}**",f'**{tot[0]}**',f'**{tot[1]}**',f'**{tot[2]}**')]
T21=tb(['Unit','Subject','Files','Lines','ISSUE','UNKNOWN','MATCH'],rows)
K=[('Intended against actual','intended against actual'),('Logic and calculation','logic and calculation'),('Flow and state','flow and state'),('Failure handling','failure handling'),('Consistency across components','consistency across components'),('Weakness','weakness')]
T23=tb(['Kind','ISSUE records (one record can stand in more than one row)'],[(a,', '.join(r['id'] for r in R if r['cls'].startswith('ISSUE') and b in r['cat'])) for a,b in K])
for r in R:
    if r['cls'].startswith('ISSUE') and not any(b in r['cat'] for a,b in K): err.append((r['id'],'kind'))
sub={}
for l in open('/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A15_REPORTS_LOGS_MONITORING_AND_EVIDENCE/A15_AUDIT_2026-12-27.md',encoding='utf-8'):
    x=re.match(r'\| (A\d\d) \| ([^|]+) \| ',l)
    if x: sub.setdefault(x[1],x[2].strip())
for l in open('/home/user/algocore_system/doc/01_PRE_PHASE/04_MASTER_SYSTEM_INVESTIGATION_INDEX/MASTER_SYSTEM_INVESTIGATION_INDEX_2026-11-04.md',encoding='utf-8'):
    x=re.match(r'\| P\d \| (A\d\d) ([^|]+) \| ',l)
    if x: sub[x[1]]=x[2].strip()
sub.setdefault('A15','Reports, logs, monitoring and evidence')
def topics(t):
    o=set()
    for m in re.finditer(r'A(\d\d)(?: to A(\d\d))?(?!-)\b',t): o|={f'A{i:02d}' for i in range(int(m[1]),int(m[2] or m[1])+1)}
    return o
own=collections.defaultdict(list)
for r in R:
    if 'A19' not in r['owner']: err.append((r['id'],'owner'))
    for t in sorted(topics(r['owner'])-{'A19'}): own[t].append(r['id'])
T14=tb(['Topic','Subject','Records'],[(t,sub.get(t,'?'),', '.join(own[t])) for t in sorted(own)])
T16=tb(['Finding ID','Component','Title','Result','Category','Owner','Decision of Rama'],[('A19 '+r['id'],u['t'],r['t'],r['cls'],re.sub(r'\|','/',r['cat']),r['owner'],'open' if r['cls'].startswith('ISSUE') else 'not needed') for u in U for r in u['R']])
def cnt(L): return [len(isi(L)),sum('KNOWN DEFECT' in r['cls'] for r in L['R']),0,sum('minor' in r['cls'] for r in L['R']),sum('latent' in r['cls'] for r in L['R']),len(unk(L)),len(L['M'])]
X=[(u['p'],*cnt(u)) for u in U]; T17=tb(['Unit','ISSUE','of these KNOWN DEFECT (provisional)','contested','minor','latent','UNKNOWN','MATCH'],X+[('**Total**',*[sum(x[i] for x in X) for i in range(1,8)])])
B=[]
for u in U:
    n=u['no']+3; a=n==11
    B+=[f"## {n}. Unit {u['no']}: {u['t'][0].lower()+u['t'][1:]}",'',f"**Files:** {u['fi']}. **Examined:** {u['ex']}.",'',f'### {n}.1 ISSUE and UNKNOWN records','']
    for r in u['R']:
        B+=[f"#### {r['id']} — {r['t']} ({r['cls']})",'']+[f"- **{NM[k]}:** {r[k]}" for k in FL]+['']
    B+=[f'### {n}.2 MATCH','']+(['Every row is FACT at the baseline where nothing else is said, and has A19 as its owner.',''] if u['no']==1 else [])+[tb(['ID','Checked item','Intent','Code path','Actual behaviour','Earlier record'],u['M']),'']
pi=open(S+'evidence/A19_INHERITED_ITEMS_2026-12-27.md',encoding='utf-8').read(); PI=[[y.strip() for y in l.strip().strip('|').split('|')] for l in pi.split('\n') if re.match(r'\| PI-\d{3} ',l)]; assert len(PI)==98
again={f'PI-{i:03d}' for i in [7,16,28,29,71,40,41,54,55,57,61,62,69,1,2,3,4,5,8,9,11,12,13,14,18,20,23,25,92,93]}
nq=sum(len(re.findall(r'"[^"]+"',x[3])) for x in IS)
V=dict(l.rstrip('\n').split(' = ',1) for l in open(A+'asm/vars.txt',encoding='utf-8') if ' = ' in l)
kw=dict(NKD=len(kd),LKD=', '.join(r['id'] for r in kd),T21=T21,T23=T23,T14=T14,T16=T16,T17=T17,PIN=len(again),NIS=len(IS),NQ=nq,CHECK=open(A+'asm/check.txt',encoding='utf-8').read().strip() if os.path.exists(A+'asm/check.txt') else '- (to be written)',**V)
doc=H+'\n'+'\n'.join(B)+TA
doc=re.sub(r'(?<!\n)\n## ',r'\n\n## ',doc)
for k,v in kw.items(): doc=doc.replace(f'@@{k}@@',str(v))
assert '@@' not in doc,re.findall('@@.{0,20}',doc)
# evidence 1
F1=f"""# A19 — AUDIT evidence: the sources of the intent

**Status:** DRAFT — evidence for the A19 AUDIT. Checked by Claude against its sources with a script and by reading; no independent helper checked it (D-80, D4). ChatGPT's review is recorded in the Topic Completion Register, entry A19.
**Date:** {D}
**Revision history:** First version, 28-Dec-2026, written with the AUDIT. Revision 1, 28-Dec-2026: one quotation added to IS-053; the column "Used in" follows the records of Revision 1.
**Purpose and scope:** The texts of the legacy system that say what its tests, test tools and the four scripts of A19 were meant to do, with the records of the AUDIT that use them.
**Source:** trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb`, files and commit messages up to that commit, read as text only. The excluded files (D-07) and the set-aside test files (D-80, D3) were not opened.
**Related documents:** `A19_AUDIT_2026-12-28.md`; the A19 STUDY, section 15.1 (sources of intent), and its evidence files; Documents 04 (section 5), 06 (section 4.2) and 08 (section 6).

## 1. How to read the table

- Every row is HISTORICAL: it says what was wanted or claimed at its time. It proves neither the behaviour of the code nor a run, and it does not govern the new system.
- Words in quotation marks are the source's own. A script compared all {nq} quotations with the named lines at the baseline or with the named commit message; none is missing. The script joins lines and leaves out line breaks, comment signs, marks of emphasis and special signs. A scenario number stands here with a hyphen (CT-159); the source writes it without.
- "whole" means a commit message without line numbers. Heads of files and comments are sources of intent only; what the code does stands in the AUDIT.
- Where two rows differ, the AUDIT takes no side (AUDIT, section 15.3). IS-049 is not used.
- Test reports among the sources (IS-079, IS-080, IS-087) are statements about runs, never evidence of them.

## 2. The sources ({len(IS)} rows)

"""+tb(['ID','Source','Lines','What it says (quoted words are the source\'s own)','Used in'],[(a,b,c,re.sub(r'(?<!\\)\|',r'\\|',d),', '.join(use[a])) for a,b,c,d in IS])+'\n'
# evidence 2
base={p:p.split('/')[-1] for p in G}
txt={r['id']:' '.join(r[k] for k in ('path','actual','evid')) for r in R}; txt.update({m[0]:' '.join(m) for m in M})
rd=lambda n:[l.rstrip('\n').split(' | ') for l in open(A+f'asm/{n}.txt',encoding='utf-8') if l.strip()]
def cited(p):
    b=base[p]; o=[]
    for i,t in txt.items():
        if b=='conftest.py':
            if f'`{p}`' in t: o.append(i)
        elif re.search(r'(?<![\w/])(?:[\w/]*/)?'+re.escape(b)+r'\b',t):
            if b=='test_webhook.py' and '`scripts/' not in t and not i.startswith('TS'): continue
            o.append(i)
    if G[p][0]==4:
        n=int(re.search(r'\d+',b)[0])
        for i,t in txt.items():
            if i not in o and re.search(rf'\bCT-{n:03d}\b',t): o.append(i)
    return o
PL=rd('places'); 
for p in PL:
    k=[q for q in G if q==p[0] or q=='tests/unit/'+p[0]]; assert len(k)==1,p
    p.insert(1,G[k[0]][2]); 
    if G[k[0]][2] in('full','names only'): print('PLACE',p)
gn={1:'Runner, requirements, shared set-up',2:'The four scripts',3:'Crash-test tools',4:'Crash-test scenarios',5:'Integration tests',6:'Unit tests',7:'`tests/core/`',8:'Data files'}
tr=collections.Counter(); FT=[]
for g in range(1,9):
    rs=[]
    for p,v in G.items():
        if v[0]!=g: continue
        c=cited(p); 
        t='set aside' if v[2]=='names only' else ('in records' if c else 'no record of its own')
        tr[(g,t)]+=1
        rs.append((f'`{base[p] if g in(3,4,5,6) else p}`',c0(v[1]),v[2],', '.join(c) if c else ('set aside' if t=='set aside' else '–')))
    FT+=[f'#### Group {g}: {gn[g]} ({len(rs)} files)','',tb(['File','Lines','Read for the STUDY','Records of the AUDIT that name it'],rs),'']
F2=f"""# A19 — AUDIT evidence: coverage ledger

**Status:** DRAFT — evidence for the A19 AUDIT. Made by scripts from the ledger of the A19 STUDY and the records of the AUDIT, and checked by Claude; no independent helper checked it (D-80, D4). ChatGPT's review is recorded in the Topic Completion Register, entry A19.
**Date:** {D}
**Revision history:** First version, 28-Dec-2026, written with the AUDIT. Revision 1, 28-Dec-2026: section 2.2 gives for seven files the reason for which they were read, marks one of them for Rama and names one more file; the lists of records follow Revision 1.
**Purpose and scope:** What became of every file, point, UNKNOWN / NOT ESTABLISHED item and inherited item of the STUDY in the AUDIT.
**Source:** The file list of the baseline trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb`; the A19 STUDY and its evidence files at `f472021b`; the Decision Register, D-77, D-79 and D-80.
**Related documents:** `A19_AUDIT_2026-12-28.md`; `A19_SOURCE_INVENTORY_AND_COVERAGE_LEDGER_2026-12-27.md` (FI) and `A19_INHERITED_ITEMS_2026-12-27.md` (PI) of the STUDY.

## 1. Rules and totals

- "Read for the STUDY" is the STUDY's own word: "full", "n of m" tests, "places", "listed" (by a program only) or "names only" (set aside).
- "Records that name it": the records of the AUDIT in whose path, behaviour or evidence the file stands. A dash means that no record names the file; it is no statement that the file has no weakness. For the unit tests of the rows with code P (UN-05) and W (UN-06) the comparison of the STUDY gives the places.
- **Set aside** (34 files, D-80, D3) means not opened: no finding, no MATCH and no statement that no defect exists.

"""+tb(['Group','Files','Named in a record','No record of its own','Set aside'],[(f'{g} {gn[g]}',sum(tr[(g,x)] for x in('in records','no record of its own','set aside')),tr[(g,'in records')],tr[(g,'no record of its own')],tr[(g,'set aside')]) for g in range(1,9)]+[('**All**',len(G),*[sum(tr[(g,x)] for g in range(1,9)) for x in('in records','no record of its own','set aside')])])+f"""

## 2. Files

### 2.1 The {len(G)} files

"""+'\n'.join(FT)+"""
### 2.2 Unit test files in which the AUDIT read single places beyond the STUDY

D-80 (D2) lets a file go deeper for a documented contradiction, a critical path or a material risk. In each of these only the named place was read, not the file.

"""+tb(['File','Read for the STUDY','Reason and record'],PL)+"""

For UN-06 a program listed the lines in which 18 test files use `main.py`; these files were not read, but for the places named in the records and above.

In files that the STUDY had read in part or by places, further single tests were read for UN-01 to UN-07: `test_position_sizer.py`, `test_step_executor.py`, `test_strategies.py`, `test_secondary_screener.py`, `test_mis_autosquareoff.py`, `test_fund_manager.py`, `test_closure_source_contract.py`, `test_fix181.py`, `test_phase17_batch2.py`, `test_instance_lock.py`, `test_main.py` and `test_migrations.py`.

## 3. Points and UNKNOWN / NOT ESTABLISHED items of the STUDY

### 3.1 The 22 points

"""+tb(['Point','Answered in','Result'],rd('points'))+"""

### 3.2 The 7 UNKNOWN / NOT ESTABLISHED items

"""+tb(['Item','Carried in','Result'],rd('unk'))+f"""

## 4. The 98 items of other topics

Every item keeps its ID, owner, classification and status in its own record; nothing is raised again. "Looked at again": the place in the test or script was read again for this AUDIT, and the STUDY's statement is right where nothing else is said. "As in the STUDY": not read again.

"""+tb(['Ref','Item','Owner\'s class; status','In this AUDIT'],[(x[0],x[1],x[3],('looked at again: right, but for one detail (AUDIT, note M-14)' if x[0]=='PI-041' else 'looked at again: right') if x[0] in again else 'as in the STUDY') for x in PI])+"""

The four entries of the Open Issues Register that name A19 (A03-11, A03-46, A04-06, A04-28) stay OPEN (AUDIT, section 15.4).
"""
LONG=re.compile(r'(?<![A-Za-z0-9])(?=[A-Za-z0-9]*\d)(?=[A-Za-z0-9]*[A-Z])(?=[A-Za-z0-9]*[a-z])[A-Za-z0-9]{32,}(?![A-Za-z0-9])')
hy=lambda t:re.sub(r'(?<![A-Za-z0-9_])CT ?(\d{3})(?![A-Za-z0-9_])',r'CT-\1',t)
os.makedirs(A+'pub/evidence',exist_ok=True)
allid=set(ids)|set(isid)
stu=''.join(open(S+x,encoding='utf-8').read() for x in ['A19_STUDY_2026-12-27.md']+['evidence/'+y for y in os.listdir(S+'evidence') if y.endswith('.md')])
for n,t in (('A19_AUDIT_'+D+'.md',doc),('evidence/A19_AUDIT_INTENT_SOURCES_'+D+'.md',F1),('evidence/A19_AUDIT_COVERAGE_LEDGER_'+D+'.md',F2)):
    t='\n'.join(x.rstrip() for x in hy(t).rstrip('\n').split('\n'))+'\n'; open(A+'pub/'+n,'w',encoding='utf-8',newline='\n').write(t)
    if LONG.search(t): err.append((n,'long word',LONG.search(t)[0]))
    for m in set(re.findall(r'\b(?:RU|GU|EE|UN|XT|XS|TS|CV)-\d{2}\b',t))-set(ids):
        # an ID of another topic: must stand after its topic
        for q in re.finditer(r'(A\d\d (?:AUDIT )?)?(?:[A-Z]{2}-\d\d(?:, | and ))*'+m,t):
            if not re.search(r'A\d\d [A-Z]{2}-',t[max(0,q.start()-25):q.end()]): err.append((n,'unknown record',m,t[max(0,q.start()-30):q.end()])); break
    for m in set(re.findall(r'\bIS-\d{3}\b',t))-set(isid):
        if m!='IS-049': err.append((n,'unknown IS',m))
    for m in set(re.findall(r'\b(?:RN|SC|IT|CR|UT|FI|PI)-[SUTC]?\d{2,3}\b|\bTF-\d{3}\b',t)):
        if m not in stu and m.replace('CR-S','S') not in stu: err.append((n,'not in STUDY',m))
    w=None
    for i,l in enumerate(t.split('\n'),1):
        if l.startswith('|'):
            c=len(re.sub(r'\\\|','',l).split('|')); 
            if w and c!=w: err.append((n,'width',i,c,w))
            w=w or c
        else: w=None
    print(n,len(t.split('\n'))-1,'lines',len(t),'chars')
print('ISSUE/UNKNOWN/MATCH',tot,'KD',len(kd)); print(T17)
for e in err: print('ERR',e)
