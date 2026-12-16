@@ PLAIN AU6/START_LOG.md => the part's start log
@@ PLAIN AU6/PROGRESS_LOG.md => the part's progress log
@@ PLAIN briefs/BRIEF_AUDIT_COMMON.md => the common brief
@@ PLAIN briefs/BRIEF_AU6.md => the writer's brief
@@ PLAIN BRIEF_AUDIT_COMMON => the common brief
@@ PLAIN BRIEF_AU6 => the writer's brief

@@ OP
target: SH-01
ref: AU6 check A, SH-01; AU6 check A.2, SH-01; AU6 check D.2, D.3, D.4; RESOLUTION 6 (AU6)
kind: CORRECT
@@ FIND
The sources conflict: three say at most 3, three say 1 to 5. No later-dated source names and replaces the other (HISTORICAL; none is dated against the others).
@@ NEW
The sources conflict: four sources state 3 (core/schema.sql L738, ST L70, spec L34, SYS L505; also spec L18-19 "SIMULATES innings 2 and 3 (up to 3 total)", AU6C-IS-001, and the kickoff L15 and the earlier lock's SH10 L371) and three state 1 to 5 (spec L228, ST L114, core/config_loader.py L1142). No later-dated source names and replaces the other (HISTORICAL; none is dated against the others). The earlier lock states both values together: docs/web_claude/01_module_instructions/modules_38_39_40_final.txt L377 "max_innings: int (default 3, validated 1-5)" (also L267 `max_innings=3` and L404 "Inning 3 completes -> no inning 4 (max_innings=3)") (AU6C-IS-016). This offers a reconciling reading: the "3" sources (ST L70, spec L34, SYS L505) describe the default and the 1-to-5 sources the permitted range; on that reading the conflict that remains is the schema comment's statement that the UNIQUE pair caps a trade at 3 innings (core/schema.sql L738), which the DDL does not do (L743-763: no CHECK on `inning_number`; L761 UNIQUE only). The result (ISSUE), "latent" and "(a) fails (no mechanism)" hold under both readings.
@@ END

@@ OP
target: SH-04
ref: AU6 check A, SH-04; AU6 check A.2, SH-04; AU6 check D.3 item 2; RESOLUTION 6 (AU6)
kind: CORRECT
@@ FIND
A13's code, pointer only
@@ NEW
A09's file, capital/fund_manager.py, pointer only; the daily-loss kill sequence that reaches the EOD path is A13's subject, wired in main.py, A01
@@ END

@@ OP
target: SH-04
ref: AU6 check A, SH-04; AU6 check A.2, SH-04; RESOLUTION 6 (AU6)
kind: CORRECT
@@ FIND
A13 (FundManager's lock, pointer only).
@@ NEW
A09 (FundManager's lock, capital/fund_manager.py; pointer only); A13 (the daily-loss kill sequence, pointer only).
@@ END

@@ OP
target: SH-06
ref: AU6 check A, SH-06; AU6 check D.3 item 1; RESOLUTION 6 (AU6)
kind: CORRECT
@@ FIND
"no owner is defined for subscription", L284-292).
@@ NEW
"no owner is defined for subscription": the first is at L146, the second at L292; L284-292 hold "worse than absent", L286).
@@ END

@@ OP
target: SH-09
ref: AU6 check A, SH-09; AU6 check D.2, D.3 item 6; RESOLUTION 6 (AU6)
kind: CORRECT
@@ FIND
ISSUE with MATCH part (the close price contradicts AU6-IS-013's fill-side reasoning; the LTP fallback at 0.0 matches it).
@@ NEW
ISSUE with MATCH part: a conflict between sources that the code resolves one way (BRIEF_AUDIT_COMMON section 5), the LTP close of spec SH5 (spec L119-126, AU6C-IS-002: "ltp = tick["last_price"] / hit = _check_hit(inning, ltp) / if hit: _close_inning(inning, ltp, exit_reason=hit)") against the fill-side exit of the later Audit #20 docstring (ST L779-780 "A LONG position exits on the bid (where we'd sell)", whose rule lines speak of detection only, "SL when (bid or ltp) <= sl_price", L784-785); the code follows the spec; "MATCH with a recorded conflict" is not available because the later text does not clearly name or replace SH5's close price; the LTP fallback at 0.0 matches AU6-IS-013 (the MATCH part).
@@ END

@@ OP
target: SH-10
ref: AU6 check A, SH-10; RESOLUTION 6 (AU6)
kind: CORRECT
@@ FIND
orders/shadow_tracker.py L245 (`float(tick["last_price"])`), L248-249 (`float` of bid and ask), and in `_close_inning` L611-615 (cascade read), L608 (`is_market_open`) and `_start_simulated_inning` outside its insert try (L481-513), none caught in ST;
@@ NEW
orders/shadow_tracker.py `_close_inning` L543, L551, L608 (`is_market_open`) and L611-615 (cascade read), and `_start_simulated_inning` outside its insert try (L481-513), none caught in ST (ST L245 `float(tick["last_price"])` and L248-249, the `float` of bid and ask, are not raise points for ticks from the committed feed, the dispatcher's only producer: data/live_feed.py L293-300 builds `last_price`, `bid` and `ask` as floats and L576-586, FIX-079, drops any tick whose `last_price` is None or 0.0 before dispatch);
@@ END

@@ OP
target: SH-11
ref: AU6 check A, SH-11; AU6 check D.3 item 3; RESOLUTION 6 (AU6)
kind: CORRECT
@@ FIND
`sl_gap_buffer_pct` at L91
@@ NEW
`sl_gap_buffer_pct` at L90
@@ END

@@ OP
target: SH-12
ref: AU6 check A, SH-12; AU6 check D.3 item 2; RESOLUTION 6 (AU6)
kind: CORRECT
@@ FIND
its registry entry (A15's file).
@@ NEW
its registry entry (config/expected_managers.yaml, A02's file; the census that reads it, core/effect_telemetry.py, is A15's).
@@ END

@@ OP
target: SH-12
ref: AU6 check A, SH-12; RESOLUTION 6 (AU6)
kind: CORRECT
@@ FIND
- Owner: A15 (the registry); A11 (the tracker's handle and increment).
@@ NEW
- Owner: A02 (the registry file, config/expected_managers.yaml); A15 (the census that reads it, core/effect_telemetry.py, pointer only); A11 (the tracker's handle and increment).
@@ END

@@ OP
target: SH-13
ref: AU6 check A, SH-13; RESOLUTION 6 (AU6)
kind: CORRECT
@@ FIND
(ISSUE, latent, minor)
@@ NEW
(ISSUE, latent)
@@ END

@@ OP
target: SH-13
ref: AU6 check A, SH-13; RESOLUTION 6 (AU6)
kind: CORRECT
@@ FIND
minor, basis: the difference is at most one tick in a simulated threshold of an analytics record that feeds no decision (P6-S088), and no order, exit, close, stored trading status, capital figure, alert, detection, recovery step or audit-trail field of a real trade changes.
@@ NEW
impact: the moment a simulated inning ends, and with it the `is_tracking` entry block, can differ by up to one tick of price movement (the simulated stop and target decide when an inning leaves `_active_innings`, ST L263-265, L580; while it stays, `is_tracking` rejects every new real entry on the symbol with SHADOW_INNING_ACTIVE, signals/signal_processor.py L1992-1997; P6-S088 itself names `is_tracking` as an influence on decisions); so the record is not "minor" under BRIEF_AUDIT_COMMON section 5.
@@ END

@@ OP
target: SH-14
ref: AU6 check A, SH-14; RESOLUTION 6 (AU6)
kind: CORRECT
@@ FIND
on two of the five timestamp writes
@@ NEW
on three of the five timestamp writes (inning 1's `entry_ts` and `exit_ts` and inning 2's `entry_ts` are naive; only the close's `exit_ts` and inning 3's `entry_ts` carry "+05:30")
@@ END

@@ OP
target: SH-15
ref: AU6 check A, SH-15; AU6 check D.3 item 4; RESOLUTION 5.4, 6 (AU6)
kind: CORRECT
@@ FIND
its asserts, L1032-1036, check only the symbol, the exit price and a "%");
@@ NEW
its asserts, L1032-1036, check the symbol and a "%", and L1035 passes on "2,600"/"2600" or "2,500"/"2500", where 2500.0 is the seeded trade's `entry_actual` (test L147), so the assert accepts the entry price as an alternative and tests neither price alone);
@@ END

@@ OP
target: SH-15
ref: AU6 check A, SH-15; AU6 check H.4 point 2; RESOLUTION 5.4
kind: CORRECT
@@ FIND
ISSUE (alert content differs from AU6-IS-028 and AU6-IS-035's stated content; severity level matches AU6-IS-002).
@@ NEW
ISSUE (alert content differs from AU6-IS-028 and AU6-IS-035's stated content; severity level matches AU6-IS-002): a conflict between sources that the code resolves one way, since the test's comment L1032 "New format: symbol in title; body has exit price and pnl_pct" (AU6C-IS-003) states a changed alert format that lists no entry price, but neither dates itself nor names the entry as dropped, so it does not clearly replace the docstring and the spec. Second reading, noted and not adopted (RESOLUTION 5.4; the comment does not say it supersedes the specification): the "New format" comment replaces the old content, which would give "MATCH with a recorded conflict".
@@ END

@@ OP
target: SH-18
ref: AU6 check A.2, SH-18 (supersedes the A row); RESOLUTION 3.5, 6 (AU6)
kind: CORRECT
@@ FIND
KNOWN DEFECT not considered: (a) fails (no mechanism distinguishes 0.0 from missing).
@@ NEW
KNOWN DEFECT considered: (a) holds on a tenable reading (SR L139 `round(ev.slippage_pct, 4) if ev.slippage_pct else None` is the code's own test for a missing figure, applied to this value; the reading that no mechanism exists for the zero case is the other tenable reading of (a)); (b) holds (0.0 is falsy in Python, so a zero `slippage_pct` is stored as NULL for certain); (c) holds (a fill at exactly the expected price can arise under the committed set-up: INTERPRETATION); (d) fails: the monitor's documented convention returns 0.0 when no slippage can be computed (broker/order_monitor.py L141 "Returns 0.0 if expected == 0 to avoid ZeroDivisionError.", L143-144), so reading 0.0 as absent does not contradict every intent source found, although it contradicts AU6-IS-018 (core/schema.sql L1043 "Append-only raw FACTS only"). Not a KNOWN DEFECT under either reading of (a); not contested (both readings give the same outcome).
@@ END

@@ OP
target: SH-28
ref: AU6 check A, SH-28; RESOLUTION 2.4, 8.6
kind: MOVE
find: scope
mark: none
@@ NEW
@@ END

@@ OP
target: SH-19
ref: AU6 check A, SH-19; AU6 check D.3 item 3; RESOLUTION 6 (AU6)
kind: CORRECT
@@ FIND
(ops_dashboard/backend/readers/db_reader.py L1840-1844, a HISTORICAL legacy text).
@@ NEW
(ops_dashboard/backend/readers/db_reader.py L1841-1845, a HISTORICAL legacy text). Completeness (no change of result): for an unresolved order the execution row's `leg` is "UNKNOWN" (SR L133) while the context row receives the raw `leg`, so `market_execution_context.leg` is NULL (SR L150, L177; nullable column core/schema.sql L1128); the two rows of one fill then disagree on the leg.
@@ END

@@ OP
target: SH-31
ref: AU6 check A, SH-31; AU6 check G open point 8; RESOLUTION 6 (AU6)
kind: ADD
pos: after
@@ FIND
so no cascade is the stated intent in either case (INTERPRETATION)
@@ NEW
. FACT: the two components read IN_PROGRESS differently, the EOD module as "recover" (its comment orders/eod_squareoff.py L358-362), the tracker as "fired"; both give the outcome AU6-IS-012 states (no cascade once the EOD fire has begun; the re-fired event is skipped by date with no active innings after a restart), and the comment ST L169-171 also holds on this route: the restarted process did miss the earlier fire's event, and the recovery fire is a new event (added at check: AU6 check A, SH-31; RESOLUTION 6 (AU6))
@@ END

@@ OP
target: SH-31
ref: AU6 check A, SH-31; AU6 check F.2; RESOLUTION 6 (AU6)
kind: CORRECT
@@ FIND
MATCH (with a recorded difference of reading: the EOD module reads IN_PROGRESS as "recover", the tracker as "fired"; both block new innings, the outcome AU6-IS-012 states).
@@ NEW
MATCH (plain: no intent sources conflict; the difference between the two components' readings is a FACT, stated in the code column).
@@ END

@@ OP
target: SH-46
ref: AU6 check A.2, SH-46 (supersedes the A row); AU6 check D.2, D.4; RESOLUTION 6 (AU6)
kind: CORRECT
@@ FIND
MATCH for the parts named: inning 1's fields, persistence, alert and the four cascade conditions follow SH3, SH8's "no new innings after EOD" and BL-13.
@@ NEW
MATCH for the parts named: inning 1's fields, persistence, alert and the four cascade conditions follow SH3, SH8's "no new innings after EOD" and BL-13; the cascade part is "MATCH with a recorded conflict": the earlier lock (AU6C-IS-009) says at modules_38_39_40_final.txt L282-284 "If inning 1 ended with TGT AND trade.close_reason != 'EOD' AND still within market hours: Start inning 2." (TGT only), and the kickoff told the builder "No changes to that spec. Build exactly as locked." (kickoff_module_39.txt L7-11); the re-issued full spec names the earlier ("Re-issued standalone because modules_38_39_40_final.txt wasn't archived on your side. This file contains everything needed to build Module 39.", L5-7) and says "If exit_reason in ("SL", "TGT") AND inning_number < max_innings AND market_windows.is_market_open(now)" (L83-85); the naming source replaces the earlier one, and the code follows it (ST L401-406: `exit_reason in ("SL", "TGT")`); the earlier lock's own SH7 already cascades later innings on SL or TGT (L331-333), as the code does at ST L604-609.
@@ END

@@ OP
target: SH-47
ref: AU6 check A.2, SH-47 (supersedes the A row); AU6 check D.2, D.4; AU6 check H.4 point 2; RESOLUTION 6 (AU6)
kind: CORRECT
@@ FIND
MATCH: steps 1 to 9 of SH4 are as specified,
@@ NEW
MATCH with a recorded conflict: SH4 is where the earlier lock (AU6C-IS-009) differs from the re-issue on two points: (1) "Register symbol with live_feed for tick callbacks (if not already tracked via other means)" (earlier lock L299-300), which the code lacks: SH-06's ISSUE; the re-issue omits the step but still gives `live_feed` the role "subscribe to tick updates" (spec L54) and specifies the missing-tick WARNING (L166-168), so the omission does not replace the earlier statement; (2) "Add (trade_id, inning_number) to _active_innings dict" (earlier lock L301), where the re-issue says "Register in _active_innings dict under RLock" (L106) with no compound key, and the code keys by trade id with one active inning per trade (ST L150-152, L527). On the reading that the re-issue, which states that it "contains everything needed to build Module 39" (L5-7), replaces the earlier lock in full, point (2) gives the recorded conflict; second tenable reading: the re-issue's silence does not replace the earlier key, and the difference, which has no route of its own (each inning is popped, ST L580, before the next starts, L632-638; `is_tracking`, `on_tick` and the EOD close iterate the values, L216, L256-257, L442), is a FACT with no ISSUE; the result is MATCH under both readings; inning 1's cascade condition is SH-46's subject (ST L401-406). Steps 1 to 9 of SH4 are as specified,
@@ END

@@ OP
target: SH-28
ref: AU6 check A, SH-28; AU6 check D.3 item 5; RESOLUTION 2.4, 8.6
kind: ADD
pos: before
scope: sec:4
nl_after: 2
@@ FIND
STATUS: DONE (rows SH-30 to SH-56; 27 MATCH records)
@@ NEWFILE AU6/A11_AU6_SLIPPAGE_AND_SHADOW_RECORDS_AUDIT_DRAFT.md 613-626
@@ SUB (ISSUE, minor, with MATCH part) => (MATCH (A11 side); A03 Q-22 unchanged) (result changed at check: AU6 check A, SH-28; RESOLUTION 2.4; the block moved from draft section 3 to this table's section, ID kept) Draft wording: «(ISSUE, minor, with MATCH part)»
@@ SUB - Evidence and reasoning: lead: P6-S136 (re-proved at the store lines and by the search above). => - Evidence and reasoning: lead: P6-S136 (re-proved at the store lines and by the search above). Added at check: the summary docstring does not describe absent wiring as present: in the same sentence it says the view is "deferred to W13" and its former caller "retired" (core/state_store.py L2912-2913); three documents state that the reader is kept uncalled on purpose, as the backfill path of the deferred view: docs/report_data_contract.md L418-422 ("DEFER (Tier-2), safe: the `innings` data persists in the DB independent of any report and is fully backfillable via `state_store.get_inning_summary_by_date`"), docs/phase_c_cutover_runbook.md L141-142 ("backfillable via `state_store.get_inning_summary_by_date`). Deferred, no data lost.") and docs/SYSTEM_MAP.md L196 (the same) (AU6C-IS-004). For `get_innings_for_trade` the intent source (spec SH10, ST L30-31) asks only that the helper exist, which it does; no source states a caller, and a lack of intent evidence alone is not an ISSUE (BRIEF_AUDIT_COMMON section 5). The approved A03 AUDIT Q-22 (A03_AUDIT_2026-11-10.md L2183-2196) treats L2912-2913 as a deferral source and records the uncalled innings readers as unused code under A03's own ISSUE, which stays A03's, as does Open Issues Register A03-37 (added at check: AU6 check A, SH-28; RESOLUTION 2.4).
@@ SUB - Result and classification: ISSUE with MATCH part (a docstring describing a non-existent wiring; a planned reader with no caller). FACT. KNOWN DEFECT not considered: (a) fails (no mechanism; unused readers). => - Result and classification: MATCH (A11 side): `get_innings_for_date` has its report caller (reports/daily_report.py L127); `get_inning_summary_by_date` is kept as the documented backfill path of the deferred view (AU6C-IS-004); `get_innings_for_trade` exists as SH10 lists; the tracker reads none back (the restart effect is SH-08). A03 Q-22's ISSUE, classification and status stay A03's. FACT. KNOWN DEFECT not considered (MATCH) (result changed at check: AU6 check A, SH-28; RESOLUTION 2.4). Draft wording: «ISSUE with MATCH part (a docstring describing a non-existent wiring; a planned reader with no caller). FACT. KNOWN DEFECT not considered: (a) fails (no mechanism; unused readers).»
@@ SUB - Severity or impact: minor, basis: => - Severity or impact: none (MATCH): the draft's severity word falls with its ISSUE (result changed at check: AU6 check A, SH-28; RESOLUTION 2.4). Draft wording: «minor, basis:
@@ SUB is recorded separately (SH-08). => is recorded separately (SH-08).»
@@ END

@@ OP
target: SH-57, SH-58, SH-59
ref: AU6 check C, proposed SH-57, SH-58, SH-59; RESOLUTION 4, 5.3
kind: ADD
pos: before
scope: sec:3
nl_after: 2
@@ FIND
STATUS: DONE (records SH-01 to SH-29; MATCH records in section 4)
@@ NEWFILE AU6_CHECK/A11_AU6_AUDIT_CHECK.md 282-411
@@ SUB ##### proposed SH-57 — => ##### SH-57 —
@@ SUB delays the retry of a failed exit for every symbol (ISSUE, latent) => delays the retry of a failed exit for every symbol (ISSUE, latent) (added at check: AU6 check C, proposed SH-57; RESOLUTION 4, 5.3)
@@ SUB callback; SH-10 names the exception route, which does not cross callbacks (data/live_feed.py L602-618). => callback; SH-10 names the exception route, which does not cross callbacks (data/live_feed.py L602-618). Thread proof: main.py L2964-2971 registers `_tick_dispatcher` (it calls `candle_store.on_tick` then `shadow_tracker.on_tick`, no try) on `live_feed`; the same `live_feed` is passed to OP (main.py L3080); OP registers `_on_ltp_tick_for_retry` on it (OP L3407-3409, once, by its flag); LF `_consume_ticks` ("Single consumer thread", LF L526 onward) calls every live callback in list order on its own thread, each in its own try (LF L600-618); the thread is "live-feed-consumer" (LF L142-147); the dispatcher is registered at construction, before any retry, so within a batch the tracker's close (synchronous `_close_inning` -> `_send_alert` -> `notifier.send`) runs before OP's retry callback (corrected at resolution: RESOLUTION 5.3).
@@ SUB an inning hit while an exit retry is pending). Not minor: => an inning hit while an exit retry is pending); the delay's length is UNKNOWN / NOT ESTABLISHED (corrected at resolution: RESOLUTION 4, 5.3). Not minor:
@@ SUB ##### proposed SH-58 — => ##### SH-58 —
@@ SUB (ISSUE; runtime effect UNKNOWN / NOT ESTABLISHED) => (ISSUE; runtime effect UNKNOWN / NOT ESTABLISHED) (added at check: AU6 check C, proposed SH-58; RESOLUTION 4)
@@ SUB size not established. Not minor: => size not established; no claim is made that an exit was delayed in production (corrected at resolution: RESOLUTION 4). Not minor:
@@ SUB ##### proposed SH-59 — => ##### SH-59 —
@@ SUB so its fill gets no execution or context row (ISSUE, latent) => so its fill gets no execution or context row (ISSUE, latent) (added at check: AU6 check C, proposed SH-59; RESOLUTION 4)
@@ SUB established at runtime). Not minor: => established at runtime). No production occurrence is claimed (corrected at resolution: RESOLUTION 4). Not minor:
@@ END

@@ OP
target: section 1.3 (documents row)
ref: AU6 check D.3 item 7; AU6 check F.8 item 6; RESOLUTION 6 (AU6)
kind: CORRECT
scope: sec:1.3
@@ FIND
The five existing technical records were not opened in this run (they are not among the inputs this part was given); no intent from them is used
@@ NEW
The five existing technical records were not opened in this run; BRIEF_AUDIT_COMMON section 4 step 2 names them in this family, and the AU6 check searched them (its section D.1): they hold no intent statement for AU6's components and one descriptive error (records observations); no intent from them is used
@@ END

@@ OP
target: section 1.3 (Rama row)
ref: AU6 check D.3 item 8; RESOLUTION 6 (AU6)
kind: CORRECT
scope: sec:1.3
@@ FIND
the hits at L298, L576, L618, L730 concern other matters
@@ NEW
the five hits at L298, L576, L577, L618 and L730 concern other matters
@@ END

@@ OP
target: A-183
ref: AU6 check B, A-183; RESOLUTION 6 (AU6)
kind: CORRECT
@@ FIND
CONFIRMED: ISSUE, latent, minor
@@ NEW
CONFIRMED: ISSUE, latent (SH-13's "minor" is not supported: the simulated stop and target decide when an inning leaves `_active_innings`, ST L263-265, L580, and `is_tracking` blocks new real entries on the symbol while it stays, signals/signal_processor.py L1992-1997)
@@ END

@@ OP
target: A-197
ref: AU6 check B, A-197; RESOLUTION 2.4
kind: CORRECT
mark: result
@@ FIND
CONFIRMED (A11 side of R-04): ISSUE, minor, with MATCH part
@@ NEW
NARROWED (A11 side of R-04): the facts hold (two innings readers have no non-test caller; `get_innings_for_date` is called at reports/daily_report.py L127), but `get_inning_summary_by_date` is kept uncalled as the documented backfill path of the deferred W13 view (core/state_store.py L2912-2913; docs/report_data_contract.md L418-422; docs/phase_c_cutover_runbook.md L141-142; docs/SYSTEM_MAP.md L196, AU6C-IS-004) and no source asks for a caller of `get_innings_for_trade` (ST L30-31); result MATCH; A03 Q-22's ISSUE stays A03's
@@ END

@@ OP
target: B-113
ref: AU6 check B, B-113; AU6 check E, R-04; RESOLUTION 2.4
kind: CORRECT
mark: result
@@ FIND
Two innings readers with no non-test caller (my own search: only reports/daily_report.py L127 calls `get_innings_for_date`); ISSUE, minor, with MATCH part
@@ NEW
MATCH at A11's side: `get_innings_for_date` called (reports/daily_report.py L127); `get_inning_summary_by_date` kept as the documented backfill path (AU6C-IS-004); `get_innings_for_trade` exists as SH10 lists; Q-22's ISSUE, classification and status, and Open Issues Register A03-37, stay A03's
@@ END

@@ OP
target: E-096
ref: AU6 check B, E-096; RESOLUTION 6 (AU6)
kind: CORRECT
@@ FIND
MATCH SH-46, SH-32; ISSUE SH-07, SH-11, SH-14, SH-23
@@ NEW
MATCH SH-46, SH-32; ISSUE SH-07, SH-11, SH-14, SH-23, SH-01 (the cascade's cap test `1 < self._max_innings` is in this function, ST L403)
@@ END

@@ OP
target: E-099
ref: AU6 check B, E-099; RESOLUTION 4, 6 (AU6)
kind: CORRECT
@@ FIND
MATCH SH-56; ISSUE SH-03, SH-04, SH-05, SH-14
@@ NEW
MATCH SH-56; ISSUE SH-03, SH-04, SH-05, SH-14, SH-01 (the cascade's cap test `inning.inning_number < self._max_innings` is in this function, ST L606), SH-57 (the UPDATE under the lock, the cascade's `fetch_all` and the alert on the caller's thread)
@@ END

@@ OP
target: G statement range (2.6)
ref: AU6 check B, G statement-range line; AU6 check F.7; RESOLUTION 6 (AU6), 10
kind: CORRECT
scope: sec:2.6
@@ FIND
Statements without a source or wrong at the baseline: none found beyond the corrections the STUDY's own check already made (pointers in section 11).
@@ NEW
Statements without a source or wrong at the baseline: two beyond the corrections the STUDY's own check already made: P6-S120 (evidence file L1198) and P6-S140 (L1678) call capital/fund_manager.py's lock and `release_used` A13's, while A11_SOURCE_FILE_INVENTORY L112 gives the file to A09 ("A09 (index L129)"); and P6-S123 (3) lists ST L245 and L248-249 among the tick path's uncaught raise points, which ticks from the committed feed cannot reach (data/live_feed.py L293-300 build floats; L576-586 drop a None or 0.0 `last_price`); both are records observations (AUDIT section 13.2; pointers in section 11).
@@ END

@@ OP
target: section 5 (A02 row)
ref: AU6 check F.1, A02; RESOLUTION 6 (AU6)
kind: ADD
pos: after
scope: sec:5
@@ FIND
the strategy fields the tracker never receives (SH-11; L1-010, disposition in AU3)
@@ NEW
; the effect-telemetry registry file config/expected_managers.yaml (SH-12), which A11_SOURCE_FILE_INVENTORY L116 gives to A02 (added at check: AU6 check F.1, A02; RESOLUTION 6 (AU6))
@@ END

@@ OP
target: section 5 (A09 row)
ref: AU6 check F.1, A09; RESOLUTION 6 (AU6)
kind: ADD
pos: after
scope: sec:5
@@ FIND
`calc_tgt_price`'s R:R form used, not re-audited, to size SH-22's bias
@@ NEW
; capital/fund_manager.py's lock on the daily-loss path (L1261, L1361), which SH-04 cites; the file is A09's (inventory L112), not A13's (added at check: AU6 check F.1, A09; RESOLUTION 6 (AU6))
@@ END

@@ OP
target: section 5 (A13 row)
ref: AU6 check F.1, A13 (row missing); RESOLUTION 4, 6 (AU6)
kind: ADD
pos: after
scope: sec:5
@@ FIND
the EOD module's write-ahead row, step-6 publish and recovery fire (SH-31, SH-34, SH-55) |
@@ NEW

| A13 (kill switch) | none | The daily-loss kill sequence that reaches the EOD path while FundManager's lock is held (main.py L774-817, L797; SH-04, pointer); the kill switch's forced-exit quote read (capital/kill_switch.py L1355; SH-58, pointer) (added at check: AU6 check F.1, A13; RESOLUTION 4, 6 (AU6)) |
@@ END

@@ OP
target: section 5 (A15 row)
ref: AU6 check F.1, A15; RESOLUTION 6 (AU6)
kind: CORRECT
scope: sec:5
@@ FIND
the effect-telemetry registry entry (SH-12);
@@ NEW
the census that reads the registry (core/effect_telemetry.py L279-300; SH-12, pointer); the registry file is A02's;
@@ END

@@ OP
target: section 6 totals
ref: AU6 check F.2; AU6 check H.2; RESOLUTION 2.4, 4, 6 (AU6), 13; recomputed at assembly
kind: CORRECT
mark: none
scope: sec:6
@@ FIND
| Records | 56: SH-01 to SH-56 |
| ISSUE | 28 (SH-01 to SH-28), of which 6 are "ISSUE with MATCH part(s)" (SH-09, SH-16, SH-20, SH-23, SH-25, SH-28) |
| UNKNOWN / NOT ESTABLISHED | 1 (SH-29) |
| MATCH | 27 (SH-30 to SH-56), of which 1 carries a recorded difference of reading (SH-31) |
| KNOWN DEFECT (provisional) given | 0 |
| KNOWN DEFECT contested | 0 |
| KNOWN DEFECT considered and not given | 9: SH-03, SH-04, SH-05, SH-07, SH-08, SH-09, SH-11, SH-17, SH-26. The other 19 ISSUE records: not considered, (a) fails (no mechanism). Inherited KNOWN DEFECTs cited unchanged: A03 P-01 (SH-34), A04 RD-01 (SH-17) |
| Severity "latent" | 16 records at heading level: SH-01 to SH-11, SH-13, SH-14, SH-15, SH-17, SH-21; parts latent in SH-22 (stop part) and SH-23 (exit-reason part; band part for decisions) |
| Severity "minor" (each with its stated basis) | 5: SH-02, SH-12, SH-13, SH-20, SH-28 |
| No severity word, stated | SH-26, SH-27; not latent: SH-16, SH-18, SH-19, SH-22 (target part), SH-24 (id part), SH-25 |
@@ NEW
| Records | 59: SH-01 to SH-59 (no ID reused or renumbered; counted by tools/counts.py over the assembled section 10) (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «56: SH-01 to SH-56») |
| ISSUE | 30 (SH-01 to SH-27; SH-57, SH-58, SH-59: added at check, AU6 check C; RESOLUTION 4), of which 5 are "ISSUE with MATCH part(s)" (SH-09, SH-16, SH-20, SH-23, SH-25) (corrected at resolution: RESOLUTION 2.4, 4, 13; recomputed at assembly; draft wording: «28 (SH-01 to SH-28), of which 6 are "ISSUE with MATCH part(s)" (SH-09, SH-16, SH-20, SH-23, SH-25, SH-28)») |
| UNKNOWN / NOT ESTABLISHED | 1 (SH-29) |
| MATCH | 28 (SH-28, in block form after the table: result changed at check, AU6 check A, SH-28; RESOLUTION 2.4; and SH-30 to SH-56), of which 2 are "MATCH with a recorded conflict" (SH-46, SH-47) and SH-31 a plain MATCH (corrected at resolution: RESOLUTION 2.4, 6 (AU6), 13; recomputed at assembly; draft wording: «27 (SH-30 to SH-56), of which 1 carries a recorded difference of reading (SH-31)») |
| KNOWN DEFECT (provisional) given | 0 |
| KNOWN DEFECT contested | 0 |
| KNOWN DEFECT considered and not given | 11: SH-03, SH-04, SH-05, SH-07, SH-08, SH-09, SH-11, SH-17, SH-18 (consideration added at check: AU6 check A.2), SH-26, SH-58 (added at check: AU6 check C). The other 19 ISSUE records (SH-01, SH-02, SH-06, SH-10, SH-12 to SH-16, SH-19 to SH-25, SH-27, SH-57, SH-59): not considered, (a) fails (no mechanism). Inherited KNOWN DEFECTs cited unchanged: A03 P-01 (SH-34), A04 RD-01 (SH-17) (corrected at resolution: RESOLUTION 4, 6 (AU6), 13; recomputed at assembly; draft wording: «9: SH-03, SH-04, SH-05, SH-07, SH-08, SH-09, SH-11, SH-17, SH-26. The other 19 ISSUE records: not considered, (a) fails (no mechanism).») |
| Severity "latent" | 18 records at heading level: SH-01 to SH-11, SH-13, SH-14, SH-15, SH-17, SH-21, SH-57, SH-59; parts latent in SH-22 (stop part) and SH-23 (exit-reason part; band part for decisions) (corrected at resolution: RESOLUTION 4, 13; recomputed at assembly; draft wording: «16 records at heading level: SH-01 to SH-11, SH-13, SH-14, SH-15, SH-17, SH-21») |
| Severity "minor" (each with its stated basis) | 3: SH-02, SH-12, SH-20 (SH-13's "minor" withdrawn, AU6 check A, SH-13; SH-28's falls with its ISSUE, RESOLUTION 2.4) (corrected at resolution: RESOLUTION 2.4, 6 (AU6), 13; recomputed at assembly; draft wording: «5: SH-02, SH-12, SH-13, SH-20, SH-28») |
| No severity word, stated | SH-26, SH-27; not latent: SH-12, SH-16, SH-18, SH-19, SH-22 (target part), SH-24 (id part), SH-25, SH-58 (corrected at resolution: RESOLUTION 4, 6 (AU6), 13; recomputed at assembly; draft wording: «SH-26, SH-27; not latent: SH-16, SH-18, SH-19, SH-22 (target part), SH-24 (id part), SH-25») |
@@ END

@@ OP
target: section 8, question 2 (SH-06)
ref: AU6 check F.4, question 2; AU6 check H.4 point 5; RESOLUTION 6 (AU6), 9.2
kind: CORRECT
scope: sec:8
@@ FIND
2. (SH-06) Was the shadow tracker meant to subscribe the live prices of its own symbols, or to rely on whatever symbols the rest of the system subscribed?
@@ NEW
2. (SH-06) The earlier locked design said that the shadow tracker registers its symbols with the live feed for tick callbacks (modules_38_39_40_final.txt L299-300), and the re-issued specification leaves that step out without saying so: was that omission meant? (Not asked.)
@@ END

@@ OP
target: section 9 (sources added at the check)
ref: AU6 check D.2, D.4, F.5; RESOLUTION 6 (AU6)
kind: ADD
pos: before
scope: sec:9
nl_after: 2
@@ FIND
STATUS: DONE (AU6-IS-001 to AU6-IS-047; AU6-IS-040 not used)
@@ NEW
Sources added at the check (AU6 check, sections D.2 and D.4; HISTORICAL legacy texts; their words are in the intent-sources file; each is listed with the records it bears on, and where a record's verdict was CONFIRMED its text is unchanged): AU6C-IS-001 (SH-01), AU6C-IS-002 (SH-09), AU6C-IS-003 (SH-15), AU6C-IS-004 (SH-28; SH-13), AU6C-IS-005 (SH-58), AU6C-IS-006 and AU6C-IS-007 (SH-57), AU6C-IS-008 (SH-22, SH-54), AU6C-IS-009 (SH-06, SH-46, SH-47; the full spec's SH3 step 6 is at L83-85, the AU6 check's own erratum, section D.4), AU6C-IS-010 (SH-12, SH-06, SH-29), AU6C-IS-011 (SH-06, SH-13, SH-29), AU6C-IS-012 (SH-29, SH-30), AU6C-IS-013 (SH-29), AU6C-IS-014 (no intent; facts only), AU6C-IS-015 (SH-57), AU6C-IS-016 (SH-01). Characterisation notes the check carries (section F.5): AU6-IS-033's L2912-2913 does not describe a non-existent caller (SH-28); AU6-IS-013 is not the only statement on the close price (AU6C-IS-002, SH-09); AU6-IS-029's "This is worse than a silent no-op." is L146 (SH-06) (added at check: AU6 check D.2, D.4, F.5; RESOLUTION 6 (AU6))
@@ END
