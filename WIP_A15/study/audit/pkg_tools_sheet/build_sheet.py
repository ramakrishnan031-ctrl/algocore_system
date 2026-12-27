"""build_sheet.py HH:MM : the A15 combined issue sheet and its trace table. Results, titles and owners are read from the committed AUDIT."""
import re,sys,textwrap,hashlib,os,json
hm=sys.argv[1]; O='out/'; os.makedirs(O,exist_ok=True)
AP='/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A15_REPORTS_LOGS_MONITORING_AND_EVIDENCE/A15_AUDIT_2026-12-27.md'
A=open(AP,encoding='utf-8').read(); sha=hashlib.sha256(A.encode()).hexdigest(); assert sha.startswith('9dbfea82')
reg={}
for l in A.split('\n'):
    m=re.match(r'\| A15 ([A-Z]{2}-\d\d) \|',l)
    if m: c=[x.strip() for x in l.strip('|').split(' | ')]; assert len(c)==7,l; reg[m[1]]=dict(title=c[2],res=c[3],owner=c[5].strip())
assert len(reg)==42
chg=json.load(open('chatgpt.json')) if os.path.exists('chatgpt.json') else {}
W=lambda s,a='',b=None,w=112: '\n'.join(textwrap.wrap(s,w,initial_indent=a,subsequent_indent=a if b is None else b,break_long_words=False,break_on_hyphens=False))
def gpt(k,ind): return W(chg[k],ind) if k in chg else ind+'(is added after its review)'
groups=[];cur=None
for l in open('findings.txt',encoding='utf-8').read().split('\n'):
    if not l.strip(): continue
    if l.startswith('@G'): a=[x.strip() for x in l[1:].split(' | ')]; cur=dict(id=a[0],title=a[1],n=int(a[2]),f=[]); groups.append(cur)
    elif l.startswith('@@C '): cur['rec']=l[4:]
    elif l.startswith(' > '): cur['f'][-1]['eff']=l[3:]
    elif l.startswith(' IC-'): cur['f'][-1]['ic']=[x.strip() for x in l.split(' | ')]
    else: i,x=l.split(' | ',1); assert i in reg and reg[i]['res'].startswith('ISSUE'),i; cur['f'].append(dict(id=i,txt=x))
ids=[f['id'] for g in groups for f in g['f']]; iss=[k for k in reg if reg[k]['res'].startswith('ISSUE')]; unk=[k for k in reg if k not in iss]
assert sorted(ids)==sorted(iss) and len(ids)==35 and len(unk)==7 and all(len(g['f'])==g['n'] for g in groups)
R='='*112; r='-'*112
KD={'MD-01':'[L-1]','XR-01':'[L-2]','SM-01':'[L-3]','TW-01':'[L-4]','TW-04':'[KD-1]'}
assert {k for k in iss if 'KNOWN DEFECT' in reg[k]['res']}==set(KD)
gl='\n'.join(f"  {g['id']}  {g['title']}: {g['n']} findings" for g in groups)
fs=[]
for g in groups:
    b=[r,f"{g['id']} - {g['title']}",f"      {g['n']} findings",r]
    for f in g['f']:
        b.append(W(f['txt'],'  '+f['id']+'  ',' '*9)); b.append(W('Effect: '+f['eff'],' '*9))
        if 'ic' in f: b.append(W(f"Left open ({f['ic'][0]}): {f['ic'][1]}",' '*9))
        b.append(W(f"AUDIT result: {reg[f['id']]['res']}{' '+KD[f['id']] if f['id'] in KD else ''}.",' '*9)); b.append('')
    b+=["  Claude's recommendation (for the new system only)",W(g['rec'],'    '),"  ChatGPT's recommendation (for the new system only)",gpt(g['id'],'    '),
        '    CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only.',f"  Your treatment for {g['id']} (T1 / T2 / T3): ______    Treated differently (ID and treatment): ____________",'']
    fs.append('\n'.join(b))
