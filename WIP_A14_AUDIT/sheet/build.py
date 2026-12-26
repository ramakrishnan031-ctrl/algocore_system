"""build.py DATE OUTDIR AUDIT_FILE SHA8 COMMIT [RECS] : A14 combined issue sheet (3 parts) and trace table, from data.py and the AUDIT.
RECS defines CG = {"G1": text} (ChatGPT's recommendations), CQ = {"Q-01": text} (its suggestions) and CR = {"R-1": text} (its advice), word for word."""
import re,sys,textwrap,collections,os,hashlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from data import G,REC,Q,KD,U,IC,R
DATE,OUTD,AP,SHA8,COMMIT=sys.argv[1:6]; CG={}; CQ={}; CR={}
if len(sys.argv)>6: exec(open(sys.argv[6],encoding='utf-8').read())
raw=open(AP,'rb').read(); assert hashlib.sha256(raw).hexdigest().startswith(SHA8); A=raw.decode()
def sec(a,b): return A[A.index(a):A.index(b)]
s15=sec('\n## 15. ','\n## 16. '); X=r'(?:SV|DV|WT|OW|NC|JN|TE)-\d\d'
REG=collections.OrderedDict()
for l in s15.splitlines():
    m=re.match(r'\| ('+X+r') \|',l)
    if m:
        c=[x.strip() for x in re.split(r'(?<!\\)\|',l)[1:-1]]; assert len(c)==7,c[0]; REG[c[0]]=dict(comp=c[1],title=c[2],res=c[3],cat=c[4],own=c[5],rama=c[6])
ISS=[i for i in REG if REG[i]['res'].startswith('ISSUE')]; UNK=[i for i in REG if REG[i]['res'].startswith('UNKNOWN')]
ids=[f[0] for g in G for f in g[3]]
assert (len(REG),len(ISS),len(UNK))==(47,42,5) and sorted(ids)==sorted(ISS) and len(set(ids))==42 and sorted(U)==sorted(UNK),(len(REG),len(ISS),len(UNK),set(ISS)^set(ids))
con=[i for i in ISS if 'contested' in REG[i]['res']]; prov=[i for i in ISS if 'KNOWN DEFECT (provisional)' in REG[i]['res']]
assert sorted(con)==sorted(k[1] for k in KD) and len(con)==2 and prov==['SV-01','DV-01','WT-01','NC-01']
grp={f[0]:g[0] for g in G for f in g[3]}; kdn={k[1]:k[0] for k in KD}
s141=sec('### 14.1 ','### 14.2 '); s142=sec('### 14.2 ','### 14.3 '); s143=sec('### 14.3 ','### 14.4 ')
own=s143[s143.index('The other eleven'):]; ALLIC=[(c,i,x) for i in ids if i in IC for c,x in IC[i]]; assert len(ALLIC)==11 and sorted(re.findall(r'IC-\d\d',own[:own.index('\n')]))==sorted(c for c,_,_ in ALLIC)
for k in KD: assert f'**{k[0]} ({k[1]}).**' in s142,k[0]
s43=sec('### 4.3 ','### 4.4 '); OPENI=re.findall(r'(?m)^\| (A\d\d-\d\d) \|',s43); assert len(OPENI)==15
W=112
def w(t,i='',s=None): return textwrap.fill(t,W,initial_indent=i,subsequent_indent=i if s is None else s,break_long_words=False,break_on_hyphens=False)
D='2026-12-25'
FN=[f'A14_COMBINED_ISSUE_SHEET_PART_1_ANSWERS_QUESTIONS_AND_LABELS_{D}.txt',f'A14_COMBINED_ISSUE_SHEET_PART_2_FINDINGS_G1_TO_G4_{D}.txt',f'A14_COMBINED_ISSUE_SHEET_PART_3_FINDINGS_G5_TO_G8_{D}.txt']
if CG: FN=[f.replace('_'+D+'.txt','_FINAL_'+D+'.txt') for f in FN]
STATE="ChatGPT passed this sheet in its review of 25-Dec-2026; its recommendations, suggestions and advice are in it word for word. " if CG else "First version, for ChatGPT's review. To be answered once ChatGPT has passed it. "
NW={3:'three',4:'four',5:'five',6:'six',7:'seven',8:'eight'}; PH='[to be added word for word after ChatGPT\'s review]'; CF='CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only.'
def head(o,n,sub):
    p=o.append
    p('TRADING_SYSTEM-v2_redesign (algocore_system)'); p('A14 (ALERTS AND NOTIFICATIONS): THE COMBINED ISSUE SHEET, FOR RAMA'); p(f'PART {n} OF 3: {sub}'); p(f'Date: {DATE}')
