import re,sys,textwrap,collections
import ex; from data import G,REC,Q,KD
from recs import CG
DATE,OUT=sys.argv[1],sys.argv[2]
A=open('/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A12_END_OF_DAY_SQUARE_OFF_CLOSURE_AND_RECONCILIATION/A12_AUDIT_2026-12-21.md',encoding='utf-8').read()
s12=A[A.index('\n## 12. '):A.index('\n## 13. ')]
REG=collections.OrderedDict()
for l in s12.splitlines():
    m=re.match(r'\| ((?:AM|EQ|AR|EJ)-\d\d) \|',l)
    if m:
        c=[x.strip() for x in re.split(r'(?<!\\)\|',l)[1:-1]]; REG[c[0]]=dict(title=c[2],res=c[3],own=c[5],rama=c[6])
ISS=[i for i in REG if REG[i]['res'].startswith('ISSUE')]; UNK=[i for i in REG if REG[i]['res'].startswith('UNKNOWN')]
ids=[f[0] for g in G for f in g[3]]
assert len(REG)==97 and len(ISS)==92 and len(UNK)==5
assert sorted(ids)==sorted(ISS) and len(set(ids))==92,(set(ISS)^set(ids))
con=[i for i in ISS if 'contested' in REG[i]['res']]; giv=[i for i in ISS if 'KNOWN DEFECT (provisional)' in REG[i]['res'] and i!='EJ-04']
assert sorted(con)==sorted(k[1] for k in KD) and len(giv)==4,(con,giv)
ofr=[i for i in REG if 'OPEN FOR RAMA' in REG[i]['res']+REG[i]['rama']]
grp={f[0]:g[0] for g in G for f in g[3]}; kdn={k[1]:k[0] for k in KD}
for t in ('AM','EQ','AR','EJ'):
    pass
W=112
def w(t,i='',s=None): return textwrap.fill(t,W,initial_indent=i,subsequent_indent=i if s is None else s,break_long_words=False,break_on_hyphens=False)
o=[]; p=o.append
def H(t): p(''); p('='*W); p(t); p('='*W); p('')
SEC={'AM':'5.3','EQ':'6.3','AR':'7.3','EJ':'8.3'}
p('TRADING_SYSTEM-v2_redesign (algocore_system)')
p('A12 (END OF DAY, SQUARE-OFF, CLOSURE AND RECONCILIATION): THE ONE COMBINED ISSUE SHEET, FOR RAMA')
p('92 findings in 14 groups, 5 questions, 9 contested readings, 5 items that cannot be established')
p(f'Date: {DATE} (checked)')
p(w('Prepared by: Claude (D-61, M4, clarification 4). Revision 1: ChatGPT reviewed the first version on 22-Dec-2026 (PASS, no correction) and its 14 recommendations are added in section 3, word for word. Nothing else changed.'))
p(w('Source: A12_AUDIT_2026-12-21.md, Revision 2, as committed in algocore_system main b5fb9a17 (SHA-256 7c04c6a7...). It describes the old system at 970aabf3. Working material, not committed (D-17).'))
H('1. HOW TO ANSWER (this is all you need to do)')
p(w('A. Section 2: five questions. Pick one of the choices, answer in your own words, or say OPEN.'))
p(w('B. Section 3: fourteen groups of findings. For each group give one treatment:'))
p('     T1 - Agree, and carry the findings forward as an input to the design of the new system (Phase 2).')
p('     T2 - Agree, but do not carry them forward.')
p('     T3 - Leave the treatment OPEN.')
p(w('One answer for all is fine ("T1 for all groups"). To treat one finding differently, write its ID and the treatment you want for it.','   '))
p(w('C. Section 4: the label KNOWN DEFECT. Say Reading 1, Reading 2 or OPEN. Leaving all of them OPEN is a full answer.'))
p(w('D. Section 5: nothing to decide. Tell us only if you remember something or still have a log.'))
p('')
p(w('Nothing here repairs the old system, and nothing becomes a requirement of the new one by your answers. A treatment covers the ISSUE part of a finding only; it changes no AUDIT result, label, count or earlier topic\'s record. Nothing is preselected.'))
p('')
p('Words used')
for a,b in [('MIS / CNC','intraday / delivery product at the broker.'),
 ('MIS square-off','the two passes at 15:03 and 15:06, with the cutoff 15:09 (orders/mis_autosquareoff.py).'),
 ('15:17 square-off','the end-of-day run (orders/eod_squareoff.py). "Early square-off" is the same run started by a daily-loss breach (fire_now).'),
 ('reconciler','the part that compares the broker with the system\'s records every 15 seconds (orders/order_reconciler.py).'),
 ('soft kill / hard kill','stop new trades / stop everything and close positions.'),
 ('GTT','the broker\'s stored order that protects a delivery position overnight.'),
 ('minor, latent','the AUDIT\'s words (its section 1.6). Minor: no order, close, stored status, capital figure or alert changes. Latent: it needs a setting, wiring or broker answer other than the committed or established one.')]:
    p(w(f'{a}: {b}','  - ','    '))
