"""build.py DATE OUTDIR [RECS] : A17 combined issue sheet (3 parts) and trace table, from data.py and the committed AUDIT.
RECS defines CG = {"G1": text} (ChatGPT's recommendations) and CQ = {"Q-01": text} (its suggestions), word for word."""
import re,sys,textwrap,collections,glob,os,hashlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from data import G,REC,Q,KD,U
DATE,OUTD=sys.argv[1:3]; CG={}; CQ={}
if len(sys.argv)>3: exec(open(sys.argv[3],encoding='utf-8').read())
AP=glob.glob('/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A17_*/A17_AUDIT_2026-12-24.md')[0]
raw=open(AP,'rb').read(); assert hashlib.sha256(raw).hexdigest().startswith('38ffeeff'); A=raw.decode()
s11=A[A.index('\n## 12. '):A.index('\n## 13. ')]
REG=collections.OrderedDict()
for l in s11.splitlines():
    m=re.match(r'\| ((?:UN|DH|SE|DD)-\d\d) \|',l)
    if m:
        c=[x.strip() for x in re.split(r'(?<!\\)\|',l)[1:-1]]; assert len(c)==7,c[0]; REG[c[0]]=dict(comp=c[1],title=c[2],res=c[3],cat=c[4],own=c[5],rama=c[6])
ISS=[i for i in REG if REG[i]['res'].startswith('ISSUE')]; UNK=[i for i in REG if REG[i]['res'].startswith('UNKNOWN')]
ids=[f[0] for g in G for f in g[3]]
assert (len(REG),len(ISS),len(UNK))==(45,41,4) and sorted(ids)==sorted(ISS) and len(set(ids))==41 and sorted(U)==sorted(UNK)
con=[i for i in ISS if 'contested' in REG[i]['res']]; assert sorted(con)==sorted(k[1] for k in KD) and len(con)==5
assert not [i for i in ISS if 'KNOWN DEFECT (provisional)' in REG[i]['res']]
grp={f[0]:g[0] for g in G for f in g[3]}; kdn={k[1]:k[0] for k in KD}
s101=A[A.index('### 11.1 '):A.index('### 11.2 ')]; s102=A[A.index('### 11.2 '):A.index('### 11.3 ')]; s103=A[A.index('### 11.3 '):A.index('\n## 12. ')]
for k in KD: assert f'**{k[0]} ({k[1]}).**' in s102,k[0]
OPENI=sorted(set(re.findall(r'\bA\d\d-\d\d\b',s103))); OPENI=[i for i in OPENI if i[:3]!='A17']; assert len(OPENI)==20,OPENI
n1=[g[0] for g in G[:6]]; n2=[g[0] for g in G[6:]]; c1=sum(len(g[3]) for g in G[:6]); c2=41-c1; assert len(G)==11
W=112
def w(t,i='',s=None): return textwrap.fill(t,W,initial_indent=i,subsequent_indent=i if s is None else s,break_long_words=False,break_on_hyphens=False)
FN=['A17_COMBINED_ISSUE_SHEET_PART_1_ANSWERS_QUESTIONS_AND_LABELS_REV1_2026-12-24.txt','A17_COMBINED_ISSUE_SHEET_PART_2_FINDINGS_G1_TO_G6_REV1_2026-12-24.txt','A17_COMBINED_ISSUE_SHEET_PART_3_FINDINGS_G7_TO_G11_REV1_2026-12-24.txt']
STATE='Revision 1, corrected after ChatGPT\'s review of 24-Dec-2026, with its recommendations and suggestions word for word. To be answered once ChatGPT has passed it. '
def head(o,n,sub):
    p=o.append
    p('TRADING_SYSTEM-v2_redesign (algocore_system)'); p('A17 (DEPLOYMENT, ENVIRONMENT, SECURITY CONTROLS AND DEPENDENCIES): THE COMBINED ISSUE SHEET, FOR RAMA'); p(f'PART {n} OF 3: {sub}'); p(f'Date: {DATE}')
