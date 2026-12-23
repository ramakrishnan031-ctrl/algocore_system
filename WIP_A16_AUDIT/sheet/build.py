"""build.py DATE OUTDIR [RECS] : A16 combined issue sheet (3 parts) and trace table, from data.py and the committed AUDIT.
RECS defines CG = {"G1": text} (ChatGPT's recommendations) and CQ = {"Q-01": text} (its suggestions), word for word."""
import re,sys,textwrap,collections,glob,os,hashlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from data import G,REC,Q,KD,U
DATE,OUTD=sys.argv[1:3]; CG={}; CQ={}
if len(sys.argv)>3: exec(open(sys.argv[3],encoding='utf-8').read())
AP=glob.glob('/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A16_*/A16_AUDIT_2026-12-23.md')[0]
raw=open(AP,'rb').read(); assert hashlib.sha256(raw).hexdigest().startswith('228a2412'); A=raw.decode()
s11=A[A.index('\n## 11. '):A.index('\n## 12. ')]
REG=collections.OrderedDict()
for l in s11.splitlines():
    m=re.match(r'\| ((?:SD|JR|CW)-\d\d) \|',l)
    if m:
        c=[x.strip() for x in re.split(r'(?<!\\)\|',l)[1:-1]]; assert len(c)==7,c[0]; REG[c[0]]=dict(comp=c[1],title=c[2],res=c[3],cat=c[4],own=c[5],rama=c[6])
ISS=[i for i in REG if REG[i]['res'].startswith('ISSUE')]; UNK=[i for i in REG if REG[i]['res'].startswith('UNKNOWN')]
ids=[f[0] for g in G for f in g[3]]
assert (len(REG),len(ISS),len(UNK))==(54,52,2) and sorted(ids)==sorted(ISS) and len(set(ids))==52 and sorted(U)==sorted(UNK)
con=[i for i in ISS if 'contested' in REG[i]['res']]; assert sorted(con)==sorted(k[1] for k in KD) and len(con)==11
assert not [i for i in ISS if 'KNOWN DEFECT (provisional)' in REG[i]['res']]
grp={f[0]:g[0] for g in G for f in g[3]}; kdn={k[1]:k[0] for k in KD}
s101=A[A.index('### 10.1 '):A.index('### 10.2 ')]; s102=A[A.index('### 10.2 '):A.index('### 10.3 ')]; s103=A[A.index('### 10.3 '):A.index('\n## 11. ')]
for k in KD: assert f'**{k[0]} ({k[1]}).**' in s102,k[0]
OPENI=sorted(set(re.findall(r'\bA\d\d-\d\d\b',s103))); assert len(OPENI)==27
n1=[g[0] for g in G[:5]]; n2=[g[0] for g in G[5:]]; c1=sum(len(g[3]) for g in G[:5]); c2=52-c1
W=112
def w(t,i='',s=None): return textwrap.fill(t,W,initial_indent=i,subsequent_indent=i if s is None else s,break_long_words=False,break_on_hyphens=False)
FN=['A16_COMBINED_ISSUE_SHEET_PART_1_ANSWERS_QUESTIONS_AND_LABELS_2026-12-23.txt','A16_COMBINED_ISSUE_SHEET_PART_2_FINDINGS_G1_TO_G5_2026-12-23.txt','A16_COMBINED_ISSUE_SHEET_PART_3_FINDINGS_G6_TO_G10_2026-12-23.txt']
STATE='Final: ChatGPT passed this sheet on 23-Dec-2026 without a correction; its recommendations stand here word for word. ' if CG else 'First version, for ChatGPT\'s review before Rama answers it. '
def head(o,n,sub):
    p=o.append
    p('TRADING_SYSTEM-v2_redesign (algocore_system)'); p('A16 (SCHEDULER, CRON REGISTRY AND SCHEDULED-JOB CONTROL): THE COMBINED ISSUE SHEET, FOR RAMA'); p(f'PART {n} OF 3: {sub}'); p(f'Date: {DATE}')
def mk():
    o=[]; p=o.append
    def H(t): p(''); p('='*W); p(t); p('='*W); p('')
    return o,p,H
