"""build.py DATE OUTDIR AUDIT_FILE SHA8 COMMIT [RECS] : A20 combined issue sheet (2 parts) and trace table, from data.py and the AUDIT.
RECS defines CG = {"G1": text} (ChatGPT's recommendations) and CQ = {"Q-01": text} (its suggestions), word for word."""
import re,sys,textwrap,collections,os,hashlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from data import G,REC,Q,KD,U,IC
DATE,OUTD,AP,SHA8,COMMIT=sys.argv[1:6]; CG={}; CQ={}
if len(sys.argv)>6: exec(open(sys.argv[6],encoding='utf-8').read())
raw=open(AP,'rb').read(); assert hashlib.sha256(raw).hexdigest().startswith(SHA8); A=raw.decode()
s13=A[A.index('\n## 13. '):A.index('\n## 14. ')]; X=r'(?:TR|NT|CH|FX|LG)-\d\d'
REG=collections.OrderedDict()
for l in s13.splitlines():
    m=re.match(r'\| ('+X+r') \|',l)
    if m:
        c=[x.strip() for x in re.split(r'(?<!\\)\|',l)[1:-1]]; assert len(c)==7,c[0]; REG[c[0]]=dict(comp=c[1],title=c[2],res=c[3],cat=c[4],own=c[5],rama=c[6])
ISS=[i for i in REG if REG[i]['res'].startswith('ISSUE')]; UNK=[i for i in REG if REG[i]['res'].startswith('UNKNOWN')]
ids=[f[0] for g in G for f in g[3]]
assert (len(REG),len(ISS),len(UNK))==(22,19,3) and sorted(ids)==sorted(ISS) and len(set(ids))==19 and sorted(U)==sorted(UNK),(len(REG),len(ISS),len(UNK),set(ISS)^set(ids))
con=[i for i in ISS if 'contested' in REG[i]['res']]; assert sorted(con)==sorted(k[1] for k in KD) and len(con)==1
grp={f[0]:g[0] for g in G for f in g[3]}; kdn={k[1]:k[0] for k in KD}
s121=A[A.index('### 12.1 '):A.index('### 12.2 ')]; s122=A[A.index('### 12.2 '):A.index('### 12.3 ')]; s123=A[A.index('### 12.3 '):A.index('### 12.4 ')]
for i,(c,x) in IC.items(): assert f'({i})' in s123 and c in s123 and c in REG[i]['rama'],i
assert len(IC)==5 and sorted(i for i in REG if 'section 12.3' in REG[i]['rama'])==sorted(IC)
for k in KD: assert f'**{k[0]} ({k[1]}).**' in s122,k[0]
s43=A[A.index('### 4.3 '):A.index('### 4.4 ')]; OPENI=re.findall(r'(?m)^\| (A\d\d-\d\d) \|',s43); assert len(OPENI)==10
W=112
def w(t,i='',s=None): return textwrap.fill(t,W,initial_indent=i,subsequent_indent=i if s is None else s,break_long_words=False,break_on_hyphens=False)
FN=['A20_COMBINED_ISSUE_SHEET_PART_1_ANSWERS_QUESTIONS_AND_LABEL_2026-12-24.txt','A20_COMBINED_ISSUE_SHEET_PART_2_FINDINGS_G1_TO_G6_2026-12-24.txt']
STATE="ChatGPT passed this sheet on 24-Dec-2026; its recommendations and suggestions are in it word for word. " if CG else "First version, for ChatGPT's review. To be answered once ChatGPT has passed it. "
def head(o,n,sub):
    p=o.append
    p('TRADING_SYSTEM-v2_redesign (algocore_system)'); p('A20 (PRE-FLIGHT ORCHESTRATION AND READINESS CHECKS): THE COMBINED ISSUE SHEET, FOR RAMA'); p(f'PART {n} OF 2: {sub}'); p(f'Date: {DATE}')
def mk():
    o=[]; p=o.append
    def H(t): p(''); p('='*W); p(t); p('='*W); p('')
    return o,p,H
