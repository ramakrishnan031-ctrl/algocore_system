"""build_sheet.py HH:MM : the A19 combined issue sheet and its trace table. Results, titles and owners are read from the committed AUDIT."""
import re,sys,textwrap,hashlib,os,json
hm=sys.argv[1]; O='out/'; os.makedirs(O,exist_ok=True); DAY='28-Dec-2026'; F='2026-12-28'
AP='/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A19_TESTING_TEST_INFRASTRUCTURE_AND_VALIDATION/A19_AUDIT_2026-12-28.md'
A=open(AP,encoding='utf-8').read(); assert hashlib.sha256(A.encode()).hexdigest().startswith('07139a4a')
reg={}
for l in A.split('\n'):
    m=re.match(r'\| A19 ([A-Z]{2}-\d\d) \|',l)
    if m: c=[x.strip() for x in l.strip('|').split(' | ')]; assert len(c)==7,l; reg[m[1]]=dict(title=c[2],res=c[3],owner=c[5])
assert len(reg)==57
chg=json.load(open('chatgpt.json')) if os.path.exists('chatgpt.json') else {}
W=lambda s,a='',b=None,w=112: '\n'.join(textwrap.wrap(s,w,initial_indent=a,subsequent_indent=a if b is None else b,break_long_words=False,break_on_hyphens=False))
gpt=lambda k,ind: W(chg[k],ind) if k in chg else ind+'(is added after its review)'
groups=[];cur=None
for l in open('findings.txt',encoding='utf-8').read().split('\n'):
    if not l.strip(): continue
    if l.startswith('@G'): a=[x.strip() for x in l[1:].split(' | ')]; cur=dict(id=a[0],title=a[1],n=int(a[2]),f=[]); groups.append(cur)
    elif l.startswith('@@C '): cur['rec']=l[4:]
    elif l.startswith(' > '): cur['f'][-1]['eff']=l[3:]
    elif l.startswith(' = '): cur['f'][-1]['parts'].append([x.strip() for x in l[3:].split(' | ')])
    elif l.startswith(' IC-'): cur['f'][-1]['ic']=[x.strip() for x in l.split(' | ')]
    else: i,x=l.split(' | ',1); assert i in reg and reg[i]['res'].startswith('ISSUE'),i; cur['f'].append(dict(id=i,txt=x,parts=[]))
ids=[f['id'] for g in groups for f in g['f']]; iss=[k for k in reg if reg[k]['res'].startswith('ISSUE')]; unk=[k for k in reg if k not in iss]
assert sorted(ids)==sorted(iss) and len(ids)==52 and len(unk)==5 and all(len(g['f'])==g['n'] and 'rec' in g for g in groups),[ (g['id'],len(g['f'])) for g in groups]
gof={f['id']:g['id'] for g in groups for f in g['f']}
LAB=[[x.strip() for x in l.split('|')] for l in open('labels.txt',encoding='utf-8') if l.strip()]
assert {l[0] for l in LAB}=={k for k in iss if 'KNOWN DEFECT' in reg[k]['res']} and len(LAB)==19
LAB.sort(key=lambda l: ids.index(l[0]))
KD={l[0]:f'L-{n}' for n,l in enumerate(LAB,1)}
R='='*112; r='-'*112
gl='\n'.join(f"  {g['id']}  {g['title']}: {g['n']} findings" for g in groups)
fs=[]
for g in groups:
    b=[r,f"{g['id']} - {g['title']}",f"      {g['n']} findings",r]
    for f in g['f']:
        b.append(W(f['txt'],'  '+f['id']+'  ',' '*9))
        for k,x in f['parts']: b.append(W(x,' '*11+(f'{k}  ' if len(k)==1 else k+'  '),' '*14))
        b.append(W('Effect: '+f['eff'],' '*9))
        if 'ic' in f: b.append(W(f"Left open ({f['ic'][0]}): {f['ic'][1]}",' '*9))
        b.append(W(f"AUDIT result: {reg[f['id']]['res']}{' ['+KD[f['id']]+']' if f['id'] in KD else ''}.",' '*9))
        if f['parts']: b.append(' '*9+'If you want some parts treated differently (letter and treatment): ____________________')
        b.append('')
    b+=["  Claude's recommendation (for the new system only)",W(g['rec'],'    '),"  ChatGPT's recommendation (for the new system only)",gpt(g['id'],'    '),
        '    CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only.',f"  Your treatment for {g['id']} (T1 / T2 / T3): ______    Treated differently (ID and treatment): ____________",'']
    fs.append('\n'.join(b))