# ---------------- part 1
o,p,H=mk(); head(o,1,'HOW TO ANSWER, THE QUESTIONS, THE LABELS AND THE ANSWER FORM')
p(w(f'Prepared by: Claude (D-67, M4). {STATE}The three parts are one sheet and come together; nothing follows later.'))
p(w('Source: A16_AUDIT_2026-12-23.md, as committed in algocore_system main 4e488a30 (SHA-256 228a2412...). It describes the old system at 970aabf3. Working material, not committed (D-17).'))
p(''); p('What the sheet holds: 52 findings in 10 groups (parts 2 and 3), 5 questions, 11 contested labels and 2 items that'); p('cannot be established (this part).')
H('1. HOW TO ANSWER (this is all you need to do)')
p('A. Parts 2 and 3: ten groups of findings. For each group give one treatment:')
p('     T1 - Agree, and carry the findings forward as an input to the design of the new system (Phase 2).')
p('     T2 - Agree, but do not carry them forward.')
p('     T3 - Leave the treatment OPEN.')
p(w('One answer for all is fine ("T1 for all groups"). To treat one finding differently, write its ID and the treatment you want for it.','   '))
p(w('B. Section 2 of this part: five questions. Pick one of the choices, answer in your own words, or say OPEN. You said on 23-Dec-2026 that you prefer to answer the questions of A01 to A20 together in Phase 2; OPEN is a full answer.','','   '))
p(w('C. Section 3 of this part: the label KNOWN DEFECT. Say Reading 1, Reading 2 or OPEN for each. Leaving all eleven OPEN is a full answer.','','   '))
p('D. Section 4 of this part: nothing to answer.')
p('Use the short form in section 7. Nothing is preselected.')
p('')
p(w('Nothing here repairs the old system, and nothing becomes a requirement of the new one by your answers. A treatment covers the ISSUE part of a finding only; it changes no AUDIT result, label, owner or count, and no earlier topic\'s record.'))
p(''); p('The ten groups')
for g,t,q,F in G: p(w(f'{g:<4}{t}: {len(F)} findings'+((' (questions ' if ' and ' in q else ' (question ')+q+')' if q and g!='G7' else '')+f'; part {2 if g in n1 else 3}','  ','      '))
p(''); p('Words used in all three parts')
for a,b in [('job list','what the AUDIT calls the registry: the file with all scheduled jobs (config/cron_registry.yaml).'),
 ('cron, crontab','cron is the part of the machine that starts jobs at fixed times; the crontab is its list, made from the job list.'),
 ('officer','the cron officer. It sends a briefing at 09:20 and an evening report at 18:50 on what the jobs did.'),
 ('drift check','at 18:00 on weekdays it compares the installed crontab with the job list and looks for missing signs of jobs.'),
 ('watchdog','a small program that is started outside cron at 19:30 on weekdays and looks whether the officer and the drift check have run.'),
 ('the three watchers','the officer, the drift check and the watchdog.'),
 ('control tower, system manager','two other programs that look at the jobs as well, at 17:05 and 18:45 (topic A15).'),
 ('pre-flight check','the checks before the market opens, in three phases A, B and C (topic A20).'),
 ('heartbeat','a row that a job writes into the database about its run (SUCCESS, FAILED, SKIPPED and so on).'),
 ('marker','a small file with the exit code and the time of a job\'s last run. Exit code 0 means "ended without an error".'),
 ('watched','the job list\'s mark `monitored: true`: a missing sign of the job is to be reported.'),
 ('trading-day guard','the check at the start of a script that skips the run on a weekend or a market holiday.'),
 ('minor, latent','the AUDIT\'s words (its section 1.6). Minor: the case changes no order, exit, close, stored status, capital figure or alert. Latent: it needs an input, a setting or a wiring other than the committed one.')]:
    p(w(f'{a}: {b}','  - ','    '))
