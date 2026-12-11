# A11 P2 CHECKER (read briefs/BRIEF_COMMON.md, then briefs/BRIEF_CHECK_COMMON.md; both govern)

Draft to check: /home/user/a11_fieldwork/P2/A11_P2_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_DRAFT.md (P2-S001 to
P2-S210; 13 sections). Expected SHA-256 at your start: 9bdb348787715c30687aaa1c1efa75c1ed2cebfcf605116141e8b37bc5715393.
If it differs, stop and report. Writer brief: briefs/BRIEF_P2.md. Your output:
/home/user/a11_fieldwork/P2/A11_P2_CHECK.md (format: BRIEF_CHECK_COMMON item 7). Do not edit the draft.

Ledger: use inputs/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt in place of Revision 1, which BRIEF_COMMON names.
Revision 2 corrects the displayed fields of four L1 entries (L1-057, L1-062, L1-090, L1-093) and three L3 ranges
(FH-03, FH-08, FH-21); its first lines list the changes. Check every inherited item's ID, owner, classification, status
and treatment against Revision 2 and, where you doubt Revision 2, against the register it cites in
/home/user/algocore_system.

Labels: when you check a statement labelled KNOWN DEFECT (provisional), or a statement that describes a mechanism that
fails for certain whenever its case occurs, apply the project's KNOWN DEFECT rule as written in
doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A01_SYSTEM_ORCHESTRATION_STARTUP_RUNTIME_AND_SHUTDOWN/
A01_AUDIT_2026-11-05.md, section 1.6 (all four conditions (a) to (d)), and say in your note which conditions hold and
which fail. Give the label your verdict supports; do not classify anything as ISSUE or MATCH (the STUDY classifies
nothing; the AUDIT does).

Writer's open points to check (the writer's own, from its final report; give a verdict on each):
1. P2-S113 to S115: on the exit-retry path an SL-only placement result reaches the orders insert with a TGT price of
   None; the writer says the insert raises and the path then cancels the legs and fires the hard kill, unlike P1's
   first-placement path. Check each step line by line (OP, OM, the store transaction).
2. P2-S011 to S013: the TGT-retry manager's kill-switch guard calls is_active() with its default intent; the writer
   says retries are therefore skipped under SOFT_KILL too, and that a read error fails open. Check against TRM and
   capital/kill_switch.py.
3. P2-S146: the writer says marketable_limit_price is called outside any try, so a raise there skips the caller's hard
   kill. Check the call site and every caller.
4. P2-S147: the writer says a SELL near one tick can be priced at 0.0, which the adapter refuses, with no MARKET
   fallback. Check the rounding, the adapter's validation and the handler.
5. P2-S085 to S087: the writer says get_by_symbol raises for an unknown symbol and that this blocks every pending exit
   retry. Check the instrument cache and the tick mapping loop.
6. P2-S097, S099, S188: the writer says the stale-entry drop runs only when a tick arrives, and that collected entries
   are lost when an exception occurs. Check both.
7. P2-S141, S142: the writer says an empty or malformed positions payload reads as flat, so the emergency exit marks
   EXITING and places no order. Check the adapter, the position helpers and the emergency exit.
8. P2-S163, S164: the writer says a None id can reach the adapter's cancel. Check the call sites and the helper.
9. FH-21 (_ExitRetryParams): the writer gives OP L453-472. Confirm or correct.
The writer also raised two scope questions (draft section 13.2, SQ-1 and SQ-2). Do not answer them as scope
questions; check only the facts the draft cites for them.
