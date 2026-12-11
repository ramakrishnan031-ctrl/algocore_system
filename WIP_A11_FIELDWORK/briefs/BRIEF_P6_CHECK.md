# A11 P6 CHECKER (read briefs/BRIEF_COMMON.md, then briefs/BRIEF_CHECK_COMMON.md; both govern)

Draft to check: /home/user/a11_fieldwork/P6/A11_P6_SLIPPAGE_AND_SHADOW_RECORDS_DRAFT.md (P6-S001 to P6-S143; 13
sections; AUDIT points AP-01 to AP-30 in section 12; scope question SQ-1, P6-S142). Expected SHA-256 at your start:
a82ef1bb0f14d5f269d3a046e846ada0e2dbf42a490642e72196ca89c3e9e5f5. If it differs, stop and report. Writer brief:
briefs/BRIEF_P6.md. Your output: /home/user/a11_fieldwork/P6/A11_P6_CHECK.md (format: BRIEF_CHECK_COMMON item 7). Do
not edit the draft. Abbreviations: BRIEF_P6's (the draft's header repeats them).

Ledger: use inputs/A11_INHERITED_HANDOFF_LEDGER_REV3_2026-12-11.txt in place of Revision 1, which BRIEF_COMMON names.
Check every inherited item's ID, owner, classification, status and treatment against Revision 3 and, where you doubt
Revision 3, against the register it cites in /home/user/algocore_system.

Labels: when you check a statement labelled KNOWN DEFECT (provisional), or a statement that describes a mechanism that
fails for certain whenever its case occurs, apply the project's KNOWN DEFECT rule as written in
doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A01_SYSTEM_ORCHESTRATION_STARTUP_RUNTIME_AND_SHUTDOWN/
A01_AUDIT_2026-11-05.md, section 1.6 (all four conditions (a) to (d)), and say in your note which conditions hold and
which fail. BRIEF_P6's rules 4 and 5 say how FACT and INTERPRETATION are separated and when KNOWN DEFECT applies. Give
the label your verdict supports; do not classify anything as ISSUE or MATCH (the STUDY classifies nothing; the AUDIT
does).

Test every statement against BRIEF_P6's rules 1 to 3 as well as against the cited lines: for an absence claim, run
the search again in every form rule 1 names; for an exclusive claim ("only", "every", "never", "the one"), look for
every other writer, caller, publisher or path, event subscribers included; for a statement that a value is written or
published, find every guard between the computation and the call (the `enabled` flag, comparisons with stored state,
locks, early returns, market-hours checks) and say whether the statement names them. A statement can cite the right
lines and still be wrong on one of these.

Statements that cite P1 to P4 statements: the P1 to P4 drafts and their checks may be read as leads only; prove every
fact the P6 draft relies on from the code, never from another draft or check.

Writer's open points to check (the writer's own, from its hand-back and its draft; give a verdict on each):
1. P6-S134, P6-S135: the writer says a broker 429 on the recorder's quote read (SR L159) penalizes the "order"
   category, because `_CATEGORY_MAP` has no "get_quote_raw" key, while the call took its token from the "quote"
   bucket. Check broker/zerodha_adapter.py L254-269, L1808-1826 and L2035-2075, and SR L154-182.
2. P6-S117, P6-S122: the writer says SR is the only asynchronous subscriber in the code base and that `publish` can
   raise from `executor.submit` before the synchronous handlers run. Check core/events.py L250-351, every non-test
   `subscribe(` call, and the label of the consequence.
3. P6-S119, P6-S120: the writer says the tracker holds its RLock across `update_inning_close` (ST L560-580), against
   the comment at ST L261, and that `is_tracking` can wait up to the busy timeout. Check ST L153, every `with
   self._lock`, ST L555-580 and core/state_store.py L112 and L2836-2870.
4. P6-S123, P6-S124: the writer says an exception in the tracker's tick path ends the dispatcher's loop for the rest
   of the tick batch, the candle store's calls included. Check main.py L2964-2971 and data/live_feed.py L590-620.
5. P6-S113, P6-S114: the writer says the innings cap is `shadow_tracker.max_innings`, validated 1 to 5, while the
   schema comment says "at most 3 innings" and the UNIQUE constraint does not enforce 3. Check core/config_loader.py
   L1139-1150, core/schema.sql L730-763 and ST L129, L403, L606.
6. P6-S099: the writer says an IN_PROGRESS eod_squareoff_log row sets `_eod_fired` at start-up as a COMPLETE row does.
   Check ST L160-195 and core/state_store.py L1300-1308, and the IN_PROGRESS write the draft cites.
7. P6-S093: the writer says the innings close has no from-state predicate or row-count check, and that the KNOWN
   DEFECT test gives (a) and (b) holding and (c) failing at the committed `enabled: false`. Check ST L534-644, the
   store's update_inning_close and SYS L504, and apply the rule as the Labels paragraph says.
The writer also raised one scope question (draft section 13, SQ-1, P6-S142). Do not answer it as a scope question;
check only the facts the draft cites for it.
