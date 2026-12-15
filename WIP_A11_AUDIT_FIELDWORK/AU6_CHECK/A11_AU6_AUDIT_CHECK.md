# A11 AUDIT — PART AU6 (SLIPPAGE AND SHADOW RECORDS) — CHECKER'S CHECK

- Part: AU6 (slippage and shadow records; record prefix SH). Check round: Round 6 (run 12 of 16).
- Draft checked: /home/user/a11_audit_fieldwork/AU6/A11_AU6_SLIPPAGE_AND_SHADOW_RECORDS_AUDIT_DRAFT.md,
  SHA-256 at the checker's start f36cac56153828c9dd669bc31418ef651ec3fda5a35ff4d0fdaed331b24f7f52 (MATCH with the pinned value).
- Baseline (legacy clone): 970aabf3c78d777d9d34549e021f7c8e756c7bdb (970aabf). Project records: algocore_system main
  5537631d1fcfc732617cc02c9da02064518fbf51 (5537631).
- Checker start: 15-Dec-2026 11:18 IST. Checker end: 15-Dec-2026 13:22 IST (after three context-compaction stops and resumes; see section H.4 point 8).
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

| SH-06 | CORRECTED (one line reference; result ISSUE unchanged) | Re-proved: ST L445-450 (L448 `self._last_price.get(ing.symbol, ing.entry_price)`, no log), L253 (only write of `_last_price`), L139 (`self._live_feed = live_feed`; `grep -n live_feed` of ST: L17, L108, L123, L139, L223 only, never read), L194-195 (bus subscriptions only), L803-810 (exit = entry gives 0.0 and 0.0); spec L54, L166-168 and ST L108 quoted exactly; SYS L500-503 exact; non-test `.subscribe(` calls (git grep, D-07 exclusions): data/live_feed.py L190 (inside `subscribe` itself), L352 (reconnect re-subscribe), orders/order_placer.py L3404 only; main.py L2949 `live_feed=live_feed`. Change: the inline citation puts "This is worse than a silent no-op." at docs/audit/tick_candle_dormancy_25jul2026.md L284-292; it is at L146 (L284-292 hold "worse than absent", L286, and "no owner is defined for subscription", L292); the record's own AU6-IS-029 row gives L146 correctly. KNOWN DEFECT "(a) fails (no mechanism)" for the WARNING and the docstring right; "latent" and "not minor" bases right. |
| SH-07 | CONFIRMED (with a note on the KNOWN DEFECT reading) | ST L164, L185, L440 are the only assignments of `_eod_fired` (checker's `grep -n _eod_fired`); L404 and L607 test it with no date; L430 alone compares `_eod_fired_date`; ST L158-160 quoted exactly; tests/unit/test_shadow_tracker.py L1272 exact; spec L83-85 name no EOD flag. Note: a second reading treats `_eod_fired`/`_eod_fired_date` (ST L158-165) as a per-day mechanism, so (a) would hold and (b) hold for the next-day case; under either reading (c) fails (SYS L504) and the result and "not a KNOWN DEFECT" stand. ST L161-163 add that the flag's stated purpose is the same-day "13-min post-EOD-pre-close restart window". |
| SH-08 | CONFIRMED | ST L152 (`_active_innings` starts empty), L172-191 (constructor reads only the eod_squareoff_log row), L203-219, L221-265, L415-461 (readers of `_active_innings` only); checker's git grep (non-test, D-07 exclusions) for `insert_inning`, `update_inning_close`, "UPDATE innings", "INSERT INTO innings": core/state_store.py L2796, L2810, L2836, L2856 and ST L388, L517, L562 only (others are docs and ops_dashboard/tests/conftest.py L373-375); core/schema.sql L753-758 ("nullable until closed"), L761 UNIQUE; ST L387-394 (inning-1 insert fails and returns). "Not established" for a new process's duty is stated correctly and the ISSUE rests on a defect the code demonstrates, so the result is not a lack-of-intent ISSUE. |
| SH-09 | CORRECTED (intent sources and basis; result ISSUE with MATCH part unchanged) | Re-proved: ST L248-249, L263-265 (close at `ltp`), L788-799; ST L778-782 quoted exactly; data/live_feed.py L279-282, L283-300 (bid and ask 0.0 unless `depth`), L191 and L353 (`MODE_LTP`); `set_mode` wrapper L206-209 has no non-test caller (checker's git grep: only core/effect_telemetry.py's unrelated `set_mode` and main.py L2585 for it); the NaN/negative/None fallback follows from `float(... or 0.0)` and `> 0.0`. Change: the record misses that the spec states the close price, spec L119-126 (SH5): "ltp = tick["last_price"] / hit = _check_hit(inning, ltp) / if hit: _close_inning(inning, ltp, exit_reason=hit)" (AU6C-IS-002). So the sources conflict on the close price: the earlier spec closes at the LTP; the later Audit #20 docstring reasons "A LONG position exits on the bid (where we'd sell)" (ST L779-780) while its rule lines speak of detection only ("SL when (bid or ltp) <= sl_price", L784-785). The code follows the spec. The basis should read "ISSUE: a conflict between sources that the code resolves one way (BRIEF_AUDIT_COMMON section 5), the LTP close of spec SH5 against the fill-side exit of the Audit #20 docstring"; "MATCH with a recorded conflict" is not available because the later text does not clearly name or replace SH5's close price. KNOWN DEFECT "(a) fails for the close price" right. |
| SH-10 | CORRECTED (evidence; result ISSUE unchanged) | Re-proved: main.py L2964-2969 (no try; L2968 candle store, L2969 tracker); data/live_feed.py L602-618 (per-callback guard, `log_exception` and CRITICAL) and L603-604 quoted exactly; spec L379-386 exact; ST L228-229 (disabled return), L601, L604-638 (cascade `is_market_open` L608 and `fetch_all` L611-615 outside any try), L481-513 (outside the insert try). Change: ST L245 (`float(tick["last_price"])`) and L248-249 (`float` of bid and ask) are not raise points for ticks from the committed feed, the dispatcher's only producer: data/live_feed.py L293-300 builds `last_price`, `bid` and `ask` as floats and L576-586 (FIX-079) drops any tick whose `last_price` is None or 0.0 before dispatch; the reachable raise points are those in `_close_inning` (L543, L551, L608, L611-615) and `_start_simulated_inning` (L481-513). The same list appears in STUDY P6-S123 (3) (section I). KNOWN DEFECT "(a) fails" right; "latent" right. |

| SH-11 | CORRECTED (one line reference; result ISSUE unchanged) | Re-proved: main.py L2946-2958 (no `strategies` argument; checker's git grep `ShadowTracker(` non-test: main.py L2946 only); ST L128, L144, L318-346 (L327 test false with `_strategies` None, L346), L666-685 (fallback, 0.01 and 0.02), L813-861 (unreachable), L821; `git grep StrategySchema`: ST L113 and L660 only; strategies/schema.py L42 `class StrategyConfig`; 16 files in config/strategies/, all `sl_method: "FIXED_PCT"` (13 plain, 3 with the ATR comment) and `tgt_method: "RISK_REWARD"`; OP L2846-2848 quoted exactly, L2870-2879 (`calc_tgt_price` of `avg_fill_price`); spec L87-96 and L268-269 exact; `grep -n "no strategy\|strategy found"` of the test file: exit 1. Change: `sl_gap_buffer_pct` is strategies/schema.py L90, not L91. KNOWN DEFECT (a) holds, (b) fails (unwired), (c) fails: right. |
| SH-12 | CORRECTED (owner field and area line; result ISSUE and "minor" unchanged) | Re-proved: config/expected_managers.yaml L205-211 (L207 `ctor: "main.py:2524"`, L209 `effect_point: ".../shadow_tracker.py:461 ..."`, L211 reason) exact; main.py L2946; ST L465, L481; SYS L504; core/effect_telemetry.py L279-284 (the `reason` prefix before "—" in MISMATCH(ii)); checker's git grep for `effect_point` and `ctor` readers in non-test .py: none. Change: the record calls the registry "A15's file" and gives the owner "A15 (the registry)"; A11_SOURCE_FILE_INVENTORY L116 gives config/expected_managers.yaml to A02 ("A02 (index L66)") and L129 gives core/effect_telemetry.py to A15. Owner should read "A02 (the registry file, config/expected_managers.yaml); A15 (the census that reads it, core/effect_telemetry.py, pointer only); A11 (the tracker's handle and increment)". The "minor" basis holds in full: the MISMATCH lines go only to the census log (core/effect_telemetry.py L293-300; no notifier call there, unlike the composition check at L210-212), and at the committed values the tracker never increments. |
| SH-13 | CORRECTED (severity: "minor" not supported; result ISSUE and "latent" unchanged) | Re-proved: ST L678-683 (unrounded), L482, L803-810; `grep -n "round(\|tick_size"` of ST: exit 1; main.py L3088; orders/price_math.py L30-36 quoted exactly, and `calc_sl_price`/`calc_tgt_price` (L84-116) do not round; signals/signal_processor.py L1748-1900 holds no `round` or `tick` and calls no price_math helper (checker's awk). Change: the "minor" basis says the thresholds belong to "an analytics record that feeds no decision (P6-S088)". P6-S088 itself names the tracker's in-memory `_active_innings` through `is_tracking` as an influence on decisions, and the simulated stop and target decide when an inning leaves `_active_innings` (ST L263-265, L580); while it stays, `is_tracking` rejects every new real entry on the symbol with SHADOW_INNING_ACTIVE (signals/signal_processor.py L1992-1997). An off-grid threshold can therefore change when new real entries on that symbol are allowed. Under BRIEF_AUDIT_COMMON section 5 the record cannot be "minor". Severity should read "latent (`enabled: true`)" with the impact "the moment a simulated inning ends, and with it the `is_tracking` entry block, can differ by up to one tick of price movement". KNOWN DEFECT "(a) fails" right. |
| SH-14 | CORRECTED (one count; result ISSUE unchanged) | Re-proved: ST L358-361 (inning 1's times naive), L483, L553 (`now.isoformat()`, aware), L589-597, L864-881 (`_parse_ts` returns the current time for an empty or unparseable value, no log), L884-896; core/state_store.py L2823, L2827 (`isoformat()` of what it receives), L2851, L2899 (`substr(entry_ts, 1, 10)`); core/schema.sql L12, L750 exact. Change: "differs ... on two of the five timestamp writes" should read "three of the five": inning 1's `entry_ts` and `exit_ts` and inning 2's `entry_ts` are naive; only the close's `exit_ts` and inning 3's `entry_ts` carry "+05:30" (the record's own actual-behaviour bullet says this). Placement within AU6 with no allocated point is right (BRIEF_AU6 section 2.3 names `_parse_ts`, `_make_naive`; STUDY 8.3 and 8.9 coverage). |
| SH-15 | CORRECTED (intent source and test facts; result ISSUE unchanged, with a second reading noted) | Re-proved: ST L689-747 (title L729-731, body L732-736, `severity="INFO"` L737-742, outer except L743-747); spec L315 and test L1010 quoted exactly; SYS L506. Changes: (1) the asserts do not check "only the symbol, the exit price and a '%'": test L1035 passes on "2,600"/"2600" or "2,500"/"2500", and 2500.0 is the seeded trade's `entry_actual` (test L147), so the assert accepts the entry price as an alternative and tests neither price alone. (2) The record misses the test's comment L1032 "New format: symbol in title; body has exit price and pnl_pct" (AU6C-IS-003), a statement of a changed alert format that lists no entry price. It neither dates itself nor names the entry as dropped, so it does not clearly replace the docstring and spec, and the ISSUE stands as a conflict between sources that the code resolves one way. The second tenable reading (the "New format" comment replaces the old content, giving "MATCH with a recorded conflict") is noted for Claude (section H). "Minor" rightly withheld (operator alert content). Placement with no allocated point is right (E-101 is in the slice). |

| SH-16 | CONFIRMED | Common basis (draft L443) re-proved: main.py L3093-3101 (built inside a try, no flag; the instance is not assigned, but core/events.py L290-298 keeps the bound handlers in lists, so it lives); SR L113-114 (async). Record re-proved: SR L283-284, L173-174, L298-299, L188-189 (no log), L149, L175, L190 (bool results unread), L151-152 and L191-192 (WARNING); core/state_store.py L2554-2571 (`except Exception: return False`, no log); core/events.py L354-365 (async wrapper logs ERROR, never re-raises). Quotes exact: SR L11-15, L151, L174; core/state_store.py L2555-2557; core/schema.sql L1043; docs/locked_decisions.yaml L434-435 (`fail_fast_no_silent`). Open Issues Register A03-38 (OPEN_ISSUES_REGISTER L721): "History: OPEN QUESTION (Rama answered OPEN)", as the record says. Result, "not latent", "minor" withheld (record integrity, awareness) and KNOWN DEFECT "(a) fails" right. |
| SH-17 | CONFIRMED | SR L157-159 (inside the try); broker/zerodha_adapter.py L1816-1817 (paper `{}`), L1818 (`acquire(_CATEGORY_MAP["get_quote"])`), L1821-1824 (operation "get_quote_raw"), L1825, L2052-2056 (`_CATEGORY_MAP.get(operation, "order")`, backoff, `penalize`), L254-269 (no "get_quote_raw" key; "order" is the category of place, cancel, modify, order history and `delete_gtt`). Quotes exact: core/schema.sql L1045-1046, L1121-1122; docs/slippage_intelligence.md L6-7; SR L11; main.py L3092. A04 RD-01 is cited as A04's KNOWN DEFECT (provisional), unchanged (A04_AUDIT_2026-11-13.md L74 lists RD-01 among the provisional KNOWN DEFECTs; L73 counts the `get_quote_raw` 429 that freezes the "order" bucket once, as RD-01). "Latent" basis holds: the recorder is built and subscribed whatever `shadow_tracker.enabled` says (main.py L3093-3101 reads no flag), so the only non-committed condition is the server's 429 answer, which is not established (P6-S137 (j)). KNOWN DEFECT reasoning at A11's side ((a) holds, (b) fails; the category error is A04's mechanism) is sound and leaves A04's record unchanged. A related route the record does not cover (ordinary token use of the shared "quote" bucket) is proposed separately (section C, proposed SH-58). |
| SH-18 | CONFIRMED (with a note) | SR L123-126, L138 (0.0 kept), L139 (`if ev.slippage_pct else None`), L141; broker/order_monitor.py L136-148 (L143-144 `return 0.0`), L138 and L141 quoted exactly; core/events.py L101 exact; core/schema.sql L1043, L1063 exact. Note: the record says a NaN `slippage_pct` "would be written"; the recorder passes it to the insert, but SQLite stores a bound NaN as NULL (library semantics, INTERPRETATION), so the stored value would also be NULL; nothing in the result changes. "Not latent" and "minor" withheld (tolerance-calibration input, docs/slippage_intelligence.md L57-68) right. |
| SH-19 | CORRECTED (one line reference, plus a completeness note; result ISSUE unchanged) | SR L150 (`actual`, the fill price, passed as `ltp`), L171-172, L177 (`now_ist()` at insert), L175-182 (no `recent_range_pct`), L127-148 (no `exchange_timestamp`), L133; core/state_store.py L2548-2552; orders/order_placer.py L410-411 (`_LEG_EOD`); core/schema.sql L1057, L1071, L1121-1122, L1128-1130, L1138 exact; SR L6, L30-32 exact; tests/unit/test_slippage_recorder.py L203-211; ops_dashboard/backend/readers/db_reader.py L1841-1845. Change: the dashboard text is at L1841-1845, not L1840-1844. Note (completeness, no change of result): for an unresolved order the execution row's `leg` is "UNKNOWN" (SR L133) while the context row receives the raw `leg`, so `market_execution_context.leg` is NULL (SR L150, L177; nullable column L1128); the two rows of one fill then disagree on the leg. |
| SH-20 | CONFIRMED | SR L247-257 quoted exactly; L261-286 (one try around both reads; orders values assigned at L270-273 before the trades read L275-277; `except Exception: pass` L283-284; event trade id wins, L272-273). "Minor" basis meets BRIEF_AUDIT_COMMON section 5: the docstring difference itself changes no stored field (the silent loss is SH-16's subject). |

| SH-21 | CONFIRMED (with a note) | broker/order_monitor.py L989-990, L992-994, L996, L999-1011 (L1006-1007 the substituted figures published); core/events.py L93-107 (no substitution marker); SR L123-126, L139-142; orders/order_placer.py L2340 (`exit_price = float(event.avg_fill_price)`); core/schema.sql L1043, L1061, L1065; docs/locked_decisions.yaml L429-430 exact. Each stated consequence follows (actual = expected gives `slippage_rs` 0.0 and `slippage_pct` NULL; both prices NULL when expected is 0.0). "Latent" basis (a COMPLETE answer with zero quantity or price, not established) holds. Note (completeness, no change): a MARKET leg's `intended_price` is itself a monitor substitute, the LTP read at tracking time (broker/order_monitor.py L316-338, "Audit #10: return a sensible `expected_price` for a MARKET order"), and after a restart re-track it is the orders row's `price` or 0.0 (L469); the recorder cannot mark that either. |
| SH-22 | CONFIRMED (open point 1; with a note) | SR L199, L203-208, L210-211, L241-242; orders/order_placer.py L1004-1005 (`sl_initial`, `tgt_initial` written once at the trade INSERT), L2870-2879 and L3164-3173 (FIX-013 `calc_tgt_price(... entry_price=avg_fill_price ...)`); no other write of `sl_initial`/`tgt_initial` in non-test code (checker's git grep); tests/unit/test_slippage_recorder.py L68-82 (an SL_HIT case from `sl_initial`); docs/slippage_intelligence.md L1-3, L21, L24 and core/schema.sql L1100, L1105, L1111 exact. Every committed target placement path places a fill-recalculated target: `_place_limit_triple_exits` (OP L2872), `_place_co_tgt_exit` (L3166), `_retry_limit_triple_exits` (L3565), `retry_tgt_for_trade` (L2715, from `entry_actual_price`), and the CNC GTT leg (orders/cnc_gtt.py L52 "trigger = the fill-recalc'd target (calc_tgt_price, FIX-013)", rounded to the tick at L116). So "not latent for the target part" holds whenever entry slippage is not zero. The record separates the parts: the target part is the ISSUE; the stop part is conditional on stop moves (P3, P4), and section 7 lists that as not established. The size "(1 + R:R) times the entry slippage" is labelled INTERPRETATION. Note: that size assumes OP's R:R (`_resolve_fill_rr`, fallback 2.0 with WARNING) equals the one behind `tgt_initial`, and it leaves out the placed target's tick rounding (orders/cnc_gtt.py L116; IC8 at main.py L3088); both stay within the INTERPRETATION label. |
| SH-23 | CONFIRMED | ST L276-277, L377 (inning 1 from the event), L347-355 (`reason_map.get(db_exit_reason, "EOD")`); SR L200, L228; orders/order_placer.py L984-991 (OP's band from `signal_trigger_price` when positive, only when `slippage_control` is enabled in `sl_fraction` mode: SYS L668-670 `enabled: true`, `mode: sl_fraction`), L415-419; SYS L695, L697 (`by_price_band: {}`), L710 exact; spec L77-79 exact; core/schema.sql L1113; pointers re-read: orders/order_reconciler.py L1391-1410 (publish follows a failed `record_manual_close_financials`), orders/cnc_gtt_monitor.py L581-600 (publish follows a failed release or financials write). Result with MATCH parts, owners (A12 and P5 as pointers) and "minor" withheld right. |
| SH-24 | CONFIRMED (with a note) | core/schema.sql L1050-1077, L1083-1115, L1123-1140 (no FOREIGN KEY, no UNIQUE), L17-18 and L1049, L1082 exact, L762 (the innings FOREIGN KEY); core/state_store.py L2562-2569; SR L119, L150, L176; core/events.py L94; ops_dashboard/backend/readers/db_reader.py L3039-3044 quoted exactly (the broker id example at L3041 rightly not copied). Note: the record does not name the in-process guard against a repeated `OrderFilled` from the monitor: broker/order_monitor.py L992-994 returns before publishing when the order is already terminal ("idempotent (OM12)"); the only other non-test `OrderFilled` publisher is paper-only (broker/zerodha_adapter.py L2393-2395, `source_module="zerodha_adapter_paper"`). So a duplicate execution row needs a repeat across processes or a second publisher, which keeps the duplicate part UNKNOWN at runtime as the record says. |
| SH-25 | CONFIRMED | SR L150, L157-159, L175-182; checker's git grep for `market_execution_context` over non-test .py, .sql, .js, .html and .sh files: core/migrations.py L53 (comment), core/schema.sql L1121-1142, core/state_store.py L2579-2580, main.py L3091 (comment), SR L6, L116, L175; no reader. docs/slippage_intelligence.md L14, L46-50, L58-59 and core/schema.sql L1043-1044 as quoted. |

| SH-26 | CONFIRMED | core/events.py L317-319 (`executor.submit(...)`, no try) before L321-336; L257-259 and L309-310 quoted exactly; SR L111-114 exact; checker's git grep `async_dispatch=True` (non-test): SR L113-114 only; OP subscribes `OrderFilled` synchronously (orders/order_placer.py L693); publisher catches broker/order_monitor.py L623-630 and orders/order_placer.py L2472-2486. The KNOWN DEFECT conditions are stated in full ((a) holds, (b) holds, (c) not established, (d) not examined) and the result follows. "No severity word" is allowed: the case needs a process-stop or thread-start condition, none of the kinds "latent" covers. Side note (section I): the bus docstring's example at core/events.py L256 names `OrderPlacer._on_order_filled` as an async user, which it is not at the baseline. |
| SH-27 | CONFIRMED | core/events.py L347-351, L348 quoted exactly, L262-266, L290-296; checker's git grep `\.shutdown(` (non-test .py): core/events.py L350 (inside `shutdown`) and executor shutdowns in orders/smart_tgt_manager.py L219, screening/*, signals/signal_processor.py L339, L344; none on the bus. The exit-hook statement is labelled INTERPRETATION; "no severity word" allowed (process-stop condition). |
| SH-28 | NOT SUPPORTED (RESULT CHANGES TO MATCH for A11's side; A03 Q-22 unchanged) | Facts re-proved: core/state_store.py L2872, L2889, L2906 (definitions), L2912-2913 quoted exactly; checker's git grep of the three names (D-07 exclusions, tests excluded): one code call, reports/daily_report.py L127; the rest are documents and ST L31. The finding is not borne out. (1) The summary docstring does not describe absent wiring as present: in the same sentence it says the view is "deferred to W13" and its former caller "retired" (L2912-2913). Three documents the record lists only as search hits state the reader is kept uncalled on purpose, as the backfill path of the deferred view: docs/report_data_contract.md L418-422 ("DEFER (Tier-2), safe: the `innings` data persists in the DB independent of any report and is fully backfillable via `state_store.get_inning_summary_by_date`"), docs/phase_c_cutover_runbook.md L141-142 ("backfillable via `state_store.get_inning_summary_by_date`). Deferred, no data lost.") and docs/SYSTEM_MAP.md L196 (same; missed by the record's search list) (AU6C-IS-004). (2) For `get_innings_for_trade`, the intent source (spec SH10, ST L30-31) asks only that the helper exist, which it does; no source states a caller, and a lack of intent evidence alone is not an ISSUE (BRIEF_AUDIT_COMMON section 5). The approved A03 AUDIT Q-22 (A03_AUDIT_2026-11-10.md L2183-2196) treats L2912-2913 as a deferral source; it counts as "docstrings that describe a wiring that does not exist" only the `daily_symbol_stats` pair, and records the uncalled innings readers as unused code under A03's own ISSUE, which stays A03's. The evidence supports a MATCH row for A11's side: `get_innings_for_date` has its report caller; `get_inning_summary_by_date` is kept as the documented backfill path; `get_innings_for_trade` exists as SH10 lists; the tracker reads none back (restart effect at SH-08). "Minor" falls away with the ISSUE. |
| SH-29 | CONFIRMED (open point 9; with a note) | Static sides re-proved: (a) SYS L504-506, L712-718, main.py L2954-2956, L3097; (b) data/live_feed.py L191, L353, orders/order_placer.py L3404; (c) ST L119-195 and the writer search (SH-08 row); (d) ST L164, L185, L404, L440, L607; (e) core/events.py L317-319, L347-351; (f) data/live_feed.py L283-300; (g) ST L248-249, L253, L448, SR L139; (h) broker/order_monitor.py L989-990, L1006-1007; (i) main.py L3100-3101, core/state_store.py L2570-2571; (j) SR L159, L173-174, broker/zerodha_adapter.py L2052-2056; (k) SR L149, L175, L190 (no idempotence); (l) SYS L497-502; (m) orders/eod_squareoff.py L1885-1887, main.py L3866. The items match STUDY P6-S137 (a) to (m) one for one; every result is UNKNOWN / NOT ESTABLISHED, as the slice (A11-U-15; L1-027 runtime point) and BRIEF_AU6 section 1 require, and the static defects are separate records (SH-06 to SH-09, SH-16 to SH-18, SH-21, SH-24, SH-26, SH-27). docs/audit/tick_candle_dormancy_25jul2026.md L123-129 is quoted correctly ("simulated exit_reason: EOD=130, NULL=11, ..."). Note: docs/SYSTEM_MAP.md L83 is a further legacy text stating runtime facts that the record does not name (HISTORICAL; not admissible): "THE 141 FABRICATED `innings` ROWS ARE VOID", "`shadow_tracker.enabled` (never logged; the only proof it took effect is `select count(*) from innings` staying at **322**)", and that the disable was "built and committed on branch `hold-shadowtracker-disable-25jul` — NOT pushed, awaiting Rama's "off"". It bears on items (a), (c) and (l) and changes no result. |

| SH-30 | CONFIRMED (open point 3, tracker part) | ST L147 and L213-214, L228-229, L273-274, L426-427 (the only uses of `_enabled`: checker's grep), L138, L172-191, L194-195 (construction, EOD-log read, subscriptions run whatever `enabled` says), L199-201 and L232; spec L248-254, SYS L493-495, L504, ST L34 and core/config_loader.py L1141 quoted exactly; main.py L2946-2961 builds the tracker, wires the cache and registers the dispatcher whatever the flag says. At `enabled: false` no handler passes its guard, so no tracker route (SH-10's raise points included) is reachable after construction; the only effects are the start-up EOD-log read (and its ERROR line if that read fails, ST L175-181) and the census handle (L138). MATCH and the INTERPRETATION labels are right. |
| SH-31 | CORRECTED (result form; open point 8) | Facts re-proved: ST L161-163, L169-171 quoted exactly, L172-191, L430-435; core/state_store.py L1300-1308 (no status test), L1302-1303 exact; orders/eod_squareoff.py L358-367 (write-ahead IN_PROGRESS row; its comment L358-362 says an IN_PROGRESS row is treated "as "recover""), L512-527 (publish at step 6), L1780-1794 (recovery re-fire from IN_PROGRESS). Change: "MATCH (with a recorded difference of reading ...)" is not a result form BRIEF_AUDIT_COMMON section 5 provides; section 5 has only "MATCH with a recorded conflict", for intent sources that conflict where a later-dated or naming source replaces the earlier. Here no intent sources conflict: the two readings of IN_PROGRESS belong to two components' code, and both give the outcome AU6-IS-012 states (no cascade once the EOD fire has begun; the re-fired event is skipped by date with no active innings after a restart). The comment L169-171 also holds on this route: the restarted process did miss the earlier fire's event, and the recovery fire is a new event. The evidence supports a plain MATCH; the difference between the two components' readings belongs in the code column as a FACT, not in the result. |
| SH-32 | CONFIRMED | ST L280-283, L304, L315-316, L363, L405, L481-513 uncaught; core/events.py L305-307 quoted exactly, L321-345; docs/locked_decisions.yaml L570-572 exact; publisher catches orders/order_placer.py L2481-2486, orders/order_reconciler.py L1416-1421, orders/cnc_gtt_monitor.py L602-603, orders/eod_squareoff.py L526-527; checker's git grep of `PositionClosed(` and `EodSquareoffComplete(` publishers (non-test): these four sites only (cnc_gtt_monitor L598, eod_squareoff L515, order_placer L2473, order_reconciler L1407), so "every publisher catches it" is complete; core/events.py L317-319 (async submit first). |
| SH-33 | CONFIRMED | main.py L3090-3101 (L3090-3092 and L3100 quoted exactly; no mode test or key); SR L14-15 exact; core/config_loader.py L2027-2029 (`slippage_bands: list[str]` with a six-band default); core/events.py L286-289. MATCH right; the runtime part kept UNKNOWN (SH-29 (i)). |
| SH-34 | CONFIRMED | ST L167-191 quoted exactly; orders/eod_squareoff.py L358-367 before L512-527 (ordering holds), L1818-1830 (no row: not due, holiday, past close CRITICAL), L1880-1887 (recovery fire); main.py L3866 (`eod.post_wire_init()`), after main.py L2946 and L3095; core/state_store.py L1370-1406 (UPDATE ... WHERE fired_date = ?, no rowcount signal); ST L405, L608. A03 P-01 is quoted unchanged: A03_AUDIT_2026-11-10.md "ISSUE; KNOWN DEFECT (provisional until ChatGPT's review and the issue discussion with Rama)", owner list including "A11 (`ShadowTracker`)". MATCH at A11's side with the INTERPRETATION label right. |

| SH-35 | CONFIRMED | main.py L3097 (`price_bands=app_config.system.slippage_bands`), L3074-3077 (OP's entry-slippage settings, `slippage_bands` included), L2513-2516 (`SlippageEngine`); SR L104, L109, L149, L175, L190; `grep -n "slippage_control\|entry_gate\|slippage_bands"` of SR and ST: exit 1; docs/slippage_intelligence.md L60-62, L79 and SYS L710-711 as quoted. |
| SH-36 | CONFIRMED | ST L203-219 (L205-211 quoted exactly), L526-527, L580, L455-456; signals/signal_processor.py L1976-2008 (L1977-1983 quoted correctly; SHADOW_INNING_ACTIVE L1992-1997, SHADOW_TRACKER_ERROR L2000-2008), call at L928; main.py L3605. Owner and A06 PQ-12 unchanged. |
| SH-37 | CONFIRMED | signals/signal_processor.py L2048 and L2405 (the same `_reject_if_shadow_inning_active`; checker's grep finds L928, L2048, L2405 only), L1980-1981 quoted exactly. A06 PQ-13 unchanged. |
| SH-38 | CONFIRMED | core/config_loader.py L1139-1150 (`extra="forbid"`, three required fields, validator 1 to 5), L2011 (section required, no default); SYS L492, L504-506; main.py L2945, L2954-2956; ST L129-131, L145-147, L213, L228, L273, L426, L403, L606, L397, L600; spec L223-231 exact. Checker's git grep (non-test .py/.js/.sh) finds no other reader of the three keys than main.py L2945-2956. |
| SH-39 | CONFIRMED | core/config_loader.py L2027-2029 (default six labels, no form validator); SYS L695, L710-718; main.py L3077, L3097; SR L77-80 (L77-78 quoted exactly), L104, L109, L190, L228; orders/order_placer.py L983-991. Other readers of the key are A15's display code (ops_dashboard/backend/services/config_view.py L50, L266, L527-528; slippage_analytics.py L82, L487), rightly a pointer. |

| SH-40 | CONFIRMED | core/schema.sql L743-769 (15 data columns, UNIQUE L761, FOREIGN KEY L762, indexes L765-769); core/state_store.py L2796-2834 (L2803-2805 quoted exactly; `is_real` 1/0 at L2832), L2836-2870 (L2848 exact), L110 (`PRAGMA foreign_keys = ON`); writers ST L388, L517, L562 only (SH-08 row); spec L172-221 as quoted. |
| SH-41 | CONFIRMED | SR L158-172; broker/zerodha_adapter.py L1808-1826 (docstring L1809-1815 quoted exactly; paper `{}` L1816-1817; quote bucket L1818). A04 RD-34 cited as owner, unchanged. |
| SH-42 | CONFIRMED | SR L37, L40-61 (docstrings L45-46, L51-53, L58-60), L125-126, L203, L207-208; core/events.py L97 ("BUY" or "SELL"); core/schema.sql L123 (`direction ... -- LONG \| SHORT`, NOT NULL), L1062-1063, L1095, L1100, L1105; docs/slippage_intelligence.md L23; tests/unit/test_slippage_recorder.py L23-34: the checker's own hand computation of all eight lines gives the stated 1.0 or -1.0. |
| SH-43 | CONFIRMED | SR L64-73 (docstring L67-69 exact), L195-244, L220-221, L28; core/schema.sql L1108-1112; docs/slippage_intelligence.md L13, L19-21; tests L39-49 (checker: 20.0, 15.0, None, 10.0) and L68-82 (checker: entry 484.60 - 481.50 = 3.10; distance 9.63; SL slip 471.87 - 471.50 = 0.37; (3.10 + 0.37) / 9.63 x 100 = 36.03; "LOSS"). |
| SH-44 | CONFIRMED | SR L76-92 (docstring L77-78 exact); SYS L710-718; core/config_loader.py L2027-2029; SR L228; tests L54-63 (checker: each case gives the stated label; `[]` gives None). |

| SH-45 | CONFIRMED | ST L788-810, L25-26, L775-787 (L786 exact); spec L128-136, L138-146, L280-287, L302-305; tests/unit/test_shadow_tracker.py L494-541 (six hit tests) and L779-809 (four P&L tests); ST L298-304; data/live_feed.py L576-586; core/schema.sql L123. The NaN statement is labelled INTERPRETATION. |
| SH-46 | CONFIRMED | ST L273-274, L276-277, L280-289, L296-316, L347-355, L363, L366, L377, L383, L387-394, L397-398, L401-413; core/schema.sql L132-133 (`sl_initial`, `tgt_initial` the trades table's stop and target), L761; spec L64-85, L170, L273-277, L310 as quoted; ST L161-163. "MATCH for the parts named", with each difference sent to its own record, is right. |
| SH-47 | CONFIRMED | ST L481-532 (INFO text L530-531 as quoted), L401-406, L604-609, L580, L632-638, L66-71 (L70 "2–3"); spec L87-107 and L327-330 as quoted; tests L1107 `test_is_real_flags`. |
| SH-48 | CONFIRMED (with a note) | ST L199-201, L222-226, L228-243, L252-259, L262-265, L23-24; core/instrument_cache.py L238-251 (`InstrumentNotFoundError` for an unknown token); main.py L2441, L2961; spec L109-126, L317-319; tests L1079-1080, L1092-1093 (docstrings as quoted). Note: the row's pointer "L245-249 (`float` of LTP, bid and ask, outside the try: SH-10)" carries SH-10's error: on the committed feed those conversions cannot raise (data/live_feed.py L293-300, L576-586; see SH-10). |
| SH-49 | CONFIRMED | ST L751-761 (L752, L758 exact), L864-896 (L865-869, L885-890 as quoted), L363, L551; main.py L40 (`import core.time_authority as time_authority`), L2951; core/time_authority.py L94-110 (L95-97 exact; `now_ist` aware IST, `today_ist` the date string). |

| SH-50 | CONFIRMED | SR L114, L185-192, L288-299 (13 columns); orders/order_placer.py L2368-2378 (`close_trade` first) before L2472-2480; pointers orders/order_reconciler.py L1391-1410, orders/cnc_gtt_monitor.py L581-600; docs/slippage_intelligence.md L13 and core/schema.sql L1082 as quoted. INTERPRETATION label on "the row read is the closed row" right. |
| SH-51 | CONFIRMED | SR L100-101, L103-114 (L111-112 exact), L11-15; core/events.py L253-259, L290-296 (thread names `ev_<EventType>`), L309-311, L317-319, L354-365; docs/slippage_intelligence.md L5-7; main.py L3093-3101. The shared "quote" bucket competition (proposed SH-58) is a further route of the same construction, not a fault in this row. |
| SH-52 | CONFIRMED | SR L30-33 (quoted exactly), L122, L133, L142-143, L252-257, L265-282; core/schema.sql L316 (`order_id TEXT PRIMARY KEY -- broker-assigned ID`); orders/order_manager.py L305 ("broker_order_id is the PK (OMgr3)"); tests/unit/test_slippage_recorder.py L173-188, L191-200 (L194 exact), L203-211, L214-221. |
| SH-53 | CONFIRMED | ST L153, L35; every non-comment line touching `_active_innings` or `_last_price` (checker's grep: L152, L156 in `__init__`; L216, L253, L257, L442, L448, L456, L527, L580) sits under `with self._lock` (L215, L252, L437, L447, L455, L526, L560); `_eod_fired` written at L440 under the lock, read at L404 and L607 without it; `grep -n "threading\|Lock\|_lock"` of SR: exit 1; SR L106-110; core/events.py L280, L290-296; spec L321-325 as quoted. |
| SH-54 | CONFIRMED (with a note) | Checker's git grep -l per table name (D-07 exclusions; tests/, docs/ and *.md excluded) gives the same file lists as the row for `order_execution_log`, `trade_slippage_log` and `market_execution_context`. For `innings` as a whole word the list is config/system_config.yaml, core/config_loader.py, core/migrations.py, core/schema.sql, core/state_store.py, the ops_dashboard api, reader, template and tests, ST, reports/daily_report.py and scripts/backup_restore_drill.py. main.py appears only in a substring search (`max_innings`, L2954), as the row's "(L2954, the key)" implies. No order, signal, monitor, reconciler, EOD, fund or risk module names any of the four tables. Note: the row's conclusion is about the four tables; the in-memory `_active_innings` does gate entries through `is_tracking` (SH-36, SH-37), which the row states, and which is why SH-13's "minor" basis fails (SH-13 row). |

| SH-55 | CONFIRMED | ST L416-461 (docstring L416-424 as quoted; L426-427, L429-435, L437-442, L444-450, L455-456, L458-461), L404, L605, L607; spec L159-170; ST L158-163, L419-420, L452-454; tests L1272 exact. |
| SH-56 | CONFIRMED (with a note) | ST L541 exact, L543-553, L555-559 (exact), L560-580, L582-586, L589-597, L599-601, L604-609, L611-644, L632-638; spec L138-157 as quoted. Note: spec SH7 puts step 1 (P&L and duration) "Under RLock", while the code computes them before taking the lock (L546-553); they are local values, so nothing in the row's MATCH changes. |

Section A totals (56 records): CONFIRMED 43; CORRECTED 12 (SH-01, SH-04, SH-06, SH-09, SH-10, SH-11, SH-12, SH-13, SH-14,
SH-15, SH-19, SH-31); NOT SUPPORTED 1 (SH-28); OUT OF SCOPE 0. RESULT CHANGES: 1 (SH-28, ISSUE to MATCH for A11's side).
Result form corrected without a change of result: SH-31 (plain MATCH). Severity corrected: SH-13 ("minor" withdrawn; "latent"
kept); SH-28's "minor" falls with its ISSUE. KNOWN DEFECT: none given in the draft and none to be given; second readings
noted (no change of outcome) at SH-03 and SH-07.

### A.2 Addenda to section A (resumed run, 15-Dec-2026 13:18 IST; each row supersedes the row of the same ID above, which is left as written)

These addenda carry into section A the effects that sections D and G record (section D's "Effect on section A" note; section
G open point 5), and one erratum in the checker's own note. Every line cited was re-opened at 970aabf on this resumed run.

| ID | Final verdict | Note (file:line at 970aabf; the exact change) |
|---|---|---|
| SH-01 | CORRECTED (unchanged; a further note) | Beyond the wording change above and section D's added "3" sources (kickoff_module_39.txt L15; earlier lock L371), the earlier lock states both values together: docs/web_claude/01_module_instructions/modules_38_39_40_final.txt L377 "max_innings: int (default 3, validated 1-5)" (also L267 `max_innings=3` and L404 "Inning 3 completes -> no inning 4 (max_innings=3)") (AU6C-IS-016, section D.4). This offers a reconciling reading: the "3" sources (ST L70, spec L34, SYS L505) describe the default and the 1-to-5 sources (spec L228, ST L114, core/config_loader.py L1142) the permitted range. On that reading the conflict that remains is the schema comment's statement that the UNIQUE pair caps a trade at 3 innings (core/schema.sql L738), which the DDL does not do (L743-763: no CHECK on `inning_number`; L761 UNIQUE only). The record's result (ISSUE), "latent" and "(a) fails (no mechanism)" hold under both readings; Claude may prefer to state the basis as the schema comment's wrong statement of what the constraint enforces. |
| SH-04 | CORRECTED (unchanged; erratum in the checker's note) | "The error comes from P6-S120 and P6-S141" should read "P6-S120 and P6-S140": the A13 attribution of capital/fund_manager.py is at evidence file L1198 (in P6-S120, L1192) and L1678 (in P6-S140, which begins at L1644); P6-S141 (L1688) does not make it. Section B.5's statement-range row already gives P6-S140. The owner correction stands (A11_SOURCE_FILE_INVENTORY L112: `capital/fund_manager.py` "A09 (index L129)"). |
| SH-18 | CORRECTED (KNOWN DEFECT consideration; result ISSUE, "not latent" and the withheld "minor" unchanged) | Replaces the CONFIRMED verdict above. The record's "KNOWN DEFECT not considered: (a) fails (no mechanism distinguishes 0.0 from missing)" should read: "KNOWN DEFECT considered: (a) holds on a tenable reading (SR L139 `round(ev.slippage_pct, 4) if ev.slippage_pct else None` is the code's own test for a missing figure, applied to this value; the record's reading, that no mechanism exists for the zero case, is the other tenable reading of (a)); (b) holds (0.0 is falsy in Python, so a zero `slippage_pct` is stored as NULL for certain); (c) holds (a fill at exactly the expected price can arise under the committed set-up: INTERPRETATION); (d) fails: the monitor's documented convention returns 0.0 when no slippage can be computed (broker/order_monitor.py L141 "Returns 0.0 if expected == 0 to avoid ZeroDivisionError.", L143-144), so reading 0.0 as absent does not contradict every intent source found, although it contradicts AU6-IS-018 (core/schema.sql L1043 "Append-only raw FACTS only"). Not a KNOWN DEFECT under either reading of (a); not contested (both readings give the same outcome)." The NaN note in the row above stands (section G open point 5). |
| SH-46 | CORRECTED (result form and intent sources; RESULT UNCHANGED, MATCH for the parts named) | Replaces the CONFIRMED verdict above. The record cites only the re-issued spec for inning 1's cascade. The earlier lock (AU6C-IS-009) says at modules_38_39_40_final.txt L282-284 "If inning 1 ended with TGT AND trade.close_reason != 'EOD' AND still within market hours: Start inning 2." (TGT only), and the kickoff told the builder "No changes to that spec. Build exactly as locked." (kickoff_module_39.txt L7-11). The re-issued full spec names the earlier ("Re-issued standalone because modules_38_39_40_final.txt wasn't archived on your side. This file contains everything needed to build Module 39.", L5-7) and says "If exit_reason in ("SL", "TGT") AND inning_number < max_innings AND market_windows.is_market_open(now)" (L83-85). The naming source replaces the earlier one, and the code follows it (ST L401-406: `exit_reason in ("SL", "TGT")`). The cascade part should read "MATCH with a recorded conflict" (BRIEF_AUDIT_COMMON section 5). The earlier lock's own SH7 already cascades later innings on SL or TGT (L331-333), as the code does at ST L604-609. |
| SH-47 | CORRECTED (intent sources and result form; RESULT UNCHANGED, MATCH) | Replaces the CONFIRMED verdict above and refines section D's effect note: inning 1's cascade condition is SH-46's subject (ST L401-406), which SH-47 cites only as the callers' tests. SH-47's own subject, SH4, is where the earlier lock differs from the re-issue on two points the record does not name. (1) "Register symbol with live_feed for tick callbacks (if not already tracked via other means)" (earlier lock L299-300), which the code lacks: SH-06's ISSUE; the re-issue omits the step but still gives `live_feed` the role "subscribe to tick updates" (spec L54) and specifies the missing-tick WARNING (L166-168), so the omission does not replace the earlier statement (section G point 4). (2) "Add (trade_id, inning_number) to _active_innings dict" (earlier lock L301), where the re-issue says "Register in _active_innings dict under RLock" (L106) with no compound key, and the code keys by trade id with one active inning per trade (ST L150-152, L527). On the reading that the re-issue, which states that it "contains everything needed to build Module 39" (L5-7), replaces the earlier lock in full, point (2) gives "MATCH with a recorded conflict". Second tenable reading: the re-issue's silence does not replace the earlier key; the difference then has no route of its own (each inning is popped, ST L580, before the next starts, L632-638; `is_tracking`, `on_tick` and the EOD close iterate the values, L216, L256-257, L442), so it is recorded as a FACT with the row and no ISSUE is proposed. The result stays MATCH under both readings. |

Updated section A totals (supersede the totals above): 56 records: CONFIRMED 40; CORRECTED 15 (SH-01, SH-04, SH-06, SH-09,
SH-10, SH-11, SH-12, SH-13, SH-14, SH-15, SH-18, SH-19, SH-31, SH-46, SH-47); NOT SUPPORTED 1 (SH-28); OUT OF SCOPE 0. RESULT
CHANGES: 1 (SH-28, ISSUE to MATCH for A11's side). Result form corrected without a change of result: SH-31 (plain MATCH); SH-46
and SH-47 ("MATCH with a recorded conflict"). Severity corrected: SH-13 ("minor" withdrawn; "latent" kept); SH-28's "minor" falls
with its ISSUE. KNOWN DEFECT: none given in the draft and none to be given; consideration added at SH-18 (not given); second
readings noted (no change of outcome) at SH-03, SH-07 and SH-18.

STATUS: DONE

## Section B — Disposition verdicts (one row per slice line), then the E-ID and FH outcome check

Method: each line of inputs/allocation/AU6_ALLOCATION.txt (94 lines: A 30, B 18, D 1, E 31, G 14) was matched to its row in
draft sections 2.1 to 2.6; the disposition word and words were compared with the records as section A leaves them and with
the code at 970aabf; inherited items were compared field by field with the original records and the Audit Findings Register
(AFR) in /home/user/algocore_system at 5537631 (A02_AUDIT_2026-11-08.md, A03_AUDIT_2026-11-10.md, A04_AUDIT_2026-11-13.md,
A05_AUDIT_2026-11-15.md, A06_AUDIT_2026-11-18.md, A09_AUDIT_2026-12-06.md; AUDIT_FINDINGS_REGISTER_2026-11-06.md). Every
slice line appears exactly once in the draft (A 30, B 18 plus the 2 added sides, D 1, E 31, G 13 subsections plus the
statement range).

### B.1 Points for the AUDIT (30 lines)

| Manifest ID | STUDY item | Verdict | Note |
|---|---|---|---|
| A-168 | P6 AP-01 | CONFIRMED | NARROWED to MATCH follows SH-30 (CONFIRMED): ST L147, L213-214, L228-229, L273-274, L426-427 are the only uses of `_enabled`; SYS L493-495 states the design. |
| A-169 | P6 AP-02 | CONFIRMED | SH-01 (CORRECTED in wording only: four sources state 3, three state 1 to 5); disposition word and result unchanged. |
| A-170 | P6 AP-03 | CONFIRMED | SH-02 (CONFIRMED). |
| A-171 | P6 AP-04 | CONFIRMED | EXTENDED as stated; SH-03 (CONFIRMED). The STUDY's check corrected AP-04 to "(a) fails as well as (c)" (evidence file L1603); the draft's L1-025 row gives that reading and SH-03 the (b)-holds detail; both leave "not given". |
| A-172 | P6 AP-05 | CONFIRMED | EXTENDED (P6-M03) as stated; SH-04 is CORRECTED in its owner field only (capital/fund_manager.py is A09's, the kill sequence A13's), which does not touch the disposition. |
| A-173 | P6 AP-06 | CONFIRMED | SH-05 (CONFIRMED). |
| A-174 | P6 AP-07 | CONFIRMED | EXTENDED as stated; SH-06 CORRECTED in one line reference only. |
| A-175 | P6 AP-08 | CONFIRMED | SH-07 (CONFIRMED). |
| A-176 | P6 AP-09 | CONFIRMED (with a note) | NARROWED to MATCH holds; the words "the EOD module's own reading ("recover") differs and is recorded" are right as a FACT about two components' code. SH-31's result form is corrected to a plain MATCH (section A), which this row already gives ("result MATCH"). |
| A-177 | P6 AP-10 | CONFIRMED | SH-08 (static ISSUE) and SH-29 (runtime UNKNOWN), both CONFIRMED. |
| A-178 | P6 AP-11 | CONFIRMED (with a note) | Result ISSUE with MATCH part unchanged. Per SH-09's correction, the ISSUE's basis is a conflict between sources that the code resolves one way (spec SH5 L119-126 closes at the LTP, AU6C-IS-002, against the Audit #20 docstring ST L779-780); the row's words do not state a basis, so nothing in them is wrong. The manifest's "always 0.0" was narrowed by the STUDY's check (P6-S051); the draft's "0.0 in LTP mode" follows the correction. |
| A-179 | P6 AP-12 | CONFIRMED (with a note) | ISSUE, latent stands. Per SH-10's correction, the reachable raise points on the committed feed are in `_close_inning` and `_start_simulated_inning`, not ST L245 and L248-249 (data/live_feed.py L293-300, L576-586). |
| A-180 | P6 AP-13 | CONFIRMED | NARROWED to MATCH follows SH-32 (CONFIRMED; four publishers, each catches: orders/order_placer.py L2481-2486, orders/order_reconciler.py L1416-1421, orders/cnc_gtt_monitor.py L602-603, orders/eod_squareoff.py L526-527). |
| A-181 | P6 AP-14 | CONFIRMED | EXTENDED as stated; SH-11 CORRECTED in one line reference only (strategies/schema.py L90). |
| A-182 | P6 AP-15 | CONFIRMED | EXTENDED (key name differs) as stated; SH-12's owner correction (registry file A02's, census A15's) does not touch the disposition. "Minor" holds (section A). |
| A-183 | P6 AP-16 | CORRECTED | The words "ISSUE, latent, minor" should read "ISSUE, latent": SH-13's "minor" is not supported (section A; the simulated stop and target decide when an inning leaves `_active_innings`, ST L263-265, L580, and `is_tracking` blocks new real entries on the symbol while it stays, signals/signal_processor.py L1992-1997). Disposition word CONFIRMED unchanged. |
| A-184 | P6 AP-17 | CONFIRMED | EXTENDED (`fail_fast_no_silent`, docs/locked_decisions.yaml L434-435) as stated; SH-16 (CONFIRMED). |
| A-185 | P6 AP-18 | CONFIRMED (with a note) | SH-17 and SH-41 (CONFIRMED); A04 RD-01 unchanged. A further route of the same quote read (competition for the shared "quote" bucket with exit-path reads) is proposed as SH-58 (section C); it does not change this disposition. |
| A-186 | P6 AP-19 | CONFIRMED | SH-18 (CONFIRMED). |
| A-187 | P6 AP-20 | CONFIRMED (with a note) | EXTENDED (`leg` values "EOD" and "UNKNOWN") as stated; SH-19 CORRECTED in one line reference (dashboard text L1841-1845). Section A's completeness note adds that for an unresolved order `market_execution_context.leg` is NULL while the execution row says "UNKNOWN" (SR L133, L150, L177). |
| A-188 | P6 AP-21 | CONFIRMED | SH-20 (CONFIRMED; "minor" basis holds). |
| A-189 | P6 AP-22 | CONFIRMED | SH-21 (CONFIRMED); A11 side of L1-048. |
| A-190 | P6 AP-23 | CONFIRMED (with a note) | EXTENDED as stated; SH-22 (CONFIRMED). The size "about (1 + R:R) times the entry slip" is labelled INTERPRETATION in SH-22; the row repeats it without the label, so it should be read as that record's INTERPRETATION (open point 1, section G). |
| A-191 | P6 AP-24 | CONFIRMED | EXTENDED as stated; SH-23 (CONFIRMED). |
| A-192 | P6 AP-25 | CONFIRMED | EXTENDED (P6-M02 duplicates) as stated; SH-24 (CONFIRMED; the in-process OM12 guard, broker/order_monitor.py L992-994, keeps the duplicate route to a cross-process or second-publisher case, as section A notes). |
| A-193 | P6 AP-26 | CONFIRMED | SH-25 (CONFIRMED). |
| A-194 | P6 AP-27 | CONFIRMED | SH-26 (CONFIRMED). |
| A-195 | P6 AP-28 | CONFIRMED | "the STUDY's corrected wording ("may be lost")" is right: the STUDY's check corrected AP-28 to keep P6-S103's qualification (evidence file L1630, L1637-1639); SH-27 and SH-29 (CONFIRMED). |
| A-196 | P6 AP-29 | CONFIRMED | SH-33 (CONFIRMED). CONFIRMED with result MATCH is consistent: the point states facts only and names no conflicting source, unlike AP-01, AP-09 and AP-13, which the draft NARROWED. |
| A-197 | P6 AP-30 | CORRECTED | SH-28 is NOT SUPPORTED and its RESULT CHANGES TO MATCH for A11's side (section A). The row should read "NARROWED (A11 side of R-04): the facts hold (two innings readers have no non-test caller; `get_innings_for_date` is called at reports/daily_report.py L127), but `get_inning_summary_by_date` is kept uncalled as the documented backfill path of the deferred W13 view (core/state_store.py L2912-2913; docs/report_data_contract.md L418-422; docs/phase_c_cutover_runbook.md L141-142; docs/SYSTEM_MAP.md L196, AU6C-IS-004) and no source asks for a caller of `get_innings_for_trade` (ST L30-31); result MATCH; A03 Q-22's ISSUE stays A03's". |

### B.2 Inherited items and records, primary (18 lines)

Each quoted field was compared with the original record (heading, Owner bullet or table row) and the AFR row (classification,
treatment and status columns); every quoted field matches unless a note says otherwise.

| Manifest ID | Item | Verdict | Note |
|---|---|---|---|
| B-017 | L1-017 A03 H-10 | CONFIRMED (with a note) | Subject and owner match A03_AUDIT L854 and its Owner bullet (L873); classification "ISSUE; FACT; HISTORICAL", treatment "A03 treatment group TG13 (AGREED, 11-Nov-2026)" and status "AGREED" match AFR L392. Item 8 (A03_AUDIT L866: the `innings` cap comment, owner "A11 (item 8)") is SH-01. Note: SH-02 ("OPEN"), SH-06 (the SYS comment), SH-12 (the registry entry) and SH-30 are A11-side comment differences outside H-10's nine items (A03_AUDIT L859-867); the row calls them "A11-side comment differences", which is right, and SH-12's registry file is A02's (SH-12 correction). |
| B-018 | L1-018 A03 H-17 | CONFIRMED | A03_AUDIT L961 and Owner bullet (L971) match; AFR L399 "ISSUE; FACT", TG7 (AGREED, 11-Nov-2026), AGREED. A11 side SH-25 (CONFIRMED). |
| B-019 | L1-019 A03 P-01 | CONFIRMED | A03_AUDIT L1577 and Owner bullet (L1587) match; AFR L423 "ISSUE; KNOWN DEFECT (provisional); FACT; INTERPRETATION; HISTORICAL", TG5 (AGREED, 11-Nov-2026), AGREED. A11 side SH-34 and SH-31 (MATCH); P-01's classification unchanged. |
| B-021 | L1-021 A03 Q-04 | CONFIRMED | A03_AUDIT L1941 and Owner bullet (L1951) match; AFR L439 "ISSUE; FACT; INTERPRETATION", TG9 (AGREED, 11-Nov-2026), AGREED. A11 side SH-16. |
| B-027 | L1-027 A03 Q-25 | CONFIRMED | A03_AUDIT L2223 and Owner "A11." (L2232) match; AFR L459: classification "UNKNOWN / NOT ESTABLISHED", treatment column "OPEN", status "UNKNOWN / NOT ESTABLISHED (no treatment)", as quoted. Static ISSUE SH-08 separate; runtime kept UNKNOWN (SH-29). |
| B-038 | L1-038 A04 RD-01 | CONFIRMED (with a note) | A04_AUDIT heading and Owner bullet match; AFR L792 "ISSUE; KNOWN DEFECT (provisional); FACT; INTERPRETATION; HISTORICAL", TG11 (AGREED, 13-Nov-2026), AGREED. RD-01's KNOWN DEFECT stays A04's. Note: proposed SH-58 (section C) adds the bucket-competition route of the same read. |
| B-048 | L1-048 A04 MO-05 (also: AU4) | CONFIRMED | A04_AUDIT heading and Owner "A04 (A10 and A11 for the consumers)" match; AFR L839 "ISSUE; FACT; HISTORICAL", TG20 (AGREED, 13-Nov-2026), AGREED. AU6 primary; AU4's side named. A11 side SH-21. |
| B-056 | L1-056 A04 CG-26 | CONFIRMED | A04_AUDIT L4966: subject, "MATCH; FACT", owner "A04 (A10, A11 for their settings)" match. A11 side SH-35. |
| B-057 | L1-057 A05 LF-12 | CONFIRMED | A05_AUDIT heading (quoted with an ellipsis, the full subject ends "... and the bid and ask meant for the shadow tracker stay 0.0") and Owner bullet match; AFR L970 "ISSUE; FACT; INTERPRETATION; HISTORICAL", TG2 (AGREED, 17-Nov-2026), AGREED. A11 side SH-09, SH-45. |
| B-069 | L1-069 A06 PQ-12 | CONFIRMED | A06_AUDIT L3989: subject and result cell "MATCH. Owner A06. Not counted here: ..." match the row's quotation. A11 side SH-36. |
| B-070 | L1-070 A06 PQ-13 | CONFIRMED | A06_AUDIT L3990: subject and result cell "MATCH (no age check, ...). Owners A07 (gate) and A18 (retest); A06 (the expiry rule)." match. A11 side SH-37. |
| B-082 | L1-082 A09 PD-01 | CONFIRMED | A09_AUDIT heading and Owner bullet match; AFR L1659 "ISSUE (minor), with MATCH parts. FACT; HISTORICAL; INTERPRETATION", "A09 batch 2, group PD-B, T3: treatment OPEN (Open Issues Register A09-38)", "OPEN QUESTION" match. A11 side SH-11 (A09's formulas not re-audited) and SH-13. |
| B-111 | R-02 A03 H-03 | CONFIRMED | A03_AUDIT L756 (record line as the manifest says) and Owner bullet match; AFR L385 "ISSUE; FACT; INTERPRETATION", AGREED (treatment TG4). A11 side SH-24. |
| B-113 | R-04 A03 Q-22 | CORRECTED | The quotation matches (A03_AUDIT L2183 and Owner bullet; AFR L456 "ISSUE; FACT", TG7, AGREED). The A11-side cell "ISSUE, minor, with MATCH part" changes with SH-28 (NOT SUPPORTED; RESULT CHANGES TO MATCH for A11's side): it should read "MATCH at A11's side: `get_innings_for_date` called (reports/daily_report.py L127); `get_inning_summary_by_date` kept as the documented backfill path (AU6C-IS-004); `get_innings_for_trade` exists as SH10 lists; Q-22's ISSUE, classification and status stay A03's". |
| B-131 | R-22 A02 K-60 | CONFIRMED | A02_AUDIT L2327: "`shadow_tracker` (L492; 3)", "MATCH (3), FACT", owner "A11", as quoted. A11 side SH-38. |
| B-134 | R-25 A02 K-69 | CONFIRMED | A02_AUDIT L2336: "`slippage_bands` (L712; 1)", "MATCH (1), FACT; ...", owner "A10, A11, A15", as quoted. A11 side SH-39, SH-44. |
| B-143 | R-34 A03 Q-44 | CONFIRMED | A03_AUDIT L2271: "Innings", "MATCH; FACT", owner "A11; A03", as quoted. A11 side SH-40. |
| B-147 | R-38 A04 RD-34 (also: AU2) | CONFIRMED | A04_AUDIT L2886: "`get_quote_raw`: the raw return contract", "MATCH; FACT", owner "A04 (A10, A11, A13 callers)", as quoted. A11 side SH-41. |

Added sides (not slice lines of AU6; checked for completeness; section E repeats them): L1-010 A02 T-14 (A02_AUDIT L1156 and
Owner bullet; AFR L267 "ISSUE; FACT; OPEN QUESTION", "Batch T3 group G3 (AGREED, 09-Nov-2026)", "AGREED") and L1-025 A03 Q-09
(A03_AUDIT L2011 and Owner bullet; AFR L444 "ISSUE; FACT; INTERPRETATION", TG5, AGREED): quotations CONFIRMED; both marked
"Disposition in AU3" and "Disposition in AU5" as BRIEF_AU6 section 1 requires.

### B.3 Consolidated UNKNOWN item (1 line)

| Manifest ID | Item | Verdict | Note |
|---|---|---|---|
| D-U-15 | A11-U-15 | CONFIRMED | Kept UNKNOWN / NOT ESTABLISHED (no new admissible evidence; the legacy texts SYS L494-502, docs/audit/tick_candle_dormancy_25jul2026.md L123-129 and docs/SYSTEM_MAP.md L83 are HISTORICAL accounts); static sides at SH-06 and SH-09; the H34 list P6-S137 (a) to (m) matches the STUDY one for one (SH-29 row, section A). |

### B.4 Functions (31 lines)

All 31 functions exist at the slice's start lines (checker's `grep -n "def "` of SR and ST at 970aabf: SR L40, L44, L50, L57,
L64, L76, L103, L117, L154, L185, L195, L220, L247, L288; ST L119, L199, L203, L221, L269, L415, L465, L534, L648, L689, L751,
L757, L768, L803, L813, L864, L884).

| Manifest ID | Function | Verdict | Note |
|---|---|---|---|
| E-078 | SR `_is_long` | CONFIRMED | MATCH SH-42. |
| E-079 | SR `adverse_entry_slip` | CONFIRMED | MATCH SH-42. |
| E-080 | SR `adverse_sl_slip` | CONFIRMED | MATCH SH-42. |
| E-081 | SR `favorable_tgt_slip` | CONFIRMED | MATCH SH-42. |
| E-082 | SR `calc_rr_damage_pct` | CONFIRMED | MATCH SH-43; reference bias ISSUE SH-22. |
| E-083 | SR `get_price_band` | CONFIRMED | MATCH SH-44; band-source ISSUE SH-23. |
| E-084 | SR `SlippageRecorder.__init__` | CONFIRMED (with a note) | MATCH SH-51, SH-33; ISSUE SH-26, SH-27. The two subscriptions at SR L113-114 are also the subject of proposed SH-59 (no `OrderPartiallyTerminated` subscription; section C). |
| E-085 | SR `_on_order_filled` | CONFIRMED | MATCH SH-52, SH-42; ISSUE SH-18, SH-21, SH-24. |
| E-086 | SR `_record_context` | CONFIRMED (with a note) | MATCH SH-41; ISSUE SH-16, SH-17, SH-19, SH-25. The quote read at SR L159 is also the subject of proposed SH-58 (section C). |
| E-087 | SR `_on_position_closed` | CONFIRMED | MATCH SH-50; ISSUE SH-16, SH-23, SH-24. |
| E-088 | SR `build_trade_slippage_row` | CONFIRMED | MATCH SH-43, SH-44; ISSUE SH-22, SH-23. |
| E-089 | SR `build_trade_slippage_row._pct` | CONFIRMED | MATCH SH-43. |
| E-090 | SR `_enrich_order` | CONFIRMED | MATCH SH-52; ISSUE SH-16, SH-20. |
| E-091 | SR `_fetch_trade` | CONFIRMED | MATCH SH-50; ISSUE SH-16. |
| E-092 | ST `ShadowTracker.__init__` | CONFIRMED | MATCH SH-30, SH-31 (plain MATCH, section A), SH-34; ISSUE SH-06, SH-08, SH-11. |
| E-093 | ST `set_instrument_cache` | CONFIRMED | MATCH SH-48. |
| E-094 | ST `is_tracking` | CONFIRMED | MATCH SH-36, SH-37; ISSUE SH-04. |
| E-095 | ST `on_tick` | CONFIRMED (with a note) | MATCH SH-48; ISSUE SH-03, SH-09, SH-10. Proposed SH-57 (section C) adds the delay of the feed's consumer thread by the synchronous close run from `on_tick` (ST L262-265). |
| E-096 | ST `_on_position_closed` | CORRECTED (record added; outcome kind unchanged) | MATCH SH-46, SH-32; ISSUE SH-07, SH-11, SH-14, SH-23; add ISSUE SH-01: the cascade's cap test `1 < self._max_innings` is in this function (ST L403). |
| E-097 | ST `_on_eod_complete` | CONFIRMED | MATCH SH-55; ISSUE SH-05, SH-06, SH-07. |
| E-098 | ST `_start_simulated_inning` | CONFIRMED | MATCH SH-47; ISSUE SH-01 (inning number `prev + 1` with no cap of its own, ST L485), SH-03 (late registration, ST L526-527). |
| E-099 | ST `_close_inning` | CORRECTED (record added; outcome kind unchanged) | MATCH SH-56; ISSUE SH-03, SH-04, SH-05, SH-14; add ISSUE SH-01: the cascade's cap test `inning.inning_number < self._max_innings` is in this function (ST L606). Proposed SH-57 also lies here (the UPDATE under the lock, the cascade's `fetch_all` and the alert on the caller's thread). |
| E-100 | ST `_compute_sl_tgt` | CONFIRMED | ISSUE SH-11, SH-13 (SH-13's severity corrected, section A). |
| E-101 | ST `_send_alert` | CONFIRMED | ISSUE SH-15. |
| E-102 | ST `_now` | CONFIRMED | MATCH SH-49. |
| E-103 | ST `_today_ist` | CONFIRMED | MATCH SH-49. |
| E-104 | ST `_check_hit` | CONFIRMED | MATCH SH-45; ISSUE SH-09. |
| E-105 | ST `_calc_pnl` | CONFIRMED | MATCH SH-45. |
| E-106 | ST `_derive_sl_tgt_from_strategy` | CONFIRMED | ISSUE SH-11 (unreachable on the committed wiring: no `strategies` argument at main.py L2946-2958). |
| E-107 | ST `_parse_ts` | CONFIRMED | MATCH SH-49; ISSUE SH-14. |
| E-108 | ST `_make_naive` | CONFIRMED | MATCH SH-49. |

### B.5 Areas, flows and statements (14 lines)

| Manifest line | Item | Verdict | Note |
|---|---|---|---|
| G | STUDY 8.1 | CONFIRMED | SH-30, SH-33, SH-51; SH-06, SH-10, SH-34 cover construction (main.py L2946-2961, L3093-3101), the dispatcher (main.py L2964-2969) and the EOD-log read. |
| G | STUDY 8.2 | CONFIRMED (with a note) | SH-16 to SH-21, SH-41 to SH-44, SH-50 to SH-52; proposed SH-58 and SH-59 (section C) add two recorder routes. |
| G | STUDY 8.3 | CONFIRMED | SH-01 to SH-15, SH-45 to SH-49, SH-55, SH-56. |
| G | STUDY 8.4 | CONFIRMED (with a note) | SH-04, SH-26, SH-27, SH-32, SH-51; proposed SH-59 adds the `OrderPartiallyTerminated` event, which no AU6 subscriber receives (broker/order_monitor.py L1037-1050). |
| G | STUDY 8.5 | CONFIRMED | SH-36, SH-37, SH-39, SH-54 (is_tracking at signals/signal_processor.py L928, L2048, L2405; get_price_band at orders/order_placer.py L983-991). |
| G | STUDY 8.6 | CONFIRMED | SH-03, SH-22 to SH-25, SH-40, SH-50. |
| G | STUDY 8.7 | CONFIRMED | SH-05, SH-07, SH-08, SH-27, SH-31, SH-34, SH-55. |
| G | STUDY 8.8 | CONFIRMED | SH-01, SH-11, SH-35, SH-38, SH-39. |
| G | STUDY 8.9 | CONFIRMED (with a note) | SH-04, SH-10, SH-13, SH-14, SH-16, SH-18, SH-32, SH-49, SH-53; proposed SH-57 adds the publisher and feed-consumer delay (the STUDY's P6-S119, added at the STUDY's check, names it; no draft record does). |
| G | STUDY 8.10 | CONFIRMED (with a note) | SH-12, SH-28 (now MATCH, section A), SH-54; checker's git grep confirms scripts/reconstruct_excursions.py names none of the four tables (exit 1). |
| G | STUDY 8.11 | CONFIRMED (with a note) | Table 2.3; the R-04 row changes with SH-28 (B-113 above). |
| G | STUDY 8.12 | CONFIRMED (with a note) | Tables 2.1 and 2.2 and SH-29; A-183 and A-197 change (above). |
| G | STUDY 8.13 | CONFIRMED | Section 5 and section 12; P6-S142 carried as answered by the approved index (evidence file L1700-1710: "Answered by the approved index (Round 6 record, section 4, H5-1; P7-S131; STUDY section 19.2)"); STUDY section 19 has no line in the slice. |
| G | P6-S001..P6-S143 + P6-M01..P6-M03 (146) | CORRECTED | The draft states "Statements without a source or wrong at the baseline: none found beyond the corrections the STUDY's own check already made". The checker finds two: P6-S120 (evidence file L1198) and P6-S140 (L1678) call capital/fund_manager.py's lock and `release_used` A13's, while A11_SOURCE_FILE_INVENTORY L112 gives the file to A09 ("A09 (index L129)"); and P6-S123 (3) lists ST L245 and L248-249 among the tick path's uncaught raise points, which ticks from the committed feed cannot reach (data/live_feed.py L293-300 build floats; L576-586 drop a None or 0.0 `last_price`). Both go to section I. The draft itself repeats the first in SH-04 and the second in SH-10 and SH-48 (section A). |

### B.6 E-ID and FH outcome check

- E-IDs: 31 of 31 have an outcome in draft section 2.4; 29 CONFIRMED, 2 CORRECTED (E-096 and E-099: SH-01 added); every cited
  record exists and covers code in the function. No E-ID is left without a record.
- FH rows: the slice has none (section F, 0 lines); draft section 2.5 says "None": CONFIRMED. No FH-36, FH-37 or FH-38 row is in
  AU6's slice; SH-27's and P6-S103's mention of FH-37 (A10's fill-map rehydration) is a citation only and re-audits nothing.

Section B totals (94 slice lines): A 30 (CONFIRMED 28, CORRECTED 2: A-183, A-197); B 18 (CONFIRMED 17, CORRECTED 1: B-113); D 1 (CONFIRMED 1); E 31
(CONFIRMED 29, CORRECTED 2: E-096, E-099); G 14 (CONFIRMED 13, CORRECTED 1: the statement-range line). Total CONFIRMED 88,
CORRECTED 6.

STATUS: DONE

## Section C — Proposed new records (full form) and missed items

Correction of the checker's own running note (made before the resumed run, never part of a verdict): the first run's note
for proposed SH-57 said that a full tick queue makes the feed call `soft_kill("LIVEFEED_QUEUE_FULL")`. At 970aabf main.py
L2927-2938 builds `LiveFeedManager` with no `kill_switch` argument (default None, data/live_feed.py L44, L76; no other
assignment in non-test code, checker's git grep), so on a full queue the feed logs CRITICAL twice and drops the tick
(data/live_feed.py L302-322). The queue consequence is A05's and needs about 10,000 queued ticks during one delay, which the
committed subscriptions (only OP's exit-retry tokens, orders/order_placer.py L3404; P2-S089) make remote; it is not proposed.
Re-proof found a nearer consequence of the same synchronous work, proposed below as SH-57.

##### proposed SH-57 — The tracker's synchronous close runs on the live feed's single consumer thread, which also runs OP's exit-retry tick callback, so a slow close delays the retry of a failed exit for every symbol (ISSUE, latent)
- Area and flow: STUDY 8.3 and 8.9 (H30); `on_tick` into `_close_inning` on the feed's consumer thread; the order placer's
  exit-retry tick callback on the same thread.
- Issue category (and categories examined): weakness (a simulation's blocking work coupled to a protection-retry path through
  one shared thread); consistency across components. Examined also: concurrency (no lock cycle: the feed takes its own lock
  only to copy the callback list, data/live_feed.py L594-596), failure handling (exceptions stay per callback: L602-618, so
  only the delay crosses over). Not applicable: calculation.
- Intended behaviour and source: spec SH14 L256-258 "tick callback fires on live_feed consumer thread" and SH5 L119-126 (the
  close inside `on_tick`): the design places the close on that thread (HISTORICAL); the feed's docstring data/live_feed.py
  L30-32 "registered callbacks via a bounded queue and single consumer thread (audit 3.3: no thread-per-callback)" and its
  FIX-029 text L306-308 "consumer thread may be dead or subscribers blocked" (a blocked subscriber treated as a failure
  condition) (AU6C-IS-006); OP's retry docstring orders/order_placer.py L3433-3436 "FIX-061: Callback for LiveFeed ticks to
  retry exit placement. Called when any tick arrives." (AU6C-IS-007). No source states how long a subscriber may hold the
  thread or that the tracker must not delay other subscribers: intent on that point not established; the ISSUE rests on the
  weakness the code demonstrates (BRIEF_AUDIT_COMMON section 5).
- Actual code path: main.py L2964-2971 (`_tick_dispatcher`: candle store, then `shadow_tracker.on_tick`, registered first);
  orders/order_placer.py L3404-3409 (`subscribe` and `register_callback(self._on_ltp_tick_for_retry)` on the same
  `LiveFeedManager`, at the first exit retry), L3431-3475 (the retry runs on a tick for a pending symbol); data/live_feed.py
  L594-618 (one consumer thread calls each callback in turn for each batch); orders/shadow_tracker.py L262-265 (`on_tick`
  calls `_close_inning` on a hit), L560-580 (UPDATE under the RLock through core/state_store.py L2853, `BEGIN IMMEDIATE`
  L531, `busy_timeout = 30000` L112), L604-638 (cascade: `is_market_open` L608, `fetch_all` L611-615, the inning-2 INSERT in
  `_start_simulated_inning` L517), L599-601 (the comment "# Alert outside lock (can be slow)" and the call) and L689-742 (`_send_alert`: the trades read L705-708 and the synchronous
  `notifier.send` L737-742; what `send` does is A14's).
- Actual behaviour and effective value: FACT: while the tracker's close runs on the consumer thread, no later callback of the
  same batch and no later batch runs, OP's exit-retry callback included; each queued batch waits for it. INTERPRETATION:
  the delay is bounded by the waits in the close (up to the 30 s busy timeout for the UPDATE and again for the inning-2
  INSERT, the cascade's read, and the notifier's send time); during it a pending retry of a failed exit leg, for any symbol,
  is not attempted. Committed `shadow_tracker.enabled: false` (SYS L504, FACT about the file): `on_tick` returns at ST
  L228-229, so the case does not arise at the committed value; production value UNKNOWN / NOT ESTABLISHED. The case also
  needs ticks for an inning's symbol, which only an exit-retry subscription provides on the committed wiring (SH-06).
- Evidence and reasoning: lead: none in the STUDY (P6-S119 names the delay of the event publishers, not of the feed's other
  callbacks; P2-S089 to P2-S094 describe the retry callback, not what shares its thread); the code lines above. SH-04 names
  waits on the tracker's lock and the candle store's ticks of the same batch (main.py L2964-2969), not the separate OP
  callback; SH-10 names the exception route, which does not cross callbacks (data/live_feed.py L602-618).
- Result and classification: ISSUE (weakness demonstrated by the code: a protection-retry path waits on a simulation's
  blocking I/O). FACT (lines, ordering); INTERPRETATION (bounds of the delay). KNOWN DEFECT not considered: (a) fails (no
  mechanism in the code isolates subscribers from one another's duration; the per-callback try covers exceptions only).
- Severity or impact: latent (`shadow_tracker.enabled: true` and an inning hit while an exit retry is pending). Not minor:
  it can delay the retry of an exit for an unprotected position (BRIEF_AUDIT_COMMON section 5).
- Owner: A11 (the tracker's tick path; the exit-retry path, AU2's records); A05 (the feed's single consumer thread, pointer
  only); A01 (the dispatcher in main.py, pointer only); A03 (the transaction and busy timeout, pointer only); A14
  (`notifier.send`, pointer only).
- Cross-reference: SH-04, SH-06, SH-10; P6-S119, P6-S120; P2-S089 to P2-S094 (AU2's exit-retry records); A05 LF-12 and
  A01's dispatcher (pointers, unchanged).
- Depends on: none.
- Rama: not needed for the classification; whether a simulation may share the tick thread with protection retries is a
  design question for Phase 2, not asked here.

##### proposed SH-58 — The recorder's post-fill quote read draws on the "quote" bucket that exit-path price reads share, with no priority, so the "NEVER blocks or affects trade execution" claim does not cover token competition (ISSUE; runtime effect UNKNOWN / NOT ESTABLISHED)
- Area and flow: STUDY 8.2 and 8.9; `_record_context` after every Live `OrderFilled`; the shared client-side rate limiter.
- Issue category (and categories examined): intended against actual (the isolation claim); weakness (shared resource with no
  priority). Examined also: concurrency (the recorder waits on its own executor thread), failure handling (a limiter timeout
  in the recorder is caught at SR L173-174). Not applicable: calculation.
- Intended behaviour and source: SR L11-15 "SAFETY: this NEVER blocks or affects trade execution. It subscribes ASYNC
  (dedicated background thread ...) ... A recording failure can only lose a log row, never a trade." (the draft's source for
  SH-17); core/schema.sql L1045-1046 "Recording is best-effort + decoupled (async event subscribers) so it can NEVER block or
  fail trade execution."; docs/slippage_intelligence.md L5-7 "it **can never block or fail trade execution**"; and
  config/broker_limits.yaml L14 "H-24 / F.1: bumped from 1 to relax quote serialization under burst" (AU6C-IS-005: the
  legacy team's own record that quote reads serialize under burst). HISTORICAL.
- Actual code path: orders/slippage_recorder.py L113 (async `OrderFilled` subscription), L150, L157-159 (`get_quote_raw`
  inside the try); broker/zerodha_adapter.py L1818 (`self._rl.acquire(_CATEGORY_MAP["get_quote"])`, category "quote",
  L262); config/broker_limits.yaml L13-15 (`quote: burst: 3, rate_per_sec: 3`); broker/rate_limiter.py L177-225 (`acquire`
  blocks until a token is free or `max_wait_sec`, default 30.0 at L152, then raises; no priority or queue, A04 RL-13). The
  same bucket serves exit-path price reads: orders/eod_squareoff.py L1138 and L1534 (`_place_marketable_limit_exit`),
  orders/structure_exit_manager.py L638 (`_ltp`), orders/cnc_gtt_monitor.py L705 (`_resolve_exit_price`),
  capital/kill_switch.py L1355 (the forced-exit LTP), orders/order_placer.py L4051 (`_fetch_ltp`) and L4078
  (`_check_liquidity`), orders/order_protocol_limit.py L256 (`_circuit_limits`), broker/order_monitor.py L327 (the MARKET
  leg's expected price), all through `get_quote` (L1730, token at L1757) or `get_quote_raw` (L1818).
- Actual behaviour and effective value: FACT: every Live fill costs the "quote" bucket one token on the recorder's executor
  thread, in the same bucket and with the same standing as the exit-path reads above; the recorder is built and subscribed
  whatever `shadow_tracker.enabled` says (main.py L3093-3101). INTERPRETATION: when fills arrive in a burst (for example
  an end-of-day square-off, where each exit fill triggers a recorder read while the EOD module prices the next exit through
  the same bucket), the recorder's reads use tokens that an exit-path read would otherwise take at once, so that read waits
  for refill (about one third of a second per token at the committed rate). Whether such waits occurred, and how long, is
  UNKNOWN / NOT ESTABLISHED (runtime counts; A04 RL-12 keeps the bucket-demand side UNKNOWN).
- Evidence and reasoning: lead: P6-S025, P6-S026 (the read and its bucket; neither names the competition); A04 RL-12 (the
  shared "quote" demand, "shared with the entry pipeline, the gate, the probe and the slippage recorder"; A04's record,
  unchanged) and RL-13 (no order of service among waiters; unchanged). The claim rests on two mechanisms, the async thread and
  the try/except (SR L11-14); neither touches the shared token budget, so the claim's guarantee does not hold for this route.
- Result and classification: ISSUE (a difference between the stated guarantee and what the mechanism covers), with the
  runtime effect UNKNOWN / NOT ESTABLISHED. FACT (lines, bucket, values in the file); INTERPRETATION (the burst
  arithmetic). KNOWN DEFECT considered: (a) holds (the async subscription and try/except are the code's mechanism for "never
  affects"); (b) fails: a delay needs an exhausted bucket at the moment of an exit read, which is not certain; (c) and (d) not
  reached. Not a KNOWN DEFECT.
- Severity or impact: not latent (committed wiring and committed bucket values); size not established. Not minor: the route
  can delay exit pricing and placement (BRIEF_AUDIT_COMMON section 5).
- Owner: A11 (the recorder's read and its claim); A04 (the limiter, the bucket budget and the categories, parts RL and RD,
  pointer only); A12 (the EOD exit pricing), A13 (the kill switch's forced-exit read), A10 (OP's and LIM's reads): pointers
  only.
- Cross-reference: SH-17 (the 429 route of the same read), SH-41, SH-51; A04 RL-12, RL-13, RD-01, RD-34 (unchanged); P6 AP-18.
- Depends on: none.
- Rama: not needed for the classification.

##### proposed SH-59 — A partially filled order that ends CANCELLED, FAILED or EXPIRED is published as `OrderPartiallyTerminated`, which the recorder does not subscribe, so its fill gets no execution or context row (ISSUE, latent)
- Area and flow: STUDY 8.2 and 8.4 (G26); the recorder's subscriptions; the monitor's terminal-with-partial-fill route.
- Issue category (and categories examined): intended against actual (the table's stated grain); flow and state (an event the
  recorder never receives). Examined also: consistency across components (the order placer handles the event). Not
  applicable: calculation, concurrency.
- Intended behaviour and source: core/schema.sql L1049 "TABLE 31: order_execution_log — one row per filled broker order/leg.";
  docs/slippage_intelligence.md L11-14 (grain "one row per filled order/leg", "Written on" "`OrderFilled` event (async)"; the
  context row also on `OrderFilled`); SR L5 "order_execution_log -- one row per filled order/leg (on OrderFilled)". The
  sources state both the grain and the trigger; for a partial fill that never reaches COMPLETE they conflict, because the
  trigger never fires (core/events.py L113-116: "Emitted when an entry order fills partially (qty_filled > 0) then gets
  terminated before COMPLETE"; OP's docstring orders/order_placer.py L1792-1795: "... the order never reached COMPLETE so
  OrderFilled did not fire"). HISTORICAL.
- Actual code path: orders/slippage_recorder.py L113-114 (subscriptions: `OrderFilled`, `PositionClosed` only);
  broker/order_monitor.py L1022-1050 (`_handle_terminal`: when `entry.filled_qty > 0` it publishes `OrderPartiallyTerminated`
  with the filled quantity and average price, reason "CANCELLED", "FAILED" or "EXPIRED"), L928-931 and L966-969 (callers);
  core/events.py L110-127 (the event, "FIX-028 ... Naked position protection: OrderPlacer subscribes and places exits for the
  filled quantity"); orders/order_placer.py L697 (the only subscriber, checker's git grep of non-test code) and L1788-1800
  (records the partial entry and places exit legs); `OrderFilled` is constructed only at broker/order_monitor.py L1000 and,
  paper-only, broker/zerodha_adapter.py L2394.
- Actual behaviour and effective value: FACT: for such an order no `order_execution_log` row and no `market_execution_context`
  row is written for the filled quantity; the trade continues (OP records it as OPEN and protects it), and its later exit
  fills and its `PositionClosed` are recorded as usual, so the trade's roll-up exists while its entry has no execution row.
  INTERPRETATION: entry slippage from partial-then-terminated orders is absent from the execution log that the tolerance
  calibration reads (docs/slippage_intelligence.md L57-68). Whether such orders occurred in production is UNKNOWN / NOT
  ESTABLISHED.
- Evidence and reasoning: lead: none (the STUDY's P6 statements name `OrderFilled` and `PositionClosed` only; A04 MO-48 maps
  the subscribers, MATCH at A04's side, unchanged). The code lines above.
- Result and classification: ISSUE (a conflict between the stated grain and the stated trigger, which the code resolves toward
  the trigger, leaving the grain unmet for this case). FACT; INTERPRETATION (effect on calibration). KNOWN DEFECT not
  considered: (a) fails (no mechanism in the recorder for the partial case).
- Severity or impact: latent (needs a broker answer of a partial fill followed by CANCELLED, FAILED or EXPIRED, not
  established at runtime). Not minor: the audit trail of fills is incomplete for that case (BRIEF_AUDIT_COMMON section 5).
- Owner: A11 (the recorder's subscriptions); A04 (the publisher and its contract, broker/order_monitor.py, pointer only); A10
  (OP's handler of the event, pointer only).
- Cross-reference: SH-21, SH-24, SH-52; A04 MO-48 (unchanged); FIX-028 (HISTORICAL).
- Depends on: none.
- Rama: not needed for the classification.

Other items examined and not proposed: (1) the full-tick-queue consequence above (A05's; remote at the committed
subscriptions). (2) The leg mismatch between the two rows of an unresolved fill (SR L133 against L150, L177): recorded as a
completeness note on SH-19 (section A), not a separate record. (3) The MARKET leg's `intended_price` as a monitor substitute
(broker/order_monitor.py L316-338, L469): a completeness note on SH-21 (section A). (4) The in-process duplicate guard
(broker/order_monitor.py L992-994): a note on SH-24 (section A).

STATUS: DONE

## Section D — Intent-source re-search (one row per Document 04 section 5.1 family); added sources; corrections to cited sources

All legacy sources below are HISTORICAL; legacy texts that state runtime facts are HISTORICAL accounts, not admissible
runtime evidence. Every search in the legacy clone ran as `git grep` with the four D-07 exclusions of BRIEF_AUDIT_COMMON
section 7; no excluded file was opened.

### D.1 Re-search by family

| Family (Document 04 section 5.1) | How searched by the checker | What found | Sources added |
|---|---|---|---|
| Configuration by key (YAML, schema comments, loaders) | SYS L488-510, L664-720 and core/schema.sql L728-770, L1036-1142 re-read; core/config_loader.py L1139-1150, L2011, L2027-2029; config/expected_managers.yaml L205-211; config/broker_limits.yaml read in full; `git grep` of `shadow_tracker`, `max_innings`, `alert_per_inning`, `slippage_bands` over non-test .py, .yaml, .js and .sh | As the draft, plus the quote bucket's comment (the legacy team's note that quote reads serialize under burst) | AU6C-IS-005 |
| Environment variables (by name only) | `grep -n "environ\|getenv"` of SR and ST, and of main.py L2945-2958 and L3088-3101 | None (exit 1), as the draft | none |
| Strategy files | config/strategies/*.yaml (`sl_method`, `tgt_method`), strategies/schema.py L42, L85-95 | As the draft (16 files, FIXED_PCT and RISK_REWARD; `StrategyConfig`); `sl_gap_buffer_pct` is L90 (SH-11 correction) | none |
| Documents and legacy technical records (docs/, the five existing technical records) | `git grep -l -i` of `shadow_tracker`, `slippage_recorder`, `ShadowTracker`, `SlippageRecorder`, `market_execution_context`, `trade_slippage_log`, `order_execution_log`, "shadow inning" in docs/ (59 files listed); targeted `grep -n` of each for the records' subjects; read in full or in the cited ranges: the module 39 spec, docs/web_claude/01_module_instructions/modules_38_39_40_final.txt L225-440, kickoff_module_39.txt L1-30, docs/audit/mo9_slippage_reference_hold_25jul2026.md (99 lines), docs/audit/effect_verification_contract_01aug2026.md L1-20, L45-56, L150-165, docs/audit/integrity_audit_2026.md L108-118, L256-266, docs/MASTER_PENDING_28-Jul-2026.txt L470-482, docs/SYSTEM_MAP.md L83 and L196, docs/report_data_contract.md L418-422, docs/phase_c_cutover_runbook.md L141-142, docs/audit/daily_report_redesign_phase0_data_audit_30jun2026.md L75-91, L235. The five records in /home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/00_EXISTING_LEGACY_TECHNICAL_RECORDS/ searched with `grep -n -i` for "shadow", "slippage", "innings", "execution_log", "market_execution_context", "trade_slippage", "is_tracking", "SHADOW_INNING"; hits read | The earlier module 39 lock (SH1 to SH15) that the re-issued full spec replaces, with statements the draft did not use; the stop-reference instruction and its hold (M-O9); the registry's measuring tree and the feed's "DORMANT BY DECISION"; HISTORICAL runtime accounts. The five technical records hold no intent statement for AU6's components; they describe the code at `e7bf477` (970aabf plus the S&R shadow files and a `force_qty` working-tree change) dated 18-Sep-2026, and their facts agree with 970aabf except one description (section I) | AU6C-IS-001, AU6C-IS-004, AU6C-IS-008 to AU6C-IS-014 |
| Comments and docstrings | SR and ST re-read in full; data/live_feed.py L25-90, L255-330, L580-625; orders/order_placer.py L3380-3475, L1788-1800; broker/order_monitor.py L1015-1060; core/events.py L80-127, L240-365 | The feed's single-consumer docstring and FIX-029 text; OP's retry-callback docstring; ST L599 "# Alert outside lock (can be slow)"; the partial-termination event's docstring | AU6C-IS-006, AU6C-IS-007, AU6C-IS-015 |
| Function and variable names | Read with the code | Nothing beyond the draft (`TICK_QUEUE_CAPACITY`, `_on_ltp_tick_for_retry` state no intent the records need) | none |
| Log and alert texts | Every log and alert text in SR and ST; the feed's CRITICAL texts (data/live_feed.py L305-321, L608-616) | The FIX-029 CRITICAL "consumer thread may be dead or subscribers blocked" (part of AU6C-IS-006) | (AU6C-IS-006) |
| Tests (stated expectations only; never run) | tests/unit/test_shadow_tracker.py (names, comments, asserts at L494-541, L779-809, L1000-1040, L1079-1110, L1260-1280); tests/unit/test_slippage_recorder.py L20-90, L170-225 | The changed-format comment at L1032 | AU6C-IS-003 |
| Earlier approved records (A01 to A10, registers) | The original records of every inherited item (section B.2) and `grep -n` of the A04 AUDIT for "RL-", "slippage_recorder", "quote" bucket; the A03 AUDIT for "innings"; the AFR rows | A04 RL-12 (the shared "quote" demand names the slippage recorder; UNKNOWN), RL-13 (no order of service among waiters; UNKNOWN), MO-48 (the monitor's events and subscribers; MATCH): not cited by the draft; used by proposed SH-58 and SH-59, unchanged | none (records, not intent sources) |
| Rama's recorded intent (Decision Register, Open Issues Register answers) | `grep -n -i` of "shadow", "slippage", "innings", "concern 4", "market_execution_context", "trade_slippage" in the Decision Register; of the component and table names in the Open Issues Register; entries A03-22, A03-36, A03-37, A03-38, A05-12 to A05-14, A09-38 read | No Rama statement on the tracker or the recorder. Decision Register hits L298, L576, L577, L618, L730 concern other matters (the draft lists four and omits L577, which is also another matter). Open Issues Register A03-37: Rama answered OPEN (11-Nov-2026) on whether the innings readers were "kept as planned interface, or left over"; an OPEN answer states no intent (A03-37 Resolution (2)), so it neither supports nor displaces the legacy documents of AU6C-IS-004. The legacy kickoff calls the tracker's purpose "Rama's Concern 4" (kickoff_module_39.txt L13): a HISTORICAL legacy text, not a recorded Rama decision | none |

### D.2 Added sources (AU6C-IS-nnn)

| ID | Source (file:lines) | Quoted words | Records affected |
|---|---|---|---|
| AU6C-IS-001 | docs/web_claude/01_module_instructions/module_39_shadow_tracker_full_spec.txt L18-19 | "shadow_tracker then SIMULATES innings 2 and 3 (up to 3 total)" | SH-01 (a further "3" source) |
| AU6C-IS-002 | same spec L119-126 (SH5) | "ltp = tick["last_price"] / hit = _check_hit(inning, ltp) / if hit: _close_inning(inning, ltp, exit_reason=hit)" | SH-09 (the close price: the conflict with the Audit #20 docstring) |
| AU6C-IS-003 | tests/unit/test_shadow_tracker.py L1032 | "# New format: symbol in title; body has exit price and pnl_pct" | SH-15 (second reading noted, section H) |
| AU6C-IS-004 | docs/report_data_contract.md L418-422; docs/phase_c_cutover_runbook.md L141-142; docs/SYSTEM_MAP.md L196 | "DEFER (Tier-2), safe: the `innings` data persists in the DB independent of any report and is fully backfillable via `state_store.get_inning_summary_by_date`"; "backfillable via `state_store.get_inning_summary_by_date`). Deferred, no data lost."; "the Multi-Inning report VIEW is DEFERRED — data persists, backfillable via `state_store.get_inning_summary_by_date`" (SYSTEM_MAP L196 also: the `innings` table "gates live re-entries + read by daily_report") | SH-28 (NOT SUPPORTED); SH-13 (the entry gate, HISTORICAL) |
| AU6C-IS-005 | config/broker_limits.yaml L14 | "burst: 3          # H-24 / F.1: bumped from 1 to relax quote serialization under burst" | proposed SH-58 |
| AU6C-IS-006 | data/live_feed.py L30-32; L306-308 | "registered callbacks via a bounded queue and single consumer thread (audit 3.3: no thread-per-callback)"; "LIVEFEED_QUEUE_FULL: consumer thread may be dead or subscribers blocked" | proposed SH-57 |
| AU6C-IS-007 | orders/order_placer.py L3433-3436 | "FIX-061: Callback for LiveFeed ticks to retry exit placement. Called when any tick arrives. Checks if we have pending retries for the symbol and retries placement if LTP is valid (> 0)." | proposed SH-57 |
| AU6C-IS-008 | docs/audit/mo9_slippage_reference_hold_25jul2026.md L18; L83-86 | "When a trailing stop has moved the SL, the trigger actually in force at `SL_HIT` is not `sl_initial`, so `sl_slip` would measure the whole trail distance as "slippage". D1: *"Fix the reference to the correct trailed-trigger value."*"; "Trailing has never fired: 0 of 421 trades have `sl_trail_count > 0`" (HISTORICAL account), "The defect is UNREACHABLE, not merely low-impact. It arms only if trailing starts firing." | SH-22 (stop part: a stated intent that the stop reference be the trailed trigger, held unbuilt; the stop part stays conditional on a moved stop); SH-54 (its "D3 verified": `trade_slippage_log` "has no reader on the order, capital, sizing or kill path", consistent) |
| AU6C-IS-009 | docs/web_claude/01_module_instructions/modules_38_39_40_final.txt L233-420 (the earlier lock SH1 to SH15) with kickoff_module_39.txt L7-15; replaced by the full spec, which names it (full spec L5-7: "Re-issued standalone because modules_38_39_40_final.txt wasn't archived on your side. This file contains everything needed to build Module 39.") | SH4 L299-300 "Register symbol with live_feed for tick callbacks (if not already tracked via other means)"; SH3 L282-284 "If inning 1 ended with TGT AND trade.close_reason != 'EOD' AND still within market hours: Start inning 2."; SH10 L369-372 "get_inning_summary_by_symbol_and_date(date_iso) ... InningSummary: one row per trade with all 3 innings flattened into columns (for daily_review Module 40)"; SH15 L419-421 "Simulated inning re-uses same SL/TGT methodology as original strategy (FIXED_PCT: same pct applied to new entry_price)"; kickoff L11 "No changes to that spec. Build exactly as locked." and L15 "simulates inning 2 and inning 3 (up to 3 innings total)" | SH-06 (an explicit registration step that the code lacks; the re-issued spec omits the step without stating its removal and keeps `live_feed # subscribe to tick updates`, so the intent stands); SH-46, SH-47 (inning 1's cascade on TGT only, against the full spec's SH3 step 6 L82-83 "If exit_reason in ("SL", "TGT") AND inning_number < max_innings", which the code follows: a recorded conflict that the naming re-issue resolves); SH-28 (the summary reader's intended consumer was the daily review, consistent with "former caller retired"); SH-11 (corroborates the strategy-rule intent); SH-01 (two further "3" sources) |
| AU6C-IS-010 | docs/audit/effect_verification_contract_01aug2026.md L10-13; L17-18; L53; L161; L162 | "Measured on: the PC tree at `b4e3dac` whose code files are byte-identical to the deployed `297b587` ... Every file:line below is therefore a line in the audited, deployed code."; "Review rule from this commit forward: a new manager ctor in main.py REQUIRES a registry entry in the same diff."; ":2524 \| `orders.shadow_tracker.ShadowTracker` \| unit (dormant)"; "`orders/shadow_tracker.py:461` `_start_simulated_inning` (the inning row write) \| SH13 `shadow.enabled: false` (yaml :402)"; "`live_feed` ... DORMANT BY DECISION (`e754c7e`): 32 connects, 0 tokens ever." | SH-12 (explains the registry's lines and key name: measured on an earlier tree; the fields were stated as lines in the deployed code then, stale at 970aabf; result and "minor" unchanged); SH-06, SH-29 (b) (HISTORICAL decision that the feed stays without tokens) |
| AU6C-IS-011 | docs/MASTER_PENDING_28-Jul-2026.txt L470-478; docs/audit/integrity_audit_2026.md L256-266 (IA-P1-06), L113-114 | "`live_feed.subscribe([tokens])` is never called in any boot path"; "DECIDED DORMANT (`e754c7e`), with a reopen trigger"; "one live runtime caller can silently end it — `order_placer.py:3393` calls `live_feed.subscribe([instrument_token])` on the exit-retry path"; "`REJECTED_SHADOW_INNING_ACTIVE` 143 on 24-Jul → 0 after — cross-confirms the 25-Jul ShadowTracker disable held" (HISTORICAL accounts) | SH-06 (contradicts SYS's "nothing else is required": a re-enabled tracker would get no ticks unless the dormancy decision is reopened); SH-13 (HISTORICAL account that the `is_tracking` guard rejected real entries); SH-29 (a), (b) |
| AU6C-IS-012 | docs/SYSTEM_MAP.md L83 | "It still constructs and still subscribes to the bus (`:190-191` unconditional) — both handlers no-op."; "THE 141 FABRICATED `innings` ROWS ARE VOID"; "`shadow_tracker.enabled` (never logged; the only proof it took effect is `select count(*) from innings` staying at **322**)"; the disable "NOT pushed, awaiting Rama's "off"" (HISTORICAL banner, 25-Jul-2026) | SH-29 (a), (c), (l); SH-30 (consistent: constructed and subscribed, handlers no-op) |
| AU6C-IS-013 | docs/audit/daily_report_redesign_phase0_data_audit_30jun2026.md L83 | "**EXISTS + live-populated** (`order_execution_log` 72, `trade_slippage_log` 36, `market_execution_context` 72). Writer = `orders/slippage_recorder.py` (async subscribers, active)." (HISTORICAL account, 30-Jun-2026) | SH-29 (i) (a legacy account that the recorder wrote rows; runtime stays UNKNOWN) |
| AU6C-IS-014 | /home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/00_EXISTING_LEGACY_TECHNICAL_RECORDS/02_REPOSITORY_AND_FILE_MAP.md L1974-2009; 03_STARTUP_RUNTIME_AND_SCHEDULER.md L108, L269 | 02: `_on_position_closed` "builds inning 1 from the trades row (recalculating a RISK_REWARD TGT from the actual fill)"; "Unknowns: ... whether order_id is meant to be the internal or broker id"; 03 L269: "`EodSquareoffComplete` is published; its only non-test subscriber is the shadow tracker" | No intent; facts only (03 L269 agrees with 970aabf: the only non-test subscription is ST L195). 02's inning-1 sentence omits that the recalculation is unreachable on the committed wiring (SH-11; section I) |
| AU6C-IS-015 | orders/shadow_tracker.py L599 | "# Alert outside lock (can be slow)" | proposed SH-57 (the code's own note that the alert can be slow, on the caller's thread) |

### D.3 Corrections to cited sources

1. docs/audit/tick_candle_dormancy_25jul2026.md: SH-06's inline citation puts "This is worse than a silent no-op." at L284-292; it is
   at L146 (the draft's AU6-IS-029 row is right). (Section A, SH-06.)
2. config/expected_managers.yaml is called "A15's file" (SH-12); A11_SOURCE_FILE_INVENTORY L116 gives it to A02. capital/fund_manager.py
   is called "A13's code" (SH-04); the inventory L112 gives it to A09. (Section A.)
3. strategies/schema.py `sl_gap_buffer_pct` is L90, not L91 (SH-11); the dashboard text is ops_dashboard/backend/readers/db_reader.py
   L1841-1845, not L1840-1844 (SH-19).
4. tests/unit/test_shadow_tracker.py L1035: the asserts accept either "2,600"/"2600" or "2,500"/"2500", and 2500.0 is the seeded entry
   price (L147); SH-15's "only the symbol, the exit price and a '%'" mischaracterises them. (Section A.)
5. core/state_store.py L2912-2913 is characterised (SH-28) as describing a caller that does not exist; it says the view is "deferred to
   W13" and its former caller "retired", and AU6C-IS-004 documents the reader as the backfill path. (Section A.)
6. The Audit #20 docstring (ST L775-787) is cited (SH-09) as the only statement on the close price; spec SH5 (AU6C-IS-002) states the
   LTP close, so the sources conflict. (Section A.)
7. Draft section 1.3, documents row: "The five existing technical records were not opened in this run (they are not among the inputs
   this part was given)". BRIEF_AUDIT_COMMON section 4 step 2 names them in this family ("documents and legacy technical records (docs/,
   the five existing technical records)"); the checker searched them (D.1): no intent statement, one descriptive error (section I).
8. Draft section 1.3, Rama row: the Decision Register's hits for "shadow", "slippage" and "innings" are L298, L576, L577, L618 and
   L730 (five, all other matters), not four.
9. Stale or contradictory sources named explicitly: config/expected_managers.yaml L207, L209 and the contract AU6C-IS-010 L53, L161
   (lines of the 01-Aug-2026 tree, stale at 970aabf); modules_38_39_40_final.txt SH3 L282-284 (TGT-only cascade, replaced by the full
   spec); the SYS comment L493-502 "nothing else is required" (contradicted by the dormant feed, AU6C-IS-010 L162, AU6C-IS-011).

Effect on section A (added by this re-search; the section A rows are left as written): SH-46 and SH-47 should carry "MATCH with a
recorded conflict" for the cascade condition of inning 1 (AU6C-IS-009: the earlier lock's SH3 says TGT only; the naming re-issue says
SL or TGT, and the code follows it, ST L401-406); their verdicts become CORRECTED (result form only; RESULT UNCHANGED, MATCH). SH-06,
SH-12, SH-22 and SH-28 gain sources that support their section A verdicts without changing them; SH-01 gains two "3" sources
(kickoff L15 and the earlier SH10 L371), which extends its section A wording correction. The recomputed totals are in section H.

### D.4 Addendum (resumed run, 15-Dec-2026 13:18 IST)

| ID | Source (file:lines) | Quoted words | Records affected |
|---|---|---|---|
| AU6C-IS-016 | docs/web_claude/01_module_instructions/modules_38_39_40_final.txt L377; L267; L404 (the earlier lock, replaced by the re-issued full spec, AU6C-IS-009) | "max_innings: int (default 3, validated 1-5)"; "max_innings=3,"; "Inning 3 completes -> no inning 4 (max_innings=3)" | SH-01 (a source that states the default and the range together, offering a reconciling reading of the "3" and "1 to 5" sources; result unchanged; section A.2) |

Errata in the checker's own section D: (1) the AU6C-IS-009 row cites "the full spec's SH3 step 6 L82-83"; the step is at L83-85
(L82 is step 5, "If alert_per_inning: send telegram INFO"). (2) The "Effect on section A" note above attributes the inning-1
cascade conflict to SH-47 as well as SH-46; it is SH-46's subject, and SH-47's recorded conflict concerns the `_active_innings`
key (section A.2).

STATUS: DONE

## Section E — Inherited and added-side items check (one row each)

Quotes compared with the original records and the AFR as section B.2 lists (file and line given there); "A11 side" is the draft's
cell in table 2.3, checked against the records as section A leaves them. No other topic's record, classification, status or
treatment is changed by the draft or by this check.

| Item | Quote (topic, ID, owner, classification, status, treatment) | Marking | A11-side facts and records | Verdict |
|---|---|---|---|---|
| L1-017 A03 H-10 | matches (A03_AUDIT L854, L873; AFR L392) | primary, AU6 | Item 8 (the cap comment, A03_AUDIT L866) = SH-01; the other A11-side comment differences (SH-02, SH-06, SH-12, SH-30) are outside H-10's nine items, as the row's wording allows | CONFIRMED |
| L1-018 A03 H-17 | matches (L961, L971; AFR L399) | primary, AU6 | SH-25: written at SR L175, read by no code (checker's git grep, section A) | CONFIRMED |
| L1-019 A03 P-01 | matches (L1577, L1587; AFR L423); KNOWN DEFECT (provisional) stays A03's | primary, AU6 | SH-34 and SH-31: MATCH at A11's side (orders/eod_squareoff.py L358-367 before L512-527; L1880-1887 recovery fire; ST L172-191) | CONFIRMED |
| L1-021 A03 Q-04 | matches (L1941, L1951; AFR L439) | primary, AU6 | SH-16: the three bool results unread (SR L149, L175, L190); core/state_store.py L2570-2571 no log | CONFIRMED |
| L1-027 A03 Q-25 | matches (L2223, L2232; AFR L459: UNKNOWN / NOT ESTABLISHED; treatment "OPEN"; status "UNKNOWN / NOT ESTABLISHED (no treatment)") | primary, AU6 | static ISSUE SH-08 separate; runtime kept UNKNOWN (SH-29 (c)); classification and status unchanged | CONFIRMED |
| L1-038 A04 RD-01 | matches (A04_AUDIT heading and Owner; AFR L792); KNOWN DEFECT (provisional) stays A04's | primary, AU6 | SH-17 (ISSUE, latent: a 429 answer not established), SH-41 (MATCH); proposed SH-58 adds the token-competition route of the same read | CONFIRMED |
| L1-048 A04 MO-05 (also: AU4) | matches (heading, Owner; AFR L839) | primary AU6, AU4 named for the exit-fill side | SH-21 (ISSUE, latent) | CONFIRMED |
| L1-056 A04 CG-26 | matches (A04_AUDIT L4966, MATCH; FACT) | primary, AU6 | SH-35: SR and ST read no `slippage_control` or `entry_gate` key (checker's grep, exit 1) | CONFIRMED |
| L1-057 A05 LF-12 | matches (heading, Owner; AFR L970) | primary, AU6 | SH-09 (ISSUE with MATCH part; basis corrected in section A to a conflict of sources), SH-45 | CONFIRMED |
| L1-069 A06 PQ-12 | matches (A06_AUDIT L3989) | primary, AU6 | SH-36 (MATCH) | CONFIRMED |
| L1-070 A06 PQ-13 | matches (A06_AUDIT L3990) | primary, AU6 | SH-37 (MATCH) | CONFIRMED |
| L1-082 A09 PD-01 | matches (heading, Owner; AFR L1659; "OPEN QUESTION"; Open Issues Register A09-38 stays A09's) | primary, AU6 | SH-11 (unreachable copy, A09's formulas not re-audited), SH-13 | CONFIRMED |
| R-02 A03 H-03 | matches (A03_AUDIT L756 and Owner; AFR L385) | primary, AU6 | SH-24 (ISSUE) | CONFIRMED |
| R-04 A03 Q-22 | matches (A03_AUDIT L2183 and Owner; AFR L456) | primary, AU6 | changes: SH-28 NOT SUPPORTED, RESULT CHANGES TO MATCH for A11's side (section A; AU6C-IS-004, AU6C-IS-009 SH10); Q-22's ISSUE and Open Issues Register A03-37 (Rama's OPEN answers) stay A03's | CORRECTED |
| R-22 A02 K-60 | matches (A02_AUDIT L2327) | primary, AU6 | SH-38 (MATCH) | CONFIRMED |
| R-25 A02 K-69 | matches (A02_AUDIT L2336) | primary, AU6 | SH-39, SH-44 (MATCH) | CONFIRMED |
| R-34 A03 Q-44 | matches (A03_AUDIT L2271) | primary, AU6 | SH-40 (MATCH) | CONFIRMED |
| R-38 A04 RD-34 (also: AU2) | matches (A04_AUDIT L2886) | primary AU6, AU2 named | SH-41 (MATCH) | CONFIRMED |
| L1-010 A02 T-14 (added side) | matches (A02_AUDIT L1156 and Owner; AFR L267) | "Disposition in AU3", as required | SH-11: no `strategies` argument at main.py L2946-2958, so no strategy field reaches the tracker; fallback 0.01 and 0.02 at ST L666-685 | CONFIRMED |
| L1-025 A03 Q-09 (added side) | matches (A03_AUDIT L2011 and Owner; AFR L444) | "Disposition in AU5", as required | SH-03: core/state_store.py L2853-2870 `WHERE trade_id = ? AND inning_number = ?`, no rowcount read; KNOWN DEFECT "(a) and (c) fail, (b) holds; not given" (the second reading at SH-03, section A, keeps "not given") | CONFIRMED |

Totals: 20 rows; CONFIRMED 19, CORRECTED 1 (R-04).

STATUS: DONE

## Section F — The writer's sections 5 to 12, item by item; recomputed totals

### F.1 Draft section 5 (handoffs; 13 rows)

| Row | Verdict | Note |
|---|---|---|
| A01 | CONFIRMED | main.py L2946-2958, L2964-2969, L3093-3101; core/events.py L317-319, L347-351 as cited. Proposed SH-57 adds the dispatcher's place on the feed's consumer thread (pointer). |
| A02 | CORRECTED | Add config/expected_managers.yaml (the effect-telemetry registry entry, SH-12), which A11_SOURCE_FILE_INVENTORY L116 gives to A02. |
| A03 | CONFIRMED | As cited; SH-28's A11 side changes to MATCH (section A), the pointer to Q-22 stays. |
| A04 | CONFIRMED (with additions for proposed records) | As cited. Proposed SH-58 cites A04 RL-12 and RL-13 (shared "quote" bucket, no order of service) and proposed SH-59 cites A04 MO-48 (the monitor's events and subscribers), all unchanged. |
| A05 | CONFIRMED (with an addition) | As cited; proposed SH-57 adds the feed's single consumer thread (data/live_feed.py L594-618; pointer). |
| A06, A07, A18 | CONFIRMED | signals/signal_processor.py L928, L2048, L2405. |
| A09 | CORRECTED | As cited, plus capital/fund_manager.py's lock on the daily-loss path (L1261, L1361), which SH-04 cites; the file is A09's (inventory L112), not A13's. |
| A10 | CONFIRMED | orders/order_placer.py L2846-2848, L2870-2879, L3164-3173, L3404 (section A, SH-22). |
| A12 | CONFIRMED | As cited. Proposed SH-58 adds the EOD module's exit pricing reads (orders/eod_squareoff.py L1138, L1534; pointer). |
| A13 | CORRECTED (row missing) | Add: the daily-loss kill sequence that reaches the EOD path while FundManager's lock is held (main.py L774-817, L797; SH-04, pointer) and the kill switch's forced-exit quote read (capital/kill_switch.py L1355; proposed SH-58, pointer). |
| A14 | CONFIRMED | ST L737-742. |
| A15 | CORRECTED | "the effect-telemetry registry entry (SH-12)" should read "the census that reads the registry (core/effect_telemetry.py L279-300; SH-12, pointer)"; the registry file is A02's. The readers of the four tables (SH-54, SH-25, SH-28) stand. |
| AU2, AU3, AU4, AU5 | CONFIRMED (with an addition) | As cited; proposed SH-57 adds, for AU2, the delay of the exit-retry tick callback (orders/order_placer.py L3404-3409, L3431-3475). |
| AU7 | CONFIRMED | As cited; proposed SH-57 is a further thread interaction for AU7's consolidation. |

### F.2 Draft section 6 (totals) and the recomputed totals

Every count in the draft's table was recomputed from its sections 2 to 4 and is arithmetically right for the draft as written
(ISSUE 28 = SH-01 to SH-28; MATCH 27 = SH-30 to SH-56; latent 16 at heading level; "minor" 5; slice counts 30, 18 + 2, 0, 1 + 13,
31, 0, 13 + 146, 0; intent sources AU6-IS-001 to AU6-IS-047 with AU6-IS-040 unused). The row "MATCH ... of which 1 carries a
recorded difference of reading (SH-31)" is CORRECTED: that form does not exist in BRIEF_AUDIT_COMMON section 5 (section A, SH-31).

Recomputed with the checker's verdicts (draft records only): records 56; ISSUE 27 (SH-01 to SH-27), of which 5 "with MATCH
part(s)" (SH-09, SH-16, SH-20, SH-23, SH-25); UNKNOWN / NOT ESTABLISHED 1 (SH-29); MATCH 28 (SH-28 and SH-30 to SH-56), of which
2 "MATCH with a recorded conflict" (SH-46, SH-47; AU6C-IS-009) and SH-31 a plain MATCH. KNOWN DEFECT: given 0; contested 0;
considered and not given 9 (SH-03, SH-04, SH-05, SH-07, SH-08, SH-09, SH-11, SH-17, SH-26); not considered, (a) fails, 18 (the other
ISSUE records). Severity: "latent" 16 at heading level (unchanged: SH-01 to SH-11, SH-13, SH-14, SH-15, SH-17, SH-21); "minor" 3
(SH-02, SH-12, SH-20; SH-13's withdrawn, SH-28's falls with its ISSUE); no severity word stated: SH-26, SH-27; not latent: SH-16,
SH-18, SH-19, SH-22 (target part), SH-24 (id part), SH-25. If Claude adopts the three proposed records: records 59; ISSUE 30;
UNKNOWN 1; MATCH 28; KNOWN DEFECT considered and not given 10 (with SH-58); not considered 20 (with SH-57, SH-59); "latent" 18
(with SH-57, SH-59); not latent adds SH-58. Slice counts unchanged. Intent sources: AU6-IS-001 to AU6-IS-047 (AU6-IS-040 unused)
plus AU6C-IS-001 to AU6C-IS-015.

### F.3 Draft section 7 (could not establish; 6 items)

| Item | Verdict | Note |
|---|---|---|
| Runtime items of P6-S137 (a) to (m) and A11-U-15 | CONFIRMED | Further HISTORICAL accounts exist (AU6C-IS-010 to AU6C-IS-013); none is admissible as runtime evidence. |
| `ThreadPoolExecutor.submit` raising | CONFIRMED | core/events.py L317-319. |
| Store connection under concurrent use | CONFIRMED | A03's; pointer. |
| Whether stops move after entry | CONFIRMED (with a note) | AU6C-IS-008 is a HISTORICAL account that trailing had not fired by 24-Jul-2026 ("0 of 421 trades"), not evidence; it also states the intent for the stop reference (D1), which bears on SH-22's stop part (section D). |
| A09's `calc_tgt_price` not re-audited | CONFIRMED | D-49, D-52 D1. |
| Rama's intent not in any register | CONFIRMED (with a note) | True of the registers; the legacy earlier lock (AU6C-IS-009) states the tracker's tick registration (SH-06) and the M-O9 record states the stop-reference instruction (SH-22), both HISTORICAL. |

### F.4 Draft section 8 (draft questions for Rama; NOT asked; 5 items)

| Question | Verdict | Note |
|---|---|---|
| 1 (SH-01) | CONFIRMED | Plain wording; tied to SH-01. |
| 2 (SH-06) | CONFIRMED (with a note) | The earlier lock's SH4 (AU6C-IS-009, L299-300) states that the tracker registers its symbols with the feed, and the re-issued spec omits that step without saying so; Claude may narrow the question to whether that omission was meant. Not asked. |
| 3 (SH-05) | CONFIRMED | |
| 4 (SH-22) | CONFIRMED | The target reference is the open point; the stop reference has a stated instruction (AU6C-IS-008, D1). |
| 5 (SH-29) | CONFIRMED | The parenthesis correctly says an answer would be a statement, not runtime evidence. |

### F.5 Draft section 9 (intent sources AU6-IS-001 to AU6-IS-047)

The 46 used IDs were checked against the files by fixed-string `grep -n -F` and, where a quotation wraps, by reading the cited
lines (SYS L492-506; core/schema.sql L733-739, L753-758; ST L158-171, L418-421, L451-455; core/state_store.py L2554-2559; the spec
L218-222, L267-270, L321-324; docs/audit/tick_candle_dormancy_25jul2026.md L117, L146, L253-255, L260, L292; core/events.py L243-259,
L280, L305, L348). Every quotation is exact (line breaks and the draft's "..." omissions aside); AU6-IS-040 is correctly marked
unused. Verdict: CONFIRMED for all 46, with three characterisation notes that section A already carries: AU6-IS-033's L2912-2913
does not describe a non-existent caller (SH-28); AU6-IS-013 is not the only statement on the close price (AU6C-IS-002, SH-09);
AU6-IS-029's "This is worse than a silent no-op." is L146, which the row itself gives, while SH-06's inline citation says L284-292.
Missed sources are listed in section D.2.

### F.6 Draft section 10 (records depending on P7-S129, P7-S130 or P7-S132)

CONFIRMED: none. Independent determination is in section G, open point 13.

### F.7 Draft section 11 (records observations)

| Item | Verdict | Note |
|---|---|---|
| "No P6 statement was found without a source or wrong at the baseline beyond the corrections the STUDY's own check already made" | CORRECTED | Two more: P6-S120 (evidence file L1198) and P6-S140 (L1678) call capital/fund_manager.py's lock A13's (the file is A09's, inventory L112); P6-S123 (3) lists ST L245 and L248-249 as reachable raise points, which ticks from the committed feed cannot reach (data/live_feed.py L293-300, L576-586). Section I. |
| broker/zerodha_adapter.py references | CONFIRMED | L1818, L1821-1825, L2052-2056. |
| tick_candle_dormancy L135-143 line references | CONFIRMED | The document's ":343-351", ":259", ":445", ":398", ":598" map to baseline L347-355, L263, L448, L402 and L605 (checker's `cat -n`). |
| core/schema.sql L1057 `leg` comment | CONFIRMED | "-- ENTRY / SL / TGT". |
| Spec L44 against L103 | CONFIRMED | |
| ST L321-323 (H-8) | CONFIRMED | |
| SYS L503 | CONFIRMED (with a note) | The SYS comment itself ties re-enabling to the tick path being wired (L494-497); the contradiction SH-06 states rests on its INTERPRETATION that ticks for other symbols would still miss innings' symbols; AU6C-IS-010 L162 and AU6C-IS-011 (the feed "DORMANT BY DECISION") add that the tick path was decided dormant. |
| config/expected_managers.yaml L205-211 | CONFIRMED (with a note) | AU6C-IS-010 explains the lines: measured on the 01-Aug-2026 tree. |
| tests/unit/test_shadow_tracker.py L1010 | CONFIRMED | With section A's SH-15 correction on L1032-1035. |
| tests/unit/test_slippage_recorder.py counts | CONFIRMED | L174-177 ("262/262 live rows"), L192-193 ("155 ENTRY + 79 SL + 50 TGT + 21 EOD"): HISTORICAL. |
| db_reader L3039-3044 | CONFIRMED | |

### F.8 Draft section 12 (scope notes and open points; 9 items)

| Point | Verdict | Note |
|---|---|---|
| 1 (SH-22 not latent) | CONFIRMED | Section G, open point 1. |
| 2 (SH-17 across RD-01) | CONFIRMED | Section G, open point 2. |
| 3 (SH-01 to SH-15 all latent) | CORRECTED | SH-12 is not latent: its heading and severity say "minor", and the stale registry text exists at the committed values whatever the flag (the draft's own section 6 lists 14 tracker records, without SH-12, as latent). Should read "SH-01 to SH-11 and SH-13 to SH-15". Section G, open point 3. |
| 4 (SH-14, SH-15 with no allocated point) | CONFIRMED | Section G, open point 7. |
| 5 (amendments made while writing) | CONFIRMED | Internal to the draft; each amended record checked in section A. |
| 6 (five technical records not opened) | CORRECTED | They belong to the documents family that BRIEF_AUDIT_COMMON section 4 step 2 names; the checker searched them (section D): no intent statement for AU6's components, one descriptive error (section I). |
| 7 (writer's process notes) | CONFIRMED as stated | Process notes; the checker does not read AU6's logs; no record's content depends on them. |
| 8 (runtime UNKNOWN) | CONFIRMED | |
| 9 (no OPEN FOR RAMA dependency) | CONFIRMED | Section G, open point 13. |

STATUS: DONE

## Section G — Open points of BRIEF_AU6_CHECK (one verdict each)

| # | Open point | Verdict | Evidence and reasoning |
|---|---|---|---|
| 1 | SH-22: the one ISSUE stated not latent | CONFIRMED (with notes) | Static facts re-proved: SR L199 (`sl0, tgt0 = t.get("sl_initial"), t.get("tgt_initial")`), L203-208, L210-211; orders/order_placer.py L1004-1005 (`sl_initial`, `tgt_initial` written once at the trade INSERT; no other non-test write, checker's git grep), L2870-2879 and L3164-3173 (FIX-013: `calc_tgt_price(... entry_price=avg_fill_price ...)`). Every committed target placement path places a fill-recalculated target: `_place_limit_triple_exits` (OP L2872), `_place_co_tgt_exit` (L3166), `_retry_limit_triple_exits` (L3565), `retry_tgt_for_trade` (L2715, from `entry_actual_price`) and the CNC GTT leg (orders/cnc_gtt.py L52, tick-rounded at L116). So the target part is not latent whenever a TGT_HIT trade had entry slippage. The record separates the parts: the target part is the ISSUE; the stop part depends on whether stops move after entry, which section 7 lists as not established. A further source the record did not use (AU6C-IS-008) states the legacy instruction that the stop reference be the trailed trigger ("D1: Fix the reference to the correct trailed-trigger value.") and the hold of that fix; the stop part is therefore against a stated intent whenever a stop has moved, and latent on that condition. The size "(1 + R:R) times the entry slippage" is labelled INTERPRETATION in SH-22 (it assumes OP's R:R equals the one behind `tgt_initial` and leaves out the placed target's tick rounding); draft section 12 point 1 and the A-190 row repeat it without the label (section B, A-190). |
| 2 | SH-17 and A04 RD-01 | CONFIRMED | A11-side facts: SR L157-159 (quote read inside the try); broker/zerodha_adapter.py L1818 ("quote" token), L1821-1824 (operation "get_quote_raw"), L1825, L2052-2056 (`_CATEGORY_MAP.get(operation, "order")`, backoff, `penalize`), L254-269 (no "get_quote_raw" key). A04 RD-01 cited unchanged (A04_AUDIT heading and Owner; AFR L792 "KNOWN DEFECT (provisional)"). "Latent" holds: main.py L3093-3101 builds and subscribes the recorder with no flag test, so the only non-committed condition is the broker's 429 answer, which is not established (P6-S137 (j)). KNOWN DEFECT at A11's side: (a) holds (async dispatch and try are the recorder's isolation mechanism), (b) fails (the mechanism works for exceptions; the category default is A04's mechanism): not given, sound, and A04's record is not touched. A separate route of the same read (token competition in the shared "quote" bucket) is proposed as SH-58. |
| 3 | SH-01 to SH-15 "latent" because `enabled: false` | CONFIRMED for 14 records; CORRECTED for SH-12 | Whatever the flag says, main.py builds the tracker (L2946-2958, no try), wires the cache (L2961) and registers the dispatcher (L2964-2971); the tracker stores the census handle (ST L138), reads the EOD log (L172-191, its failure caught at L173-182) and subscribes both bus handlers (L194-195). Every entry point then returns first when disabled: `is_tracking` L213-214 (returns False, so no entry is gated), `on_tick` L228-229, `_on_position_closed` L273-274, `_on_eod_complete` L426-427. SH-10's dispatcher-batch effect is not reachable: `on_tick` returns at L228-229 before any raise point, and the candle store's call comes first in each iteration (main.py L2968-2969). So no route of SH-01 to SH-11 or SH-13 to SH-15 runs at the committed value. SH-12 is not a tracker route and is not latent: its record says "minor", and the stale registry text exists whatever the flag (draft section 12 point 3 corrected, section F). |
| 4 | SH-06 | CONFIRMED (result and labels follow; one line reference corrected in section A) | ST L448 (`self._last_price.get(ing.symbol, ing.entry_price)`, no log); L253 (only write of `_last_price`); L139 (`self._live_feed = live_feed`, never read again); ST L194-195 are bus subscriptions; the only non-test `LiveFeedManager.subscribe` call is orders/order_placer.py L3404. ISSUE follows: the WARNING of spec SH8 (L166-168) is absent, a FACT; the docstring use of `live_feed` (ST L108) does not exist, a FACT; SYS L503's "nothing else is required" is contradicted only on the record's INTERPRETATION (ticks for other symbols would still miss innings' symbols), which it labels so. A missed source strengthens the intent: the earlier lock's SH4 "Register symbol with live_feed for tick callbacks (if not already tracked via other means)" (AU6C-IS-009); the legacy decision that the feed stays without tokens (AU6C-IS-010 L162, AU6C-IS-011) shows why ticks would not flow. "Latent" and "not minor" (awareness and record integrity) hold. |
| 5 | KNOWN DEFECT: none given; 9 considered; 19 "(a) fails" | CONFIRMED for the 9, with one record that should have been considered (SH-18) | The 9 against (a) to (d): SH-03 ((a) fails as written; a second reading gives (a) and (b) holding; (c) fails at SYS L504 under both); SH-04 ((a) holds for the tick loop's section, (b) fails); SH-05 ((a) fails, (c) fails); SH-07 ((a) fails as written; second reading (a) and (b) hold; (c) fails); SH-08 ((a) fails, (c) fails); SH-09 ((a) fails for the close price); SH-11 ((a) holds, (b) fails, (c) fails); SH-17 ((a) holds, (b) fails); SH-26 ((a) holds, (b) holds, (c) not established): none meets all four; "not given" is right for each, and no case is "contested" (both readings at SH-03 and SH-07 give the same outcome). Of the 19 others, SH-18 shows a mechanism that should have been considered: SR L139 `round(ev.slippage_pct, 4) if ev.slippage_pct else None` is the code's mechanism for a missing figure; (a) holds; (b) holds (0.0 is falsy, so a zero slippage is stored as NULL for certain); (c) holds (a fill at exactly the expected price can arise under the committed set-up, INTERPRETATION); (d) fails: the monitor's own convention returns 0.0 when no slippage can be computed (broker/order_monitor.py L141-144, "Returns 0.0 if expected == 0"), so NULL for 0.0 does not contradict every intent source. Not a KNOWN DEFECT; SH-18's "(a) fails (no mechanism distinguishes 0.0 from missing)" should read as above (verdict change in the addenda to section A). SH-14 (`_parse_ts` returns "now" on an empty or unparseable value, ST L871-872, L880-881) and SH-23 (`reason_map.get(db_exit_reason, "EOD")`, ST L347-355) also have mechanisms that work as coded with certain outcomes; for both, (c) fails at the committed `enabled: false`, so their "not considered" leaves the outcome unchanged; noted, no verdict change. SH-28's consideration falls away with its result (MATCH). |
| 6 | Severity: "minor" in SH-02, SH-12, SH-13, SH-20, SH-28; none in SH-26, SH-27 | CORRECTED for SH-13 and SH-28; CONFIRMED for the others | SH-02: no reader filters on "OPEN" (section A), so no alert, detection, recovery or audit-trail effect: holds. SH-12: the stale fields are read only for the `reason` prefix of a census MISMATCH line that goes to the census log (core/effect_telemetry.py L279-284, L293-300; no notifier call), and the tracker never increments at the committed value: holds. SH-13: fails: the simulated stop and target decide when an inning leaves `_active_innings` (ST L263-265, L580), and while it stays `is_tracking` blocks new real entries on the symbol (signals/signal_processor.py L1992-1997), so the case can change when real entries are allowed (a HISTORICAL account counts 143 such rejections on 24-Jul-2026, AU6C-IS-011); "latent" stays. SH-20: the docstring difference changes no stored field (the silent loss is SH-16's): holds. SH-28: falls with its ISSUE (RESULT CHANGES TO MATCH). SH-26 and SH-27: "no severity word" is allowed; each case needs a process-stop or thread-start condition that "latent" does not name, and each record states its impact. |
| 7 | SH-14 and SH-15 with no allocated point | CONFIRMED | Both lie in AU6's functions: SH-14 in `_on_position_closed`, `_close_inning`, `_parse_ts` and `_make_naive` (E-096, E-099, E-107, E-108; ST L358-361, L483, L553, L864-896), SH-15 in `_send_alert` (E-101; ST L689-747); BRIEF_AU6 section 2.3 names `_send_alert`, `_parse_ts` and `_make_naive`; STUDY 8.3 and 8.9 cover them. Placed correctly as ISSUE records reported under STUDY coverage; no boundary is crossed. Both are CORRECTED in section A on facts (SH-14 "three of the five" timestamp writes; SH-15 the test asserts and AU6C-IS-003), with results unchanged. |
| 8 | SH-31's "recorded difference of reading" | CORRECTED (plain MATCH) | BRIEF_AUDIT_COMMON section 5 provides "MATCH with a recorded conflict" only where intent sources conflict and a later-dated or naming source replaces the earlier. At SH-31 no intent sources conflict: the two readings of an IN_PROGRESS row belong to two components' code (ST L172-191; orders/eod_squareoff.py L358-367, L1780-1794), and both give the outcome AU6-IS-012 states. The evidence supports a plain MATCH, with the components' difference stated as a FACT in the code column (section A). |
| 9 | UNKNOWN items: SH-29 | CONFIRMED | Every static side re-proved (section A, SH-29 row: items (a) to (m) one for one with STUDY P6-S137); each result UNKNOWN / NOT ESTABLISHED as the slice (A11-U-15) and BRIEF_AU6 section 1 require; L1-027's runtime point kept UNKNOWN with its static part at SH-08; static defects are separate records. New HISTORICAL accounts (AU6C-IS-010 to AU6C-IS-013: "32 connects, 0 tokens ever"; "143 on 24-Jul → 0 after"; the 30-Jun-2026 row counts; the SYSTEM_MAP banner) are not admissible evidence and change no result. |
| 10 | The 18 primary inherited items and the two added sides | CONFIRMED, except R-04's A11 side (CORRECTED) | Quotes checked against the original records and the AFR (sections B.2 and E): topic, ID, owner, classification, status and treatment unchanged in every row. Marking right: AU6 primary for all 18 (L1-048 also AU4; R-38 also AU2); L1-010 "Disposition in AU3" (SH-11) and L1-025 "Disposition in AU5" (SH-03). A11-side facts right except R-04 (A03 Q-22), whose A11 side follows SH-28 (MATCH). |
| 11 | The 31 functions and STUDY 8.1 to 8.13 | CONFIRMED, with E-096, E-099 and the statement-range line CORRECTED | Every function exists at its slice line (section B.4). E-096 and E-099 omit SH-01, whose cap tests are at ST L403 and L606 in those functions. STUDY coverage rows are right; the statement-range line's "none found" misses P6-S120, P6-S140 and P6-S123 (3) (section B.5, section I). |
| 12 | The five existing legacy technical records | Searched; no intent; one descriptive error | Folder searched with `grep -n -i` for the components, tables, keys and guard names (section D.1). 01_SYSTEM_OVERVIEW, 03A_CRON_REGISTRY_TABLE and LEGACY_SYSTEM_MANUAL_INDEX mention only the S&R shadow track and other "shadow" items (not AU6's components). 02_REPOSITORY_AND_FILE_MAP L1974-2009 describes both modules and 03_STARTUP_RUNTIME_AND_SCHEDULER L108 and L269 the wiring and the EOD subscriber; their basis is `e7bf477` with a working-tree change in main.py (so main.py line numbers differ from 970aabf), dated 18-Sep-2026; they state no intent. Facts agree with 970aabf (03 L269: the shadow tracker is the only non-test `EodSquareoffComplete` subscriber, ST L195) except 02's sentence that `_on_position_closed` builds inning 1 "recalculating a RISK_REWARD TGT from the actual fill", which omits that the recalculation is unreachable on the committed wiring (SH-11; section I). 02's "Unknowns" ask whether `order_id` is the internal or broker id; SH-24 settles that at the code (FACT). Records affected: none changes; SH-11 gains a records observation. |
| 13 | OPEN FOR RAMA dependency | CONFIRMED: no AU6 record depends on P7-S129, P7-S130 or P7-S132 | From the exact wording of STUDY section 19.1 (A11_STUDY_2026-12-12.md L967-981): P7-S129 asks whether the plan places a check of whether any option can set CO_PLUS_TGT for a DELIVERY strategy; no AU6 record concerns product or protocol choice. P7-S130 asks whether A12 examines a DELIVERY trade queued in OP's memory-only exit-retry queue at a stop; proposed SH-57 touches OP's exit-retry callback only as a thread it shares with the tracker, not the queue's restart or ownership, so it does not depend on it. P7-S132 SQ1 asks which topic follows the closure classification, costs and capital release of trades closed by A12-placed exits; SH-23 records how A11's tracker maps whatever exit reason the trades row holds (ST L347-355), a fact of A11's code whichever topic follows classification. SQ2 asks which topic examines a rate-limit abort in the shutdown window; proposed SH-58 concerns token competition, not the shutdown abort. SQ3 asks where the loss of redelivery after an exception escaping the exit-fill handler is examined; SH-32 shows the tracker's exception is caught by OP (orders/order_placer.py L2481-2486) and does not escape, and SH-24's duplicate route rests on the monitor's in-process guard (broker/order_monitor.py L992-994) as a FACT, not on the answer. No question is answered and no owner is assigned here. |
| 14 | Records observations (section 11) | CONFIRMED, with additions | Each item of draft section 11 checked (section F.7). STUDY statements relied on and wrong at the baseline beyond the draft's list: P6-S120 and P6-S140 (fund_manager.py attributed to A13), P6-S123 (3) (raise points unreachable from the committed feed). Other records found wrong: the 02 technical record's inning-1 sentence; A03 Q-22's and Open Issues Register A03-37's statement that no source says whether the innings readers are kept (section I). Nothing is changed in any of them. |

STATUS: DONE

## Section H — Summary counts, clone checks at the end, scope notes for Claude

Where a count here differs from an earlier section, this section governs: section A.2 (the addenda) supersedes the first section
A totals, and H.2 supersedes section F.2's recomputed totals (F.2 was written before the SH-18 addendum and counts 9 KNOWN DEFECT
considerations and 18 "not considered").

### H.1 Summary counts

| Item | Count | Detail |
|---|---|---|
| Records checked | 56 of 56 (SH-01 to SH-56) | every section 3 block and section 4 row |
| CONFIRMED | 40 | all other records |
| CORRECTED | 15 | SH-01, SH-04, SH-06, SH-09, SH-10, SH-11, SH-12, SH-13, SH-14, SH-15, SH-18, SH-19, SH-31, SH-46, SH-47 |
| NOT SUPPORTED | 1 | SH-28 |
| OUT OF SCOPE | 0 | no record breaches a boundary of BRIEF_AUDIT_COMMON section 3 |
| Results that change | 1 | SH-28: RESULT CHANGES TO MATCH for A11's side (A03 Q-22 and Open Issues Register A03-37 unchanged) |
| Result forms corrected, result unchanged | 3 | SH-31 (plain MATCH, not "MATCH with a recorded difference of reading"); SH-46 and SH-47 ("MATCH with a recorded conflict", AU6C-IS-009) |
| Result bases corrected, result unchanged | 2 | SH-09 (a conflict between spec SH5's LTP close and the Audit #20 docstring, AU6C-IS-002); SH-15 (a conflict with the test's "New format" comment, AU6C-IS-003; second reading noted in H.4) |
| KNOWN DEFECT verdicts | given 0 by the draft, 0 by the checker; contested 0 | the draft's 9 considerations (SH-03, SH-04, SH-05, SH-07, SH-08, SH-09, SH-11, SH-17, SH-26) CONFIRMED "not given" (second readings at SH-03 and SH-07 give the same outcome); 1 consideration added (SH-18: (a) holds on a tenable reading, (b) and (c) hold, (d) fails: not given); SH-28's falls with its result; SH-14 and SH-23 show mechanisms but (c) fails at the committed `enabled: false` (no change) |
| Severity corrections | 3 | SH-13 "minor" withdrawn ("latent" kept; the simulated thresholds decide when `is_tracking` stops blocking real entries); SH-28 "minor" falls with its ISSUE; SH-12 is not latent (draft section 12 point 3 corrected) |
| Slice lines (94) | CONFIRMED 88, CORRECTED 6 | A 30 (28 / 2: A-183, A-197); B 18 (17 / 1: B-113); D 1 (1 / 0); E 31 (29 / 2: E-096, E-099); G 14 (13 / 1: the statement-range line); C, F, H: none in the slice |
| E-IDs and FH rows | 31 of 31 E-IDs with a correct outcome after E-096 and E-099 add SH-01; FH rows: none in the slice (draft "None" CONFIRMED) | |
| Inherited and added-side items (section E) | 20 rows: CONFIRMED 19, CORRECTED 1 | R-04 A03 Q-22 (A11 side follows SH-28); quotations of all 18 primary items and both added sides match the original records and the AFR |
| Writer's sections 5 to 12 (section F) | items corrected: 9 | section 5 rows A02, A09, A13 (missing), A15; section 6 (SH-31 form; totals recomputed in H.2); section 11 first item; section 12 points 3 and 6 |
| Open points of BRIEF_AU6_CHECK (section G) | 14 of 14 with a verdict | CORRECTED in part at points 3 (SH-12), 5 (SH-18), 6 (SH-13, SH-28), 8 (SH-31), 10 (R-04), 11 (E-096, E-099, statement range); point 12: no intent in the five technical records, one descriptive error (I-3); point 13: no OPEN FOR RAMA dependency |
| Proposed new records | 3 | proposed SH-57 (ISSUE, latent: the tracker's synchronous close delays OP's exit-retry tick callback on the feed's single consumer thread); proposed SH-58 (ISSUE, runtime effect UNKNOWN / NOT ESTABLISHED: the recorder's post-fill quote read competes for the shared "quote" bucket with exit-path reads; KNOWN DEFECT considered, not given); proposed SH-59 (ISSUE, latent: `OrderPartiallyTerminated` is not subscribed, so a partial-then-terminated fill gets no execution or context row) |
| Intent sources added | 16 | AU6C-IS-001 to AU6C-IS-016 (sections D.2, D.4) |
| Corrections to cited sources | 9 | section D.3; plus 2 errata in the checker's own section D (D.4) |
| Records observations (not counted) | 6 | section I, I-1 to I-6 |

### H.2 Recomputed totals of the draft's records with the checker's verdicts

Records 56: ISSUE 27 (SH-01 to SH-27), of which 5 "with MATCH part(s)" (SH-09, SH-16, SH-20, SH-23, SH-25); UNKNOWN / NOT
ESTABLISHED 1 (SH-29); MATCH 28 (SH-28 and SH-30 to SH-56), of which 2 "MATCH with a recorded conflict" (SH-46, SH-47) and SH-31
a plain MATCH. KNOWN DEFECT: given 0; contested 0; considered and not given 10 (SH-03, SH-04, SH-05, SH-07, SH-08, SH-09, SH-11,
SH-17, SH-18, SH-26); not considered, "(a) fails", 17 (SH-01, SH-02, SH-06, SH-10, SH-12, SH-13, SH-14, SH-15, SH-16, SH-19,
SH-20, SH-21, SH-22, SH-23, SH-24, SH-25, SH-27). Severity: "latent" 16 at heading level (SH-01 to SH-11, SH-13, SH-14, SH-15,
SH-17, SH-21); "minor" 3 (SH-02, SH-12, SH-20); no severity word: SH-26, SH-27 (allowed; process-stop or thread-start
conditions); not latent: SH-12, SH-16, SH-18, SH-19, SH-22 (target part), SH-24 (id part), SH-25. Records depending on P7-S129,
P7-S130 or P7-S132: none. If Claude adopts the three proposed records: records 59; ISSUE 30; UNKNOWN 1; MATCH 28; KNOWN DEFECT
considered and not given 11 (with SH-58); not considered 19 (with SH-57, SH-59); "latent" 18 (with SH-57, SH-59); not latent
adds SH-58. Slice counts unchanged (A 30, B 18 plus 2 added sides, D 1, E 31, G 14). Intent sources: AU6-IS-001 to AU6-IS-047
(AU6-IS-040 unused) plus AU6C-IS-001 to AU6C-IS-016.

### H.3 Clone checks at the end (15-Dec-2026 13:21 IST)

- (i) algocore_system HEAD 5537631d1fcfc732617cc02c9da02064518fbf51: MATCH.
- (ii) `git --no-optional-locks -C /home/user/algocore_system status --short`: nothing: MATCH.
- (iii) legacy clone HEAD 970aabf3c78d777d9d34549e021f7c8e756c7bdb: MATCH.
- (iv) `git --no-optional-locks -C .../trading-system-prod-snapshot status --short`: nothing: MATCH.
- (v) `find .../trading-system-prod-snapshot ! -type l -perm /222 -print -quit`: no output (no write bit): MATCH.
- Draft SHA-256 at the end f36cac56153828c9dd669bc31418ef651ec3fda5a35ff4d0fdaed331b24f7f52: unchanged from the start (MATCH).
- Tool pins at the end: tools/backup_wip_audit.sh 7bc3c0fa...db024 and tools/scan_identifiers.py 085afe6c...67667: MATCH.

### H.4 Scope notes and open points for Claude (decisions are Claude's; nothing is decided here)

1. SH-28 (section A): the checker finds the ISSUE not supported and the A11 side a MATCH, on three legacy documents that state
   `get_inning_summary_by_date` is kept as the backfill path (AU6C-IS-004) and on the absence of any source asking for a caller of
   `get_innings_for_trade`. A03 Q-22's ISSUE and Open Issues Register A03-37 (Rama's OPEN answers) stay A03's; I-4 records that
   A03-37's Evidence sentence "No source says whether they are kept or retired" is incomplete for one method. Adopting the change
   alters the R-04 row, the A-197 disposition and the totals (H.2).
2. Second readings that Claude may choose between, each stated in section A or A.2: SH-03 and SH-07 (whether (a) holds; outcome
   unchanged); SH-15 (ISSUE as a conflict between sources, or "MATCH with a recorded conflict" if the test's "New format" comment,
   tests/unit/test_shadow_tracker.py L1032, is taken to replace the docstring and spec; this one would change the result); SH-18
   (two readings of (a); outcome unchanged); SH-47 (whether the re-issued spec replaces the earlier lock's `(trade_id,
   inning_number)` key in full; result MATCH either way); SH-01 (the earlier lock's "default 3, validated 1-5", AU6C-IS-016,
   offers a reconciling reading under which the remaining conflict is the schema comment's statement about the UNIQUE pair;
   result ISSUE either way).
3. Proposed SH-57, SH-58 and SH-59 (section C): for Claude's adoption. SH-57 touches OP's exit-retry tick callback, which AU2's
   records audit (pointer), and adds a thread interaction for AU7's consolidation; SH-58 cites A04 RL-12, RL-13, RD-01 and RD-34
   and SH-59 cites A04 MO-48, all unchanged; SH-59's publisher (broker/order_monitor.py L1022-1050) is A04's and its handler
   (orders/order_placer.py L697, L1788-1800) A10's.
4. Owner attributions: capital/fund_manager.py is A09's (SH-04; also the STUDY's P6-S120 and P6-S140, I-1) and
   config/expected_managers.yaml is A02's (SH-12); the draft's section 5 rows A02, A09, A13 and A15 change accordingly (F.1).
5. Draft section 8 question 2 (SH-06): Claude may narrow it to whether the re-issued spec's omission of the earlier lock's
   registration step ("Register symbol with live_feed for tick callbacks", modules_38_39_40_final.txt L299-300) was meant. Not asked.
6. The five existing legacy technical records: searched for the part's components, tables, keys and guard names (section D.1);
   they hold no intent for AU6's components; one descriptive error (I-3); the draft's statement that they were not opened is
   corrected in F.8 point 6.
7. OPEN FOR RAMA: no AU6 record, draft or proposed, depends on P7-S129, P7-S130 or P7-S132 (section G point 13, from the wording
   of STUDY section 19.1); nothing is answered and no owner is assigned.
8. Process notes of this checker run (recorded in AU6_CHECK/PROGRESS_LOG.md; no effect on any verdict): (a) at about 12:27 IST
   a shell command that would have started `python3 -I -B -` on empty standard input was issued by mistake; the permission system
   denied it and nothing ran; (b) at 12:40-12:41 IST seventeen section 4 rows (SH-40 to SH-56) were re-proved in one pass, more
   than 5 records between saves (under 15 minutes); their verdicts were then written and saved in batches of five; (c) context
   compaction was detected three times (11:30, 12:44 and 13:11 IST); each time the run stopped, backed up, and resumed only on
   Claude's resume prompt with all 23 pins and checks (i) to (v) re-run (MATCH each time: START_LOG.md); after the first two,
   the unsaved notes were redone from the saved file and the code, not from memory; after the third, section G, which was
   already written in the check file before the stop, was kept as written (its points restate verdicts recorded in sections A
   to F) and saved by the 13:15 IST resume backup, and the facts behind the pending addenda (SH-01, SH-04, SH-18, SH-46, SH-47)
   and section I were re-opened at 970aabf and in the records on that resume; (d) the checker's own errata are recorded where
   they arise (section C first paragraph; section A.2 SH-04; section D.4).

STATUS: DONE

## Section I — Records observations (not counted; nothing changed)

Running notes (superseded by the items below; kept as written except the statement ID): (1) P6-S120 and P6-S140 call capital/fund_manager.py's lock A13's code; the file is A09's
(A11_SOURCE_FILE_INVENTORY L112), the daily-loss kill sequence A13's (from SH-04). (2) P6-S123 (3) lists ST L245 and
L248-249 among the tick path's uncaught raise points; for ticks from the committed feed these cannot raise
(data/live_feed.py L293-300, L576-586) (from SH-10).

Final list (every item re-opened on the resumed run of 15-Dec-2026; nothing in any STUDY statement, record or register is
changed; none of these items is counted in section H):

| # | Statement or record | What is wrong or incomplete at the baseline | Evidence (file:line) | Draft records that repeat it |
|---|---|---|---|---|
| I-1 | STUDY evidence file (A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md) P6-S120 (L1192-1200: "capital/fund_manager.py L1261, L1356-1361; A13's", L1198) and P6-S140 (begins L1644; "A13 (capital): `release_used` and its daily-loss callback under FundManager's lock (capital/fund_manager.py L1204, ...", L1678) | Owner attribution: capital/fund_manager.py is A09's; only the daily-loss kill sequence that its callback reaches is A13's subject. P6-S120's check line (L1201, "CONFIRMED") confirms the code facts, not the attribution. | A11_SOURCE_FILE_INVENTORY_2026-12-12.md L112 (`capital/fund_manager.py` "A09 (index L129)"); main.py L774-817 (the daily-loss callback calls `fire_now`, L797) | SH-04 (Evidence and Owner; CORRECTED in section A) |
| I-2 | P6-S123 (3) (L1246-1250) | Lists `float(tick["last_price"])` (ST L245) and the `float` of `bid`/`ask` (L248-249) among `on_tick`'s uncaught raise points. For ticks from the committed feed, the dispatcher's only producer, these cannot raise: the feed builds `last_price`, `bid` and `ask` as floats and drops any tick whose `last_price` is None or 0.0 before dispatch. The rest of item (3) holds (`_close_inning`'s cascade read L611-615, `is_market_open` L608, `_start_simulated_inning` outside its insert try). | data/live_feed.py L293-300, L576-586 (FIX-079); main.py L2964-2969 | SH-10 (CORRECTED), SH-48 (note), and the A-179 row (note) |
| I-3 | Existing legacy technical record 02_REPOSITORY_AND_FILE_MAP.md L1983 (basis `e7bf477`, whose orders/shadow_tracker.py is 970aabf's) | `_on_position_closed` "builds inning 1 from the trades row (recalculating a RISK_REWARD TGT from the actual fill)": the recalculation runs only when a strategies mapping was injected (ST L327), and main.py builds the tracker with no `strategies` argument, so on the committed wiring inning 1 keeps the trades row's `tgt_initial` (ST L344-346); the comment ST L321-323 (H-8) itself records that the recalculation "never ran" before the column fix. | orders/shadow_tracker.py L318-346; main.py L2946-2958 | none (the draft did not open the technical records; SH-11 states the code fact) |
| I-4 | Open Issues Register A03-37, Evidence (OPEN_ISSUES_REGISTER_2026-11-05.md L1283), as put to Rama in A03's batch 3 | "No source says whether they are kept or retired." For `get_inning_summary_by_date`, three legacy documents state that it is kept as the backfill path of the deferred multi-inning view (docs/report_data_contract.md L418-422, docs/phase_c_cutover_runbook.md L141-142, docs/SYSTEM_MAP.md L196; AU6C-IS-004; HISTORICAL). Rama's OPEN answers (A03-37 Status L1288 and Resolution (2) L1289) stand; A03 Q-22's ISSUE, classification and treatment (TG7, AGREED) stay A03's. Correction of the checker's own wording in section G point 14: the statement is in A03-37's Evidence, not in the Q-22 record, whose "Intended behaviour" cites core/state_store.py L2912-2913 as the deferral source (A03_AUDIT_2026-11-10.md L2187). | as stated | SH-28 (NOT SUPPORTED in section A; its search list named two of the three documents without using them) |
| I-5 | core/events.py L253-259 (the bus docstring; a legacy code comment, HISTORICAL) | Its example of an async subscriber, "OrderPlacer._on_order_filled called from the paper-synth thread" (L256-257), is stale at 970aabf: OP subscribes `OrderFilled` synchronously, and the only `async_dispatch=True` subscribers are the recorder's two. | orders/order_placer.py L693 (`self._bus.subscribe(OrderFilled, self._on_order_filled)`, no `async_dispatch`); orders/slippage_recorder.py L113-114 | none relies on it (side note at SH-26) |
| I-6 | Stale legacy intent sources named in section D.3 item 9 | config/expected_managers.yaml L207, L209 and the effect-verification contract L53, L161 give lines of the 01-Aug-2026 tree; modules_38_39_40_final.txt SH3 L282-284 is replaced by the re-issued spec; the SYS comment L493-502 "nothing else is required" is contradicted by the dormant feed. | section D.2 (AU6C-IS-009, AU6C-IS-010, AU6C-IS-011) | SH-12, SH-46, SH-06 (section A and A.2) |

Not an error, noted for completeness: 02_REPOSITORY_AND_FILE_MAP.md L2009 lists among its "Unknowns" whether the recorder's
`order_id` "is meant to be the internal or broker id"; at the code it is the internal id when the event carries one, else the
broker id (orders/slippage_recorder.py L119), which SH-24 and SH-52 record as FACT.

STATUS: DONE
