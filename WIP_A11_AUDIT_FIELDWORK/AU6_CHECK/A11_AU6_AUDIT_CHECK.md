# A11 AUDIT — PART AU6 (SLIPPAGE AND SHADOW RECORDS) — CHECKER'S CHECK

- Part: AU6 (slippage and shadow records; record prefix SH). Check round: Round 6 (run 12 of 16).
- Draft checked: /home/user/a11_audit_fieldwork/AU6/A11_AU6_SLIPPAGE_AND_SHADOW_RECORDS_AUDIT_DRAFT.md,
  SHA-256 at the checker's start f36cac56153828c9dd669bc31418ef651ec3fda5a35ff4d0fdaed331b24f7f52 (MATCH with the pinned value).
- Baseline (legacy clone): 970aabf3c78d777d9d34549e021f7c8e756c7bdb (970aabf). Project records: algocore_system main
  5537631d1fcfc732617cc02c9da02064518fbf51 (5537631).
- Checker start: 15-Dec-2026 11:18 IST. Checker end: (filled at the end).
- Governing briefs: BRIEF_AUDIT_COMMON.md, BRIEF_AUDIT_CHECK_COMMON.md, BRIEF_AU6.md, BRIEF_AU6_CHECK.md (all MATCH their pins).

## Section A — Record verdicts (one row per record)

Method: every cited file:line was opened at 970aabf (`cat -n`, `awk 'NR>=a && NR<=b'`, `git grep` with the four D-07
exclusions); every quoted intent source was compared word for word; each result, label, KNOWN DEFECT consideration,
severity basis, owner, cross-reference and "Depends on" field was checked against BRIEF_AUDIT_COMMON sections 3, 5 and 6.
Abbreviations as BRIEF_AU6: SR, ST, EV, SS, ZA, MON, LF, SYS; OP orders/order_placer.py; CL core/config_loader.py;
"spec" docs/web_claude/01_module_instructions/module_39_shadow_tracker_full_spec.txt. All line numbers below are the
checker's own at 970aabf.

