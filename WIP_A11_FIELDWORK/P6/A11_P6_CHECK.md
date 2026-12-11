# A11 P6 CHECK — SLIPPAGE AND SHADOW RECORDS (checker, Round 6)

- Draft checked: /home/user/a11_fieldwork/P6/A11_P6_SLIPPAGE_AND_SHADOW_RECORDS_DRAFT.md (P6-S001 to P6-S143)
- Draft SHA-256 at start: a82ef1bb0f14d5f269d3a046e846ada0e2dbf42a490642e72196ca89c3e9e5f5 (MATCH)
- Checker brief SHA-256 at start: ba2e588b60e07db908c7ed0427dcac724cba61d38f3ea86407380acc84886a23 (MATCH)
- Ledger: inputs/A11_INHERITED_HANDOFF_LEDGER_REV3_2026-12-11.txt, SHA-256 b9aa527d2631f7759d87b3512cfe06709f3947c00c2179dcf954b990f22344ad (MATCH)
- Check started: 11-Dec-2026 21:00 IST
- Baselines: legacy clone at 970aabf3c78d777d9d34549e021f7c8e756c7bdb; algocore_system main at 1c164c94082b37d2eb473807416bcba953c5b878
- Abbreviations as BRIEF_P6 (SR, ST, OP, MON, SP, ORC, EV, SS, SYS, CL).

## A. Verdict table

STATUS: IN PROGRESS (continues at P6-S051)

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

## B. MISSED items

STATUS: IN PROGRESS

## C. Inherited items and M1 records

STATUS: IN PROGRESS

## D. Writer's open points

STATUS: IN PROGRESS

## E. Summary counts

STATUS: IN PROGRESS