p('')
p(w('Each finding below is one line in plain words, then its effect, then its result exactly as the AUDIT records it. The full record with code lines and sources is in the AUDIT under the same ID (AM: section 5.3, EQ: 6.3, AR: 7.3, EJ: 8.3); where the short line and the AUDIT differ, the AUDIT counts. Whether any of these cases happened in live trading is UNKNOWN / NOT ESTABLISHED: no production log or database survives.'))
H('2. THE FIVE QUESTIONS')
p(w('The question texts are the AUDIT\'s (section 11.1), word for word. Your answer is recorded as your statement of what you want or meant, not as proof of what ran. Claude\'s view for the new system stands with the group named, not here.'))
s11=A[A.index('### 11.1 '):A.index('### 11.2 ')]
for q,rec,g,old,ch in Q:
    m=re.search(r'\*\*'+q+r'\*\* \((.*?)\): (.*)',s11); assert m,q
    p(''); p(f'{q}   Records: {rec}   Group: {g}')
    p(w('"'+m[2]+'"','  ')); p(w(old,'  '))
    p('  Your choice (or your own words):')
    for c in ch: p('    '+c)
    p('  Answer: ______________________________________________')
H('3. THE 92 FINDINGS IN 14 GROUPS (one treatment per group; every finding on its own line)')
p(w('The considerations are for the new system only (Phase 2 inputs, carried forward, not approved). They choose no history and no design.'))
for g,t,q,F in G:
    p(''); p('-'*W); p(f'{g} - {t}'); p(f'      {len(F)} findings'+(f'; question {q}' if q else '')); p('-'*W)
    for i,a,b in F:
        r=REG[i]['res']+(f' [{kdn[i]}]' if i in kdn else '')
        p(w(f'{i}  {a}','  ','         ')); p(w(f'Effect: {b}','         ')); p(w(f'AUDIT result: {r}.','         ')); p('')
    p('  Claude\'s recommendation (for the new system only)'); p(w(REC[g],'    '))
    p('  ChatGPT\'s recommendation (for the new system only)'); p(w(CG[g][1],'    ')); p('    CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only.')
    p(f'  Rama\'s treatment for {g} (T1 / T2 / T3): ______    Treated differently (ID and treatment): ____________')
    p(w('Covers: '+', '.join(f[0] for f in F),'  ','          '))
H('4. THE LABEL "KNOWN DEFECT"')
p(w('The label is given only when four conditions of the A01 AUDIT (section 1.6) all hold. It changes neither the finding nor its treatment; all 13 records below are findings either way.'))
p('')
p('KD-0  Given for four records (provisional; ChatGPT\'s step-7 review kept them):')
for i in giv: p(w(f'{i} ({grp[i]})','        '))
p('      Your answer (agree / disagree with which / OPEN): ______'); p('')
p(w('Nine more are contested: the rule can be read in two ways. The AUDIT applies Reading 1 and does not give the label. No recommendation is made.')); p('')
def kl(c):
    for k,i,t,cl,_ in KD:
        if cl==c: p(w(f'{k}  {i} ({grp[i]}): {t}','      ','            ')); p('            Your answer (Reading 1 / Reading 2 / OPEN): ______')
p(w('Point A - the fault shows only when a second event falls into a short time window.'))
p(w('Reading 1: a fault that needs such a coincidence does not happen every time, so it is not a known defect.','   ','      '))
p(w('Reading 2: once the event has fallen into that window the code fails every time, so it is a known defect.','   ','      ')); kl('A'); p('')
p(w('Point B - the code or its sources name the case, but that it really arises is known only from old legacy notes, or no occurrence is on record.'))
p(w('Reading 1: that is not enough to say that the case arises, so it is not a known defect.','   ','      '))
p(w('Reading 2: it is enough that the code or its sources name the case, so it is a known defect.','   ','      ')); kl('B'); p('')
p('Point C and point D - what the old texts mean by the case.')
for k,i,t,cl,txt in KD:
    if cl in 'CD':
        p(w(f'{k}  {i} ({grp[i]}): {t}','      ','            '))
        for l in txt.split('\n'): p(w(l.strip(),'            ','               '))
        p('            Your answer (Reading 1 / Reading 2 / OPEN): ______')
