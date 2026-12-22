import re
def sub(p,prs):
    t=open(p,encoding='utf8').read()
    for a,b in prs:
        assert t.count(a)==1,(p,t.count(a),a[:100]); t=t.replace(a,b)
    open(p,'w',encoding='utf8').write(t)
sub('audit/ic/ic.txt',[('the choice of 25-Jul-2026 of a trigger inside the process, and the screen','the choice of a trigger inside the process (recorded on 25-Jul-2026), and the screen'),
 ('F2 "DROPPED" (25-Jul-2026, the same day)','F2 "DROPPED" (25-Jul-2026)')])
t=open('audit/ic/ic.txt',encoding='utf8').read().rstrip('\n'); assert 'IC-21' not in t
t+='\nIC-21 | Rama\'s requirement of 06-Aug-2026 (a halt at the loss limit "should apply only to the affected pipeline") and the target architecture of 04-Aug-2026 against the answer written down on 06-Aug-2026 ("keep the kill portfolio-wide", the question left open) and the rule and configuration of 22-Aug-2026 (the breaker "stays global") (IS-255, IS-276, IS-278; IS-255, IS-277, IS-052) | how far the daily-loss kill reaches | BK\n'
open('audit/ic/ic.txt','w',encoding='utf8').write(t)
sub('audit/tpl/rama.txt',[('25-Jul-2026 | F2, the operator\'s kill of the running system: first the choice of a trigger inside the process, then, on the same day, the drop','25-Jul-2026 | F2, the operator\'s kill of the running system: first the choice of a trigger inside the process (its day is not stated), then, on 25-Jul-2026, the drop'),
 ('06-Aug-2026 | a halt for the largest loss should apply only to the affected pipeline; the answer is a gate for entries beside a kill that stays for the whole portfolio | IS-255 | BK-32','04-Aug-2026 | the target architecture: two independent pipelines that share, among others, the existence of the kill switch (as the legacy register gives it) | IS-276 | BK-12\n06-Aug-2026 | a halt at the loss limit should apply only to the affected pipeline; the answer written beside it is a gate for entries and a kill that stays for the whole portfolio; the question was left open | IS-255, IS-278 | BK-12')])
