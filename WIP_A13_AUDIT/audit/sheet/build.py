"""build.py DATE OUT_SHEET OUT_TRACE [RECS] : A13 combined issue sheet and trace table, from data.py and the committed AUDIT."""
import re,sys,textwrap,collections,glob,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from data import G,REC,Q,KD,U
DATE,OUT,TR=sys.argv[1:4]
CG={}
if len(sys.argv)>4: exec(open(sys.argv[4],encoding='utf-8').read())
A=open(glob.glob('/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A13_*/A13_AUDIT_2026-12-22.md')[0],encoding='utf-8').read()
s11=A[A.index('\n## 11. '):A.index('\n## 12. ')]
REG=collections.OrderedDict()
for l in s11.splitlines():
    m=re.match(r'\| ((?:KE|BK|RV)-\d\d) \|',l)
    if m:
        c=[x.strip() for x in re.split(r'(?<!\\)\|',l)[1:-1]]; assert len(c)==7,c[0]; REG[c[0]]=dict(comp=c[1],title=c[2],res=c[3],cat=c[4],own=c[5],rama=c[6])
ISS=[i for i in REG if REG[i]['res'].startswith('ISSUE')]; UNK=[i for i in REG if REG[i]['res'].startswith('UNKNOWN')]
ids=[f[0] for g in G for f in g[3]]
assert (len(REG),len(ISS),len(UNK))==(51,48,3) and sorted(ids)==sorted(ISS) and len(set(ids))==48 and sorted(U)==sorted(UNK)
con=[i for i in ISS if 'contested' in REG[i]['res']]; assert sorted(con)==sorted(k[1] for k in KD) and len(con)==3
assert not [i for i in ISS if 'KNOWN DEFECT (provisional)' in REG[i]['res']]
grp={f[0]:g[0] for g in G for f in g[3]}; kdn={k[1]:k[0] for k in KD}
s101=A[A.index('### 10.1 '):A.index('### 10.2 ')]; s103=A[A.index('### 10.3 '):A.index('\n## 11. ')]
OPENI=sorted(set(re.findall(r'\bA\d\d-\d\d\b',s103)))
W=112
def w(t,i='',s=None): return textwrap.fill(t,W,initial_indent=i,subsequent_indent=i if s is None else s,break_long_words=False,break_on_hyphens=False)
o=[]; p=o.append
def H(t): p(''); p('='*W); p(t); p('='*W); p('')
p('TRADING_SYSTEM-v2_redesign (algocore_system)')
p('A13 (KILL SWITCH, CIRCUIT BREAKERS, FAILURE AND RECOVERY): THE COMBINED ISSUE SHEET, FOR RAMA')
p('48 findings in 11 groups, 3 questions, 3 contested readings, 3 items that cannot be established')
p(f'Date: {DATE}')
p(w('Prepared by: Claude (D-65, M4). '+('Revision 2, final: ChatGPT passed this sheet on 23-Dec-2026, after its corrections to the BK-06 line; its 11 recommendations stand in section 3, word for word. All A13 issues are in this one sheet; nothing follows later.' if CG else 'First version, for ChatGPT\'s review before Rama answers it. All A13 issues are in this one sheet; nothing follows later.')))
p(w('Source: A13_AUDIT_2026-12-22.md, Revision 1, as committed in algocore_system main 8ff645b0 (SHA-256 4849fb66...). It describes the old system at 970aabf3. Working material, not committed (D-17).'))
H('1. HOW TO ANSWER (this is all you need to do)')
p('A. Section 2: three questions. Pick one of the choices, answer in your own words, or say OPEN.')
p('B. Section 3: eleven groups of findings. For each group give one treatment:')
p('     T1 - Agree, and carry the findings forward as an input to the design of the new system (Phase 2).')
p('     T2 - Agree, but do not carry them forward.')
p('     T3 - Leave the treatment OPEN.')
p(w('One answer for all is fine ("T1 for all groups"). To treat one finding differently, write its ID and the treatment you want for it.','   '))
p('C. Section 4: the label KNOWN DEFECT. Say Reading 1, Reading 2 or OPEN. Leaving all three OPEN is a full answer.')
p('D. Section 5: nothing to answer.')
p('')
p(w('Nothing here repairs the old system, and nothing becomes a requirement of the new one by your answers. A treatment covers the ISSUE part of a finding only; it changes no AUDIT result, label, owner or count, and no earlier topic\'s record. Nothing is preselected.'))
p(''); p('Words used')
for a,b in [('kill switch','the part that stops trading and remembers that it is stopped (capital/kill_switch.py).'),
 ('soft kill','no new entries; open positions go on to their stop, target or square-off.'),
 ('hard kill','no new entries, and a closing run for the intraday positions starts; delivery positions stay open.'),
 ('closing run','what the AUDIT calls the flatten: it cancels stops and targets and sends an exit for every intraday position. Its last step, the sweep, closes the intraday positions at the broker that no trade of the system covers.'),
 ('scheduled kill, emergency kill','the soft kill of 15:15 and that of the square-off (15:17) are scheduled; every other kill is an emergency kill.'),
 ('clear','the end of a kill, by the start, by the square-off or by an operator.'),
 ('halt','a start that finds a kill in force and ends without trading.'),
 ('order monitor, reconciler','the parts that follow the orders, and that compare the broker with the system\'s records.'),
 ('minor, latent','the AUDIT\'s words (its section 1.6). Minor: no order, exit, close, stored status, capital figure or alert changes. Latent: it needs an input, a setting or a wiring other than the committed one, or a broker answer whose form is not established.')]:
    p(w(f'{a}: {b}','  - ','    '))
