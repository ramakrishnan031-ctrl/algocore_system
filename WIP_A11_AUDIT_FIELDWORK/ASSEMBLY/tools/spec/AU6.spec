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
