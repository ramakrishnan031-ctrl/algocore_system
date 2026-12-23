import sys,textwrap
sys.path.insert(0,'/home/user/a13_work/sheet')
from data import G,KD,U
W=112; o=[]; p=o.append
def w(t,i='',s=None): p(textwrap.fill(t,W,initial_indent=i,subsequent_indent=i if s is None else s,break_long_words=False,break_on_hyphens=False))
def H(t): p(''); p('='*W); p(t); p('='*W); p('')
ids={g[0]:[f[0] for f in g[3]] for g in G}; assert sum(map(len,ids.values()))==48
p('TRADING_SYSTEM-v2_redesign (algocore_system)')
p("A13 STEP 8 (D-65, M4): READ-BACK OF RAMA'S ANSWERS TO THE COMBINED ISSUE SHEET, FOR RAMA'S CONFIRMATION")
p(f'Date: 23-Dec-2026, {sys.argv[1]} IST'); p('Prepared by: Claude')
p('Status: working material (D-17: not committed). Nothing is recorded in a register yet.')
w("What you answered: A13_COMBINED_ISSUE_SHEET_FOR_RAMA_FINAL_2026-12-23.txt (SHA-256 0e4c712d...). Your answers: A13_REPLY_TO_CLAUDE_RAMA_ANSWERS_2026-12-23.txt (e4f39a0d...), prepared by ChatGPT on your word and sent by you at 08:52 IST, with two screenshots of that chat.")
H('1. THE THREE QUESTIONS: ALL OPEN')
for l in ['Q-01 (restart after an emergency kill with open positions; RV-07): OPEN','Q-02 (whether the report was a condition of your decision of 20-Jun-2026; RV-01, RV-15): OPEN',"Q-03 (whether an operator's kill inside the running system was still wanted; BK-04, RV-14): OPEN"]: w(l,'  ','        ')
p(''); w('Your reason, as recorded: you prefer to answer the historical questions of A01 to A20 together in Phase 2. OPEN is deliberate, not overlooked and not incomplete. No answer, wish or legacy intent of yours is inferred.','  ')
H('2. THE THREE CONTESTED "KNOWN DEFECT" READINGS: ALL OPEN')
for k in KD: p(f'  {k[0]} ({k[1]}): OPEN')
p(''); w('Neither reading is chosen; no label is given; the three stay findings.','  ')
H('3. THE TREATMENTS: T1 FOR ALL 11 GROUPS')
for g,t,q,F in G: w(f'{g:<4} T1  {t} ({len(F)}): '+', '.join(ids[g]),'  ','           ')
p(''); w("48 findings, each once, all T1: agreed, and carried forward as inputs to Phase 2. You accept ChatGPT's recommendation of each group as a Phase 2 consideration. That approves no requirement, no design and no work.",'  ')
H('4. ONE POINT TO CHECK: KE-14')
w('KE-14 (minor, group G11) reads: "Ten texts of the kill switch\'s own code do not describe what the code does." Your answer file says T1 for the whole of G11. The table in ChatGPT\'s chat, just before your words "ChatGPT suggestion is accepted", suggested T1 for G11 "except KE-14: T2".','  ')
p(''); w('Read back here as your file says it: KE-14 = T1. If you meant ChatGPT\'s table, KE-14 becomes T2 (agreed, not carried forward), and the totals become 47 T1 and 1 T2.','  ')
H('5. THE SUGGESTIONS FOR THE FUTURE SYSTEM ON Q-01, Q-02 AND Q-03')
w("Section 4 of your answer file holds one ChatGPT suggestion for each question. Each is recorded word for word with its question, marked as a Phase 2 consideration, not approved. None of them answers the historical question.",'  ')
H('6. THE THREE ITEMS THAT CANNOT BE ESTABLISHED')
w(', '.join(U)+' stay UNKNOWN / NOT ESTABLISHED, without a treatment.','  ')
H('7. HOW IT WILL BE RECORDED, AFTER YOUR CONFIRMATION')
for l in ['Audit Findings Register: a new A13 section with 51 lines (48 findings with their treatment, status AGREED; 3 UNKNOWN / NOT ESTABLISHED), and ChatGPT\'s 11 recommendations word for word, marked "CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only".',
 'Open Issues Register: six new entries, all OPEN: A13-01 to A13-03 for Q-01 to Q-03, A13-04 to A13-06 for KD-1 to KD-3.',
 'Topic Completion Register: A13\'s entry brought up to date; A13 stays IN PROGRESS.',
 'Not changed: every AUDIT result, label, owner and count, every earlier topic\'s record, and the Decision Register, because no open item is closed and no design is decided.',
 'Your preference for A01 to A20 is quoted with the A13 entries. In A14 to A20 the questions will still be listed, so that none is lost, and "OPEN" stays a full answer.']: w(l,'  - ','    ')
H('8. WHAT HAPPENS NEXT')
w('After you confirm, ChatGPT reviews the exact register change. Nothing is committed before ChatGPT has passed it and you have separately approved the commit. Main is unchanged at 8ff645b0.','  ')
p(''); p('END'); open(sys.argv[2],'w',encoding='utf8').write('\n'.join(o)+'\n')