def mk():
    o=[]; p=o.append
    def H(t): p(''); p('='*W); p(t); p('='*W); p('')
    return o,p,H
o,p,H=mk(); head(o,1,'HOW TO ANSWER, THE QUESTIONS, THE LABELS AND THE ANSWER FORM')
p(w(f'Prepared by: Claude (D-74, M4). {STATE}The three parts are one sheet and come together; nothing follows later.'))
p(w(f'Source: A14_AUDIT_2026-12-25.md, as committed in algocore_system main {COMMIT} (SHA-256 {SHA8}...). It describes the old system at 970aabf3. Working material, not committed (D-17).'))
p(''); p(w(f'What the sheet holds: {len(ISS)} findings in {len(G)} groups (parts 2 and 3), {len(Q)} questions, {len(KD)} contested labels, {len(UNK)} items that cannot be established and {len(R)} points about the records (this part).'))
H('1. HOW TO ANSWER (this is all you need to do)')
p('A. Parts 2 and 3: eight groups of findings. For each group give one treatment:')
p('     T1 - Agree, and carry the findings forward as an input to the design of the new system (Phase 2).')
p('     T2 - Agree, but do not carry them forward.')
p('     T3 - Leave the treatment OPEN.')
p(w('One answer for all is fine ("T1 for all groups"). To treat one finding differently, write its ID and the treatment you want for it.','   '))
p(w('B. Section 2 of this part: two questions. Pick one of the choices, answer in your own words, or say OPEN. You said on 23-Dec-2026 that you prefer to answer the questions of A01 to A20 together in Phase 2; OPEN is a full answer.','','   '))
p(w('C. Section 3 of this part: the label KNOWN DEFECT, twice. Say Reading 1, Reading 2 or OPEN. OPEN is a full answer.','','   '))
p('D. Section 4 of this part: nothing to answer.')
p('E. Section 5 of this part: two points about our own records. Pick one of the choices, or say OPEN.')
p('Use the short form in section 8. Nothing is preselected.'); p('')
p(w('Nothing here repairs the old system, and nothing becomes a requirement of the new one by your answers. A treatment is your agreement on what happens with the finding; it does not finally accept the finding or its interpretation, and it changes no AUDIT result, label, owner or count, and no earlier topic\'s record.'))
p(''); p('The eight groups')
for n,(g,t,q,F) in enumerate(G): p(w(f'{g:<4}{t}: {len(F)} findings'+(f' (question {q})' if q else '')+f'; part {2 if n<4 else 3}','  ','      '))
p(''); p('Words used in all parts')
for a,b in [('severity','how serious an alert is. The old system has four steps: INFO, WARNING (or WARN), ERROR and CRITICAL.'),
 ('notifier','the part of the old system that sends a message by Telegram (`alerts/telegram_notifier.py`). For a critical alert it first writes an alert file. When Telegram does not take a critical alert of the trading program, it also tries an e-mail of its own.'),
 ('alert file','a small file with one alert, kept for the watcher. The old texts call it a sentinel. The watcher marks it as delivered or as failed.'),
 ('watcher','a program of its own (`scripts/alert_watcher.py`) that looks for waiting alert files about once a minute and sends them by e-mail; after a refused sign-in at the mail server it uses Telegram.'),
 ('round','one such look of the watcher; for the square-off, one of its runs of 15:03 and 15:06.'),
 ('failed-alerts log','the file in which the notifier notes the text of an ERROR or CRITICAL alert that Telegram did not take.'),
 ('accepted','a provider (Telegram or the mail server) took the message. Whether a person received or read it is another matter and is not known for the old system.'),
 ('square-off','the closing of the intraday positions, declared for 15:03 to 15:09; the evening square-off of 15:17 comes after it (topic A12).'),
 ('square-off notices','the messages about the square-off, by e-mail and Telegram, with a self-test at the start of the trading program and one at 15:01 (`alerts/mis_squareoff_notifier.py`).'),
 ('trading program','the main program of the old system, which takes the signals and places the orders.'),
 ('kill','the brake of the old system: a soft kill blocks new entries, a hard kill also closes the positions (topic A13).'),
 ('protective order','the standing order at the broker that guards a position (topic A11).'),
 ('reconciler','the part that compares the system\'s trades with the broker\'s (topic A12).'),
 ('job','a program that is declared for a fixed time (topic A16). A declared time is no proof that something ran.'),
 ('canary, liveness probe, log watchman','three programs that watch the system: a daily test of the ways of alerting, a check that the trading program runs during market hours, and a reader of the log that asks a language model (topic A15).'),
 ('cron officer, system manager, morning check','programs that report on the jobs, on the whole system and, before the market opens, on the readiness (topics A16, A15 and A20).'),
 ('locked decision, locked rule','a decision that the old project wrote down as fixed. Like every text of the old system it is HISTORICAL.'),
 ('minor, latent','the AUDIT\'s words (its section 1.6). Minor: the case changes no order, exit, close, stored status, capital figure or alert. Latent: it needs an input, a configuration, a wiring or a machine other than the committed or documented one.')]:
    p(w(f'{a}: {b}','  - ','    '))
