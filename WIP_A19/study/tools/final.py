"""final.py: fills status and check texts, writes the files under their final names (root/ and ev/), checks IDs, table widths and leftovers."""
import re,sys,shutil,collections,os
D='2026-12-27'
ST='DRAFT — the STUDY of topic A19 (Document 04, section 4, step 4). Checked by Claude against its sources in a separate pass, with the limits of section 1.5; no independent helper checked it (D-80, D4). ChatGPT\'s review is recorded in the Topic Completion Register, entry A19.'
EV='DRAFT — evidence for the A19 STUDY. Checked by Claude against its sources in a separate pass (the STUDY, section 1.5, with its limits); no independent helper checked it (D-80, D4). ChatGPT\'s review is recorded in the Topic Completion Register, entry A19.'
RH='**Revision history:** First version, 2026-12-27: written by Claude from static reading of the fixed baseline after the A19 opening commit was verified (D-80).'
R1=' Revision 1, 2026-12-28: '
RV={'fi':'corrected after ChatGPT\'s review: set-aside tests by name only, the filter of D-07 first, the figures made again (FI-S005 to S007).','names':'made again after ChatGPT\'s review: set-aside tests by name only.','ut':'after ChatGPT\'s review, UT-S002, S016 and S020 brought into line with the new inventory; the comparison unchanged.','rn':'after ChatGPT\'s review, one figure in RN-S012; nothing else.','cr':'no change of content.','pi':'after ChatGPT\'s review, in the rows of A16 CW-13 and A17 SG-P11 the words on the set-aside tests; nothing else. Revision 2, 2026-12-28: after ChatGPT\'s review of Revision 1, PI-S005 corrected: which tests of A14 and A20 were read.'}
M={'out/study.md':'pub/A19_STUDY','asm/rn.md':'pub/evidence/A19_RUNNER_SETUP_SCRIPTS_AND_INTEGRATION_TESTS','asm/cr.md':'pub/evidence/A19_CRASH_TEST_TOOLS_AND_SCENARIOS','out/ut.md':'pub/evidence/A19_UNIT_TESTS_READ_AND_COMPARISON_WITH_FINDINGS','out/fi.md':'pub/evidence/A19_SOURCE_INVENTORY_AND_COVERAGE_LEDGER','out/names.md':'pub/evidence/A19_TEST_FUNCTIONS_BY_FILE','out/pi.md':'pub/evidence/A19_INHERITED_ITEMS'}
os.makedirs('pub/evidence',exist_ok=True); T={}
for a,b in M.items():
    t=open(a,encoding='utf-8').read(); s=a=='out/study.md'
    assert t.count('@@STATUS@@')==1,a
    t=t.replace('@@STATUS@@',ST if s else EV).replace('@@CHECK@@',open('asm/check.txt').read().strip())
    if not s: t=t.replace('**Date:** '+D+'\n','**Date:** '+D+'\n'+RH+R1+RV[a.split('/')[1][:-3]]+'\n',1)
    assert '**Revision history:**' in t and '@@' not in t,(a,re.findall('@@.{0,20}',t))
    t='\n'.join(x.rstrip() for x in t.rstrip('\n').split('\n'))+'\n'
    p=f'{b}_{D}.md'; open(p,'w',encoding='utf-8',newline='\n').write(t); T[p]=t
shutil.copy('tools/inventory.py',f'pub/evidence/A19_INVENTORY_PROGRAM_{D}.txt')
LONG=re.compile(r'(?<![A-Za-z0-9])(?=[A-Za-z0-9]*\d)(?=[A-Za-z0-9]*[A-Z])(?=[A-Za-z0-9]*[a-z])[A-Za-z0-9]{32,}(?![A-Za-z0-9])')
CTN=re.compile(r'(?<![A-Za-z0-9_])CT(\d{3})(?![A-Za-z0-9_])')   # S2: capitals with digits look like an account identifier
hy=lambda t:LONG.sub(lambda m:re.sub(r'(\d[a-z]?)(?=[A-Z])',r'\1-',m[0],count=1),CTN.sub(r'CT-\1',t))   # the validator (S5) takes a word of 32 or more letters and digits for a key
import hashlib
mo=open(f'ev/A19_MANIFEST_TWELVE_AREAS_{D}.md',encoding='utf-8',newline='').read(); mn=hy(mo); ws=sorted(set(LONG.findall(mo)))
NW=['TestBl12-OrderStatusEventPipeline','TestBl7c-OrderPlacerTrackingWiring','TestFix016-Fix017OrderStatusChanged']; back=mn
for x in NW: back=back.replace(x,x.replace('-',''))
assert ws==[x.replace('-','') for x in NW] and back==mo and hashlib.sha256(mo.encode()).hexdigest().startswith('c15794f3'); print('manifest places',len(LONG.findall(mo)),hashlib.sha256(mn.encode()).hexdigest()[:16])
open(f'pub/evidence/A19_MANIFEST_TWELVE_AREAS_{D}.md','w',encoding='utf-8',newline='').write(mn)
for p in list(T):
    n=hy(T[p]); print(p[-60:],sorted(set(LONG.findall(T[p])))) if n!=T[p] else None; T[p]=n; open(p,'w',encoding='utf-8',newline='\n').write(n)
def_=collections.Counter()
for t in T.values():
    for m in re.finditer(r'^(?:- |\| )(?:\*\*)?((?:RN|SC|IT|CR|UT|TF|FI|PI)-[SUFTC]?\d+)\b',t,re.M): def_[m[1]]+=1
P=T[f'pub/A19_STUDY_{D}.md']; 
for m in re.finditer(r'A19-(P\d{3})',P): def_['A19-'+m[1]]+=1
dup=[k for k,v in def_.items() if v>1]; miss=[]; n=0
for p,t in T.items():
    if 'TEST_FUNCTIONS' in p: continue
    for m in re.finditer(r'\b(RN|SC|IT|CR|UT|TF|FI|PI)-([SUFTC]?)(\d{2,3})\b((?:(?:, | and | to |/)(?:[SUFTC]\d{2,3}|TF-\d+)\b(?!:))*)',t):
        pre=m[1]+'-'; L=m[2]; ids=[(L,int(m[3]))]; last=ids[0]
        for sep,x in re.findall(r'(, | and | to |/)((?:[SUFTC]|TF-)\d{2,3})',m[4]):
            l=re.match(r'\D+',x)[0].replace('TF-',''); k=int(re.search(r'\d+',x)[0])
            ids+= [(l,i) for i in range(last[1]+1,k+1)] if sep==' to ' and l==last[0] else [(l,k)]; 
            rng=sep==' to '; last=(l,k)
            if rng: ids=[(a,b) for a,b in ids if any(f'{pre}{a}{b:0{w}d}' in def_ for w in(2,3)) or (a,b)==(l,k)]
        for l,k in ids:
            n+=1
            if not any(f'{pre}{l}{k:0{w}d}' in def_ for w in(2,3)): miss.append((p[:20],pre+l+str(k),m[0][:60]))
    w=None
    for i,l in enumerate(t.split('\n'),1):
        if l.startswith('|'):
            c=len(re.sub(r'\\\|','',re.sub(r'`[^`]*`',lambda q:q[0].replace('|',''),l)).split('|'))
            if w and c!=w: print('WIDTH',p,i,c,w,l[:80])
            w=w or c
        else: w=None
print('defined',len(def_),'dup',dup,'cited',n,'missing',sorted(set(miss)))
print(collections.Counter(re.sub(r'\d+$','',k) for k in def_))