def mk():
    o=[]; p=o.append
    def H(t): p(''); p('='*W); p(t); p('='*W); p('')
    return o,p,H
# ---------------- part 1
o,p,H=mk(); head(o,1,'HOW TO ANSWER, THE QUESTIONS, THE LABELS AND THE ANSWER FORM')
p(w(f'Prepared by: Claude (D-70, M4). {STATE}The three parts are one sheet and come together; nothing follows later.'))
p(w('Source: A17_AUDIT_2026-12-24.md, as committed in algocore_system main 7b4de24b (SHA-256 38ffeeff...). It describes the old system at 970aabf3. Working material, not committed (D-17).'))
p(''); p('What the sheet holds: 41 findings in 11 groups (parts 2 and 3), 5 questions, 5 contested labels and 4 items that'); p('cannot be established (this part).')
H('1. HOW TO ANSWER (this is all you need to do)')
p('A. Parts 2 and 3: eleven groups of findings. For each group give one treatment:')
p('     T1 - Agree, and carry the findings forward as an input to the design of the new system (Phase 2).')
p('     T2 - Agree, but do not carry them forward.')
p('     T3 - Leave the treatment OPEN.')
p(w('One answer for all is fine ("T1 for all groups"). To treat one finding differently, write its ID and the treatment you want for it.','   '))
p(w('B. Section 2 of this part: five questions. Pick one of the choices, answer in your own words, or say OPEN. You said on 23-Dec-2026 that you prefer to answer the questions of A01 to A20 together in Phase 2; OPEN is a full answer.','','   '))
p(w('C. Section 3 of this part: the label KNOWN DEFECT. Say Reading 1, Reading 2 or OPEN for each. Leaving all five OPEN is a full answer.','','   '))
p('D. Section 4 of this part: nothing to answer.')
p('Use the short form in section 7. Nothing is preselected.')
p('')
p(w('Nothing here repairs the old system, and nothing becomes a requirement of the new one by your answers. A treatment covers the ISSUE part of a finding only; it changes no AUDIT result, label, owner or count, and no earlier topic\'s record.'))
p(''); p('The eleven groups')
for g,t,q,F in G: p(w(f'{g:<4}{t}: {len(F)} findings'+((' (questions ' if ' and ' in q else ' (question ')+q+')' if q else '')+f'; part {2 if g in n1 else 3}','  ','      '))
p(''); p('Words used in all three parts')
for a,b in [('push','the way in which a change reaches the machine: the PC sends a commit, and the machine puts its files into the project folder.'),
 ('hook','a small script that git runs by itself before or after a push, or before a commit.'),
 ('service, service file','a program that the machine keeps running, and the file that says how (systemd, the service manager). The AUDIT calls the file a unit.'),
 ('installer','the script `deploy/install_vm_services.sh`.'),
 ('project folder','the folder on the machine with the running files of the system.'),
 ('`.env`','the file on the machine with the names and values that the programs need to log in. Only its names are spoken of here.'),
 ('token watcher','the service that waits for the new login token each morning and then starts the trading service (topic A04).'),
 ('security monitor, security watcher','the program that looks for changed files, foreign keys, unusual log-ins and copies about once a minute, and the service that keeps it running.'),
 ('copy gate','the program that lets a copy from the machine pass only with a permission of 15 minutes.'),
 ('evening check, evening report','the check of topic A15, from Monday to Friday, whether the project folder still equals the deployed commit, and the report in which its result stands.'),
 ('check before the market','the checks before the market opens (topic A20).'),
 ('control tower','the overview of topic A15 at 17:05.'),
 ('alert watcher, alert file','the service that sends an e-mail, and the file that tells it to do so (topic A14).'),
 ('watchdog','the small program that looks at 19:30 whether the watchers of the scheduled jobs have run (topic A16).'),
 ('minor, latent','the AUDIT\'s words (its section 1.6). Minor: the case changes no order, exit, close, stored status, capital figure or alert. Latent: it needs an input, a setting, a wiring or a machine other than the committed or documented one.')]:
    p(w(f'{a}: {b}','  - ','    '))
