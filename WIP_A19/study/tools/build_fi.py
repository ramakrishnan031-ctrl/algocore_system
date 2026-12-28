#!/usr/bin/env python3
"""build_fi.py: writes the inventory ledger and the list of test names from inventory.json, manifest_tests.json and the reading notes."""
import json,re,glob,collections
INV=json.load(open('/home/user/a19out/inventory.json')); MAN=json.load(open('/home/user/a19out/manifest_tests.json')); BY=json.load(open('/home/user/a19out/by_production_file.json'))
G={1:'Runner, requirements, shared set-up',2:'A19 scripts',3:'Crash-test tools',4:'Crash-test scenarios',5:'Integration tests',6:'Unit tests',7:'`tests/core/`',8:'Data files'}
sel={}
for p in glob.glob('notes/N4_area*'):
    for l in open(p):
        if l.startswith('T|'): _,f,n,_=l.split('|',3); sel[f]=sel.get(f,0)+int(re.match(r'\d+',n).group())
PL="test_closure_source_contract test_phase17_batch2 test_cron_registry test_fix135_fno_ban test_fix181 test_phase19_batch3 test_strategy_registry_officer test_fix135_auto_token test_phase18_batch1 test_entry_throttle test_preflight_scanner test_quality_scorer test_sr_detector_fetch test_s1_market_day_guard test_sr_level_export test_sr_anchors test_position_sizer test_alert_direction_eod_29jun test_ni18_constraint_reports_multiplier test_mc6_zero_multiplier_skip test_fix133_dynamic_sizing test_fix134_strategy_metrics test_sr_detector_backfill test_cost_calculator".split()
names={r['path'].split('/')[-1][:-3] for r in INV if r['path'].endswith('.py')}
assert set(PL)<=names, set(PL)-names
def nochk(t): return  not sum(t['checks'].values()) and not sum(t['helper_checks'].values())
def status(r):
    b=r['path'].split('/')[-1]; n=len(r['tests'])
    if r.get('set_aside'):
        assert b not in sel and b[:-3] not in PL,b
        return 'names only'
    if r['group'] in (1,2,3,4,5,8): return 'full'
    if r['group']==7: return 'listed'
    if b=='test_fix065_market_hours_guard.py': return 'full (added)'
    if b in sel: return 'full' if sel[b]==n else '%d of %d'%(sel[b],n)
    if b[:-3] in PL: return 'places'
    return 'listed'
S={r['path']:status(r) for r in INV}
# groups
o=['| Group | Files | Lines | Test functions | Cases, where countable, without the set-aside files |','|---|---|---|---|---|']; T=[0]*4
for g in range(1,9):
    R=[r for r in INV if r['group']==g]; v=[len(R),sum(r['lines'] for r in R),sum(len(r['tests']) for r in R),sum((t['cases'] or 1) for r in R if not r.get('set_aside') for t in r['tests'])]
    T=[a+b for a,b in zip(T,v)]; o.append('| %d %s | %s |'%(g,G[g],' | '.join(format(x,',') for x in v)))
o.append('| **All** | %s |'%' | '.join(format(x,',') for x in T)); GR='\n'.join(o); print(GR)
# read
o=['| Group | Full | In part | Places | Listed | Names only |','|---|---|---|---|---|---|']; tot=collections.Counter(); ntr=0
for g in range(1,9):
    c=collections.Counter()
    for r in INV:
        if r['group']!=g: continue
        s=S[r['path']]; k='full' if s.startswith('full') else 'part' if ' of ' in s else s; c[k]+=1
    tot.update(c); o.append('| %d %s | %d | %d | %d | %d | %d |'%(g,G[g],c['full'],c['part'],c['places'],c['listed'],c['names only']))
o.append('| **All** | %d | %d | %d | %d | %d |'%tuple(tot[k] for k in('full','part','places','listed','names only'))); RD='\n'.join(o); print(RD)
U=collections.Counter(); F=collections.Counter()
for r in INV:
    if r['group'] in (3,5,6,7):
        for k,v in r.get('uses',{}).items(): U[k]+=v; F[k]+=1
