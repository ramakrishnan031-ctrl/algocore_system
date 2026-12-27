"""Assemble the A15 AUDIT and its intent-sources file from the unit records (u/*.txt), is.tsv, pts.tsv and the templates."""
import re,glob,collections,sys,os
sys.path[:0]=['/home/user/a15/study/audit','/home/user/a15/study/audit/tools']
os.chdir('/home/user/a15/study/audit')
import m2
rd=lambda p:open(p,encoding='utf-8').read()
FL=[('area','Area and flow'),('cat','Issue category'),('intent','Intended behaviour and source'),('path','Actual code path'),('actual','Actual behaviour'),('evid','Evidence'),
('result','Result and classification'),('impact','Severity or impact'),('owner','Owner'),('xref','Cross-reference')]
DEF=dict(cat='not applicable (runtime evidence)',result='UNKNOWN / NOT ESTABLISHED.',impact='not established.')
UN=[l.split('|') for l in rd('tpl/units.txt').splitlines() if l.strip()]
rec={};order=[];mat={};inh=collections.defaultdict(list)
pre={u[1]:int(u[0]) for u in UN}
def cap(s): return s[:1].upper()+s[1:]
for n in range(1,11):
    cur=None
    for l in rd('u/U%d.txt'%n).splitlines():
        if l.startswith('@@ISSUE'):
            a=l[8:].split(' | '); assert len(a)==3,l; fl=[] if a[1].strip()=='-' else [x.strip() for x in a[1].replace('latent minor','latent, minor').split(',')]
            cur=a[0].strip(); rec[cur]=dict(k='ISSUE',fl=fl,title=a[2].strip(),f={},u=n); order.append(cur)
        elif l.startswith('@@UNKNOWN'):
            a=l[10:].split(' | '); assert len(a)==2,l; cur=a[0].strip(); rec[cur]=dict(k='UNKNOWN',fl=[],title=a[1].strip(),f={},u=n); order.append(cur)
        elif l.startswith('@@MATCH'):
            a=l[8:].split(' | '); assert len(a)==6,(len(a),l); mat[a[0]]=dict(c=a,u=n); cur=None
        elif l.startswith('@@INH'):
            a=l[6:].split(' | '); assert len(a)==3,(len(a),l); inh[n].append(a); cur=None
        elif l.strip():
            k,v=l.split(':',1)
            if k=='rama': assert v.strip().startswith('not needed'),l; continue
            assert cur and k in dict(FL),l; assert k not in rec[cur]['f'],(cur,k); rec[cur]['f'][k]=v.strip()
for r,x in rec.items():
    assert pre[r[:2]]==x['u'],r
    if x['k']=='UNKNOWN':
        for k,v in DEF.items(): x['f'].setdefault(k,v)
    miss=[k for k,_ in FL if not x['f'].get(k)]; assert not miss,(r,miss)
order.sort(key=lambda r:(rec[r]['u'],r))
def kd(r):
    t=rec[r]['f']['result']
    if rec[r]['k']=='UNKNOWN': return 'n/a'
    if 'KNOWN DEFECT (provisional)' in t and 'contested' not in t: return 'given'
    if 'contested' in t: return 'contested'
    if 'KNOWN DEFECT considered' in t: return 'considered'
    raise Exception(r)
KD={r:kd(r) for r in order}; IS=[r for r in order if rec[r]['k']=='ISSUE']; UK=[r for r in order if rec[r]['k']=='UNKNOWN']
for r in IS:
    for w in ('minor','latent'):
        t=rec[r]['f']['result']+rec[r]['f']['impact']
        if any(w in x for x in rec[r]['fl'])!=(w in rec[r]['f']['result']): print('WORD DIFFERS',w,r)
def res(r):
    x=rec[r]
    if x['k']=='UNKNOWN': return 'UNKNOWN / NOT ESTABLISHED'
    s='ISSUE'
    if KD[r]=='given': s+='; KNOWN DEFECT (provisional)'+(', memory value only' if r=='MD-01' else '')
    if KD[r]=='contested': s+='; KNOWN DEFECT contested'
    return s+''.join(', '+f for f in x['fl'])
def tab(h,rows):
    for r in rows: assert len(r)==len(h),(h,r)
    return '\n'.join(['| '+' | '.join(h)+' |','|'+'---|'*len(h)]+['| '+' | '.join(str(c) for c in r)+' |' for r in rows])