p('')
p(w('Each finding is one line in plain words, then its effect, then its result exactly as the AUDIT records it. The full record with code lines, sources and owner is in the AUDIT under the same ID (UN: section 5.2, DH: 6.2, SE: 7.2, DD: 8.2); where the short line and the AUDIT differ, the AUDIT counts. Whether any of these cases happened in live use is UNKNOWN / NOT ESTABLISHED, because nothing taken from the machine is in the project and the machine no longer exists.'))
H('2. THE FIVE QUESTIONS')
p(w('The question texts are the AUDIT\'s (section 11.1), word for word. They ask what was meant in the old system. Your answer is recorded as your statement, not as proof of what ran. The suggestion under each question is for the new system only (Phase 2 input, not approved) and answers no question about the old one.'))
for q in Q:
    rec,g,old,sug=Q[q]
    m=re.search(r'- \*\*'+q+r' \((.*?)\)\.\*\* (.*?) Answers: (.*?)\.\n',s101+'\n'); assert m,q
    for r in re.findall(r'(?:UN|DH|SE|DD)-\d\d',m[1]): assert r in rec,(q,r)
    p(''); p(f'{q}   Records: {rec}   Group: {g}'); p(w('"'+m[2].replace('`','')+'"','  ')); p(w(old,'  '))
    p('  Your choice (or your own words):'); p(w(m[3].replace(' / ','  /  '),'    ')); p('  Answer: ______________________________________________')
    p(w('Claude\'s suggestion for the new system: '+sug,'  ','    '))
    p(w('ChatGPT\'s suggestion for the new system: '+(CQ[q] if CQ else '[to be added word for word after ChatGPT\'s review]'),'  ','    '))
    if CQ: p('    CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only.')
H('3. THE LABEL "KNOWN DEFECT": FIVE CONTESTED READINGS')
p(w('The label is given only when four conditions of the A01 AUDIT (section 1.6) all hold. It changes neither the finding nor its treatment. The AUDIT gives it to no A17 record. For five records the rule can be read in two ways; the AUDIT states both and takes no side, and no recommendation is made here. In this sheet Reading 1 is always the one without the label, Reading 2 the one with it (the AUDIT\'s records number three of the five the other way round: UN-06, SE-01 and SE-03).'))
for k,i,t,r1,r2 in KD:
    p(''); p(w(f'{k}  {i} ({grp[i]}): {t}',' ' if len(k)>4 else '  ','        ')); p(w('Reading 1 (no label): '+r1,'        ','           ')); p(w('Reading 2 (label): '+r2,'        ','           '))
    p('        Your answer (Reading 1 / Reading 2 / OPEN): ______')
H('4. THE FOUR ITEMS THAT CANNOT BE ESTABLISHED (not findings; no treatment; nothing to answer)')
for i in UNK: p(w(f'{i}  {U[i]}','  ','         '))
p(''); p(w('They stay UNKNOWN / NOT ESTABLISHED, because nothing taken from the machine is in the project and the machine no longer exists. No recollection is asked for.'))
H('5. NOT ASKED HERE')
for l in [f'{len(OPENI)} entries of the Open Issues Register that touch the same files stand in the register from earlier topics and are not asked again; each keeps its status and owner: '+', '.join(OPENI)+'. The AUDIT, section 11.3, names the A17 record beside each.',
 'UN-06 and A03 E-05 stay two entries: the removal of the logs is counted in A03 E-05, which keeps its result and owner; UN-06 adds the time, the third pattern and the reading in the tool\'s own source.',
 'The separate crontab-comparison check in the hook before a push is A16 SD-07; the reading of that check remains OPEN under A16-06. DH-01 speaks of the market-hours guard only.',
 'The database and its copies belong to topic A03, the token watcher\'s script to A04, the network path to A06, the messages and the mail to A14, the evening check, the control tower, the dashboard and the server for the sign of life to A15, the scheduled jobs to A16, the check before the market to A20, the settings files to A02. A17 records only what its own files have to do with them.',
 'Nothing here asks about an exposed credential, and none was looked for (D-07).',
 'The 31 matches, the inherited items and the points handed to other topics keep their records and owners.',
 'The notes on the STUDY (AUDIT, section 9) wait for the reconciled topic record.']: p(w(l,'  - ','    '))