p('')
p(w('Each finding is a short text in plain words, then its effect, then its result exactly as the AUDIT records it. The full record with code lines, sources and owner is in the AUDIT under the same ID (SV: section 5.2, DV: 6.2, WT: 7.2, OW: 8.2, NC: 9.2, JN: 10.2, TE: 11.2); where the short text and the AUDIT differ, the AUDIT counts. Whether any of these cases happened in live use is UNKNOWN / NOT ESTABLISHED, because no log, alert file or mailbox of the machine is in the project and the machine no longer exists.'))
H('2. THE TWO QUESTIONS')
p(w('The question texts are the AUDIT\'s (section 14.1), word for word. They ask what was meant in the old system. Your answer is recorded as your statement, not as proof of what ran. The suggestions under each question are for the new system only (Phase 2 input, not approved) and answer no question about the old one.'))
for q in Q:
    rec,g,old,ch,sug=Q[q]
    m=re.search(r'- \*\*'+q+r' \((.*?)\)\.\*\* (.*?)\n',s141+'\n'); assert m and re.findall(X,m[1])==rec,q
    p(''); p(f'{q}   Record: {", ".join(rec)}   Group: {g}'); p(w('"'+m[2].replace('`','')+'"','  ')); p(w(old,'  '))
    p('  Your choice (or your own words):'); p(w(ch.replace(' / ','  /  '),'    ')); p('  Answer: ______________________________________________')
    p(w('Claude\'s suggestion for the new system: '+sug,'  ','    '))
    p(w('ChatGPT\'s suggestion for the new system: '+(CQ[q] if CQ else PH),'  ','    '))
    if CQ: p('    '+CF)
p(''); p(w('Section 8.1 of the AUDIT lists the 22 places one by one.','  '))
H('3. THE LABEL "KNOWN DEFECT": TWO CONTESTED READINGS')
p(w(f'The label is given only when four conditions of the A01 AUDIT (section 1.6) all hold. It changes neither the finding nor its treatment. The AUDIT gives it provisionally to {len(prov)} records ({", ".join(prov)}); there is nothing to answer on these. For two other records the rule can be read in two ways; the AUDIT states both and takes no side, and no recommendation is made here. Reading 1 is the one without the label, Reading 2 the one with it.'))
for k,i,t,r1,r2 in KD:
    p(''); p(w(f'{k}  {i} ({grp[i]}): {t}','  ','        ')); p(w('Reading 1 (no label): '+r1,'        ','           ')); p(w('Reading 2 (label): '+r2,'        ','           '))
    p('        Your answer (Reading 1 / Reading 2 / OPEN): ______')