lst=lambda a:a[0] if len(a)==1 else ', '.join(a[:-1])+' and '+a[-1]
def rng(ids,w=2):
    o=[]
    g=collections.OrderedDict()
    for i in ids: g.setdefault(i[:-w],[]).append(int(i[-w:]))
    for p,a in g.items():
        a=sorted(a);i=0
        while i<len(a):
            j=i
            while j+1<len(a) and a[j+1]==a[j]+1: j+=1
            f=lambda n:p+str(n).zfill(w)
            o.append(f(a[i]) if j==i else f(a[i])+', '+f(a[j]) if j==i+1 else f(a[i])+' to '+f(a[j])); i=j+1
    return ', '.join(o)
G={}
G['N_GIVEN']=str(sum(v=='given' for v in KD.values())); G['GIVEN']=lst([r+(' for the memory value only' if r=='MD-01' else '') for r in IS if KD[r]=='given'])
G['N_CONT']=str(sum(v=='contested' for v in KD.values())); G['CONT']=lst([r for r in IS if KD[r]=='contested'])
FILES={1:(1,472),2:(2,810),3:(2,394),4:(1,393),5:(4,1195),6:(2,571),7:(1,538),8:(1,1355),9:(14,1335),10:(0,0)}
import subprocess
FP={1:['core/logger.py'],2:['core/evidence_contract.py','core/evidence_artefact_manifest.txt'],3:['core/effect_telemetry.py','core/daily_stats.py'],4:['scripts/gemini_data_integrity_check.py'],
5:['scripts/healthcheck_server.py','scripts/liveness_probe.py','scripts/monitoring_canary.py','scripts/check_vm_state.py'],6:['scripts/capture_metrics_baseline.py','scripts/disk_monitor.py'],7:['scripts/reconstruct_excursions.py'],8:['scripts/system_manager.py'],
9:sorted(os.path.relpath(p,'/home/user/a15/plain') for p in glob.glob('/home/user/a15/plain/ops/**/*',recursive=True) if os.path.isfile(p)),10:[]}
def nl(p):
    b=open('/home/user/a15/plain/'+p,'rb').read(); return b.count(b'\n')+(1 if b and not b.endswith(b'\n') else 0)
ur=[]
for n in range(1,11):
    f=len(FP[n]); ln=sum(nl(p) for p in FP[n]); assert (f,ln)==FILES[n],(n,f,ln,FILES[n])
    ur.append(['%s (section %d)'%(UN[n-1][0],n+3),UN[n-1][2],f or '–',format(ln,',') if ln else '–',sum(rec[r]['u']==n for r in IS),sum(rec[r]['u']==n for r in UK),sum(m['u']==n for m in mat.values())])
tot=[sum(FILES[n][0] for n in FILES),sum(FILES[n][1] for n in FILES)]; assert tot==[28,7063]
ur.append(['**Total**','','**28**','**7,063**','**%d**'%len(IS),'**%d**'%len(UK),'**%d**'%len(mat)])
G['T_UNITS']=tab(['Unit','Subject','Files','Lines','ISSUE','UNKNOWN','MATCH'],ur)
import funcs,ast
T=0;miss=[]
for k,p in funcs.SN.items():
    if not p.endswith('.py') or k=='MAIN': continue
    for x in sorted((n.lineno,n.end_lineno,n.name) for n in ast.walk(ast.parse(rd('/home/user/a15/plain/'+p))) if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef))):
        T+=1
        if not any(a<=x[1] and b>=x[0] for a,b in funcs.C[p]): miss.append((k,x))