p('')
p(w('Each finding below is one line in plain words, then its effect, then its result exactly as the AUDIT records it. The full record with code lines, sources and owner is in the AUDIT under the same ID (KE: section 5.2, BK: 6.2, RV: 7.2); where the short line and the AUDIT differ, the AUDIT counts. Whether any of these cases happened in live trading is UNKNOWN / NOT ESTABLISHED, because no production log or database survives; where the old notes record one, the line says so (HISTORICAL).'))
p(w('The groups are called G1 to G11, because A12 already has a group TG10.'))
H('2. THE THREE QUESTIONS')
p(w('The question texts are the AUDIT\'s (section 10.1), word for word. They ask what was meant in the old system. Your answer is recorded as your statement, not as proof of what ran.'))
for q in Q:
    rec,g,old=Q[q]
    m=re.search(r'- \*\*'+q+r' \((.*?)\)\.\*\* (.*?) Answers: (.*?)\.\n',s101+'\n'); assert m,q
    p(''); p(f'{q}   Records: {rec}   Group: {g}'); p(w('"'+m[2]+'"','  ')); p(w(old,'  '))
    p('  Your choice (or your own words):'); p('    '+m[3].replace(' / ','  /  ')); p('  Answer: ______________________________________________')
H('3. THE 48 FINDINGS IN 11 GROUPS (one treatment per group; every finding on its own line)')
p(w('The recommendations are for the new system only (Phase 2 inputs, carried forward, not approved). They choose no history and no design.'))
for g,t,q,F in G:
    p(''); p('-'*W); p(f'{g} - {t}'); p(f'      {len(F)} findings'+(f'; question {q}' if q else '')); p('-'*W)
    for i,a,b in F:
        r=REG[i]['res']+(f' [{kdn[i]}]' if i in kdn else '')
        p(w(f'{i}  {a}','  ','         ')); p(w(f'Effect: {b}','         ')); p(w(f'AUDIT result: {r}.','         ')); p('')
    p('  Claude\'s recommendation (for the new system only)'); p(w(REC[g],'    '))
    p('  ChatGPT\'s recommendation (for the new system only)')
    if CG: p(w(CG[g],'    ')); p('    CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only.')
    else: p('    [to be added word for word after ChatGPT\'s review]')
    p(f'  Rama\'s treatment for {g} (T1 / T2 / T3): ______    Treated differently (ID and treatment): ____________')
    p(w('Covers: '+', '.join(f[0] for f in F),'  ','          '))