sub('audit/tpl/is_tpl.md',[('(the ones that A13 cites as sources: IS-180 to IS-191)','(the rows IS-180 to IS-191 give the register lines of a part of them)')])
sub('audit/tpl/inh_r.txt',[('A09 FL-10 | BK-32, RV-13','A09 FL-10 | BK-08, BK-12, BK-32, RV-13'),('A09 LR-05 | BK-34','A09 LR-05 | BK-34, RV-04'),('A01-19 | RV-04','A01-19 | RV-04, RV-35'),('A04-27 | BK-09','A04-27 | BK-09, BK-43'),('A04-32 | KE-13','A04-32 | KE-08, KE-13')])
sub('audit/tpl/comp.txt',[('BK-10 |','BK-12 | `capital/fund_manager.py`; `main.py` (callback); `capital/risk_engine.py`\nBK-10 |')])
sub('audit/tpl/points.txt',[('TB-P05 | BK-02, BK-32, RV-13','TB-P05 | BK-02, BK-12, BK-32, RV-13')])
q=open('audit/tpl/questions.txt',encoding='utf8').read(); print([l for l in q.split('\n') if re.match(r'(2|5|7|8|11|25) \|',l)])
sub('audit/tpl/questions.txt',[('BK-01, BK-03, BK-04, BK-11, RV-04;','BK-01, BK-03, BK-04, BK-11, BK-12, RV-04;'),('IC-01 to IC-20','IC-01 to IC-21')])
sub('audit/tpl/audit_tpl.md',[
 ('A15: the health page and the metrics show the stored row, which can differ from the state in force (KE-48); a reader of the clears, if one is wanted (KE-17). A14: messages for the clears and for a spared delivery position without a trigger, if wanted (KE-17, KE-21). A10, A12: the recovery of an entry in flight, if it is ever wired (KE-22). A12: none new otherwise.',
  'A01: the start\'s check for a kill switch (KE-23). A03: the unreadable row (KE-06), the event types without a writer (KE-17). A10, A12: the recovery of an entry in flight, if it is ever wired (KE-22). A11: the trigger of a spared delivery position (KE-21), the legs that the flatten\'s cancel does not reach (KE-11). A12: check 2 as the only cover after a kill (KE-07), the booking of the flatten\'s closes (KE-20). A14: messages for the clears and for a spared delivery position without a trigger, if wanted (KE-17, KE-21). A15: the health page and the metrics show the stored row, which can differ from the state in force (KE-48); an evaluation of the clears, if one is wanted (KE-17).'),
 ('A05: the feed that nothing uses (BK-11). A09: the callback that is not given (BK-07). A14: the texts and the missing message (BK-02, BK-07, BK-08). A15: the evening script and the control screen (BK-03, BK-04). A16: when the evening script runs (BK-03).',
  'A04: the stop of the order monitor beside a HARD_KILL and the session (BK-01, BK-06). A05: the feed whose loss stops the entries (BK-11). A09: the callback that is not given (BK-07); the figure and the limit of the daily loss for two books (BK-12). A09, A10: a commit, a write or a protection that fails while the kill cannot be stored (BK-08). A14: the texts and the missing message (BK-02, BK-07, BK-08). A15: the evening script, the control screen, the later readers of the log (BK-03, BK-04, BK-07). A16: when the evening script runs (BK-03).'),
 ('A17: the unit and the deployment script (RV-04, RV-08, RV-16).','A17: the unit (RV-04) and what was installed (RV-16).'),
 ('| the kill for a feed that nothing uses (LF-05) | BK-11 |','| the kill for a feed to which nothing is subscribed at a start (LF-05, LF-17) | BK-11 |'),
 ('the callback that the fund manager is not given (A09); the recovery of an entry in flight (A10) | BK-08, BK-07, KE-22 |','the callback that the fund manager is not given, the figure and the limit of the daily loss for two books, the reset of the day\'s sum (A09 FL-10); the recovery of an entry in flight (A10) | BK-08, BK-07, BK-12, KE-22, RV-13 |'),
 ('| A17 | the unit\'s restarts and `resume.sh` as a deployed script; what was installed | RV-04, RV-08, RV-16 |','| A17 | the unit\'s restarts; what was installed | RV-04, RV-16 |'),
 ('- **One statement is wrong in its second half:** KW-S028 says','- **Two statements are wrong in one part.** KW-S028 says'),
 ('The check tests the object in `main.py`, not the engine (KE-23).','The check tests the object in `main.py`, not the engine (KE-23). RR-S102 says that the stored field "classification" is used by nothing. The dashboard\'s audit screen shows it, with the former state and reason; no code evaluates it (KE-17, RV-15).'),
 ('RV-13 names them all.','RV-13 names those that were found.'),
 ('- **One statement needs its condition:** RR-S054 and the STUDY, section 5.4 ("a refused or failed clear leaves the service stopped"), describe what the script does;','- **Two statements need their condition:** RR-S050 and RR-S054 (STUDY, section 5.4: "a refused or failed clear leaves the service stopped") describe what the script does;'),
 ('- **Three facts that the STUDY does not state are used here:**','- **Facts that the STUDY does not state are used here,** among them:'),
 ('wants the clears shown in its kill section (IS-239; RV-15).','wants the clears shown in its kill section (IS-239; RV-15); the close in the reconciler\'s recovery reads a product that `trades` does not hold (KE-22); the breaker of the daily loss adds up both books (BK-12).'),
 ('On 25-Jul-2026 you first chose an operator\'s kill inside the running process and then dropped it, because it would have needed a signed request,','By 25-Jul-2026 you had chosen an operator\'s kill inside the running process, and on that day you dropped it, because it would have needed a signed request,'),
 ('A01-12 (BK-33), A01-14','A01-12 (BK-33), A01-13 (BK-02), A01-14'),
 ('A03-32 (RV-02, RV-41), A04-09','A03-32 (RV-02, RV-41), A03-34 (KE-44), A04-04 (KE-46), A04-09'),
 ('A04-15 (RV-39), A04-23 (BK-31), A04-27','A04-15 (RV-39), A04-17 (KE-16), A04-18 (KE-10), A04-20 (KE-13), A04-23 (BK-31), A04-25 (BK-38), A04-27'),
 ('A04-30 (RV-05), A05-09','A04-30 (RV-05), A04-32 (KE-08, KE-13), A04-33 (KE-39), A05-09'),
 ('A11-58 (BK-07), A12-03','A11-58 (BK-07), A11-68 (KE-20), A12-03'),
 ('Each entry\'s evidence here is in the record beside it; no status changes.','What this AUDIT found on the subject of each entry stands in the record beside it; no status changes.'),
 ('The treatment column is filled only after the discussion with Rama.','The register\'s fields on the treatment are not shown here; they are filled only after the discussion with Rama.'),
 ('- External: how the service manager reports a unit after a reset (RR-S066) and how the broker answers while a session is rejected are known from documentation or legacy notes only.','- External: how the service manager reports a unit after a reset is UNKNOWN / NOT ESTABLISHED (RR-S066; RV-08 (e), RV-16). How the broker answers while a session is rejected is known from documentation or legacy notes only (BK-01).'),
 ('KE-21, KE-22, KE-23 and BK-11 come from the independent check (section 13.2).','KE-21, KE-22, KE-23 and BK-11 come from the independent check, BK-12 from the comparison that followed it (section 13.2).'),
 ('the numbers between are not used.','the numbers between are not used. KE-47 of the first version is withdrawn (its subject is KE-23) and is not used again.'),
])