o,p,H=mk(); head(o,1,'HOW TO ANSWER, THE QUESTIONS, THE LABEL AND THE ANSWER FORM')
p(w(f'Prepared by: Claude (D-72, M4). {STATE}The two parts are one sheet and come together; nothing follows later.'))
p(w(f'Source: A20_AUDIT_2026-12-24.md, as committed in algocore_system main {COMMIT} (SHA-256 {SHA8}...). It describes the old system at 970aabf3. Working material, not committed (D-17).'))
p(''); p(w(f'What the sheet holds: {len(ISS)} findings in {len(G)} groups (part 2), {len(Q)} questions, {len(KD)} contested label and {len(UNK)} items that cannot be established (this part).'))
H('1. HOW TO ANSWER (this is all you need to do)')
p('A. Part 2: six groups of findings. For each group give one treatment:')
p('     T1 - Agree, and carry the findings forward as an input to the design of the new system (Phase 2).')
p('     T2 - Agree, but do not carry them forward.')
p('     T3 - Leave the treatment OPEN.')
p(w('One answer for all is fine ("T1 for all groups"). To treat one finding differently, write its ID and the treatment you want for it.','   '))
p(w('B. Section 2 of this part: three questions. Pick one of the choices, answer in your own words, or say OPEN. You said on 23-Dec-2026 that you prefer to answer the questions of A01 to A20 together in Phase 2; OPEN is a full answer.','','   '))
p(w('C. Section 3 of this part: the label KNOWN DEFECT. Say Reading 1, Reading 2 or OPEN. OPEN is a full answer.','','   '))
p('D. Section 4 of this part: nothing to answer.')
p('Use the short form in section 7. Nothing is preselected.'); p('')
p(w('Nothing here repairs the old system, and nothing becomes a requirement of the new one by your answers. A treatment is your agreement on what happens with the finding; it does not finally accept the finding or its interpretation, and it changes no AUDIT result, label, owner or count, and no earlier topic\'s record.'))
p(''); p('The six groups')
for g,t,q,F in G: p(w(f'{g:<4}{t}: {len(F)} findings'+(f' (question {q})' if q else ''),'  ','      '))
p(''); p('Words used in both parts')
for a,b in [('morning check','the programs in `scripts/preflight/`, which look before the market opens whether the system is ready. The old texts call them pre-flight.'),
 ('phase A, B, C','the three parts of the morning check, declared for 08:30, 09:14 and 09:15, Monday to Friday. A declared time is no proof that something ran.'),
 ('check','one of the 64 questions that the phases ask. The AUDIT calls it a row and gives it a number.'),
 ('result of a check','PASS, WARN (a warning), FAIL, SKIPPED, or AUTOFIXED (repaired, and good when it was asked again).'),
 ('critical','a check with the highest weight has failed; then the phase is critical.'),
 ('result file','the small file in which the morning check keeps the result of the day.'),
 ('report, message','what a phase writes about its own checks, and the e-mail or Telegram text that is made from it.'),
 ('briefing','the report that is declared for 09:20 and shows one line on the morning check (topic A16).'),
 ('token','the broker\'s log-in permission of the day, kept in a file (topic A04).'),
 ('trading program','the main program of the old system, which takes the signals and places the orders.'),
 ('receiver','the part of the trading program that takes the signals from the scanner (topic A06).'),
 ('watchman','a service of the old system that watches the trading program (topic A15).'),
 ('delivery position, intraday position','one that may be held overnight, and one that is to be closed on the same day.'),
 ('minor, latent','the AUDIT\'s words (its section 1.6). Minor: the case changes no order, exit, close, stored status, capital figure or alert. Latent: it needs an input, a configuration, a wiring or a machine other than the committed or documented one.')]:
    p(w(f'{a}: {b}','  - ','    '))
p('')
p(w('Each finding is a short text in plain words, then its effect, then its result exactly as the AUDIT records it. The full record with code lines, sources and owner is in the AUDIT under the same ID (TR: section 5.2, NT: 6.2, CH: 7.2, FX: 8.2, LG: 9.2); where the short text and the AUDIT differ, the AUDIT counts. Whether any of these cases happened in live use is UNKNOWN / NOT ESTABLISHED, because nothing taken from the machine is in the project and the machine no longer exists.'))
H('2. THE THREE QUESTIONS')
p(w('The question texts are the AUDIT\'s (section 12.1), word for word. They ask what was meant in the old system. Your answer is recorded as your statement, not as proof of what ran. The suggestion under each question is for the new system only (Phase 2 input, not approved) and answers no question about the old one.'))
for q in Q:
    rec,g,old,ch,sug=Q[q]
    m=re.search(r'- \*\*'+q+r' \((.*?)\)\.\*\* (.*?)\n',s121+'\n'); assert m,q
    for r in re.findall(X,m[1]): assert r in rec,(q,r)
    p(''); p(f'{q}   Record: {rec}   Group: {g}'); p(w('"'+m[2].replace('`','')+'"','  ')); p(w(old,'  '))
    p('  Your choice (or your own words):'); p(w(ch.replace(' / ','  /  '),'    ')); p('  Answer: ______________________________________________')
    p(w('Claude\'s suggestion for the new system: '+sug,'  ','    '))
    p(w('ChatGPT\'s suggestion for the new system: '+(CQ[q] if CQ else '[to be added word for word after ChatGPT\'s review]'),'  ','    '))
    if CQ: p('    CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only.')