H('5. THE FIVE ITEMS THAT CANNOT BE ESTABLISHED (not findings; no treatment)')
U={'AM-10':'which closing time the broker applied to MIS positions of closing-auction stocks in 2026. It is asked in Q-02; your answer there is about the schedule you want.',
'AM-12':'whether the MIS square-off ever placed or filled an exit, and whether its CRITICAL alerts reached you.',
'EQ-22':'on which days the 15:17 square-off ran, with what result.',
'AR-24':'whether the reconciler\'s cases ever occurred.',
'EJ-13':'how the evening jobs and the next-day start really ran.'}
assert sorted(U)==sorted(UNK)
for i in UNK: p(w(f'{i}  {U[i]}','  ','         '))
p(''); p(w('They stay UNKNOWN / NOT ESTABLISHED. If you remember something or have a surviving log or database, say so here; a memory is recorded as your statement, not as evidence of what ran.'))
p('Optional remark: ______________________________________________')
H('6. NOT ASKED HERE')
for l in ['Open Issues Register A11-03 (who follows the exits that A12 places; EQ-17 and EJ-11): you answered OPEN on 17-Dec-2026. It stays OPEN and is not asked again.',
'EJ-07: whether the broker\'s "realised" figure is before or after charges stays an OPEN QUESTION for the broker\'s documentation.',
'The 54 matches, the 148 inherited items and the points handed to other topics keep their records and owners.',
'The 29 additions and corrections to the STUDY wait for the reconciled topic record (ChatGPT\'s step-7 review).']: p(w(l,'  - ','    '))
H('7. WHAT HAPPENS WITH YOUR ANSWERS')
for l in ['Claude reads them back to you once, exactly as given. Nothing is recorded before you confirm.',
'Then the register change is prepared: in the Audit Findings Register one line for each of the 97 records, with the group\'s treatment repeated for each finding; in the Open Issues Register one entry for each question or reading you leave OPEN and each finding or group you leave T3. ChatGPT reviews its exact diff and you approve the commit separately.',
'Any effect of an answer on a record is settled in the reconciled topic record, after ChatGPT\'s review.']: p(w(l,'  - ','    '))
H('8. SHORT ANSWER FORM (copy, fill in, send)')
p('Q-01 (a) ____ (b) ____ (c) ____     Q-02 ____     Q-03 (i) ____ (ii) ____'); p('Q-04 (a) ____ (b) ____     Q-05 (a) ____ (b) ____')
p('Treatments: T1 / T2 / T3 for all 14 groups: ____     Different for: ________________')
p('KD-0 ____     KD-1 ____ KD-2 ____ KD-3 ____ KD-4 ____ KD-5 ____ KD-6 ____ KD-7 ____ KD-8 ____ KD-9 ____')
p('Remark on section 5 (optional): ________________')
p(''); p('END')
open(OUT,'w',encoding='utf-8').write('\n'.join(o)+'\n')
# trace table for ChatGPT
pl={f[0]:(f[1],f[2]) for g in G for f in g[3]}
T=['A12 COMBINED ISSUE SHEET - TRACE TABLE FOR CHATGPT\'S REVIEW (not for Rama)',f'Date: {DATE}','For each of the 97 records: the AUDIT\'s own title and result (section 12, as committed) and the sheet\'s plain line, side by side.','']
for i in REG:
    T.append(f'{i} | {grp.get(i,"section 5")} | {REG[i]["res"]}'); T.append(w(REG[i]['title'].replace('`',''),'  AUDIT: ','         '))
    T.append(w((pl[i][0]+' // '+pl[i][1]) if i in pl else U[i],'  SHEET: ','         ')); T.append('')
T.append(f'SUMMARY: records {len(REG)}; ISSUE {len(ISS)} (each in exactly one group); UNKNOWN / NOT ESTABLISHED {len(UNK)}; groups {len(G)}; KNOWN DEFECT given {len(giv)}, contested {len(con)}; OPEN FOR RAMA in the result or Rama column: {", ".join(ofr)}')
open(sys.argv[3],'w',encoding='utf-8').write('\n'.join(T)+'\n')
print('records',len(REG),'issue',len(ISS),'unknown',len(UNK),'groups',[(g[0],len(g[3])) for g in G],'given',giv,'contested',len(con)); print('OFR',ofr); print('lines',len(o),'maxlen',max(len(x) for l in o for x in l.split('\n')))