p('')
p(w('Each finding is one line in plain words, then its effect, then its result exactly as the AUDIT records it. The full record with code lines, sources and owner is in the AUDIT under the same ID (SD: section 5.2, JR: 6.2, CW: 7.2); where the short line and the AUDIT differ, the AUDIT counts. Whether any of these cases happened in live use is UNKNOWN / NOT ESTABLISHED, because no log or database of that time survives in the project.'))
H('2. THE FIVE QUESTIONS')
p(w('The question texts are the AUDIT\'s (section 10.1), word for word. They ask what was meant in the old system. Your answer is recorded as your statement, not as proof of what ran. The suggestion under each question is for the new system only (Phase 2 input, not approved) and answers no question about the old one.'))
for q in Q:
    rec,g,old,sug=Q[q]
    m=re.search(r'- \*\*'+q+r' \((.*?)\)\.\*\* (.*?) Answers: (.*?)\.\n',s101+'\n'); assert m,q
    for r in re.findall(r'(?:SD|JR|CW)-\d\d',m[1]): assert r in rec,(q,r)
    p(''); p(f'{q}   Records: {rec}   Group: {g}'); p(w('"'+m[2].replace('`','')+'"','  ')); p(w(old,'  '))
    p('  Your choice (or your own words):'); p(w(m[3].replace(' / ','  /  '),'    ')); p('  Answer: ______________________________________________')
    p(w('Claude\'s suggestion for the new system: '+sug,'  ','    '))
    p(w('ChatGPT\'s suggestion for the new system: '+(CQ[q] if CQ else '[to be added word for word after ChatGPT\'s review]'),'  ','    '))
    if CQ: p('    CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only.')
H('3. THE LABEL "KNOWN DEFECT": ELEVEN CONTESTED READINGS')
p(w('The label is given only when four conditions of the A01 AUDIT (section 1.6) all hold. It changes neither the finding nor its treatment. The AUDIT gives it to no A16 record. For eleven records the rule can be read in two ways; the AUDIT states both and takes no side, and no recommendation is made here.'))
for k,i,t,r1,r2 in KD:
    p(''); p(w(f'{k}  {i} ({grp[i]}): {t}',' ' if len(k)>4 else '  ','        ')); p(w('Reading 1 (no label): '+r1,'        ','           ')); p(w('Reading 2 (label): '+r2,'        ','           '))
    p('        Your answer (Reading 1 / Reading 2 / OPEN): ______')
H('4. THE TWO ITEMS THAT CANNOT BE ESTABLISHED (not findings; no treatment; nothing to answer)')
for i in UNK: p(w(f'{i}  {U[i]}','  ','         '))
p(''); p(w('They stay UNKNOWN / NOT ESTABLISHED, because no log, database or machine state of that time survives in the project.'))
H('5. NOT ASKED HERE')
for l in [f'{len(OPENI)} entries of the Open Issues Register that touch the same code stand in the register from earlier topics and are not asked again; each keeps its status and owner: '+', '.join(OPENI)+'. The AUDIT, section 10.3, names the A16 record beside each.',
 'A07 IC-009 (can the strategy table differ from the entry gate): A16 has examined the officer\'s side only (CW-20, KD-6). A07 keeps its record, its result and its status; nothing of it is closed here beyond A16\'s part.',
 'The deployment hooks and the watchdog\'s units belong to topic A17, the messages to A14, the control tower, the system manager, the canary and the dashboard to A15, the pre-flight check to A20. A16 records only what they mean for the scheduled jobs.',
 'The 46 matches, the inherited items and the points handed to other topics keep their records and owners.',
 'The notes on the STUDY (AUDIT, section 8) wait for the reconciled topic record.']: p(w(l,'  - ','    '))
H('6. WHAT HAPPENS WITH YOUR ANSWERS')
for l in ['Claude reads them back to you once, exactly as given. Nothing is recorded before you confirm.',
 'Then the register change is prepared: in the Audit Findings Register one line for each of the 54 records, with the group\'s treatment repeated for each finding; in the Open Issues Register one entry for each question or reading that you leave OPEN and each finding or group that you leave T3. ChatGPT reviews its exact diff and you approve the commit separately.',
 'Any effect of an answer on a record is settled in the reconciled topic record, after ChatGPT\'s review.']: p(w(l,'  - ','    '))