want=[('ETL','reset_for_tests'),('GDI','_call_gemini_cli'),('SYM','_avg'),('SYM','_check'),('SYM','_wr'),('SYM','_rl_count')]
assert [(k,x[2]) for k,x in miss]==want,miss
G['N_FUNC']=str(T);G['N_FUNC_CITED']=str(T-len(miss));G['N_FUNC_NOT']={6:'six'}[len(miss)]
G['FUNC_NOT']='`_call_gemini_cli` (set aside by D-77, D6), a reset that only tests use (ETL L313-320) and four one-line helpers inside checks of the evening check that are cited (SYM L358-359, L391-402, L559-560, L583-588)'
# points
pts=[l.split('\t') for l in rd('pts.tsv').splitlines() if l and l[0]!='#']
P=[p for p in pts if '-P' in p[0]];U=[p for p in pts if '-U' in p[0]]
assert (len(P),len(U))==(47,8),(len(P),len(U))
part=lambda a:sum(p[0].endswith('*') for p in a)
R=m2.table(); assert len(R)==437
k=collections.Counter(r['k'] for r in R); A=[r for r in R if r['d']=='A']; ax=[r for r in A if r['k'] in 'RM']
oir=[r for r in R if r['sec']=='3.']; ko=collections.Counter(r['k'] for r in oir)
G['T_COVER']=tab(['What the STUDY left for the AUDIT','Number','Examined here','Of these in part only','Set aside (D-77)'],[
['Points',144,len(P),part(P),144-len(P)],['UNKNOWN / NOT ESTABLISHED items',13,len(U),part(U),13-len(U)],
['Earlier findings and entries of other topics in the ledger of the STUDY',437,k['R']+k['M']+k['N'],k['M'],k['E']],
['— of these, marked for a new look in the AUDIT',len(A),len(ax),sum(r['k']=='M' for r in ax),len(A)-len(ax)],
['— of these, entries of the Open Issues Register whose Owner names A15',len(oir),ko['R']+ko['M'],ko['M'],ko['E']]])
def recs(t): return re.findall(r'\b(?:LG|EV|TL|CC|HP|MD|XR|SM|TW|XU)-\d\d\b',re.sub(r'\bA\d\d (?:[A-Z]{2}-\d\d(?:, | and )?)+',' ',t))
ni=[p[0].rstrip('*') for p in P if not any(x in IS for x in recs(p[2]))]
G['NOISSUE']=lst(ni)
for p in P+U:
    for x in recs(p[2]): assert x in rec or x in mat,(p,x)
KIND=['Intended against actual','Logic and calculation','Flow and state','Failure handling','Consistency across components','Weakness']
kr=collections.OrderedDict((x,[]) for x in KIND)
for r in IS:
    c=rec[r]['f']['cat'].lower(); hit=[x for x in KIND if x.lower() in c]; assert hit,r
    n=len([y for y in re.sub(r'\(.*?\)','',c).split(';') if y.strip()]); assert n==len(hit),(r,c,hit)
    for x in hit: kr[x].append(r)
G['T_KINDS']=tab(['Kind','ISSUE records (one record can stand in more than one row)'],[[x,', '.join(v)] for x,v in kr.items()])
q=subprocess.run(['python3','-B','tools/ischeck.py'],capture_output=True,text=True).stdout.strip().splitlines()[-1]; print('ISCHECK',q)
mm=re.findall(r'\d+',q); G['N_Q']=mm[0]; assert mm[1]=='0',q
isr=[l.split('\t') for l in rd('is.tsv').splitlines() if l and l[0]!='#']; G['N_IS']=str(len(isr))
G['T_COUNTS']=rd('tpl/counts.md').strip()
# units
def unit(n):
    u=UN[n-1]; s=n+3; o=['## %d. Unit %s: %s'%(s,u[0],u[2][0].lower()+u[2][1:] if not u[2].startswith('The Control') else 'the Control Tower'),'','**Files:** %s. **Examined:** %s.'%(u[3],u[4]),'']
    rs=[r for r in order if rec[r]['u']==n]
    o+=['### %d.1 %s'%(s,'ISSUE and UNKNOWN records' if any(rec[r]['k']=='ISSUE' for r in rs) else 'UNKNOWN record'),'']
    for r in rs:
        o+=['#### %s — %s (%s)'%(r,rec[r]['title'],res(r)),'']+['- **%s:** %s'%(lab,rec[r]['f'][k]) for k,lab in FL]+['']
    ms=[m for m in sorted(mat) if mat[m]['u']==n]
    o+=['### %d.2 MATCH'%s,'','Every row is FACT at the baseline where nothing else is said, and has A15 as its owner.','',tab(['ID','Checked item','Intent','Code path','Actual behaviour','Earlier record'],[[c for c in mat[m]['c']] for m in ms]),'']
    o+=(['### %d.3 Earlier records looked at again'%s,'','They keep their IDs, classifications, owners and statuses; nothing is raised again.','',tab(['Earlier record','Result on A15\'s side','Where'],inh[n]),'']) if inh[n] else ['### %d.3 Earlier records looked at again'%s,'','None needed a new look in this unit; the earlier records that it touches are named in the two sections above.','']
    return '\n'.join(o)