H('4. THE FIVE ITEMS THAT CANNOT BE ESTABLISHED (not findings; no treatment; nothing to answer)')
for i in UNK: p(w(f'{i}  {U[i]}','  ','         '))
p(''); p(w('They stay UNKNOWN / NOT ESTABLISHED, because no log, alert file or mailbox of the machine is in the project and the machine no longer exists. No recollection is asked for.'))
H('5. TWO POINTS ABOUT OUR OWN RECORDS')
for r in R:
    p(w(f'{r}   {R[r][0]}','','      ')); p(w('Your choice: '+R[r][1].replace(' / ','  /  '),'      ','        ')); p('      Answer: ______________________________________________')
    p(w('ChatGPT\'s advice: '+(CR[r] if CR else PH),'      ','        ')); p('')
o.pop()
H('6. LEFT OPEN OR NOT ASKED HERE')
p(w('Eleven conflicts of the old texts stay open without a question of their own. The AUDIT chooses no side (its section 14.3). Each stands under its finding in part 2 or 3 with the words "Left open". There is nothing to answer on the conflicts themselves (R-1 asks only how they are kept); if you want to say something on one of them, write its number (IC-..) and your words, and they are recorded as your statement.','  - ','    '))
for c,i,x in sorted(ALLIC): p(w(f'{c} ({i}): {x}','      ','             '))
for l in [f'{len(OPENI)} entries of the Open Issues Register whose owner field names A14 stand there from earlier topics and are not asked again; each keeps its status and owner: '+', '.join(OPENI)+'. The AUDIT, section 4.3, says what A14\'s files do on each.',
 'Of the 20 conflicts the other nine are not put to you as open: two carry the questions Q-01 and Q-02 (IC-03 and IC-14), in five a later text names the change itself and the code follows it (IC-04, IC-06, IC-09, IC-15 and IC-20), and two stand with other records (IC-11 with DV-10, IC-16 with A03 H-14).',
 'What the switch does to the critical alerts of the notifier (A03 E-01) and place 7 of the 22 places (A10 AS-08) keep their records; SV-04 and OW-01 name them and do not count them again.',
 'The programs that send the messages belong to their own topics: among others the signal to A06, the orders to A10, the protective orders to A11, the square-off and the reconciler to A12, the kill to A13, the canary and the other watching programs to A15, the jobs to A16, the morning check to A20. A14 holds how a message is sent, recorded and kept.',
 'Whether a person received any alert is not decided here: the old texts contradict each other (IC-11), and the item stands in section 4 (DV-10).',
 'Nothing here asks about an exposed credential, and none was looked for (D-07). No address, chat number or name stands in the sheet.',
 'The 50 matches, the inherited items and the points handed to other topics keep their records and owners.',
 'The notes on the STUDY (AUDIT, section 12) wait for the reconciled topic record.']: p(w(l,'  - ','    '))
H('7. WHAT HAPPENS WITH YOUR ANSWERS')
for l in ['Claude reads them back to you once, exactly as given. Nothing is recorded before you confirm.',
 f'Then the register change is prepared: in the Audit Findings Register one line for each of the {len(REG)} records, with the group\'s treatment repeated for each finding; in the Open Issues Register one entry for each question or reading that you leave OPEN and each finding or group that you leave T3, and entries for the eleven conflicts only if you choose so in R-1. ChatGPT reviews its exact diff and you approve the commit separately.',
 'Any effect of an answer on a record is settled in the reconciled topic record, after ChatGPT\'s review.']: p(w(l,'  - ','    '))