H('4. THE LABEL "KNOWN DEFECT": THREE CONTESTED READINGS')
p(w('The label is given only when four conditions of the A01 AUDIT (section 1.6) all hold. It changes neither the finding nor its treatment. The AUDIT gives it to no A13 record. For three records the rule can be read in two ways; the AUDIT states both and takes no side, and no recommendation is made.'))
for k,i,t,r1,r2 in KD:
    p(''); p(w(f'{k}  {i} ({grp[i]}): {t}','  ','        ')); p(w('Reading 1 (no label): '+r1,'        ','           ')); p(w('Reading 2 (label): '+r2,'        ','           '))
    p('        Your answer (Reading 1 / Reading 2 / OPEN): ______')
H('5. THE THREE ITEMS THAT CANNOT BE ESTABLISHED (not findings; no treatment; nothing to answer)')
for i in UNK: p(w(f'{i}  {U[i]}','  ','         '))
p(''); p('They stay UNKNOWN / NOT ESTABLISHED, because no log, database or machine state of that time survives.')
H('6. NOT ASKED HERE')
for l in [f'{len(OPENI)} entries of the Open Issues Register that touch the same code stand in the register from earlier topics and are not asked again; each keeps its status and owner: '+', '.join(OPENI)+'. The AUDIT, section 10.3, names the A13 record beside each.',
 'A12\'s group TG10 (EQ-01, EQ-02, AR-13, AR-42, EJ-08 and EJ-10) stays an input to Phase 2, as you decided on 22-Dec-2026.',
 'The 52 matches, the inherited items and the points handed to other topics keep their records and owners.',
 'The notes on the STUDY (AUDIT, section 8) wait for the reconciled topic record.']: p(w(l,'  - ','    '))
H('7. WHAT HAPPENS WITH YOUR ANSWERS')
for l in ['Claude reads them back to you once, exactly as given. Nothing is recorded before you confirm.',
 'Then the register change is prepared: in the Audit Findings Register one line for each of the 51 records, with the group\'s treatment repeated for each finding; in the Open Issues Register one entry for each question or reading you leave OPEN and each finding or group you leave T3. ChatGPT reviews its exact diff and you approve the commit separately.',
 'Any effect of an answer on a record is settled in the reconciled topic record, after ChatGPT\'s review.']: p(w(l,'  - ','    '))
H('8. SHORT ANSWER FORM (copy, fill in, send)')
p('Q-01 ____________     Q-02 ____________     Q-03 ____________')
p('Treatments: T1 / T2 / T3 for all 11 groups: ____     Different for: ________________')
p('KD-1 ____     KD-2 ____     KD-3 ____'); p(''); p('END')
open(OUT,'w',encoding='utf-8').write('\n'.join(o)+'\n')
pl={f[0]:(f[1],f[2]) for g in G for f in g[3]}
T=['A13 COMBINED ISSUE SHEET - TRACE TABLE FOR CHATGPT\'S REVIEW (not for Rama)',f'Date: {DATE}','For each of the 51 records: the AUDIT\'s own title, result and owner (section 11, as committed in 8ff645b0) and the sheet\'s plain line, side by side.','']
for i in REG:
    T.append(f'{i} | {grp.get(i,"section 5")} | {REG[i]["res"]}'); T.append(w(REG[i]['title'].replace('`',''),'  AUDIT: ','         ')); T.append(w(REG[i]['own'].replace('`',''),'  OWNER: ','         '))
    T.append(w((pl[i][0]+' // '+pl[i][1]) if i in pl else U[i],'  SHEET: ','         ')); T.append('')
T.append(f'SUMMARY: records {len(REG)}; ISSUE {len(ISS)} (each in exactly one group); UNKNOWN / NOT ESTABLISHED {len(UNK)}; groups {len(G)} ('+', '.join(str(len(g[3])) for g in G)+f'); KNOWN DEFECT given 0, contested {len(con)}'); T.append('END')
open(TR,'w',encoding='utf-8').write('\n'.join(T)+'\n')
print('records',len(REG),'groups',[(g[0],len(g[3])) for g in G],'open items',len(OPENI),'lines',len(o),'max',max(len(x) for l in o for x in l.split('\n')))