| ID | Verdict | Note (file:line at 970aabf; for CORRECTED the exact change) |
|---|---|---|
| SH-01 | CORRECTED (wording only; result ISSUE unchanged) | Every code fact re-proved: CL L1139-1150 (`_validate_max_innings` 1 to 5), main.py L2954, ST L145, L403 (`1 < self._max_innings`), L606 (`inning.inning_number < self._max_innings`), core/schema.sql L743-763 (no CHECK on `inning_number`; UNIQUE L761). Quotes exact: schema L735-738, ST L70, L114, spec L34, L228, CL L1142, SYS L505. Change: the sentence "three say at most 3, three say 1 to 5" undercounts the "3" side, which the record itself extends with SYS L505; it should read "four sources state 3 (core/schema.sql L738, ST L70, spec L34, SYS L505; also spec L18-19 "SIMULATES innings 2 and 3 (up to 3 total)", AU6C-IS-001) and three state 1 to 5 (spec L228, ST L114, CL L1142)". Latent basis (needs `enabled: true` and `max_innings` 4 or 5) holds; KNOWN DEFECT "not considered: (a) fails" is right (no mechanism enforces 3); owner A03 for the comment matches A03 H-10's owner text "A11 (item 8)". Depends on: none, correct. |
| SH-02 | CONFIRMED | spec L44 and core/schema.sql L755 list "OPEN"; spec L103 and ST L83 give `None`; ST L497-513 (L508 `exit_reason=None`); `grep -n "OPEN" orders/shadow_tracker.py`: no match (checker's run). Readers re-searched (`git grep -n -w innings`, non-test, D-07 exclusions): ops_dashboard/backend/readers/db_reader.py L956 (MAX(inning_number)) and L1541 (COUNT, SUM(is_real)); reports/daily_report.py L127 and L641-651 (reads `exit_price` only); no reader filters on `exit_reason = 'OPEN'`. "Minor" basis meets BRIEF_AUDIT_COMMON section 5 in full (no reader, so no alert, detection, recovery or audit-trail effect). |
| SH-03 | CONFIRMED (with a note on the KNOWN DEFECT reasoning) | ST L252-265, L437-450, L442, L449, L455-456, L526-527, L560-580 (pop result unused, L580), L600-601, L604-638 (unlocked read of `_eod_fired` at L607); SS L2853-2870 (bare `WHERE trade_id = ? AND inning_number = ?`, no rowcount read). Both double-close and late-registration interleavings follow from these lines. Note: the record says (a) fails and (b) holds, which reads oddly because (b) presupposes the mechanism of (a); a second tenable reading treats the RLock and pop-on-success as the code's mechanism for consistent state under concurrent closes (spec L321-323, ST L35), so (a) holds and (b) holds for the "both reach the same inning" case. Under either reading (c) fails at SYS L504 (`enabled: false`), so "not a KNOWN DEFECT" stands and nothing in the record changes. Severity "latent"; "minor" rightly withheld (recovery, record integrity). |
| SH-04 | CORRECTED (owner field) | Facts re-proved: ST L153, L252-265, L560-580; SS L112 (`busy_timeout = 30000`), L531 (`BEGIN IMMEDIATE`), L2853; ST L194-195; EV L321-336; lock takers ST L215, L252, L437, L447, L455, L526, L560; thread names broker/order_monitor.py L510 ("order-monitor"), orders/order_reconciler.py L448 ("order_reconciler_poll"), orders/eod_squareoff.py L308 ("eod_squareoff_poll"); OP L2472-2486 publish and catch; signals/signal_processor.py L1991-1992 (`tracker.is_tracking(symbol)`); capital/fund_manager.py L1261 (`with self._lock:`) and L1361 (`self._on_loss_breach()` inside it); main.py L774-817 (the daily-loss callback calls `fire_now`, L797). Quotes exact (ST L261, L555; spec L139-149, L256-262; EV L243, L304). Change: the Evidence line and the Owner field call FundManager's lock "A13's code"; capital/fund_manager.py is A09's (EV-INV, A11_SOURCE_FILE_INVENTORY L112: "A09 (index L129)"); the daily-loss kill sequence that reaches EOD is A13's subject, wired in main.py (A01). Owner should read "... A09 (FundManager's lock, capital/fund_manager.py; pointer only); A13 (the daily-loss kill sequence, pointer only)". The error comes from P6-S120 and P6-S141 (section I). Result, KNOWN DEFECT reasoning ((a) holds for the tick loop's own section; (b) fails) and "latent" (`enabled: true`) unchanged. |
| SH-05 | CONFIRMED | ST L556-559 and L573-575 quoted exactly; L561-579 (ERROR and return, no pop, no cascade); L445-450 then L455-456 (clear whatever each close did). Writer search re-run (`git grep -n -w innings`, non-test): only core/state_store.py L2796-2942, core/migrations.py L41, L118, reports/daily_report.py L127, ops_dashboard readers L956, L1541, scripts/backup_restore_drill.py L58 (and the dashboard api/template); orders/order_reconciler.py L2385-2388 is a docstring about PositionClosed on partials; no code recovers innings. KNOWN DEFECT (a) fails for the "reconciler recovery" (the only working retry is a later tick, L262-265) and (c) fails (SYS L504); not given, right. "Not minor" basis right (recovery, record integrity). |

STATUS: IN PROGRESS (continues at SH-06)

## Section B — Disposition verdicts (one row per slice line), then the E-ID and FH outcome check

STATUS: IN PROGRESS

## Section C — Proposed new records (full form) and missed items

STATUS: IN PROGRESS

## Section D — Intent-source re-search (one row per Document 04 section 5.1 family); added sources; corrections to cited sources

STATUS: IN PROGRESS

## Section E — Inherited and added-side items check (one row each)

STATUS: IN PROGRESS

## Section F — The writer's sections 5 to 12, item by item; recomputed totals

STATUS: IN PROGRESS

## Section G — Open points of BRIEF_AU6_CHECK (one verdict each)

STATUS: IN PROGRESS

## Section H — Summary counts, clone checks at the end, scope notes for Claude

STATUS: IN PROGRESS

## Section I — Records observations (not counted; nothing changed)

STATUS: IN PROGRESS
