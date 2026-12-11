# A11 P6 CHECK — SLIPPAGE AND SHADOW RECORDS (checker, Round 6)

- Draft checked: /home/user/a11_fieldwork/P6/A11_P6_SLIPPAGE_AND_SHADOW_RECORDS_DRAFT.md (P6-S001 to P6-S143)
- Draft SHA-256 at start: a82ef1bb0f14d5f269d3a046e846ada0e2dbf42a490642e72196ca89c3e9e5f5 (MATCH)
- Checker brief SHA-256 at start: ba2e588b60e07db908c7ed0427dcac724cba61d38f3ea86407380acc84886a23 (MATCH)
- Ledger: inputs/A11_INHERITED_HANDOFF_LEDGER_REV3_2026-12-11.txt, SHA-256 b9aa527d2631f7759d87b3512cfe06709f3947c00c2179dcf954b990f22344ad (MATCH)
- Check started: 11-Dec-2026 21:00 IST
- Baselines: legacy clone at 970aabf3c78d777d9d34549e021f7c8e756c7bdb; algocore_system main at 1c164c94082b37d2eb473807416bcba953c5b878
- Abbreviations as BRIEF_P6 (SR, ST, OP, MON, SP, ORC, EV, SS, SYS, CL).

## A. Verdict table

STATUS: DONE (P6-S001 to P6-S143)

Every statement was opened at the cited lines of the legacy clone (commit 970aabf3). "Reference only" in a
CORRECTED note means the fact stands and only a line reference is wrong. Leads (P1 to P4 drafts and checks) were not
needed to establish any verdict; every fact below is from the code.