G['UNITS']='\n'.join(unit(n) for n in range(1,11)).rstrip()
# owners
idx=rd(glob.glob('/home/user/algocore_system/doc/01_PRE_PHASE/**/MASTER_SYSTEM_INVESTIGATION_INDEX*.md',recursive=True)[0])
name=dict(re.findall(r'^\| P\d[^|]*\| (A\d\d) ([^|]+?) \|',idx,re.M))
ow=collections.OrderedDict()
for r in order:
    t=re.sub(r'A(\d\d) to A(\d\d)',lambda m:', '.join('A%02d'%i for i in range(int(m.group(1)),int(m.group(2))+1)),rec[r]['f']['owner'])
    for a in sorted(set(re.findall(r'A\d\d',t))-{'A15'}):
        ow.setdefault(a,[]).append(r)
G['T_OWN']=tab(['Topic','Subject','Records'],[[a,name.get(a,'?'),', '.join(ow[a])] for a in sorted(ow)])
G['T_AFR']=tab(['Finding ID','Component','Title','Result','Category','Owner','Decision of Rama'],[['A15 '+r,UN[rec[r]['u']-1][2],rec[r]['title'],res(r),rec[r]['f']['cat'],rec[r]['f']['owner'],'open' if rec[r]['k']=='ISSUE' else 'not needed'] for r in order])
def cnt(n,f): return sum(1 for r in IS if (rec[r]['u']==n or n==0) and f(r))
G['T_TOTALS']=tab(['Unit','ISSUE','of these KNOWN DEFECT (provisional)','contested','minor','latent','UNKNOWN','MATCH'],[[(UN[n-1][1] if n else '**Total**'),cnt(n,lambda r:1),cnt(n,lambda r:KD[r]=='given'),cnt(n,lambda r:KD[r]=='contested'),cnt(n,lambda r:any('minor' in x for x in rec[r]['fl'])),cnt(n,lambda r:any('latent' in x for x in rec[r]['fl'])),sum(1 for r in UK if rec[r]['u']==n or n==0),sum(1 for m in mat.values() if m['u']==n or n==0)] for n in list(range(1,11))+[0]])
G['CHECK']=re.sub(r'@@([A-Z_]+)@@',lambda m:G[m.group(1)],rd('tpl/check.md').strip())
t=rd('tpl/audit.md')
t=re.sub(r'@@([A-Z_]+)@@',lambda m:G[m.group(1)],t); assert '@@' not in t
os.makedirs('out/evidence',exist_ok=True); open('out/A15_AUDIT_2026-12-27.md','w',encoding='utf-8').write(t.rstrip()+'\n')
# intent sources
cite=collections.defaultdict(list)
def ises(s): return re.findall(r'IS-\d\d\d',re.sub(r'IS-(\d\d\d) to IS-(\d\d\d)',lambda m:', '.join('IS-%03d'%i for i in range(int(m.group(1)),int(m.group(2))+1)),s))
for r in order:
    for x in set(ises(' '.join(rec[r]['f'].values()))): cite[x].append(r)
for m in sorted(mat):
    for x in set(ises(' '.join(mat[m]['c']))): cite[x].append(m)
ids={x[0] for x in isr}
print('IS cited but missing',sorted(set(cite)-ids)); print('IS without a record',sorted(ids-set(cite)))
for x in ises(rd('tpl/audit.md')): assert x in ids,x
rows=[]
for x in isr:
    f=x[1]; f='commit message `%s`'%f[4:] if re.fullmatch(r'MSG:[0-9a-f]+',f) else 'commit messages `853a3a1` and `305ed3c`' if f.startswith('MSG:') else '`%s`'%f
    rows.append([x[0],f,x[2] if x[2] not in('-','whole') else 'whole',x[3].replace('|','/'),', '.join(cite[x[0]]) or 'section 17.3'])
s=rd('tpl/sources.md'); s=s.replace('@@ROWS@@',tab(['ID','Source','Lines','What it says (quoted words are the source\'s own)','Used in'],rows)).replace('@@N_IS@@',G['N_IS']).replace('@@N_Q@@',G['N_Q']); assert '@@' not in s
open('out/evidence/A15_AUDIT_INTENT_SOURCES_2026-12-27.md','w',encoding='utf-8').write(s.rstrip()+'\n')
print('ISSUE',len(IS),'UNKNOWN',len(UK),'MATCH',len(mat),'functions',T,len(miss),'no issue points',len(ni))
