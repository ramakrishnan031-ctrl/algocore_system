"""make_request.py HH:MM : review request for Revision 4 of the A15 AUDIT; old and new wording taken from the exact diff."""
import difflib,hashlib,sys,textwrap
C='/home/user/a15/fixpkg/'; P=C+'package/'; DF='A15_AUDIT_REV4_EXACT_DIFF_FROM_02b0d615_2026-12-27.txt'
v=dict(l.strip().split('=',1) for l in open(C+'vars.sh')); R=lambda p: open(p,encoding='utf-8').read()
d=R(P+DF); assert hashlib.sha256(d.encode()).hexdigest()==v['DSHA']
for f in 'KF': assert R(C+f+'_rehearsal.txt').rstrip().endswith('RESULT: PASS')
assert '95 checks, PASS (0 failed)' in R(C+'K_rehearsal.txt')
W=lambda s: '\n'.join(textwrap.wrap(s,150,initial_indent='    ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False))
plus=[l[1:] for l in d.split('\n') if l.startswith('+') and not l.startswith('+++')]; minus=[l[1:] for l in d.split('\n') if l.startswith('-') and not l.startswith('---')]
assert (len(plus),len(minus))==(9,8)
def cut(ls,a,b):
    x=[l for l in ls if a in l]; assert len(x)==1,(a,len(x)); x=x[0]; i=x.index(a); return x[i:x.index(b,i)+len(b)]
g=lambda ls,s: next(l for l in ls if l.startswith(s))
tw_o=g(minus,'- **Actual behaviour:**'); tw_n=g(plus,'- **Actual behaviour:**'); r4=g(plus,'- **Revision 4'); lg_o=g(minus,'| `scripts/gemini'); lg_n=g(plus,'| `scripts/gemini'); nr_o=g(minus,'Not in a record'); nr_n=g(plus,'Not in a record')
st=cut(plus,'It was committed as DRAFT on 27-Dec-2026 (`02b0d615`)','approval of its commit. |')
au=cut(plus,"ChatGPT's reviews of 27-Dec-2026 did not pass its earlier versions and","section 20.1).")
rh=cut(plus,'Hundred-and-eighty-ninth version','No other entry or topic changed.')
ha=cut(plus,"Revision 4, 27-Dec-2026, after ChatGPT's check",'(section 20.1).'); hl=cut(plus,'Revision 4, 27-Dec-2026: the sentence','L328.')
t=f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A15 AUDIT, REVISION 4: THE CORRECTION OF TW-08, FOR CHATGPT'S REVIEW OF THE EXACT DIFF
Date: 27-Dec-2026, {sys.argv[1]} IST. From: Claude (Opus 5.6). For: ChatGPT, through Rama. Decision: Rama.
main is at 02b0d615 (PUSH VERIFIED by you on 27-Dec-2026).

1. WHAT IS ASKED
One verdict on the exact diff (file 2): PASS or NOT PASS. Rama gets the approval card only after your PASS. Nothing of it is on main.

2. YOUR POINT ON TW-08: APPLIED
You are right: TW-08 used the place of the excluded AI call. The sentence is removed. The clause on the broker went with it, as you asked to rely on
the due time, the heartbeat and the tower's time only. The fact that the check leaves no end mark stays: the tower accepts either sign, so the
finding needs it, and it is the program's own. The class (ISSUE, latent), the owner and all totals stay.
Old:
{W(tw_o)}
New:
{W(tw_n)}

3. TWO ERRORS THAT CLAUDE FOUND IN THE COVERAGE LEDGER WHILE CHECKING THE SAME BOUNDARY
3.1 Section 2.2 named wrong lines for the use of the AI's answer: L302-305. These belong to the program's own comparison, which is examined (CC-01).
The right lines are L317-319 and L328, as Claude's post-push report also said for the call. A program took only line numbers and names from the old
file to settle this; its text was not read again.
Old:
{W(lg_o)}
New:
{W(lg_n)}
3.2 Under the table of section 2.1, "All were read" also covered the function that calls the AI, which this AUDIT does not examine.
Old:
{W(nr_o)}
New:
{W(nr_n)}

4. THE OTHER CHANGED LINES
AUDIT, section 20.1, new entry:
{W(r4)}
AUDIT, revision history, added:
{W(ha)}
Coverage ledger, revision history, added:
{W(hl)}
Topic Completion Register (189th version), Status of A15, the changed end:
{W(st)}
Topic Completion Register, AUDIT field of A15, the changed sentence:
{W(au)}
Topic Completion Register, revision history, added:
{W(rh)}
The intent-sources file, the STUDY and the other registers do not change. There is no new decision.

5. CHECKS
- Every sentence of the AUDIT and its evidence files that names the AI or this program was looked at again. No other record uses the excluded part.
- 178 quotations against their lines, no difference; all line ranges and cited IDs exist; totals unchanged (ISSUE 35, UNKNOWN 7, MATCH 69).
- Validator on the tree of the proposed commit: 95 checks, PASS (0 failed). Identifier scan: 0 findings. The commit was rehearsed on a throwaway
  local copy: K0 to K9 and F0 to F6 PASS.

6. FILES AND THE PROPOSED COMMIT
1. this request (working material, not for main; D-17)
2. {DF} (the exact diff)
   SHA-256 {v['DSHA']}
   {len(d):,} characters, {d.count(chr(10))} lines. Most of its length is the register's one-line revision history, which git shows whole, old and new.
   If your view stops early, please reopen the file from there; sections 2 to 4 above hold the wording of every change.
Base {v['BASE']}; tree after the commit {v['TREE']}.
Three files, all modified: A15_AUDIT_2026-12-27.md, A15_AUDIT_COVERAGE_LEDGER_2026-12-27.md, TOPIC_COMPLETION_REGISTER_2026-11-04.md.
9 insertions, 8 deletions. Commit message, word for word:
-----
{R(C+'tools/MESSAGE.txt').rstrip()}
-----

7. NEXT
After your PASS and Rama's approval: commit, push, check from a fresh clone, report for your PUSH VERIFIED. Then the one combined issue sheet, which
you review before Rama gets it. Sources: no change.
Please reply to Rama with one .txt file for Claude.
END
"""
bad=[l for l in t.split('\n') if len(l)>155]; print('long',len(bad),bad[:2],len(t),'characters')
open(P+'A15_AUDIT_REV4_REVIEW_REQUEST_FOR_CHATGPT_2026-12-27.txt','w',encoding='utf-8').write(t)