H('3. THE LABEL "KNOWN DEFECT": ONE CONTESTED READING')
p(w('The label is given only when four conditions of the A01 AUDIT (section 1.6) all hold. It changes neither the finding nor its treatment. The AUDIT gives it to no A20 record. For one record the rule can be read in two ways; the AUDIT states both and takes no side, and no recommendation is made here. Reading 1 is the one without the label, Reading 2 the one with it.'))
for k,i,t,r1,r2 in KD:
    p(''); p(w(f'{k}  {i} ({grp[i]}): {t}','  ','        ')); p(w('Reading 1 (no label): '+r1,'        ','           ')); p(w('Reading 2 (label): '+r2,'        ','           '))
    p('        Your answer (Reading 1 / Reading 2 / OPEN): ______')
H('4. THE THREE ITEMS THAT CANNOT BE ESTABLISHED (not findings; no treatment; nothing to answer)')
for i in UNK: p(w(f'{i}  {U[i]}','  ','         '))
p(''); p(w('They stay UNKNOWN / NOT ESTABLISHED, because nothing taken from the machine is in the project and the machine no longer exists. No recollection is asked for.'))
H('5. LEFT OPEN OR NOT ASKED HERE')
p(w('Five conflicts of the old texts stay open without a question of their own. The AUDIT chooses no side (its section 12.3). Each stands under its finding in part 2 with the words "Left open". There is nothing to answer; if you want to say something on one of them, write its number (IC-..) and your words, and they are recorded as your statement.','  - ','    '))
for i in IC: p(w(f'{IC[i][0]} ({i}): {IC[i][1]}','      ','             '))
for l in [f'{len(OPENI)} entries of the Open Issues Register whose owner field names A20 stand there from earlier topics and are not asked again; each keeps its status and owner: '+', '.join(OPENI)+'. The AUDIT, section 4.3, says what A20\'s files do and names the A20 record beside each. The same holds for A03-04 to A03-06.',
 'What the briefing does with the result file is A16 CW-05 and stays there; TR-01 speaks of the program that writes the file only.',
 'Two phases that write at the same time (A03 G-06), records that are dropped from the log (A03 G-25) and the tables that the dashboard reads and nobody writes (A03 H-15) keep their results and owners.',
 'What the checks look at belongs to its own topic: the settings to A02, the database to A03, the token and the broker to A04, the instrument list and the calendar to A05, the receiver to A06, the kill switch to A13, the sending of the e-mail to A14, the dashboard and the watchman to A15, the declared times and the briefing to A16, the services and packages to A17.',
 'Ten things that no check looks at, without an old text that asks the morning check for them (AUDIT, section 7.6), are observations and no findings: they get no treatment and no register entry. Among them are the inner order of the database, the way from the scanner to the receiver, the names of the broker\'s credentials and the log-in for the e-mail that carries the alerts. Each stays with its earlier record or its topic.',
 'Nothing here asks about an exposed credential, and none was looked for (D-07).',
 'The 42 matches, the inherited items and the points handed to other topics keep their records and owners.',
 'The notes on the STUDY (AUDIT, section 10) wait for the reconciled topic record.']: p(w(l,'  - ','    '))
H('6. WHAT HAPPENS WITH YOUR ANSWERS')
for l in ['Claude reads them back to you once, exactly as given. Nothing is recorded before you confirm.',
 f'Then the register change is prepared: in the Audit Findings Register one line for each of the {len(REG)} records, with the group\'s treatment repeated for each finding; in the Open Issues Register one entry for each question or reading that you leave OPEN and each finding or group that you leave T3. The five conflicts of section 5 get no entry; they go into the reconciled topic record as they stand. ChatGPT reviews its exact diff and you approve the commit separately.',
 'Any effect of an answer on a record is settled in the reconciled topic record, after ChatGPT\'s review.']: p(w(l,'  - ','    '))