H('8. SHORT ANSWER FORM (copy, fill in, send)')
p('Treatments: T1 / T2 / T3 for all 8 groups: ____     Different for: ________________________________')
p('Q-01 __________   Q-02 __________'); p('KD-1 ____   KD-2 ____'); p('R-1 __________   R-2 __________'); p(''); p('END OF PART 1')
P=[o]
for n,(a,b) in ((2,(0,4)),(3,(4,8))):
    o,p,H=mk(); GG=G[a:b]; head(o,n,f'FINDINGS, GROUPS {GG[0][0]} TO {GG[-1][0]} ({sum(len(g[3]) for g in GG)} OF THE {len(ISS)})')
    p(w(f'Prepared by: Claude (D-74, M4). {STATE}How to answer, the words used and the answer form: part 1. Each group gets one treatment (T1 carry forward, T2 do not carry forward, T3 OPEN); every finding stands on its own.'))
    p(w('The recommendations are for the new system only (Phase 2 inputs, carried forward, not approved). They choose no history and no design.'))
    for g,t,q,F in GG:
        p(''); p('-'*W); p(f'{g} - {t}'); p(f'      {len(F)} findings'+(f'; question {q}' if q else '')); p('-'*W)
        for i,x,e in F:
            r=REG[i]['res']+(f' [{kdn[i]}]' if i in kdn else '')
            p(w(f'{i}  {x}','  ','         ')); p(w(f'Effect: {e}','         '))
            for c,y in IC.get(i,[]): p(w(f'Left open ({c}): {y}','         '))
            p(w(f'AUDIT result: {r}.','         ')); p('')
        p('  Claude\'s recommendation (for the new system only)'); p(w(REC[g],'    '))
        p('  ChatGPT\'s recommendation (for the new system only)')
        if CG: p(w(CG[g],'    ')); p('    '+CF)
        else: p('    '+PH)
        p(f'  Rama\'s treatment for {g} (T1 / T2 / T3): ______    Treated differently (ID and treatment): ____________')
        p(w('Covers: '+', '.join(f[0] for f in F),'  ','          '))
    p(''); p(f'END OF PART {n}'); P.append(o)
os.makedirs(OUTD,exist_ok=True)
for f,x in zip(FN,P): open(os.path.join(OUTD,f),'w',encoding='utf-8').write('\n'.join(x)+'\n')
pl={f[0]:(f[1],f[2]) for g in G for f in g[3]}
T=['A14 COMBINED ISSUE SHEET - TRACE TABLE FOR CHATGPT\'S REVIEW (not for Rama)',f'Date: {DATE}',w(f'For each of the {len(REG)} records: the AUDIT\'s own title, result and owner (section 15, as committed in {COMMIT}) and the sheet\'s plain text, side by side; then the AUDIT\'s text of the contested readings (section 14.2).'),'']
for i in REG:
    T.append(f'{i} | {grp.get(i,"part 1, section 4")} | {REG[i]["res"]}'); T.append(w(REG[i]['title'].replace('`',''),'  AUDIT: ','         ')); T.append(w(REG[i]['own'].replace('`',''),'  OWNER: ','         '))
    T.append(w((pl[i][0]+' // '+pl[i][1]) if i in pl else U[i],'  SHEET: ','         '))
    for c,y in IC.get(i,[]): T.append(w(f'{c}: {y}','  LEFT OPEN: ','         '))
    T.append('')
for l in s142.splitlines():
    if l.startswith('- **KD-'): T.append(w('AUDIT 14.2: '+l[2:].replace('**',''),'  ','         '))
T.append(''); T.append(w(f'SUMMARY: records {len(REG)}; ISSUE {len(ISS)} (each in exactly one group); UNKNOWN / NOT ESTABLISHED {len(UNK)}; groups {len(G)} ('+', '.join(str(len(g[3])) for g in G)+f'); KNOWN DEFECT (provisional) {len(prov)}, contested {len(con)}; minor {sum("minor" in REG[i]["res"] for i in ISS)}, latent {sum("latent" in REG[i]["res"] for i in ISS)}; questions {len(Q)}; open items not asked again {len(OPENI)}; conflicts shown as left open {len(ALLIC)}; points about the records {len(R)}')); T.append('END')
open(os.path.join(OUTD,f'A14_COMBINED_ISSUE_SHEET_TRACE_TABLE_FOR_CHATGPT_{D}.txt'),'w',encoding='utf-8').write('\n'.join(T)+'\n')
print(T[-2]); print('max width',max(len(y) for z in P+[T] for x in z for y in x.split('\n')),'lines',[len('\n'.join(x).split('\n')) for x in P+[T]],'chars',[len('\n'.join(x))+1 for x in P+[T]])
