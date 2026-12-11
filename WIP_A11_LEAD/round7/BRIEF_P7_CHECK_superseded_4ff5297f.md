# A11 P7 CHECKER (read briefs/BRIEF_COMMON.md, then briefs/BRIEF_CHECK_COMMON.md; both govern)

Draft to check: /home/user/a11_fieldwork/P7/A11_P7_CROSS_PART_SYNTHESIS_DRAFT.md (P7-S001 to P7-S133; 15 sections;
19 statements are tables, 231 rows in all). Expected SHA-256 at your start:
e5f4b469a252346390f7b2f6fb5416765abf56fc0e6b031facd76a1697b5a43d. If it differs, stop and report. Writer brief:
briefs/BRIEF_P7.md. Your output: /home/user/a11_fieldwork/P7/A11_P7_CHECK.md (format: BRIEF_CHECK_COMMON item 7). Do
not edit the draft. Abbreviations: BRIEF_P7's (the draft uses them).

Ledger: use inputs/A11_INHERITED_HANDOFF_LEDGER_REV3_2026-12-11.txt in place of Revision 1, which BRIEF_COMMON names.
Check every inherited item's ID, owner, classification, status and treatment against Revision 3 and, where you doubt
Revision 3, against the register it cites in /home/user/algocore_system.

Tables: a table is one statement. Check every row against its cited lines. Give one verdict for the statement, and in
the note list each row you correct by its row number, with the correct fact, label and file:line. A table whose rows
are all right is CONFIRMED.

Labels: when you check a statement labelled KNOWN DEFECT (provisional), a KNOWN DEFECT test (the draft has them in
sections 3, 4, 5, 6, 10 and 11), or a statement that describes a mechanism that fails for certain whenever its case
occurs, apply the project's KNOWN DEFECT rule as written in
doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A01_SYSTEM_ORCHESTRATION_STARTUP_RUNTIME_AND_SHUTDOWN/
A01_AUDIT_2026-11-05.md, section 1.6 (all four conditions (a) to (d)), and say in your note which conditions hold and
which fail. BRIEF_P7's rules 4 and 5 say how FACT and INTERPRETATION are separated and when KNOWN DEFECT applies. Give
the label your verdict supports; do not classify anything as ISSUE or MATCH (the STUDY classifies nothing; the AUDIT
does).

Test every statement against BRIEF_P7's rules 1 to 3 and 10 to 12 as well as against the cited lines: for an absence
claim, run the search again in every form rule 1 names; for an exclusive claim ("only", "every", "never", "the one"),
look for every other writer, caller, publisher or path, event subscribers and other topics' writers included; for a
statement that a value is written, sent or published, find every guard between the computation and the call and say
whether the statement names them; for a reachability claim, check it against the committed configuration and wiring;
for an owner, check the Master System Investigation Index line cited. A statement can cite the right lines and still
be wrong on one of these. Where the draft relies on a part statement ("map: ..."), the P1 to P6 drafts and checks may
be read as leads only; where a check corrected that statement, the corrected fact applies. Prove every fact from the
code, never from a draft or a check. A wrong "map:" citation with a right fact is a minor correction.

Writer's open points to check (the writer's own, from its hand-back and draft section 15.3; give a verdict on each):
1. P7-S095 row 7 and P7-S091 row 7: the writer finds KNOWN DEFECT conditions (a) to (c) holding for CGM's payload
   reads before the parse try (CGM L261-267) and condition (d) "not established", because the reconciler's stated
   intent for a prepass failure is met (ORC L691-707). Check CGM L159-282, CGM L736-740, ORC L686-707 and apply the
   rule as the Labels paragraph says.
2. P7-S092 and P7-S132 (P7-SQ2): the writer says a first placement processed during shutdown, between main.py L1629
   and L1773-1776, can be routed to the emergency exit and the hard kill by a rate-limit abort, and that whether it
   happens depends on the bucket's state. Check main.py L1599-1776, broker/order_monitor.py L530-570 and L1211-1345,
   OP L1914-2072 and L2825-2945, broker/rate_limiter.py L177-246 and core/exceptions.py L243, L284.
3. P7-S101 row 1: the writer says a NaN price on the first placement passes A11's and PM's tests and that what the
   adapter does with it is A04's (not traced). Check the path to the adapter call and whether the statement's boundary
   and labels are right.
4. P7-S006 row 3 and P7-S119: the writer says a DELIVERY trade reaches the TGT-only placement only through A12's
   writers (ORC L3327-3342, L4458-4463). Check the exclusive claim (rule 2).
5. The writer reports two line fixes made during its own verification: P7-S054 row 9 (the trades.sl_initial read is
   OP L2707) and P7-S044 row 9 (the CHECK8 open-orders call is ORC L4108). Check both.
The writer raised three new scope questions (P7-S132: P7-SQ1 to P7-SQ3) and recorded facts for the parts' scope
questions (P7-S119 to P7-S131). Do not answer any of them as a scope question; check only the facts the draft cites.