H('7. SHORT ANSWER FORM (copy, fill in, send)')
p('Treatments: T1 / T2 / T3 for all 6 groups: ____     Different for: ________________________________')
p('Q-01 __________   Q-02 __________   Q-03 __________'); p('KD-1 ____'); p(''); p('END OF PART 1')
P1=o
o,p,H=mk(); head(o,2,f'THE {len(ISS)} FINDINGS, GROUPS G1 TO G6')
p(w(f'Prepared by: Claude (D-72, M4). {STATE}How to answer, the words used and the answer form: part 1. Each group gets one treatment (T1 carry forward, T2 do not carry forward, T3 OPEN); every finding stands on its own.'))
p(w('The recommendations are for the new system only (Phase 2 inputs, carried forward, not approved). They choose no history and no design.'))
for g,t,q,F in G:
    p(''); p('-'*W); p(f'{g} - {t}'); p(f'      {len(F)} findings'+(f'; question {q}' if q else '')); p('-'*W)
    for i,a,b in F:
        r=REG[i]['res']+(f' [{kdn[i]}]' if i in kdn else '')
        p(w(f'{i}  {a}','  ','         ')); p(w(f'Effect: {b}','         ')); 
        if i in IC: p(w(f'Left open ({IC[i][0]}): {IC[i][1]}','         '))
        p(w(f'AUDIT result: {r}.','         ')); p('')
    p('  Claude\'s recommendation (for the new system only)'); p(w(REC[g],'    '))
    p('  ChatGPT\'s recommendation (for the new system only)')
    if CG: p(w(CG[g],'    ')); p('    CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only.')
    else: p('    [to be added word for word after ChatGPT\'s review]')
    p(f'  Rama\'s treatment for {g} (T1 / T2 / T3): ______    Treated differently (ID and treatment): ____________')
    p(w('Covers: '+', '.join(f[0] for f in F),'  ','          '))
p(''); p('END OF PART 2'); P2=o
os.makedirs(OUTD,exist_ok=True)
for f,x in zip(FN,(P1,P2)): open(os.path.join(OUTD,f),'w',encoding='utf-8').write('\n'.join(x)+'\n')
pl={f[0]:(f[1],f[2]) for g in G for f in g[3]}
T=['A20 COMBINED ISSUE SHEET - TRACE TABLE FOR CHATGPT\'S REVIEW (not for Rama)',f'Date: {DATE}',w(f'For each of the {len(REG)} records: the AUDIT\'s own title, result and owner (section 13, as committed in {COMMIT}) and the sheet\'s plain text, side by side; then the AUDIT\'s text of the contested reading (section 12.2).'),'']
for i in REG:
    T.append(f'{i} | {grp.get(i,"part 1, section 4")} | {REG[i]["res"]}'); T.append(w(REG[i]['title'].replace('`',''),'  AUDIT: ','         ')); T.append(w(REG[i]['own'].replace('`',''),'  OWNER: ','         '))
    T.append(w((pl[i][0]+' // '+pl[i][1]) if i in pl else U[i],'  SHEET: ','         '))
    if i in IC: T.append(w(f'{IC[i][0]}: {IC[i][1]}','  LEFT OPEN: ','         '))
    T.append('')
for l in s122.splitlines():
    if l.startswith('- **KD-'): T.append(w('AUDIT 12.2: '+l[2:].replace('**',''),'  ','         '))
T.append(''); T.append(w(f'SUMMARY: records {len(REG)}; ISSUE {len(ISS)} (each in exactly one group); UNKNOWN / NOT ESTABLISHED {len(UNK)}; groups {len(G)} ('+', '.join(str(len(g[3])) for g in G)+f'); KNOWN DEFECT given 0, contested {len(con)}; minor {sum("minor" in REG[i]["res"] for i in ISS)}, latent {sum("latent" in REG[i]["res"] for i in ISS)}; questions {len(Q)}; open items not asked again {len(OPENI)}; conflicts shown as left open {len(IC)}')); T.append('END')
open(os.path.join(OUTD,'A20_COMBINED_ISSUE_SHEET_TRACE_TABLE_FOR_CHATGPT_2026-12-24.txt'),'w',encoding='utf-8').write('\n'.join(T)+'\n')
print(T[-2]); print('max width',max(len(y) for z in (P1,P2,T) for x in z for y in x.split('\n')),'lines',len(P1),len(P2),len(T))