H('6. WHAT HAPPENS WITH YOUR ANSWERS')
for l in ['Claude reads them back to you once, exactly as given. Nothing is recorded before you confirm.',
 'Then the register change is prepared: in the Audit Findings Register one line for each of the 45 records, with the group\'s treatment repeated for each finding; in the Open Issues Register one entry for each question or reading that you leave OPEN and each finding or group that you leave T3. ChatGPT reviews its exact diff and you approve the commit separately.',
 'Any effect of an answer on a record is settled in the reconciled topic record, after ChatGPT\'s review.']: p(w(l,'  - ','    '))
H('7. SHORT ANSWER FORM (copy, fill in, send)')
p('Treatments: T1 / T2 / T3 for all 11 groups: ____     Different for: ________________________________')
p('Q-01 __________   Q-02 __________   Q-03 __________   Q-04 __________   Q-05 __________')
p('KD-1 ____   KD-2 ____   KD-3 ____   KD-4 ____   KD-5 ____'); p(''); p('END OF PART 1')
P1=o
def part(n,GS,cnt):
    o,p,H=mk(); head(o,n,f'THE FINDINGS OF {GS[0][0]} TO {GS[-1][0]} ({cnt} OF 41)')
    p(w(f'Prepared by: Claude (D-70, M4). {STATE}How to answer, the words used and the answer form: part 1. Each group gets one treatment (T1 carry forward, T2 do not carry forward, T3 OPEN); every finding stands on its own line.'))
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
P2=part(2,G[:6],c1); P3=part(3,G[6:],c2)
os.makedirs(OUTD,exist_ok=True)
for f,x in zip(FN,(P1,P2,P3)): open(os.path.join(OUTD,f),'w',encoding='utf-8').write('\n'.join(x)+'\n')
pl={f[0]:(f[1],f[2]) for g in G for f in g[3]}
T=['A17 COMBINED ISSUE SHEET - TRACE TABLE FOR CHATGPT\'S REVIEW (not for Rama)',f'Date: {DATE}',w('For each of the 45 records: the AUDIT\'s own title, result and owner (section 12, as committed in 7b4de24b) and the sheet\'s plain line, side by side; then the AUDIT\'s text of the 5 contested readings (section 11.2).'),'']
for i in REG:
    T.append(f'{i} | {grp.get(i,"part 1, section 4")} | {REG[i]["res"]}'); T.append(w(REG[i]['title'].replace('`',''),'  AUDIT: ','         ')); T.append(w(REG[i]['own'].replace('`',''),'  OWNER: ','         '))
    T.append(w((pl[i][0]+' // '+pl[i][1]) if i in pl else U[i],'  SHEET: ','         ')); T.append('')
for l in s102.splitlines():
    if l.startswith('- **KD-'): T.append(w('AUDIT 11.2: '+l[2:].replace('**',''),'  ','         '))
T.append(''); T.append(w(f'SUMMARY: records {len(REG)}; ISSUE {len(ISS)} (each in exactly one group); UNKNOWN / NOT ESTABLISHED {len(UNK)}; groups {len(G)} ('+', '.join(str(len(g[3])) for g in G)+f'); KNOWN DEFECT given 0, contested {len(con)}; minor {sum("minor" in REG[i]["res"] for i in ISS)}, latent {sum("latent" in REG[i]["res"] for i in ISS)}; questions {len(Q)}; open items not asked again {len(OPENI)}')); T.append('END')
open(os.path.join(OUTD,'A17_COMBINED_ISSUE_SHEET_TRACE_TABLE_FOR_CHATGPT_REV1_2026-12-24.txt'),'w',encoding='utf-8').write('\n'.join(T)+'\n')
print(T[-2]); print('max width',max(len(y) for z in (P1,P2,P3,T) for x in z for y in x.split('\n')),'lines',len(P1),len(P2),len(P3))