ls=[]
for i,x,what,pro,con in LAB:
    ls+=[f"{KD[i]:<5} {i} ({gof[i]}){': '+x if x else ''}",W(what,'      '),W('For the label: '+pro,'      ',' '*8),W('Against it: '+con,'      ',' '*8),'      Your answer (ACCEPT / REJECT / OPEN): ______','']
UT={'RU-20':'when and with what result the tests were run, and why the two tests of the lock against a second start failed','UN-20':'what the unit tests that were not read would show',
'XS-20':'which crash-test scenarios were run, with what result, and whether something was left unrestored on the machine','TS-20':'whether the four scripts were run, and what they showed','CV-20':'how much of the program the tests run'}
assert sorted(UT)==sorted(unk)
ul='\n'.join(W(UT[k]+'.','  '+k+'  ',' '*9) for k in UT)
IC=[(f['ic'][0],f['id']) for g in groups for f in g['f'] if 'ic' in f]; IC.sort(); assert IC==[('IC-01','RU-01'),('IC-02','RU-03'),('IC-03','EE-02'),('IC-04','EE-03'),('IC-05','XS-08'),('IC-06','XS-09')]
for a,b in IC: assert re.search(rf'^\| {a} \|.*\| {b} \|$',A,re.M),a
minor=sum('minor' in reg[k]['res'] for k in iss); lat=sum('latent' in reg[k]['res'] for k in iss); assert (minor,lat)==(3,1)
form=''
row=[f"{KD[l[0]]} ({l[0]}) ____" for l in LAB]
for n in range(0,19,5): form+='  '+'   '.join(f'{x:<18}' for x in row[n:n+5]).rstrip()+'\n'
S=f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A19 (TESTING, TEST INFRASTRUCTURE AND VALIDATION): THE COMBINED ISSUE SHEET, FOR RAMA
Date: {DAY}, {hm} IST
Prepared by: Claude (D-80; Document 04, step 8). {chg.get('head',"DRAFT FOR CHATGPT'S REVIEW.%sRama: please do not answer yet; you get the final sheet after that review." % chr(10))}
Source: A19_AUDIT_2026-12-28.md, Revision 1, as committed in algocore_system main d43b78f2 (SHA-256 07139a4a...). It
describes the old system at 970aabf3. Working material, not committed (D-17).

What the sheet holds: 52 findings in 9 groups, 19 labels to accept or reject, 2 points about our own records, and
5 items that cannot be established. It is complete; nothing follows later.

{R}
1. HOW TO ANSWER (this is all you need to do)
{R}

A. Section 2: nine groups of findings. For each group give one treatment:
     T1 - Agree to carry the finding forward as an input for Phase 2 examination and resolution.
     T2 - Agree, but do not carry them forward.
     T3 - Leave the treatment OPEN.
   T1 is agreement to the treatment only. It does not finally accept the underlying finding or its interpretation,
   approve the recommendation, or make it a requirement. Any carried-forward item remains subject to Phase 2
   investigation and the normal design and approval gates.
   One answer for all is fine ("the same for all groups"). To treat one finding differently, write its ID and
   the treatment you want for it. XT-05 and XT-17 have lettered parts, and you can treat each part by itself.
B. Section 3: nineteen labels. For each say ACCEPT, REJECT or OPEN. One answer for all is fine here too.
C. Section 4: two points about our own records. Pick a choice, or say OPEN.
D. Section 5: nothing to answer.
Use the short form in section 7. Nothing is preselected, and OPEN is always a full answer.

