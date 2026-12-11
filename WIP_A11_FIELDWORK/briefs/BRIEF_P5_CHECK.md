# A11 P5 CHECKER (read briefs/BRIEF_COMMON.md, then briefs/BRIEF_CHECK_COMMON.md; both govern)

Draft to check: /home/user/a11_fieldwork/P5/A11_P5_CNC_GTT_PROTECTION_DRAFT.md (P5-S001 to P5-S123; 14 sections;
AUDIT points AP-01 to AP-30 in P5-S118; scope questions SQ-1 to SQ-3, P5-S121 to P5-S123). Expected SHA-256 at your
start: 738b1ff17f227a6e0f4efbbafdc0174b9e750c4bca7cf84192b7b73e75aee6c5. If it differs, stop and report. Writer brief:
briefs/BRIEF_P5.md. Your output: /home/user/a11_fieldwork/P5/A11_P5_CHECK.md (format: BRIEF_CHECK_COMMON item 7). Do
not edit the draft. Abbreviations: BRIEF_P5's (the draft's header repeats them).

Ledger: use inputs/A11_INHERITED_HANDOFF_LEDGER_REV3_2026-12-11.txt in place of Revision 1, which BRIEF_COMMON names.
Check every inherited item's ID, owner, classification, status and treatment against Revision 3 and, where you doubt
Revision 3, against the register it cites in /home/user/algocore_system.

Labels: when you check a statement labelled KNOWN DEFECT (provisional), or a statement that describes a mechanism that
fails for certain whenever its case occurs, apply the project's KNOWN DEFECT rule as written in
doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A01_SYSTEM_ORCHESTRATION_STARTUP_RUNTIME_AND_SHUTDOWN/
A01_AUDIT_2026-11-05.md, section 1.6 (all four conditions (a) to (d)), and say in your note which conditions hold and
which fail. BRIEF_P5's rules 4 and 5 say how FACT and INTERPRETATION are separated and when KNOWN DEFECT applies. Give
the label your verdict supports; do not classify anything as ISSUE or MATCH (the STUDY classifies nothing; the AUDIT
does).

Test every statement against BRIEF_P5's rules 1 to 3 as well as against the cited lines: for an absence claim, run
the search again in every form rule 1 names; for an exclusive claim ("only", "every", "never", "the one"), look for
every other writer, caller or path, event subscribers included; for a statement that a value is sent, written or
published, find every guard between the computation and the call (comparisons with stored state, rounding re-checks,
locks, early returns) and say whether the statement names them. A statement can cite the right lines and still be
wrong on one of these.

Statements that cite P1 to P4 statements: the P1 to P4 drafts and their checks may be read as leads only; prove every
fact the P5 draft relies on from the code, never from another draft or check.

Writer's open points to check (the writer's own, from its hand-back and its draft; give a verdict on each):
1. P5-S020: the writer's worked example (a SELL leg with a 0.05 trigger and the 3% offset gives 0.0485, floored to 0.0
   on a 0.05 tick) is labelled INTERPRETATION of Decimal rounding. Check the arithmetic and the label against
   orders/price_math.py L30-57 and L220-252 and CG L114-121.
2. P5-S017: the writer relies on A04's `_resolve_tick` never returning a non-positive tick. Check
   broker/zerodha_adapter.py L1383-1407, main.py L3034 and CG L229-234, including every value `_resolve_tick` can
   return and what `_safe_tick` does with it.
3. P5-S105 (c): the writer took the exit retry's thread from a P2 lead and re-read only data/live_feed.py L526-535.
   Check the caller chain of the exit retry's placement from the code.
4. P5-S116: the writer cites the legacy document PATHS.md L359 as HISTORICAL intent text only. Check the label and
   the quotation.
5. P5-S081 and the L1-016 answer (c): the writer says a second ACTIVE gtt_state row after an adoption needs a later
   place_for_fill for the same trade, and that whether the fill path makes such a call for a partially filled
   DELIVERY trade is P1's. Check CG L87-187 and L190-227, CGM L159-253, and the facts the draft cites.
6. P5-S123: the writer says, from its docstring, that A12's `_check_cnc_overnight_positions` flags CNC positions that
   have no OPEN local trade (ORC L743-753). Check the quotation and the facts cited; the reconciler's own logic is
   A12's.
7. The writer extended P5-S024, P5-S035, P5-S065, P5-S081, P5-S091 and P5-S095 with new FACT text at the end of its
   run. Check the added text with the same care as the rest.
The writer also raised three scope questions (draft section 14, SQ-1 to SQ-3). Do not answer them as scope questions;
check only the facts the draft cites for them.