H('7. SHORT ANSWER FORM (copy, fill in, send)')
p('Treatments: T1 / T2 / T3 for all 10 groups: ____     Different for: ________________________________')
p('Q-01 __________   Q-02 __________   Q-03 __________   Q-04 __________   Q-05 __________')
p('KD-1 ____   KD-2 ____   KD-3 ____   KD-4 ____   KD-5 ____   KD-6 ____'); p('KD-7 ____   KD-8 ____   KD-9 ____   KD-10 ____  KD-11 ____'); p(''); p('END OF PART 1')
P1=o
def part(n,GS,cnt):
    o,p,H=mk(); head(o,n,f'THE FINDINGS OF {GS[0][0]} TO {GS[-1][0]} ({cnt} OF 52)')
    p(w(f'Prepared by: Claude (D-67, M4). {STATE}How to answer, the words used and the answer form: part 1. Each group gets one treatment (T1 carry forward, T2 do not carry forward, T3 OPEN); every finding stands on its own line.'))
    p(w('The recommendations are for the new system only (Phase 2 inputs, carried forward, not approved). They choose no history and no design.'))
    for g,t,q,F in GS:
        p(''); p('-'*W); p(f'{g} - {t}'); p(f'      {len(F)} findings'+((f'; questions {q}' if ' and ' in q else f'; question {q}') if q else '')); p('-'*W)
        for i,a,b in F:
            r=REG[i]['res']+(f' [{kdn[i]}]' if i in kdn else '')
            p(w(f'{i}  {a}','  ','         ')); p(w(f'Effect: {b}','         ')); p(w(f'AUDIT result: {r}.','         ')); p('')
        p('  Claude\'s recommendation (for the new system only)'); p(w(REC[g],'    '))
        p('  ChatGPT\'s recommendation (for the new system only)')
        if CG: p(w(CG[g],'    ')); p('    CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only.')
        else: p('    [to be added word for word after ChatGPT\'s review]')
        p(f'  Rama\'s treatment for {g} (T1 / T2 / T3): ______    Treated differently (ID and treatment): ____________')
        p(w('Covers: '+', '.join(f[0] for f in F),'  ','          '))
    p(''); p(f'END OF PART {n}'); return o
P2=part(2,G[:5],c1); P3=part(3,G[5:],c2)
os.makedirs(OUTD,exist_ok=True)
for f,x in zip(FN,(P1,P2,P3)): open(os.path.join(OUTD,f),'w',encoding='utf-8').write('\n'.join(x)+'\n')
pl={f[0]:(f[1],f[2]) for g in G for f in g[3]}
T=['A16 COMBINED ISSUE SHEET - TRACE TABLE FOR CHATGPT\'S REVIEW (not for Rama)',f'Date: {DATE}',w('For each of the 54 records: the AUDIT\'s own title, result and owner (section 11, as committed in 4e488a30) and the sheet\'s plain line, side by side; then the AUDIT\'s text of the 11 contested readings (section 10.2).'),'']
for i in REG:
    T.append(f'{i} | {grp.get(i,"part 1, section 4")} | {REG[i]["res"]}'); T.append(w(REG[i]['title'].replace('`',''),'  AUDIT: ','         ')); T.append(w(REG[i]['own'].replace('`',''),'  OWNER: ','         '))
    T.append(w((pl[i][0]+' // '+pl[i][1]) if i in pl else U[i],'  SHEET: ','         ')); T.append('')
for l in s102.splitlines():
    if l.startswith('- **KD-'): T.append(w('AUDIT 10.2: '+l[2:].replace('**',''),'  ','         '))
T.append(''); T.append(w(f'SUMMARY: records {len(REG)}; ISSUE {len(ISS)} (each in exactly one group); UNKNOWN / NOT ESTABLISHED {len(UNK)}; groups {len(G)} ('+', '.join(str(len(g[3])) for g in G)+f'); KNOWN DEFECT given 0, contested {len(con)}; minor {sum("minor" in REG[i]["res"] for i in ISS)}, latent {sum("latent" in REG[i]["res"] for i in ISS)}; questions {len(Q)}; open items not asked again {len(OPENI)}')); T.append('END')
open(os.path.join(OUTD,'A16_COMBINED_ISSUE_SHEET_TRACE_TABLE_FOR_CHATGPT_2026-12-23.txt'),'w',encoding='utf-8').write('\n'.join(T)+'\n')
print(T[-2]); print('max width',max(len(y) for z in (P1,P2,P3,T) for x in z for y in x.split('\n')),'lines',len(P1),len(P2),len(P3))