Nothing here repairs the old system, and nothing becomes a requirement of the new one by your answers. A treatment
changes no AUDIT result, owner or count, and no earlier topic's record.

What A19 is about: the tests of the old system, the crash-test tools and four test scripts. A finding here says that a
test, a tool or a script does not do or show what it should. It does not by itself say that the trading program is
wrong.

Not in this sheet: the 34 test files of the parts that you set aside (D-77 and A18, D-79) and the tests of the old GUI
were not examined. By D-80 most unit test files were only listed and not read. That is no statement that they are free
of defects.

The nine groups
{gl}

Words used
  - unit test: a small program that tries one part. Integration test: it tries several parts together.
  - test run: all tests started together. Green: passed. Red: failed.
  - stand-in: a dummy that takes the place of a real part, for example of the broker.
  - guard: a rule in the test set-up that stops a test from touching live data or the network.
  - crash test: a planned failure on a machine (a killed program, a full disk, no network), written as a scenario.
  - runner: the program that carries out the scenarios. Checker: a program that looks at the database afterwards.
  - invariant: a rule that must always hold, for example that the money adds up.
  - scratch file: a copy that a test may damage. Residue: something that a test leaves behind.
  - framework, catalogue: the old plans of the crash tests.
  - replay: old signals are worked through again, on paper, to see what today's settings would do.
  - kill, kill switch: the brake that stops new entries. Hard kill: it also closes the positions.
  - minor: the case changes no result that a person would act on. Latent: it needs an input, a setting or an event
    that no source shows. The AUDIT's section 1.5 has the exact rule.

Each finding is a short text in plain words, then its effect, then its result as the AUDIT records it. The full
record with code lines and sources is in the AUDIT under the same ID; where the two differ, the AUDIT counts.
Whether any test was run, and with what result, is UNKNOWN / NOT ESTABLISHED: no result file is in the project.

{R}
2. THE 52 FINDINGS IN NINE GROUPS
{R}

"""+'\n'.join(fs)+f"""
{R}
3. NINETEEN LABELS "KNOWN DEFECT": ACCEPT OR REJECT
{R}

A finding gets this label when four things hold together: the test or tool has a step for the matter; the step fails
every time the case occurs; the case can arise under the documented set-up; and every old text that was found wants
something else. The AUDIT gave it provisionally to nineteen findings, to six of them for a named part only. Your answer
decides the label only. The finding stays an ISSUE in any case, and its treatment is your answer in section 2.
  ACCEPT: the label is final.   REJECT: the label is removed.   OPEN: the label stays provisional.
"Against it" gives a point that qualifies the label. It is no proof that the label is wrong, and no advice.
One answer for all nineteen is fine. L-5 and L-6 name two parts each; you may answer each part by itself.

"""+'\n'.join(ls)+f"""
{R}
4. TWO POINTS ABOUT OUR OWN RECORDS
{R}

R-1   In six places the old texts contradict each other, and the AUDIT takes no side:
        """+'; '.join(f"{a} at {b}" for a,b in IC[:5])+f""";
        {IC[5][0]} at {IC[5][1]}.
      Each stands under its finding in section 2. For A14 and A20 you decided that such conflicts get no entries of
      their own in the Open Issues Register; for A15 you left the same question OPEN. What shall hold for A19?
      Your choice: no entries of their own  /  one entry for each  /  OPEN
      OPEN means no decision is made now about separate register entries. All six conflicts remain visible in the
      AUDIT under their linked findings; no conflict is treated as resolved.
      Answer: ______________________________________________
      ChatGPT's advice:
{gpt('R-1','        ')}

R-2   By D-80 a unit test that was not selected is only listed; it is read only for a documented contradiction, a
      critical path or a material risk. In the file test_instrument_cache.py Claude read one test, because Claude's own
      program had marked it as a test that might swallow its errors. That is a possible material risk, and the weakest
      of the three reasons. Nothing was found, and no finding, count or label rests on it.
      Was this reason enough?
      Your choice: enough  /  not enough  /  OPEN
      "Not enough" means that the RECONCILED TOPIC RECORD names the reading as a departure from D-80; nothing else
      changes. OPEN means that it stays marked as OPEN FOR RAMA.
      Answer: ______________________________________________
      ChatGPT's advice:
{gpt('R-2','        ')}

