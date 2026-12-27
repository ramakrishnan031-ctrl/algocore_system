"""Coverage ledger of the A15 AUDIT (D-77, A3). Imports the builder of the AUDIT for its records and the inherited rows."""
import re,ast,os,glob,collections,sys
sys.path[:0]=['/home/user/a15/study/audit','/home/user/a15/study/audit/tools']
import build_audit as B, funcs, m2
os.chdir('/home/user/a15/study/audit'); rd=B.rd; tab=B.tab; PL='/home/user/a15/plain/'
paths=[l.strip() for l in rd('/home/user/a15/study/tools/a15_paths_from_index.txt').splitlines() if l.strip()]; assert len(paths)==230
def nl(p):
    b=open(PL+p,'rb').read()
    if p.endswith('.webp'): return 0
    return b.count(b'\n')+(1 if b and not b.endswith(b'\n') else 0)
full={p for n in B.FP for p in B.FP[n]}; part={'scripts/gemini_data_integrity_check.py','scripts/reconstruct_excursions.py'}; assert full<=set(paths)
D3={'scripts/'+x for x in ('generate_screened_stocks_csv.py','trade_journal.py','gemini_premarket_brief.py','gemini_trade_coach.py','gemini_weekly_patterns.py')}
D6={'scripts/agy_runner.py','scripts/gemini_watchman.py','scripts/gemini_log_review.py','deploy/systemd/trading-watchman.service'}
G={}; g={}
for p in paths: g[p]='IN' if p in full else 'D3' if p in D3 else 'D6' if p in D6 else 'D2' if p.startswith('reports/') else 'D1' if p.startswith('ops_dashboard/') else '?'
c=collections.Counter(g.values()); L=collections.Counter()
for p in paths: L[g[p]]+=nl(p)
assert c==dict(IN=28,D1=183,D2=10,D3=5,D6=4),c; assert (L['IN'],L['D1'],L['D2'],L['D3'],L['D6'])==(7063,67996,5438,1362,1008),L
unit={p:n for n in B.FP for p in B.FP[n]}
f=lambda n:format(n,',')
rows=[]
order=[p for n in range(1,10) for p in B.FP[n]]
for i,p in enumerate(order,1):
    fs=[(n.lineno,n.end_lineno) for n in ast.walk(ast.parse(rd(PL+p))) if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef))] if p.endswith('.py') else []
    ci=sum(any(a<=e and b>=s for a,b in funcs.C[p]) for s,e in fs)
    rows.append([i,'`%s`'%p,f(nl(p)),'in part' if p in part else 'in full','%d (AUDIT, section %d)'%(unit[p],unit[p]+3),len(fs) if fs else '–',ci if fs else '–'])
assert sum(r[5] for r in rows if r[5]!='–')==228 and sum(r[6] for r in rows if r[6]!='–')==222
G['T_IN']=tab(['No.','File','Lines','Treatment','Unit','Functions','In a record'],rows)
k=28
for d in ('D2','D3','D6','D1'):
    r=[]
    for p in paths:
        if g[p]==d: k+=1; r.append([k,'`%s`'%p,f(nl(p))])
    G['T_'+d]=tab(['No.','File','Lines'],r)
assert k==230
fl=[p for p in full if p not in part]
G['T_TOT']=tab(['Treatment','Files','Lines','Points of the STUDY','UNKNOWN items','Earlier items'],[
['Examined in full',len(fl),f(sum(map(nl,fl))),sum(not p[0].endswith('*') for p in B.P),sum(not p[0].endswith('*') for p in B.U),B.k['R']],
['Examined in part',2,f(sum(map(nl,part))),B.part(B.P),B.part(B.U),B.k['M']],
['Set aside',202,f(82867-7063),144-len(B.P),13-len(B.U),B.k['E']],
['No side in A15\'s programs','–','–','–','–',B.k['N']],
['**Total**','**230**','**82,867**','**144**','**13**','**437**']])
REST={'SP-P003':'SP-S055, S082, S083 and S154: the brief, the weekly review and the journal (D3)','SP-P005':'SP-S054, S063 and S084: the brief, the coach and the weekly review (D3); SP-S045: the log review (D6)',
'SP-P011':'the journal, the brief and the coach (D3); the daily review (D2)','SP-P013':'the lists, the journal (D3), the files of the watchman and of the log review (D6)','SP-P016':'SP-S054: the brief (D3)',
'SP-P018':'the set-aside programs among the readers (D2, D3)','SP-P019':'SP-S200: the log review (D6)','SP-P020':'the logic of the choice, and the meaning of the values, which stays with A11 (A2)',
'SP-U001':'the five other programs that ask the AI (D3, D6)','SP-U002':'the declared jobs of the set-aside programs (D2, D3, D6)','SP-U003':'who started the watchman (D6)',
'DB-P018':'the page that shows the values (D1)','CT-P014':'the dashboard\'s own rule for the disk (D1)','FI-P001':'the 22 screens and the control actions (D1)','FI-U001':'pages, workbooks and answers of the AI (D1, D2, D6)',
'PI-P001':'the 27 rows whose side in A15 lies in set-aside files (section 4)','PI-P002':'the same search for set-aside files','PI-P005':'questions about pages and workbooks (D1, D2)','PI-P006':'the items of set-aside files'}
st=[p[0].rstrip('*') for p in B.pts if p[0].endswith('*')]; assert set(st)==set(REST),set(st)^set(REST)
ordk={x:i for i,x in enumerate(['CL','SP','CT','DB','FI','PI'])}
G['T_PTS']=tab(['Point or item','Unit','Where it is answered in the AUDIT','Set aside (ground)'],[[p[0].replace('*','\\*'),p[1][1:],p[2],REST.get(p[0].rstrip('*'),'–')] for p in sorted(B.pts,key=lambda p:(ordk[p[0][:2]],'P' not in p[0],p[0]))])
have={p[0].rstrip('*') for p in B.pts}
S='\n'.join(rd(x) for x in glob.glob('/home/user/algocore_system/doc/02*/T*/A15*/evidence/*.md'))
allp=sorted(set(re.findall(r'^(?:- |\| )?\**((?:DB|DP|RP|SP|PI|CL|FI|CT)-P\d{3})\b',S,re.M))); allu=sorted(set(re.findall(r'^(?:- |\| )?\**((?:DB|DP|RP|SP|PI|CL|FI|CT)-U\d{3})\b',S,re.M)))
assert (len(allp),len(allu))==(144,13),(len(allp),len(allu)); out=[x for x in allp+allu if x not in have]; assert len(out)==102
grp=[('DB','P','the dashboard\'s programs','D1'),('DP','P','the dashboard\'s pages, documents and tests','D1'),('RP','P','the reports','D2'),('SP','P','the watchman and the runner of the AI','D6'),('PI','P','the dashboard\'s part of A02 K-05','D1'),('DB','U','the dashboard as installed','D1'),('DP','U','the pages in a browser','D1'),('RP','U','the workbooks that existed','D2')]
r=[];n=0
for a,q,s,d in grp:
    x=[i for i in out if i[:2]==a and i[3]==q]; n+=len(x); r.append([B.rng(x,3),len(x),s,d+(' (DP-P027: D3)' if (a,q)==('DP','P') else '')])