lab=[('real_store','the real data store'),('sqlite_connect','a database opened directly'),('patch','`patch`'),('mock_objects','`Mock` or `MagicMock` objects'),('mock_with_spec','of these with a `spec`, so that only real names are accepted'),('mp_setattr','`monkeypatch.setattr`'),('fake_classes','hand-made stand-in classes'),('simplenamespace','`SimpleNamespace` objects'),('source_text','checks on the text of a source file'),('subprocess','another process started'),('threads','threads'),('sleep','a real wait (`sleep`)'),('reads_clock','the real clock read')]
US='; '.join('%s %s in %d'%(l,format(U[k],','),F[k]) for k,l in lab)+'. The figures count uses, not tests, where a file uses a means several times.'
un=[p for p,v in BY.items() if not v]; real=[p for p in un if not p.endswith('__init__.py')]
h=open('asm/fi_head.md').read()
for k,v in {'GROUPS':GR,'READ':RD,'USES':US,'UNN':str(len(un)),'UNL':', '.join('`%s`'%p for p in real)}.items(): h=h.replace('@@%s@@'%k,v)
L=[]
for g in range(1,9):
    R=[r for r in INV if r['group']==g]; L+=['### Group %d: %s (%d files)'%(g,G[g],len(R)),'']
    pre={3:'tests/crash_test/',4:'tests/crash_test/scenarios/',5:'tests/integration/',6:'tests/unit/'}.get(g,'')
    if pre: L+=['Folder: `%s`'%pre,'']
    if g in(5,6,7) or g==3: L+=['| File | Lines | Tests | Cases | Checks 0 | Read |','|---|---|---|---|---|---|']
    else: L+=['| File | Lines | Read |','|---|---|---|']
    for r in R:
        n=r['path'][len(pre):]; ts=r['tests']
        if g in(1,2,4,8): L.append('| `%s` | %d | %s |'%(n,r['lines'],S[r['path']]))
        elif r.get('set_aside'): L.append('| `%s` | %d | %d | – | – | names only |'%(n,r['lines'],len(ts)))
        else:
            ca=sum((t['cases'] or 1) for t in ts); q='+' if any(t['cases_unknown'] for t in ts) else ''
            L.append('| `%s` | %d | %d | %d%s | %d | %s |'%(n,r['lines'],len(ts),ca,q,sum(map(nochk,ts)),S[r['path']]))
    L.append('')
L+=['"+" after the cases: at least one parameter list is calculated and not counted.','','## 5. Tests of parts that Rama set aside','','Listed by file and test name in `A19_TEST_FUNCTIONS_BY_FILE_2026-12-27.md`; nothing else is taken from them (FI-S005). A18 is skipped (D-79); the parts of D-77 are the old dashboard, the old reports and the old AI programs.','','| Unit test file | Set aside with | Lines | Tests |','|---|---|---|---|']
SA=[r for r in INV if r.get('set_aside')]; assert len(SA)==34
for k in('A18','D-77'):
    for r in SA:
        if r['set_aside']==k: L.append('| `%s` | %s | %d | %d |'%(r['path'].split('/')[-1],k,r['lines'],len(r['tests'])))
L.append('| **All 34** | | %s | %d |'%(format(sum(r['lines'] for r in SA),','),sum(len(r['tests']) for r in SA)))
L+=['','Two test files that name a file of `reports/` are not in this list, because they test other parts and D-80 has them read: `tests/integration/test_full_signal_flow.py` (an integration test, read in full; IT-S015) and `test_reconciler_product_filter.py` (the reconciler; a file of the manifest, area 2). In the second, one test (219) compares a constant of `reports/daily_trade_review.py`; nothing here rests on it. The program opens no file of `reports/`.','','Two files of the list, `test_fix133_trade_journal.py` and `test_gemini_premarket_brief.py`, had been read by mistake and were withdrawn (FI-S022). Some files of the list may also test parts that belong to other topics; they are kept to names all the same, and what they test there is UNKNOWN / NOT ESTABLISHED. Nothing is concluded on the parts set aside.','']
open('out/fi.md','w').write(h+'\n'.join(L))
# names
W=['# A19 STUDY evidence: the test functions by file','','**Status:** @@STATUS@@','**Date:** 2026-12-27','**Purpose:** Every test function that pytest finds by name in the files of A19, with its line, and the production files that the test file names. Of the 34 set-aside files (A18, D-77) the names of the tests only.','**Source:** the committed files at `970aabf3`, listed by the inventory program (`A19_INVENTORY_PROGRAM_2026-12-27.txt`). A name is no proof of what a test checks: whatever is taken from this list alone is "inferred from the name".','**Related documents:** `A19_SOURCE_INVENTORY_AND_COVERAGE_LEDGER_2026-12-27.md`.','','`test_` at the start of each name is left out. The number is the line. "x3" = three cases by a literal parameter list. "Names" = production files that the test file imports, patches or names by path; "set aside" = nothing but the test names was taken (FI-S005). A class name of 32 or more letters and digits is written with a hyphen after its first number, because the project\'s validator takes such a word for a key.','']
nt=0
for r in INV:
    if not r['tests']: continue
    nm=sorted(set(r.get('modules',[])+r.get('named_files',[]))); 
    W.append('## `%s`'%r['path']); W.append(''); W.append('Set aside (%s): test names only.'%r['set_aside'] if r.get('set_aside') else 'Names: %s'%(', '.join(nm) if nm else 'none')); W.append('')
    cur=None; cl=[]
    for t in r['tests']:
        nt+=1; c,_,f=t['name'].rpartition('.'); f=f[5:] if f.startswith('test_') else f
        cl.append(((c+'.') if c and c!=cur else '')+f+' %d'%t['line']+(' x%d'%t['cases'] if (t.get('cases') or 1)>1 else '')); cur=c
    W.append('; '.join(cl)+'.'); W.append('')
open('out/names.md','w').write('\n'.join(W)); print(nt,len(un),real)