{R}
5. NOTHING TO ANSWER HERE
{R}

Five items cannot be established and stay UNKNOWN / NOT ESTABLISHED. No recollection is asked for.
{ul}

"""+W("Four entries of the Open Issues Register from earlier topics name A19 as an owner. They keep their status and are not asked again: A03-11 (programs that call themselves read-only), A03-46 (how long certain data files are kept), A04-06 (the proof with real money) and A04-28 (one request limit for all programs).")+'\n'+W("That the crash-test tools can no longer clean the live system was marked for your decision in July 2026. No answer was found. It concerns only the old system, so nothing is asked.")+'\n'+W("All findings of the closed topics keep their records, owners and statuses. No question about the old intent is needed for A19.")+f"""

{R}
6. WHAT HAPPENS WITH YOUR ANSWERS
{R}

  - Claude reads them back to you once, exactly as given. Nothing is recorded before you confirm.
  - Then Claude prepares the register change: one line for each of the 57 records in the Audit Findings Register, and
    entries in the Open Issues Register for each label, finding or group that you leave open, and for R-1 and R-2 if
    you leave them open. The six conflicts get entries only if you choose so in R-1. ChatGPT reviews the exact diff,
    and you approve the commit separately.

{R}
7. SHORT ANSWER FORM (copy, fill in, send)
{R}

Treatments: T1 / T2 / T3 for all 9 groups: ____     Different for: ________________________________
Labels: ACCEPT / REJECT / OPEN for all 19: ______     or one by one:
{form}R-1 (conflicts) __________     R-2 (one file read) __________

END OF THE SHEET
"""
n='A19_COMBINED_ISSUE_SHEET_'+chg.get('tag','')+F+'.txt'; open(O+n,'w',encoding='utf-8').write(S)
T=[f"""A19 COMBINED ISSUE SHEET - TRACE TABLE FOR CHATGPT'S REVIEW (not for Rama)
Date: {DAY}, {hm} IST
For each of the 57 records the AUDIT's own title, result and owner (section 16, as committed in d43b78f2), taken over by
program. The sheet's text stands in its section 2 under the same ID; the five UNKNOWN items stand in its section 5.
"""]
for k in reg: T.append(f"{k} | {gof.get(k,'section 5')} | {reg[k]['res']}\n"+W('AUDIT: '+reg[k]['title'],'  ','    ')+'\n'+W('OWNER: '+reg[k]['owner'],'  ','    ')+'\n')
T.append("THE AUDIT'S TEXT ON THE LABELS, THE CONFLICTS AND THE ONE FILE, word for word\n")
for i in KD:
    b=A[A.index(f'#### {i} '):]; x=re.search(r'- \*\*Result and classification:\*\* .*',b)[0]; T.append(W(f'{KD[i]} {i}, '+x[2:])+'\n')
T.append(W('Section 18.2, point 1: '+re.search(r'^1\. Are the 19 provisional labels right\?.*',A,re.M)[0][3:])+'\n')
sec=lambda a,b: A[A.index(a):A.index(b)].rstrip()
for a,b in (('### 15.3','### 15.4'),('### 15.5','## 16.')): T.append('\n'.join(W(x) for x in sec(a,b).split('\n') if x.strip() and not x.startswith('|---'))+'\n')
T.append('END\n'); tr='\n'.join(T); open(O+f'A19_COMBINED_ISSUE_SHEET_TRACE_TABLE_FOR_CHATGPT_{F}.txt','w',encoding='utf-8').write(tr)
for x in (S,tr): assert max(map(len,x.split('\n')))<=120,[l for l in x.split("\n") if len(l)>120][:3]
print(n,len(S),S.count('\n'),'| trace',len(tr),tr.count('\n'))