assert n==102; G['T_POUT']=tab(['Points and items','Number','Subject','Ground'],r)
# inherited rows
def exp(s):
    o=[]
    for m in re.finditer(r'\b(A(?:0[1-9]|1[0-46-9]|20)) ((?:[A-Z]{1,3}-?\d+[a-z]?)(?:(?:, | and )(?!A\d\d)(?:[A-Z]{1,3}-?\d+[a-z]?)\b(?!-\d))*)',s):
        for i in re.split(r', | and ',m.group(2)): o.append(m.group(1)+' '+i)
    return o
wh=collections.defaultdict(list)
for x in B.order:
    for i in set(exp(' '.join(v for v in B.rec[x]['f'].values()))): wh[i].append(x)
for m,v in B.mat.items():
    for i in set(exp(' '.join(v['c']))): wh[i].append(m)
sec=collections.defaultdict(list)
for n in B.inh:
    for a in B.inh[n]:
        for i in exp(a[0]): sec[i].append(n)
for i in B.order+list(B.mat):
    t=' '.join(B.rec[i]['f'].values()) if i in B.rec else ' '.join(B.mat[i]['c'])
    for x in re.findall(r'\bA\d\d-(?:Q-)?\d\d\b',t): wh[x].append(i)
P={'2.1':'PI-1 2.1','2.2':'PI-2 2.2','2.3':'PI-2 2.3','3.':'PI-2 3','4.':'PI-3 4','5.1':'PI-3 5.1'}
def ground(r):
    s=set()
    if (r['sec'],r['num'])==('2.2','189'): return 'D1'
    for p,q,i in r['st']:
        if p in('DB','DP'): s.add('D1')
        elif p=='RP': s.add('D2')
        elif p=='SP' and q=='S' and i in m2.OUT_SP: s.add('D3' if (50<=i<=63 or 80<=i<=84 or 140<=i<=155) else 'D6')
        elif p=='CL' and q=='S' and i in m2.OUT_CL: s.add('D6')
    assert s or r['k'] in 'RN',r; return ', '.join(sorted(s))
rows=[];na=0
for r in B.R:
    i=r['item']; w=[]
    if r['k'] in 'RM':
        if i in sec: w.append('section '+', '.join('%d.3'%(n+3) for n in sorted(set(sec[i]))))
        w+=sorted(set(wh.get(i,[])),key=lambda x:(list('LETCHMXS').index(x[0]) if x[0] in 'LETCHMXS' else 9,x))
    t={'R':'examined','M':'in part','E':'set aside','N':'no side'}[r['k']]
    if r['d']=='A' and r['k'] in 'RM': t+=', new look'; na+=1; assert w,i
    rows.append(['%s, %s'%(P[r['sec']],r['num']) if r['num']!=i else P[r['sec']],i,t,r['u'] if r['k'] in 'RM' else '–',ground(r) or '–',', '.join(w) or '–'])
assert na==52
G['T_INH']=tab(['Place','Item','Treatment','Unit','Ground of what is set aside','Where in the AUDIT'],rows)
t=re.sub(r'@@([A-Z0-9_]+)@@',lambda m:G[m.group(1)],rd('tpl/ledger.md')); assert '@@' not in t
open('out/evidence/A15_AUDIT_COVERAGE_LEDGER_2026-12-27.md','w',encoding='utf-8').write(t.rstrip()+'\n')
print('LEDGER ok',len(t),'rows with a place',sum(r[5]!='–' for r in rows))