| Statement | Verdict | Note |
|---|---|---|
| P6-S001 | CONFIRMED | SR is 299 lines; the 14 functions and methods sit at the stated ranges (decorator L194, def L195; `_pct` L220-221); imports L24-25. |
| P6-S002 | CONFIRMED | ST is 896 lines; 12 methods plus 5 module functions (17) and the frozen dataclass `Inning` L64-87 with 15 fields L73-87; imports L52-57; `_PRODUCT_TO_INTENT` occurs only at ST L56 (grep of the file). |
| P6-S003 | CONFIRMED | main.py L2945-2958 inside `_main_locked` (L2193) at function-body level (no enclosing try in that function); objects at main.py L2233-2237, L2238, L2320, L40, L2628, L2645, L2927-2938; only `strategies` (ST L128) is left at its default. |
| P6-S004 | CONFIRMED | ST L138-195 as stated; `get_eod_squareoff_log_for_date` read in a try (L173-182); subscriptions at L194-195 without `async_dispatch`; no `enabled` test in `__init__`. Minor: `_store` and `_bus` are stored at L134-135, before the effect handle at L138 (the draft's "in order" list starts at L138). |
| P6-S005 | CONFIRMED | main.py L2961; ST L199-201, L232. Note: the cache is loaded inside a try at main.py L2439-2441 (`instrument_cache` stays `None` on failure), and with `None` `on_tick` returns at ST L233-234. |
| P6-S006 | CONFIRMED | main.py L2964-2971 (the loop also computes `ts` and `vol = int(t.get("volume") or 0)` at L2966-2967 before the two calls); data/live_feed.py L211-232 (weakref.ref for a plain function, L230), L577-586, L602-618, L142-147, L648-651. |
| P6-S007 | CONFIRMED | INTERPRETATION is the right label (rests on Python semantics). The `int(...)` of the volume at main.py L2967 is a third raise point in the same unguarded loop. |
| P6-S008 | CONFIRMED | main.py L3093-3101; adapter built at main.py L2383-2411; no mode test or key around L3089-3101. |
| P6-S009 | CONFIRMED | SR L106-110, L113-114; core/events.py L290-298. |
| P6-S010 | CONFIRMED | core/events.py L296 holds the bound methods; core/config_loader.py L2027-2029 (`slippage_bands: list[str]` with a default_factory); core/events.py L286-289. |
| P6-S011 | CONFIRMED | main.py L2946, L3095 precede L3866, L3880, L3960, L3961, L4094-4100; the EOD instance is put into the daily-loss callback's `_eod_ref` only at main.py L3321 (built L3300), so `fire_now` cannot run before both subscriptions either. |
| P6-S012 | CONFIRMED | SYS L492-506 (texts at L493-503; counts at L497-502) and L712-718. HISTORICAL treatment of the comment's counts is right. |
| P6-S013 | CONFIRMED | ST L213-214, L228-229, L273-274, L426-427; private call sites L265, L398, L407, L449, L488, L601, L632 are all inside the four guarded entry points. |
| P6-S014 | CONFIRMED | INTERPRETATION; rests on P6-S013 and section 5. |
| P6-S015 | CONFIRMED | core/events.py L317-319, L321-345, L354-365. |
| P6-S016 | CONFIRMED | INTERPRETATION (CPython names workers `<prefix>_<n>`); core/events.py L291-294; neither SR handler reads `order_execution_log`, `market_execution_context` or `trade_slippage_log` (SR L265-277, L292-296). |
| P6-S017 | CONFIRMED | SR L117-152; field list checked against core/events.py L71-74, L93-107. |
| P6-S018 | CONFIRMED | broker/order_monitor.py L999-1012 sets the ten fields; legacy fields L104-107 (comment L103); `ord_<hex32>` comment L94. |
| P6-S019 | CONFIRMED | SR L247-286; core/state_store.py L564-574, L215-225; core/schema.sql L316 (`order_id TEXT PRIMARY KEY, -- broker-assigned ID`). |
| P6-S020 | CONFIRMED | INTERPRETATION; SR L250, L265-284. |
| P6-S021 | CONFIRMED | OP L1525 before L1609/L1640/L1665; atomic inserts L2600, L2769, L3025, L3253, L3691 each return on failure before their `track` calls, and L3965 shares one try with its `track` (L3986). The draft's pairs omit the second `track` calls at OP L3080 and L3738, which follow the same atomic inserts at L3025 and L3691 (no change to the fact). Other `track` callers: orders/eod_squareoff.py L1314, L1562, L1673; orders/structure_exit_manager.py L464 (git grep of `.track(`). |
| P6-S022 | CONFIRMED | 20 keys at SR L127-148; core/schema.sql L1050-1077 (`retry_count` DEFAULT 0 L1067, `exchange_timestamp` L1071, `created_at` DEFAULT CURRENT_TIMESTAMP L1076); `_OEL_COLS` core/state_store.py L2531-2538 holds all 20. |
| P6-S023 | CONFIRMED | SR L40-47, L125-126, L138; broker/order_monitor.py L136-148; core/schema.sql L1062. ("Case-folded" is `.upper()`.) |
| P6-S024 | CONFIRMED | INTERPRETATION; SR L123-126, L139; broker/order_monitor.py L997, L1010. |
| P6-S025 | CONFIRMED | SR L150, L154-174. |
| P6-S026 | CONFIRMED | broker/zerodha_adapter.py L1816-1826, L262; broker/rate_limiter.py L177-246 (capacity raise L191, timeout raise L215, shutdown abort L239); core/exceptions.py L30, L158, L243, L284. |
| P6-S027 | CONFIRMED | SR L175-182 sits after the quote `try`/`except` (L157-174); `_MEC_COLS` core/state_store.py L2548-2552 includes `recent_range_pct`, which SR never supplies. When the event's fill price was 0.0 and the quote read failed, `ltp` is NULL as well (consistent with "equal to the fill price", which is then `None`). |
| P6-S028 | CONFIRMED | INTERPRETATION; SR L124, L150, L171-172, L177; the limiter wait is inside `acquire` (broker/rate_limiter.py L177-246). |
| P6-S029 | CONFIRMED | SR L185-192. |
| P6-S030 | CONFIRMED | SR L288-299. |
| P6-S031 | CONFIRMED | SR L194-244; 25 keys, all in `_TSL_COLS` (core/state_store.py L2539-2547). |
| P6-S032 | CONFIRMED | SR L203-204, L44-47. |
| P6-S033 | CONFIRMED | SR L205-208, L50-61; OP L415-419 (`_LEG_TO_EXIT_REASON`); core/state_store.py L1813-1815 (`exit_reason = 'MANUAL'`); orders/cnc_gtt_monitor.py L506, L526, L528 pass `reason="GTT_EXIT"` to `mark_trade_closed_gtt` (core/state_store.py L2423-2435). The list is "for example"; orders/eod_squareoff.py L1729 also writes `exit_reason = 'EOD_EXIT_FAILED'` (another value that leaves the stop and target fields NULL). |
| P6-S034 | CONFIRMED | SR L210-221, L231, L234, L237. |
| P6-S035 | CONFIRMED | SR L64-73, L241-242; SR imports only core.events and core.time_authority (L24-25). |
| P6-S036 | CONFIRMED | SR L76-92; SYS L712-718. The NaN remark is correctly marked as INTERPRETATION inside the statement. |
| P6-S037 | CONFIRMED | INTERPRETATION. git grep of `sl_initial`/`tgt_initial` in non-test code: the only write is the INSERT of orders/order_manager.py L214-262 (columns L218, values L250) fed from OP L1004-1005; no `UPDATE trades` sets either column (git grep of every `UPDATE trades` in non-test code). OP L2711 holds the quoted comment. |
| P6-S038 | CONFIRMED | broker/order_monitor.py L989-990, L996, L1006-1008, L765, L136-148, L284-285; core/events.py L93-107. Minor: `_ltp_expected_fallback` starts at L316 (def), not L318. |
| P6-S039 | CONFIRMED | INTERPRETATION; SR L123-126, L139-142; OP L2139-2144; orders/order_manager.py L412-420; OP L2340, L2370-2378. |
| P6-S040 | CONFIRMED | ST L194-195; core/events.py L317-345; broker/zerodha_adapter.py L476-477 (paper only); git grep of `.subscribe(` in non-test code finds no other subscriber of either type. |
| P6-S041 | CONFIRMED | ST L147, L213-214, L228-229, L273-274, L426-427, L34. |
| P6-S042 | CORRECTED | Reference only: `fetch_all` is core/state_store.py L576-586 (its last line `cur.close()` is L586). Facts and label stand: ST L276-289. |
| P6-S043 | CONFIRMED | ST L291-361, L371, L409; core/schema.sql L122-124, L130, L132-133 (NOT NULL). |
| P6-S044 | CONFIRMED | ST L327-346, L363, L366, L377, L383. |
| P6-S045 | CONFIRMED | ST L803-810, L864-881, L884-896. |
| P6-S046 | CONFIRMED | ST L387-398; core/state_store.py L2796-2834 (isoformat at L2823 and L2827; `1 if inning.is_real else 0` L2832), L505-543; core/schema.sql L761-762. |
| P6-S047 | CONFIRMED | ST L401-413; core/market_windows.py L132-141. |
| P6-S048 | CORRECTED | INTERPRETATION stands, one item corrected: "`_parse_ts` cannot raise" is too strong and contradicts P6-S123. `_parse_ts` catches only `ValueError` and `TypeError` (ST L880); an exception of another class from L874-879 (for example an `OverflowError` from `astimezone`, L877, Python semantics) would escape the handler like the other unguarded steps. The rest of the list (ST L280-283, L292-316, L363, L405, and `_start_simulated_inning` outside its try) is right. |
| P6-S049 | CONFIRMED | ST L221-265. |
| P6-S050 | CONFIRMED | ST L768-800. |
| P6-S051 | CORRECTED | Two corrections, conclusion unchanged. (1) Search report: git grep of `set_mode(` in non-test code also matches core/effect_telemetry.py L123 (`def set_mode(is_paper)`) and main.py L2585 (`effect_telemetry.set_mode(is_paper)`), a different function; `LiveFeedManager.set_mode` (data/live_feed.py L206-209) still has no non-test caller. (2) Label: the code facts (data/live_feed.py L191, L283-300, L353; ST L248-249, L789, L795) are FACT; the conclusion "in Live, the tracker's bid and ask are 0.0" rests on A05 LF-12's statement about the SDK's LTP-mode payload, which the A11 code does not show, so it is INTERPRETATION (resting on A05 LF-12). |
| P6-S052 | CONFIRMED | INTERPRETATION; OP L3404 is the only non-test `LiveFeedManager.subscribe` call (git grep); SYS L494-497 HISTORICAL; UNKNOWN for production is right. Note: OP also registers its own feed callback at OP L3408 on that path. |
| P6-S053 | CORRECTED | ST L481-485 confirmed; one fact corrected: inning 3's entry is always the tick LTP at which inning 2 closed, never an EOD price, because a cascade needs reason "SL" or "TGT" (ST L605) and the EOD path closes with "EOD" (ST L449), which never cascades (as P6-S060 and P6-S123 themselves say). FACT. |
| P6-S054 | CONFIRMED | ST L488-513. |
| P6-S055 | CONFIRMED | ST L516-532; the callers' tests at L401-406 and L604-609. |
| P6-S056 | CONFIRMED | ST L543-553, L265, L449. |
| P6-S057 | CONFIRMED | ST L560-580; core/state_store.py L2836-2870 (`WHERE trade_id = ? AND inning_number = ?`, L2863; no rowcount read; returns None). |
| P6-S058 | CONFIRMED | INTERPRETATION. git grep -w `innings` in non-test, non-doc files also lists core/migrations.py L41, L118 (rebuild list), core/schema.sql, ops_dashboard/backend/api/analytics.py L160 (passes the db_reader count on) and reports/daily_report.py L80, L201, L644 (report use); none reads or updates innings for recovery, so the conclusion stands. orders/order_reconciler.py L2385-2388 is a docstring that names "an inning". |
| P6-S059 | CONFIRMED | ST L582-644. |
| P6-S060 | CONFIRMED | INTERPRETATION; ST L604-615; data/live_feed.py L605-618. |
| P6-S061 | CONFIRMED | ST L415-461. |
| P6-S062 | CONFIRMED | INTERPRETATION; ST L437-456, L543-553. Minor: besides the arithmetic, `self._now()` (L543), the INFO log and `dc_replace` (L589-597) are also outside a try on the EOD route; the conclusion is unchanged. |
| P6-S063 | CONFIRMED | grep of ST: `_eod_fired` assigned only at L164, L185, L440; read at L404, L607; `_eod_fired_date` compared only at L430. |
| P6-S064 | CONFIRMED | INTERPRETATION; ST L404, L430, L440, L607. |
| P6-S065 | CONFIRMED | ST L648-685. |
| P6-S066 | CONFIRMED | git grep of `ShadowTracker(` in non-test code: main.py L2946 only; ST L128, L144, L327, L346, L666, L670-685, L825-855. |
| P6-S067 | CONFIRMED | ST L813-861, L113, L660; strategies/schema.py L42 (`StrategyConfig`), fields L85-95. |
| P6-S068 | CONFIRMED | ST L327-341, L648-685, L813-861; P6-S013. |
| P6-S069 | CONFIRMED | ST L689-747. |
| P6-S070 | CONFIRMED | ST L138, L481; core/effect_telemetry.py L84-87, L102-114; config/expected_managers.yaml L205-211 (texts quoted exactly). |
| P6-S071 | CONFIRMED | ST L751-761, L405, L608, L871-872, L880-881; core/time_authority.py L94-99, L107-109. |
| P6-S072 | CONFIRMED | INTERPRETATION; ST L361, L553, L589-597, L483; core/state_store.py L2823, L2827, L2889-2904. |
| P6-S073 | CONFIRMED | broker/order_monitor.py L981-1020, L777, L624-630, L594-600, L508-512 (only caller chain of `_handle_complete`, grep of the file); OP L693. |
| P6-S074 | CONFIRMED | broker/zerodha_adapter.py L2393-2406 (paper synthesiser); paper out of scope. |
| P6-S075 | CONFIRMED | OP L2275, L1786 (only call of `_handle_exit_fill`; OP's `_on_order_filled` is reached only through the subscription at OP L693), L2340, L2472-2486. |
| P6-S076 | CONFIRMED | orders/order_reconciler.py L1194, L1365-1385 (publish in the `else:` of the `release_used` try), L1391-1405, L1406-1421, callers L889, L1542, L2400 (the latter two reached from `_reconcile` L955 and L912), `reconcile_once` L633-656, `start` L442 and L446-450, `_poll_loop` L660-666; main.py L3880. |
| P6-S077 | CONFIRMED | orders/cnc_gtt_monitor.py L544, L597-603; `_finalize_gtt_exit` is called only at L506, L526, L528 inside `_handle_row` (L486), which only `reconcile` calls (L147; def L108); `reconcile` is called only at orders/order_reconciler.py L437 (inside `start`, L435-439) and L687 (inside `_maybe_run_cnc_monitor`, L669-689, called at L667). `adopt_orphan_gtts` (L159; called at orders/order_reconciler.py L705) does not reach the publish. |
| P6-S078 | CORRECTED | Reference only: in orders/eod_squareoff.py the `try:` is L513, the publish L514-525 and `except Exception as exc: log_exception(...)` L526-527 (the draft gives publish L513-524 and except L525-526). The rest stands: `_fire` L326; step 8 L459-497 precedes it; `check_and_fire` L230; `start_polling` L290-312 ("eod_squareoff_poll", L308); `fire_now` L274 (only non-test caller main.py L797); `_check_restart_recovery` L1788, L1887 via `post_wire_init` L182-189; main.py L3866, L4094-4100; capital/fund_manager.py L1204, L1356-1361. |
| P6-S079 | CONFIRMED | INTERPRETATION; OP L2448-2458 (`release_used`) precedes OP L2472 (publish); capital/fund_manager.py L1361 calls the breach callback inside `with self._lock:` (L1261); main.py L797. |
| P6-S080 | CONFIRMED | Summary of P6-S073 to P6-S078; core/events.py L317-336; SR L113-114; ST L194-195. |
| P6-S081 | CONFIRMED | ST L203-219, L526-527, L580, L455-456. |
| P6-S082 | CONFIRMED | main.py L3605; SP L185, L228, L1976-2008; calls SP L928 (`_process_one` L867), L2048 (`continue_from_gate` L2010), L2405 (`continue_from_retest` L2375). |
| P6-S083 | CONFIRMED | INTERPRETATION; ST L213-219, L560-580; SP L1991-2008. |
| P6-S084 | CONFIRMED | OP L247, L983-991, L251-276; main.py L3077; OP L588, L680. Not named: `resolve_slippage_fraction` consults the three maps only when `overrides.enabled` is truthy (OP L266); committed `true` (SYS L690-691). The only non-test call of `get_price_band` outside SR is OP L989 (git grep). |
| P6-S085 | CONFIRMED | INTERPRETATION; SYS L669-670, L691, L697, L701, L706; OP L264-276, L986-988; SR L228. |
| P6-S086 | CONFIRMED | git grep (non-test, docs/ excluded): imports only at main.py L75, L3094 and OP L247; the SR function names and ST method names appear elsewhere only in comments and docstrings; no `_active_innings`, `_last_price` or `_eod_fired` outside ST (any form). |
| P6-S087 | CORRECTED | The reader lists are right (ops/control_tower/freshness.py L100-103; ops_dashboard/backend/readers/db_reader.py L1482, L1497, L1729, L1791, L2256, L2441, L3053, L3599, L3643, L956, L1541; reports/daily_trade_review.py L379, L1442, L1797, L1863-1868; reports/daily_report.py L127; scripts/backup_restore_drill.py L58), but "Apart from these, the four names occur in non-test code only in the store's own methods ... and in the migration runner's rebuild lists" is too strong: the names also occur in comments, docstrings and display strings that read nothing (for example main.py L3091; config/system_config.yaml L710; core/config_loader.py L2027; core/schema.sql L205; core/migrations.py L41, L53, L58; ops_dashboard/backend/api/analytics.py L4; ops_dashboard/backend/services/execution_analytics.py L29-31, L102, L755; ops_dashboard/backend/services/slippage_analytics.py L84; ops_dashboard/frontend/templates/execution.html L25 and trade_explorer.html L1074; reports/daily_trade_review.py L14, L1733, L1752, L1795). The conclusion that no other module reads the tables, and that `market_execution_context` has no reader, stands. FACT. |
| P6-S088 | CONFIRMED | INTERPRETATION; rests on P6-S081 to P6-S087. |
| P6-S089 | CONFIRMED | grep of SR and ST: no `execute(`; the only store calls are SR L149, L175, L190, L266, L275, L292 and ST L174, L280, L388, L517, L562, L611, L705; core/state_store.py L2554-2580, L2796-2870. |
| P6-S090 | CONFIRMED | core/schema.sql L1050-1077, L1083-1115, L1123-1140 (no UNIQUE, no FOREIGN KEY; NOT NULL at L1055, L1057, L1086-1089, L1127), L761-762; core/state_store.py L107-113. W3's `symbol` has no recorder fallback; it is satisfied by `trades.symbol NOT NULL` (core/schema.sql L122). |
| P6-S091 | CONFIRMED | core/state_store.py L2554-2571; SR L149, L175, L190; ST L387-394, L516-523, L561-579. |
| P6-S092 | CONFIRMED | core/schema.sql L755; ST L350-355, L506-511, L265, L449; grep of ST: no "OPEN" literal. |
| P6-S093 | CORRECTED | Facts and final label (FACT and INTERPRETATION, no KNOWN DEFECT) confirmed: `_close_inning` is called only at ST L265 and L449; the UPDATE (core/state_store.py L2856-2863) has no from-state predicate and no rowcount read; the pop result at ST L580 is not tested; the register-after-copy race (L437-442, L455-456, L526-527) is as described. KNOWN DEFECT test corrected: (a) FAILS as well: the code implements no mechanism for the case "a second close of an inning already closed" (no still-active test before the UPDATE, no predicate); the lock and pop only keep one close's write and removal together; this is a requirement the path omits (A01 AUDIT section 1.6 last paragraph; precedent A01 C10e). (b) holds for the case (the second UPDATE always writes). (c) fails as the writer says: every route needs `shadow_tracker.enabled: true`, which the committed configuration does not select (SYS L504) and no documented option, flag or bypass sets (BRIEF_P6 rule 5; precedent A01 C7c). (d) not needed. |
| P6-S094 | CONFIRMED | P6-S022, P6-S025, P6-S027, P6-S031 as checked. |
| P6-S095 | CONFIRMED | P6-S043, P6-S044, P6-S053 to P6-S056, P6-S061, P6-S065 as checked. |
| P6-S096 | CONFIRMED | INTERPRETATION; OP L2340, L2370-2378, L2472-2480; orders/order_reconciler.py L1391-1406 (the CLOSED_MANUAL update, core/state_store.py L1813-1818, writes no `exit_price`); orders/cnc_gtt_monitor.py L552, L567-603 (`mark_trade_closed_gtt` writes no `exit_price`; the financials are also skipped when `entry_price <= 0` or `qty <= 0`, L567); SR L198-201, L212-217; ST L277, L347-355. |
| P6-S097 | CONFIRMED | ST L152-165, L201, L215, L252-253, L437, L447-448, L455, L526, L560, L404, L430, L607; `_last_price` is written only at L253 and read only at L448 (grep). `_instrument_cache` is written and read without the lock (L201, L232). |
| P6-S098 | CONFIRMED | SR L106-110; core/events.py L291-296. |
| P6-S099 | CONFIRMED | ST L172-191; core/state_store.py L1300-1308 (no status condition); the IN_PROGRESS row is written by `insert_eod_squareoff_log_start` (core/state_store.py L1348-1368, `'IN_PROGRESS'` at L1365) called at orders/eod_squareoff.py L363-367 (the draft's L360-378 starts in the comment above the try); ST's only innings store calls are L388, L517, L562 (grep). |
| P6-S100 | CONFIRMED | git grep of `insert_inning`, `update_inning_close`, `UPDATE innings`, `INSERT INTO innings` in non-test code: only ST L388, L517, L562 and the store's own SQL (core/state_store.py L2810, L2856). |
| P6-S101 | CONFIRMED | orders/eod_squareoff.py L459-497, L463-497 (UPDATE L465-475; fallback only in its `except`, L476-497), L512-527 (step 6); core/state_store.py L1370-1406 (`UPDATE ... WHERE fired_date = ?`, no rowcount read); ST L172-191. |
| P6-S102 | CORRECTED | INTERPRETATION stands except the last "window" sentence. The no-row recovery fire at orders/eod_squareoff.py L1887 has no try (unlike the IN_PROGRESS branch, L1787-1816), `_fire`'s steps 2 to 4 are not wrapped (L380-432: `soft_kill`, `_cancel_pending_entries`, `_cancel_pending_exit_legs`, `_exit_open_positions`), and `post_wire_init` (L182-189) is called at main.py L3866 at the body level of `_main_locked`, whose caller only has `try/finally` (main.py L2187-2190). So a raise before step 6 on that route ends the start-up itself; no tracker runs in that process, and "cascades stay possible until the close" does not follow (Python semantics; what the process then does is A01's). The rest (L1819, L1822, L1825, L1887; main.py L3866 after the subscriptions) is right. |
| P6-S103 | CONFIRMED | INTERPRETATION; core/events.py L262-266, L317-319, L347-351; git grep of `bus.shutdown(`, `event_bus.shutdown(`, `_bus.shutdown(` and `EventBus.shutdown` in non-test code: no match. |
| P6-S104 | CORRECTED | INTERPRETATION; one ordering fact corrected: only the reconciler's synchronous `reconcile_once()` (main.py L3880) runs before the order monitor starts; the CNC GTT monitor's start-up reconcile runs inside `order_reconciler.start()` (orders/order_reconciler.py L435-439), which main.py calls at L3961, just after `order_monitor.start()` (L3960), still on the main thread. The rest (rows for start-up closures; "MANUAL" and "GTT_EXIT" carry no stop or target fill and start no inning) stands. |
| P6-S105 | CONFIRMED | grep of SR (no match) and ST (L109 docstring, L405, L608) for `environ`, `getenv`, `yaml`, `config`, `open(`; core/config_loader.py L20, L1987-1988, L2441-2442, L2457-2516. |
| P6-S106 | CONFIRMED | main.py L2945, L2956; core/config_loader.py L1139-1143, L1140, L2011; ST L131, L147, L213, L228, L273, L426; SYS L504. |
| P6-S107 | CONFIRMED | main.py L2954; core/config_loader.py L1142, L1145-1150; ST L114, L129, L145, L403, L606; SYS L505. |
| P6-S108 | CONFIRMED | main.py L2955; core/config_loader.py L1143; ST L130, L146, L397, L600; SYS L506. |
| P6-S109 | CONFIRMED | main.py L3077, L3097; SR L104, L109, L79-80, L190, L228; OP L588, L680, L989; core/config_loader.py L2027-2029 (only occurrence in the loader). |
| P6-S110 | CONFIRMED | main.py L2645, L2957; ST L132, L148, L730; SR L159, L138-139, L179-180; ST L671-676, L448. |
| P6-S111 | CONFIRMED | grep of SR and ST for `slippage_control`, `entry_gate`, `slippage_bands`: no match (SR's own parameter is `price_bands`, L104, L109); main.py L3074-3076, L2513-2516 (`SlippageEngine(app_config.slippage, instrument_cache)` at L2515); core/config_loader.py L2445; SYS L648-708. |
| P6-S112 | CONFIRMED | INTERPRETATION; SYS L695; OP L279-286. |
| P6-S113 | CONFIRMED | main.py L2954; SYS L505; core/config_loader.py L1145-1150; ST L129; core/schema.sql L735-736, L738, L743-763, L761. |
| P6-S114 | CONFIRMED | INTERPRETATION (SQLite semantics of UNIQUE); ST L403, L606. |
| P6-S115 | CONFIRMED | main.py L2954-2956, L3077, L3097; SR L190, L228; ops_dashboard/backend/services/config_view.py L50, L266, L527-528; reports/daily_trade_review.py L1278; ops_dashboard/backend/services/slippage_analytics.py L82-91. The same config view also files the `shadow_tracker` section under "Execution" for display (config_view.py L45). |
| P6-S116 | CONFIRMED | Summary of the threads in P6-S003 to P6-S083 as checked; the feed thread is "live-feed-consumer-restarted" after a restart (data/live_feed.py L648-651). |
| P6-S117 | CONFIRMED | core/events.py L268-274, L290-298; git grep of `async_dispatch` in non-test `.py` files outside core/events.py: SR L113-114 only; every non-test bus `.subscribe(` call is at broker/zerodha_adapter.py L477, main.py L3847, L3858, orders/order_manager.py L144, OP L693, L697, L700, ST L194-195, SR L113-114 (data/live_feed.py L190, L352 and OP L3404 are feed subscriptions, not bus ones). |
| P6-S118 | CONFIRMED | grep of SR: no `threading` or `Lock`; SR L106-110; grep of core/state_store.py: no `Lock(` (only `threading.local`, L192); core/state_store.py L215-225, L505-543, L107-113. |
| P6-S119 | CONFIRMED | Every `with self._lock` in ST: L215, L252, L437, L447, L455, L526, L560 (grep); the store write at L562-571 is inside the `with` of L560; comments L261 and L555-559; `_close_inning` is never called with the lock held (L262-265 and L449 are outside their `with` blocks). |
| P6-S120 | CONFIRMED | INTERPRETATION (SQLite busy-wait semantics); core/state_store.py L112 (`busy_timeout = 30000`), L2853; main.py L2964-2969; capital/fund_manager.py L354 (`RLock`), L1261, L1361 (no store transaction is open around the callback in `release_used`). |
| P6-S121 | CONFIRMED | SR L283-284, L173-174, L298-299, L188-189, L151-152, L191-192; core/state_store.py L2554-2571; core/events.py L354-365. |
| P6-S122 | CORRECTED | INTERPRETATION stands; the exclusive clause "this can occur only while the process exits" is corrected: `ThreadPoolExecutor.submit` also raises when no worker exists yet and the worker thread cannot be started (a `RuntimeError` from `Thread.start`, Python semantics), whenever the executor has no live worker. The rest (core/events.py L317-319 before L321-336; no `EventBus.shutdown` call; the monitor's `_poll_cycle` catch, broker/order_monitor.py L625-630) is right. |
| P6-S123 | CORRECTED | Reference only: the EOD publisher's `except Exception: log_exception(...)` is orders/eod_squareoff.py L526-527 (not L525-526). The rest stands: ST L280-283, L304, L315-316, L405, L481-513, L387-394, L743-747, L429, L543-553, L561-579, L605, L235-249, L611-615, L608; OP L2481-2486; orders/order_reconciler.py L1416-1421; orders/cnc_gtt_monitor.py L602-603; data/live_feed.py L602-618; core/events.py L321-345. |
| P6-S124 | CONFIRMED | INTERPRETATION; main.py L2965-2969 (no try); data/live_feed.py L602-618 (the feed's loop then goes on to its next callback). |
| P6-S125 | CONFIRMED | SR L136-139, L177-180, L229-242; grep of SR for `tick`: no match. |
| P6-S126 | CONFIRMED | grep of ST for `round(` and `tick_size`: no match; ST L482, L678-683, L803-810, L530-531, L583-585, L717, L721, L725; comparisons at L790-799 (L784-786 is the docstring). |
| P6-S127 | CONFIRMED | SR L123-126, L139, L141, L203-217, L204, L210-211, L238, L64-73, L40-41, L227, L90-91. |
| P6-S128 | CONFIRMED | ST L788-799, L805-809, L671-683, L864-881, L363, L551, L248-249, L789, L795; data/live_feed.py L577-586. ("Not a number" holds for NaN; a non-numeric string would raise at L248-249, which P6-S123 (3) already lists as uncaught.) |
| P6-S129 | CONFIRMED | INTERPRETATION (Python and SQLite semantics); ST L253, L448; SR L139. |
| P6-S130 | CONFIRMED | scripts/reconstruct_excursions.py is 538 lines; `SELECT {cols} FROM trades WHERE status IN ('CLOSED','CLOSED_MANUAL') ...` at L244-252; `candles` reads L105, L128, L323; header L11; grep of the file for the four table names and `slippage`: no match; OP L2396-2402. |
| P6-S131 | CONFIRMED | ops/control_tower/freshness.py L99-103; db_reader lines as listed; reports/daily_report.py L127; reports/daily_trade_review.py L379, L1442, L1797, L1863-1868; scripts/backup_restore_drill.py L58; orders/order_reconciler.py L2385-2388 (docstring). The plan's B3 names "ops_dashboard readers (A15)" (plan L56-60); the L1-018 and L1-019 owner texts name A15 as stated (ledger Revision 3). |
| P6-S132 | CONFIRMED | ST L52, L138, L481; grep of SR for `effect`: no match; config/expected_managers.yaml L205-211. |
| P6-S133 | CONFIRMED | INTERPRETATION; rests on P6-S087, P6-S088, P6-S130, P6-S131. |
| P6-S134 | CONFIRMED | SR L157-174 (only `get_quote_raw` call, L159; grep of SR); broker/zerodha_adapter.py L1818, L1821-1825, L2035-2077, L2053 (`_CATEGORY_MAP.get(operation, "order")` with operation "get_quote_raw"), L2054 (`_compute_429_backoff_delay` also increments the "order" attempt counter, L2010-2028), L2056 (`penalize`), L2071-2077; `_CATEGORY_MAP` L254-269 has no "get_quote_raw" key. Writer's open point 1: see section D. |
| P6-S135 | CONFIRMED | INTERPRETATION; broker/zerodha_adapter.py L255-258, L268; grep of SR: no counter or delay. |
| P6-S136 | CONFIRMED | core/state_store.py L2872-2887, L2889-2904, L2906-2942, L2912-2913; git grep (tests excluded, docs included): only call reports/daily_report.py L127; ST L30-31; docs/report_data_contract.md L421; docs/phase_c_cutover_runbook.md L142; also older specs under docs/web_claude/ name the methods (no caller). |
| P6-S137 | CONFIRMED | UNKNOWN / NOT ESTABLISHED is the right label for every item (a) to (m); references checked. Item (m)'s second half is narrowed by the correction to P6-S102 (a raise before step 6 on the no-row route ends the start-up). |
| P6-S138 | CONFIRMED | Index only; each AP-01 to AP-16 points to the statements named and cites the right lines. Apply the corrections of P6-S048, P6-S053, P6-S093 (AP-04: condition (a) fails as well as (c)) and P6-S051 (AP-11's "always 0.0" rests on A05 LF-12, INTERPRETATION) when the points are used. |
| P6-S139 | CORRECTED | Index; AP-17 to AP-27, AP-29 and AP-30 restate their statements correctly. AP-28 does not: "events queued in the recorder's executors are lost at a stop" drops P6-S103's qualification; P6-S103 says they are lost unless the interpreter's exit handling runs them (Python's executor exit hook drains and joins the workers at a normal interpreter exit; INTERPRETATION). AP-28 should read "may be lost at a stop (P6-S103)". AP-27 rests on P6-S122 as corrected. |
| P6-S140 | CONFIRMED | Pointers checked; get_quote_raw's other callers are capital/kill_switch.py L1355 and OP L4051, L4078 (git grep). Minor: the EOD publish is orders/eod_squareoff.py L513-527 (see P6-S078). |
| P6-S141 | CONFIRMED | Leads read only where cited: P1-S157 (CONFIRMED in P1/A11_P1_CHECK.md L184), P2-S143 (CONFIRMED, P2 check L161), P4-S076, P4-S096, P4-S097, P4-S114 (CONFIRMED) and P4-S159 (CORRECTED on an unrelated line; its shadow_tracker.py L56 fact holds); every fact P6 relies on was re-proved from the code above. |
| P6-S142 | CONFIRMED | OPEN QUESTION (scope question; not answered here, as the checker brief says). Cited facts checked: reports/daily_report.py L127; reports/daily_trade_review.py L379, L1442, L1797, L1863-1868; scripts/backup_restore_drill.py L58; the four input files and BRIEF_P6 name no owner for reports/ or that script (grep). |
| P6-S143 | CONFIRMED | No potentially material omitted path found by this check either; the MISSED items of section B lie inside the plan's files. |

## B. MISSED items

STATUS: DONE

- P6-M01 [FACT] (construction; L1-017 family, A11 side) The tracker stores `bus` (ST L135) and `live_feed` (ST L139) and never
  reads `self._bus` or `self._live_feed` again (grep of ST: L135 and L139 only; the subscriptions use the parameter `bus`,
  L194-195). The class docstring says "live_feed -- used for last-price fallback in EOD handler" (ST L108), while the EOD
  handler's fallback is the tick-fed `_last_price`, else the inning's entry price (ST L447-448). So main.py's
  `live_feed=live_feed` argument (main.py L2949) has no effect inside ST. P6-S003 and P6-S004 list the argument and the
  store of the attribute but not that it is unused, and the docstring difference is not among the comment differences of
  the L1-017 answer.
- P6-M02 [FACT; consequence INTERPRETATION] (G28 / A4 input) The recorder has no duplicate or idempotence check: every
  `OrderFilled` and `PositionClosed` that reaches it inserts new rows (SR L149, L175, L190), the three tables have no
  UNIQUE key (core/schema.sql L1050-1077, L1083-1115, L1123-1140), and the store's insert has no predicate
  (core/state_store.py L2554-2571). So a repeated event for one order or trade (for example a fill published again after a
  restart, the case P6-S103 leaves to FH-37 and P7) adds a second `order_execution_log`, `market_execution_context` or
  `trade_slippage_log` row, which the readers of P6-S087 then count. The draft records the missing UNIQUE (P6-S090) and the
  tracker's protection by UNIQUE (P6-S048), but not this consequence for the recorder's own rows.
- P6-M03 [INTERPRETATION] (H30) The tracker's synchronous handlers delay their publishers' threads. With `enabled` true,
  `_on_position_closed` runs on the publisher's thread (core/events.py L325-327) the trades read (ST L280-283), the
  inning-1 INSERT in a `BEGIN IMMEDIATE` transaction that can wait up to the 30 s busy timeout (core/state_store.py L112,
  L2807; L536 opens the transaction), the alert's trades read and the synchronous `notifier.send` call (ST L705-708,
  L737-742; what `send` does is A14's), `is_market_open` and possibly the inning-2 INSERT (ST L517). For OP's publish this
  is the "order-monitor" thread inside `_handle_exit_fill` (P6-S075), so the monitor's poll cycle for every watched order
  and OP's remaining exit-fill steps (OP L2488 onwards) wait for it; for the reconciler and the CNC GTT monitor it is
  their reconcile pass. `_on_eod_complete` likewise runs every close's UPDATE (under the tracker's lock) and alert on the
  EOD publisher's thread, inside FundManager's RLock on the daily-loss path (P6-S120). The draft names the threads
  (P6-S040, P6-S069, P6-S116) and the waits on the tracker's lock (P6-S120), but not this delay of the publishers. Not
  reached at the committed `enabled: false` (P6-S013).

## C. Inherited items and M1 records

STATUS: DONE

Ledger: inputs/A11_INHERITED_HANDOFF_LEDGER_REV3_2026-12-11.txt (SHA-256 MATCH). For every item below the ID exists in
Revision 3, belongs to the stated topic and record, and the draft's owner, classification, status and treatment are
copied unchanged (compared field by field with the ledger entries for L1-010, L1-017, L1-018, L1-019, L1-021, L1-025,
L1-027, L1-038, L1-048, L1-056, L1-057, L1-069, L1-070, L1-082 and section 7's R-02, R-04, R-22, R-25, R-34, R-38). Nothing
is reclassified; L1-027 stays UNKNOWN / NOT ESTABLISHED. No discrepancy with Revision 3 was found, so the A03 to A09
registers were not consulted.

| Item | Fields vs Revision 3 | A11-side facts cited | Note |
|---|---|---|---|
| L1-017 A03 H-10 (item 8) | unchanged | right (P6-S107, P6-S113, P6-S114; P6-S092, P6-S070, P6-S041) | P6-M01 adds one more docstring difference at A11's side (ST L108). |
| L1-018 A03 H-17 | unchanged | right (P6-S025, P6-S027, P6-S089, P6-S087, P6-S131) | "once per Live `OrderFilled`" holds for each event that reaches a successfully constructed recorder and gets past the row build (SR L127-148); the insert itself is best-effort (P6-S091). |
| L1-019 A03 P-01 | unchanged | right, with P6-S102's last sentence corrected (section A) | A raise before step 6 on the no-row recovery route ends the start-up (orders/eod_squareoff.py L1887; main.py L3866), so no "window" with a running tracker remains on that route. |
| L1-021 A03 Q-04 | unchanged | right (P6-S022, P6-S027, P6-S029, P6-S091, P6-S121) | |
| L1-027 A03 Q-25 | unchanged (UNKNOWN / NOT ESTABLISHED; Treatment OPEN) | right (P6-S099, P6-S100) | The A11 side establishes the code's behaviour only; production rows stay UNKNOWN. |
| L1-038 A04 RD-01 | unchanged | right (P6-S025, P6-S026, P6-S027, P6-S134, P6-S135) | Open point 1 confirmed (section D). |
| L1-048 A04 MO-05 [P6, P4] | unchanged | right (P6-S038, P6-S039, P6-S096 item 7) | P4-S096 and P4-S097 are CONFIRMED in P4's check (leads only). |
| L1-056 A04 CG-26 | unchanged (MATCH) | right (P6-S109, P6-S111, P6-S112, P6-S087, P6-S088) | |
| L1-057 A05 LF-12 | unchanged | right (P6-S049, P6-S050, P6-S051, P6-S052, P6-S128) | "Always 0.0 in LTP mode" rests on A05 LF-12 (INTERPRETATION at A11's side; P6-S051 correction). |
| L1-069 A06 PQ-12 | unchanged (MATCH) | right (P6-S081 to P6-S083, P6-S119, P6-S120) | |
| L1-070 A06 PQ-13 | unchanged (MATCH) | right (P6-S082, P6-S083) | |
| L1-082 A09 PD-01 | unchanged (OPEN QUESTION; A09-38 stays with A09) | right (P6-S044, P6-S065 to P6-S068) | A09 formulas not re-audited. |
| L1-010 A02 T-14 [P3, P6] | unchanged | right (P6-S003, P6-S065, P6-S066, P6-S110) | |
| L1-025 A03 Q-09 [P5, P6, P3] | unchanged | facts right (P6-S048, P6-S057, P6-S090, P6-S092, P6-S093) | KNOWN DEFECT condition analysis corrected: (a) and (c) fail, (b) holds (P6-S093, section A). |
| R-02 A03 H-03 | unchanged (ISSUE; FACT; INTERPRETATION / AGREED) | right (P6-S090, P6-S018, P6-S020, P6-S022) | |
| R-04 A03 Q-22 | unchanged (ISSUE; FACT / AGREED) | right (P6-S136, P6-S099) | |
| R-22 A02 K-60 | unchanged (MATCH) | right (P6-S106 to P6-S108, P6-S115, P6-S012, P6-S013) | |
| R-25 A02 K-69 | unchanged (MATCH) | right (P6-S109, P6-S115, P6-S036, P6-S084, P6-S085) | |
| R-34 A03 Q-44 | unchanged (MATCH) | right (P6-S046, P6-S055 to P6-S057, P6-S089 to P6-S093, P6-S099, P6-S100, P6-S113, P6-S114) | |
| R-38 A04 RD-34 | unchanged (MATCH) | right (P6-S025, P6-S026, P6-S027, P6-S134) | P2-S143 CONFIRMED in P2's check (lead only). |

## D. Writer's open points

STATUS: DONE

1. P6-S134, P6-S135 (429 on the recorder's quote read penalizes "order"): CONFIRMED. broker/zerodha_adapter.py L1818 takes
   the token with `_CATEGORY_MAP["get_quote"]` ("quote", L262) outside the try; on failure L1822-1824 call
   `_translate_broker_exception(exc, {...}, "get_quote_raw")`; for a 429, L2053 takes `_CATEGORY_MAP.get("get_quote_raw",
   "order")`, and the map (L254-269) has no such key, so the "order" attempt counter is incremented (L2054, L2010-2028),
   the "order" bucket is penalized (L2056) and `BrokerRateLimit429Error` is returned with category "order" (L2071-2077);
   the "quote" attempts are reset only on success (L1825). SR L154-182 swallows it (L173-174) and still writes the context
   row. The labels (FACT; INTERPRETATION for the consequence) are right.
2. P6-S117, P6-S122 (only asynchronous subscriber; `publish` can raise from `submit`): CONFIRMED, with one narrowing.
   core/events.py L250-351: `async_dispatch` is keyword-only (L272-273) and creates the only executors (L290-296); every
   non-test bus `subscribe(` call is listed correctly and only SR L113-114 passes `async_dispatch=True`. `publish` calls
   `executor.submit` at L318-319 with no try, before the synchronous loop (L321-336), so a raise there skips OP's and the
   tracker's handlers and reaches the publisher's own handler as a `RuntimeError`. INTERPRETATION is the right label (it
   rests on `ThreadPoolExecutor` semantics). Narrowing (P6-S122 CORRECTED): besides the interpreter-exit and after-shutdown
   cases, `submit` also raises when no worker exists and the worker thread cannot be started.
3. P6-S119, P6-S120 (lock held across `update_inning_close`): CONFIRMED. ST L153 creates one RLock; the `with self._lock`
   blocks are L215, L252, L437, L447, L455, L526, L560; the store call at L562-571 is inside the L560 block, against the
   comment at L261, which describes only `on_tick`'s loop (L262-265 run after the L252 block). The UPDATE runs in a
   `BEGIN IMMEDIATE` transaction (core/state_store.py L2853, L505-543) with `busy_timeout = 30000` (L112), so
   `is_tracking` (L215) can wait about that long: INTERPRETATION, as labelled.
4. P6-S123, P6-S124 (a tracker exception ends the dispatcher's batch): CONFIRMED. main.py L2964-2969 loops with no try
   and calls `candle_store.on_tick` before `shadow_tracker.on_tick`; data/live_feed.py L602-618 catches the exception
   around the whole callback call (L605-607), logs `log_exception` and CRITICAL and goes on with its next callback, so the
   rest of the batch is lost to both the candle store and the tracker. The dispatcher's own `int(...)` at main.py L2967
   is a further raise point in the same loop (A01's code).
5. P6-S113, P6-S114 (innings cap): CONFIRMED. core/config_loader.py L1139-1150 (`max_innings: int`, validated 1 to 5 at
   L1145-1150); core/schema.sql L738 ("at most 3 innings"), L761 (UNIQUE(trade_id, inning_number)), no CHECK in L743-763;
   ST L129 (default 3), L403, L606.
6. P6-S099 (an IN_PROGRESS row sets `_eod_fired`): CONFIRMED. ST L172-191 tests only `log_row is not None`;
   core/state_store.py L1300-1308 selects with no status condition; the IN_PROGRESS row is written by
   `insert_eod_squareoff_log_start` (core/state_store.py L1348-1368, status at L1365) from orders/eod_squareoff.py
   L363-367 at the start of every fire.
7. P6-S093 (innings close without predicate; KNOWN DEFECT test): facts CONFIRMED (ST L534-644; core/state_store.py
   L2836-2870; SYS L504) and the resulting label (FACT and INTERPRETATION, no KNOWN DEFECT) CONFIRMED; the condition analysis
   is CORRECTED. Under A01_AUDIT_2026-11-05.md section 1.6: (a) FAILS: the code implements no mechanism for the case of a
   second close of an already closed inning (no still-active test, no predicate; the pop result at ST L580 is unused), a
   requirement the path omits (precedent A01 C10e); (b) holds for the case (the second UPDATE always writes); (c) FAILS:
   reachable only with `shadow_tracker.enabled: true`, which the committed configuration does not select and no documented
   option, flag or bypass sets (precedent A01 C7c); (d) not needed.

Scope question SQ-1 (P6-S142): not answered as a scope question. The facts it cites are right (section A, P6-S142).

## E. Summary counts

STATUS: DONE

| Count | Value |
|---|---|
| Statements checked (P6-S001 to P6-S143) | 143 |
| CONFIRMED | 131 |
| CORRECTED | 12 (P6-S042, P6-S048, P6-S051, P6-S053, P6-S078, P6-S087, P6-S093, P6-S102, P6-S104, P6-S122, P6-S123, P6-S139) |
| NOT SUPPORTED | 0 |
| OUT OF SCOPE | 0 |
| MISSED items (section B) | 3 (P6-M01 to P6-M03) |
| Inherited-item or M1 discrepancies against ledger Revision 3 (section C) | 0 |
| Writer's open points (section D) | 7: points 1 to 6 CONFIRMED (point 2 with the P6-S122 narrowing); point 7 facts and label CONFIRMED, condition analysis CORRECTED ((a) fails as well as (c)); SQ-1 facts right, not answered as a scope question |

Of the 12 CORRECTED, 3 change only a line reference (P6-S042, P6-S078, P6-S123); the substantive corrections are
P6-S048, P6-S051, P6-S053, P6-S087, P6-S093 (condition analysis only), P6-S102, P6-S104, P6-S122 and P6-S139. No
statement was classified as ISSUE or MATCH.

Check ended 11-Dec-2026 21:18 IST.