LAB=[('L-1','MD-01','the memory value only',"Every five minutes a small script stores a memory figure that is meant as a health figure of the system. It is the memory of the small script itself, or -1.",
 "The old texts name memory as a health figure of the system, and one of them names the question \"is the process leaking memory\", which the stored figures cannot answer. The stored value is no memory figure of the system and cannot show such a leak for any process.",
 "The text does not say which process it means. The AUDIT holds that the result does not depend on it."),
('L-2','XR-01','',"Example (invented): bought on Monday, sold on Thursday, lowest price on Tuesday. The run looks at Monday and Thursday only and stores the result as complete.",
 "Every source found speaks of the best and worst price \"during trade\", so of the whole trade.",
 "The fetch mechanism exists, but it does not enumerate or check the intermediate trading days. The issue may therefore be viewed as an omitted coverage step rather than a failed step."),
('L-3','SM-01','',"Example (invented): a share bought on Monday is sold on Wednesday with a loss of Rs 4,000. No evening report shows this loss: on Monday there is no result yet, on Wednesday the trade counts as one of Monday.",
 "The old text wants the result of the \"trades closed today\", worked out in the same way as the running program does it.",
 "The day of the opening could have been chosen on purpose. No source for such a choice was found."),
('L-4','TW-01','',"Example: a table is missing in the database, the look at the six stages breaks off, and the page shows all stages as OK.",
 "The old text wants that a check \"that errored\" never makes a finding look settled, and that a source without data is shown as \"unavailable\".",
 "The case needs a damaged or incomplete database. An earlier record (A03 Y-03) shows a documented way to it.")]
ls=[]
for k,i,x,ex,pro,con in LAB:
    ls+=[f"{k}   {i} ({[g['id'] for g in groups if i in [f['id'] for f in g['f']]][0]}){': '+x if x else ''}",W(ex,'      '),W('For the label: '+pro,'      ',' '*8),W('Against it: '+con,'      ',' '*8),'      Your answer (ACCEPT / REJECT / OPEN): ______','']
UT={'LG-10':'whether log lines were lost at the end of the program or by a full queue','EV-10':'whether evidence records were ever written on a machine, and who was to read them',
'TL-10':'on which days the count of the parts was written, what it said, and whether a person read it','CC-10':'whether the check of the candles ever compared a candle, and what it reported',
'HP-10':'whether a monitor outside the machine ever asked the health page','TW-10':'whether the control tower ran on the days of 2026, what it found, and whether a person used its pages',
'XU-10':'whether the declared jobs of these programs ran, with which result, and whether a person saw what they gave out'}
assert sorted(UT)==sorted(unk)
ul='\n'.join(W(UT[k]+'.','  '+k+'  ',' '*9) for k in UT)
IC=[('IC-01','SM-02'),('IC-02','TW-04'),('IC-03','TW-03'),('IC-04','HP-02'),('IC-05','CC-01'),('IC-06','SM-03')]
led=open(os.path.dirname(AP)+'/evidence/A15_AUDIT_COVERAGE_LEDGER_2026-12-27.md',encoding='utf-8').read(); oi=re.findall(r'^\| PI-2 3 \| (A\d\d-\d\d) \|',led,re.M); assert len(oi)==31
minor=sum('minor' in reg[k]['res'] for k in iss); lat=sum('latent' in reg[k]['res'] for k in iss); assert (minor,lat)==(10,11)
S=f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A15 (REPORTS, LOGS, MONITORING AND EVIDENCE): THE COMBINED ISSUE SHEET, FOR RAMA
Date: 27-Dec-2026, {hm} IST
Prepared by: Claude (D-76, M4). {chg.get('head',"REVISION 1, DRAFT FOR CHATGPT'S SECOND REVIEW.\nRama: please do not answer yet; you get the final sheet after that review.")}
Source: A15_AUDIT_2026-12-27.md, Revision 4, as committed in algocore_system main 54021b64 (SHA-256 9dbfea82...). It
describes the old system at 970aabf3. Working material, not committed (D-17).

What the sheet holds: 35 findings in 7 groups, 4 labels to accept or reject, 1 contested label, 1 point about our
records, and 7 items that cannot be established. It is complete; nothing follows later.

{R}
1. HOW TO ANSWER (this is all you need to do)
{R}

A. Section 2: seven groups of findings. For each group give one treatment:
     T1 - Agree to carry the finding forward as an input for Phase 2 examination and resolution.
     T2 - Agree, but do not carry them forward.
     T3 - Leave the treatment OPEN.
   T1 is agreement to the treatment only. It does not finally accept the underlying finding or its interpretation,
   approve the recommendation, or make it a requirement. Any carried-forward item remains subject to Phase 2
   investigation and the normal design and approval gates.
   One answer for all is fine ("T1 for all groups"). To treat one finding differently, write its ID and the
   treatment you want for it.
B. Section 3: four labels. For each say ACCEPT, REJECT or OPEN.
C. Section 4: one contested label. Say Reading 1, Reading 2 or OPEN.
D. Section 5: one point about our own records. Pick a choice, or say OPEN.
E. Section 6: nothing to answer.
Use the short form in section 8. Nothing is preselected, and OPEN is always a full answer.

Nothing here repairs the old system, and nothing becomes a requirement of the new one by your answers. A treatment
changes no AUDIT result, owner or count, and no earlier topic's record.

Not in this sheet, by your decision D-77: the old GUI, the old reports, the old AI programs and five scripts that
make lists or texts (202 files). They were not examined. That is no statement that they are free of defects.
Your words that the new system has a new GUI, gets its reports from it and has ChatGPT as its only AI stand in D-77
as inputs for Phase 2. You do not need to repeat them.

The seven groups
{gl}

Words used
  - trading program: the main program of the old system, which takes the signals and places the orders.
  - job: a program that is declared for a fixed time. A declared time is no proof that something ran.
  - evening check: the program (System Manager) that looks at the whole system at 18:45 and sends one report.
  - control tower: the program that looks at the day's stages, jobs, disk and security at 17:05 and keeps a page.
  - cron officer: the program that reports on the jobs at 18:50. Pre-flight: the check at 09:14 before trading.
  - liveness probe: the job that asks every five minutes whether the trading program runs.
  - health page: a page of the trading service that says whether its parts are alive.
  - excursion run: the job that works out the best and the worst price that each closed trade saw.
  - evidence record: a line that is kept for each accepted or refused signal, to judge the strategies later.
  - delivery trade: a position that may be held over days; the others are closed on the same day.
  - soft kill: the brake that blocks new entries. Hard kill: it also closes the positions.
  - INFO, WARNING, CRITICAL: how serious a message is. MEDIUM, HIGH, CRITICAL: the same for the control tower.
  - idempotent (in ChatGPT's texts): doing it a second time changes nothing more, so nothing is counted or sent twice.
  - minor: the case changes no order, exit, stored result or alert. Latent: it needs an input or a setting other than
    the committed one, or an event that is not known to have happened. The AUDIT's section 1.5 has the exact rule.

Each finding is a short text in plain words, then its effect, then its result as the AUDIT records it. The full
record with code lines and sources is in the AUDIT under the same ID; where the two differ, the AUDIT counts.
Whether any case happened in live use is UNKNOWN / NOT ESTABLISHED: no log, database or report of the machine is in
the project.

{R}
2. THE 35 FINDINGS IN SEVEN GROUPS
{R}

"""+'\n'.join(fs)+f"""
{R}
3. FOUR LABELS "KNOWN DEFECT": ACCEPT OR REJECT
{R}

A finding gets this label when four things hold together: the old program has a step for the matter; the step gives a
wrong result; this can happen under the documented set-up; and every old text that was found wants something else. The
AUDIT gave it provisionally to four findings. Your answer decides the label only. The finding stays an ISSUE in any
case, and its treatment is your answer in section 2.
  ACCEPT: the label is final.   REJECT: the label is removed.   OPEN: the label stays provisional.

"""+'\n'.join(ls)+f"""
{R}
4. ONE CONTESTED LABEL (KD-1, FINDING TW-04, GROUP G4)
{R}

The rule can be read in two ways here. The AUDIT takes no side, and no recommendation is made.
Example (invented): on Monday the disk is 86 % full; you acknowledge the finding. On Tuesday it is 87 % full. The
text has changed, so the control tower takes it for a new finding and sends the message again.

"""+W("Reading 1 (no label): The texts say that a finding is known by its type, name and text. The text has changed, so it is a new finding, and the program does what they say.",'  ','     ')+'\n'+W("Reading 2 (label): The texts also promise that an acknowledged finding sends no more messages. It does send them, so it is a known defect (provisional).",'  ','     ')+f"""
  OPEN means neither reading is selected; the KNOWN DEFECT label remains contested and provisional, with no final
     disposition.
  Your answer (Reading 1 / Reading 2 / OPEN): ______

{R}
5. ONE POINT ABOUT OUR OWN RECORDS
{R}

R-1   In six places the old texts contradict each other, and the AUDIT takes no side:
        """+'; '.join(f"{a} at {b}" for a,b in IC)+f""".
      Each stands under its finding in section 2 (IC-02 is KD-1 of section 4). For A14 and A20 you decided that such
      conflicts get no entries of their own in the Open Issues Register; both decisions were for those topics only.
      What shall hold for A15?
      Your choice: no entries of their own  /  one entry for each  /  OPEN
      OPEN means no decision is made now about separate register entries. All six conflicts remain visible in the
      AUDIT under their linked findings; no conflict is treated as resolved.
      Answer: ______________________________________________
      ChatGPT's advice:
{gpt('R-1','        ')}

{R}
6. NOTHING TO ANSWER HERE
{R}

Seven items cannot be established and stay UNKNOWN / NOT ESTABLISHED. No recollection is asked for.
{ul}

"""+W(f"{len(oi)} entries of the Open Issues Register from earlier topics name A15 as an owner. They keep their status and are not asked again: "+', '.join(oi)+'.')+'\n'+W("A09-Q-07 (the caps for delivery trades) stays open in its own record. All earlier findings on these programs keep their records and owners. No question about the old intent is needed for A15.")+f"""

{R}
7. WHAT HAPPENS WITH YOUR ANSWERS
{R}

  - Claude reads them back to you once, exactly as given. Nothing is recorded before you confirm.
  - Then Claude prepares the register change: one line for each of the 42 records in the Audit Findings Register, and
    entries in the Open Issues Register for each label, reading, finding or group that you leave open. The six conflicts
    get entries only if you choose so in R-1. ChatGPT reviews the exact diff, and you approve the commit separately.

{R}
8. SHORT ANSWER FORM (copy, fill in, send)
{R}

Treatments: T1 / T2 / T3 for all 7 groups: ____     Different for: ________________________________
L-1 (MD-01, memory) ______   L-2 (XR-01) ______   L-3 (SM-01) ______   L-4 (TW-01) ______
KD-1 (TW-04) ______
R-1 __________

END OF THE SHEET
"""
n='A15_COMBINED_ISSUE_SHEET_'+('FINAL_' if 'head' in chg else 'REV1_')+'2026-12-27.txt'; open(O+n,'w',encoding='utf-8').write(S)
T=[f"""A15 COMBINED ISSUE SHEET - TRACE TABLE FOR CHATGPT'S REVIEW (not for Rama)
Date: 27-Dec-2026, {hm} IST
For each of the 42 records the AUDIT's own title, result and owner (section 18, as committed in 54021b64), taken over by
program. The sheet's text stands in its section 2 under the same ID; the seven UNKNOWN items stand in its section 6.
"""]
where={f['id']:g['id'] for g in groups for f in g['f']}
for k in reg: T.append(f"{k} | {where.get(k,'section 6')} | {reg[k]['res']}\n"+W('AUDIT: '+reg[k]['title'],'  ','    ')+'\n'+W('OWNER: '+reg[k]['owner'],'  ','    ')+'\n')
sec=lambda a,b: A[A.index(a):A.index(b)].rstrip()
T.append("THE AUDIT'S TEXT ON THE LABELS AND THE CONFLICTS, word for word\n\n"+'\n\n'.join(W(x) for x in sec('### 17.2','### 17.4').split('\n') if x.strip() and not x.startswith('|---'))+'\n')
for i in ('MD-01','XR-01','SM-01','TW-01'):
    b=A[A.index(f'#### {i} '):]; x=re.search(r'- \*\*Result and classification:\*\* .*',b)[0]; T.append(W(f'{i}, '+x[2:])+'\n')
T.append(W('Section 20.2, point 1: '+re.search(r'^1\. Are the four provisional labels right\?.*',A,re.M)[0][3:])+'\n\nEND\n')
tr='\n'.join(T); open(O+'A15_COMBINED_ISSUE_SHEET_TRACE_TABLE_FOR_CHATGPT_2026-12-27.txt','w',encoding='utf-8').write(tr)
for x in (S,tr): assert max(map(len,x.split('\n')))<=122,[l for l in x.split("\n") if len(l)>122][:3]
print(n,len(S),S.count('\n'),'| trace',len(tr),tr.count('\n'))
