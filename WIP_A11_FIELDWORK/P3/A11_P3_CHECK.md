# A11 P3 CHECK — SMART TARGET, BREAKEVEN AND STOP-LOSS BREACH (checker: P3 checker, Round 4, run 7 of 16)

- Draft checked: /home/user/a11_fieldwork/P3/A11_P3_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_DRAFT.md (P3-S001 to P3-S118)
- Draft SHA-256 at start: 0e70458c50677471b364ad0da80382cf5f90c96b59fd6d8e148a51917fac2fa4 (MATCH with the expected value)
- Checker brief SHA-256: c963ee86270244b41780f848818353459ad74586ca79d23062c41e7de64edb4b (MATCH)
- Ledger: inputs/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt, SHA-256 d24dceb69e153c580170ecd48fe1c2de38d8b7018cf91f97288daecb8e9b0cba (MATCH)
- Baseline: legacy clone at 970aabf3c78d777d9d34549e021f7c8e756c7bdb; algocore_system main at 1c164c94082b37d2eb473807416bcba953c5b878
- Check started: 11-Dec-2026 17:41 IST

## A. Verdict table (statement | verdict | note)
STATUS: DONE (118 of 118)

Abbreviations as in the draft (OP, OM, CO, STM, BEM, SBM; ZA broker/zerodha_adapter.py). All references at the
baseline. Every fact below was re-read from the code by the checker; the P1, P2 and P4 drafts and checks were not needed
and were not opened (the draft's leads to them were proved from the code instead).

| Statement | Verdict | Note |
|---|---|---|
| P3-S001 | CONFIRMED | main.py L2973-2988 (4-space indent, main() body, no condition); arguments at L2974-2979, L2982, L2985-2987; on_critical_failure not passed (STM L94 default None, stored L106); set_instrument_cache main.py L2989, STM L153-155; no mode branch in STM L86-151. |
| P3-S002 | CONFIRMED | STM L100-107, L110, L116, L120, L122-123, L129, L139-147, L150-151; EffectCounter/handle core/effect_telemetry.py L102-114; register_on_candle_close data/candle_store.py L197-201 (`fn not in` list; bound methods of one instance compare equal). |
| P3-S003 | CONFIRMED | main.py L2992-2994; data/live_feed.py L378-424 (flag L411-414, call L413-414 outside any try), cleared at L338; handler L522; `connect(threaded=True)` L151. Labels right (third-party handling UNKNOWN). |
| P3-S004 | CONFIRMED | main.py L3071-3072; OP L620-621; the gate and call OP L2204-2240 are P1's. |
| P3-S005 | CONFIRMED | main.py L3974-3977 at main() body level; entry point L4285-4293 (TradingSystemError -> "system_error", exit 1; Exception -> "unexpected_error", exit 2). |
| P3-S006 | CONFIRMED | main.py L1599, L1603; L1747-1764, L1767-1776, L1787-1794; call at L4252 (argument L4255) after `_shutdown_event.wait()` L4249. |
| P3-S007 | CORRECTED (minor) | The grep also finds core/evidence_artefact_manifest.txt L63, a plain file list hashed by core/evidence_contract.py (docstring L265); it imports and constructs nothing, so the conclusion stands (FACT). Every other reference checked: OP L577, L622, L2173-2199, L2517-2526 (the block ends at L2526, not L2525); ops_dashboard/backend/services/system_logs.py L84; config/expected_managers.yaml L335-338; orders/structure_exit_manager.py L73, L649 (comments); main.py has no reference and its OrderPlacer construction (L3061-3087) passes no `breakeven_manager`; non-test `register_on_candle_close` calls are STM L151, L171, main.py L3944, orders/structure_exit_manager.py L150. |
| P3-S008 | CORRECTED (minor) | As P3-S007: the grep also finds core/evidence_artefact_manifest.txt L78 (file list; not an importer). The rest is confirmed: config/expected_managers.yaml L339-342; live-feed callbacks main.py L2971 and OP L3408 only; dispatcher main.py L2964-2969; no call of SBM `on_tick` (SBM L82-100) or `set_token_map` (SBM L69-70; the only non-test `set_token_map` call is the candle store's, main.py L3946). |
| P3-S009 | CONFIRMED | Recursive grep of *.py (D-07 exclusions): non-test hits only signals/signal_processor.py L1745-1746; core/effect_telemetry.py L102-121 compares names only. |
| P3-S010 | CONFIRMED | INTERPRETATION correctly labelled. KNOWN DEFECT: (c) fails for every BEM and SBM path (no non-test construction; no documented option constructs them); (a), (b), (d) not reached. |
| P3-S011 | CONFIRMED | STM L237-300, L173-196; OP L2222 behind OP L2204-2208; core/state_store.py L2238-2272; grep of all non-test files for `insert_smart_tgt_state` and every INSERT/REPLACE form into `smart_tgt_state`: only STM L283 calls it (a docs text aside). |
| P3-S012 | CONFIRMED | OP L572 default "LIMIT_TRIPLE", L961; main.py L3061-3087 passes no `default_order_protocol`. Added check: the fill-map rehydration skips ENTRY legs (OP L818-820; FH-37, cited for this one fact), so a stored CO_PLUS_TGT trade cannot reach the registration gate after a restart either. Registry text config/expected_managers.yaml L184-190 is correctly treated as intent. |
| P3-S013 | CONFIRMED | data/candle_store.py L110-118, L233-251, L253-368 (real L314-329, synthetic L331-347 from L281-287, return L349-351, callbacks L353-368); live feed L173-197, L324-364 (L352); OP L3404 is the only non-test `subscribe` caller outside the live feed (bus subscriptions aside); paper return L138-140. Note: the "mapped" tokens are the store's `_token_map`, which main.py L3946 fills with the whole instrument cache's token map. |
| P3-S014 | CORRECTED (line) | The OP comment "cache miss; smart_tgt tolerates 0 (LTP lookup fallback)" is on OP L2221 (`token = 0  # ...`), not L2220 (the `except Exception:` line). STM's uses of `instrument_token` are as stated (L367-370, L799, L804, L268, L286, L184). Labels right. |
| P3-S015 | CONFIRMED | BEM L16, L68; SBM L13-14; BEM L394-396; registry entries as in P3-S007/P3-S008. |
| P3-S016 | CORRECTED (minor) | Keys and state confirmed (STM L265-280, L181-196, L105, L141, L143; core/schema.sql L713-730, PK L714, FK L729). Correction: the INFO text L298 contains `initial_sl` but not `qty` (L296-300); `qty`'s only uses are the stored values (L273, L189, L291). `initial_sl` also seeds `current_sl` at L272 and L290; the stored `initial_sl` key is read by nothing (FACT). |
| P3-S017 | CONFIRMED | STM L167-168, L171, L173, L175-196, L198-201, L203-204; core/state_store.py L2304-2306. |
| P3-S018 | CONFIRMED | STM L161-204 (no status, order-state, direction or value test; L173 and L186-193 unwrapped). INTERPRETATION labelled correctly. |
| P3-S019 | CONFIRMED | STM L839-844, L846-852, L854-867, L870-873, L875-880, L881-891, L892-896; main.py L2978. |
| P3-S020 | CONFIRMED | STM L834-896 writes nothing. Checked the alert claim: in-process log handlers are file and stdout only (core/logger.py L441-452; the only other `addHandler` in non-test code is scripts/alert_watcher.py L479, for its own log); scripts/alert_watcher.py relays sentinel files written by alerts/critical.py (L7, L62-66), not log lines. The reconciler docstring "alert_watcher relays to Telegram" (orders/order_reconciler.py L4088-4089) is an intent text that the code does not bear out. |
| P3-S021 | CONFIRMED | ZA L1757 (acquire outside the try), L1761-1766, L1773-1798, L1787; STM L862-873, L863. INTERPRETATION labelled correctly. |
| P3-S022 | CONFIRMED | STM L237-300 (L254-258, L260-264, L265-280, L282-295, L296-300); core/state_store.py L2238-2272 (14 columns), L505-543; OP L964, L1597, L2230-2231. |
| P3-S023 | CONFIRMED | INTERPRETATION. core/state_store.py L110 (`PRAGMA foreign_keys = ON`), L236; OP L2233-2240; the reconciler's reader is check8 (orders/order_reconciler.py L4104). |
| P3-S024 | CONFIRMED | STM L308-309, L311-314, L316-318; core/state_store.py L2296-2302; OP L2488-2515 (the trail-count copy failure is logged at DEBUG, OP L2503-2506). |
| P3-S025 | CONFIRMED | INTERPRETATION; STM L548-566 (ERROR at L554-557 with no count when untracked). |
| P3-S026 | CONFIRMED | STM L206-226 (L215, L216-221, L222-225, L226), L480-492; data/candle_store.py L203-209. |
| P3-S027 | CONFIRMED | INTERPRETATION (stdlib executor semantics); STM L619-622; data/candle_store.py L360. |
| P3-S028 | CONFIRMED | STM L228-231, L320-328; grep of all non-test *.py for `.disable(`, `tracked_trade_ids`, `.size()` and the names as strings: only the definitions. Early returns L167, L254, L308, L340, L363; no flag test in L379-478, L536-697. INTERPRETATION fair; the instrument-token selection of `_on_candle_close` (L366-370) is a further gate on which trades are processed (listed in the draft's L1-004 answer). |
| P3-S029 | CONFIRMED | scripts/eod_cleanup.py L91-93, L172-189 (DELETE L185; the dry-run branch L175-181 only counts); deploy/cron/trading-system.cron L99-100 (15:50, Mon-Fri); core/state_store.py L2283-2294. INTERPRETATION labelled. |
| P3-S030 | CONFIRMED | STM L358-373, L379-423 (L387-415, L397-402, L405-413, L415, L417-423); data/candle_store.py L365-368. |
| P3-S031 | CONFIRMED | STM L494-530; ST4 L17-20; core/config_loader.py L1693-1701 (comments L1688-1689). |
| P3-S032 | CORRECTED (minor) | INTERPRETATION confirmed in real arithmetic, and no comparison with a close or LTP exists in L494-530 or L536-600; broker treatment UNKNOWN, correctly labelled. Correction: the code computes in binary floats and truncates with `int()` (STM L508, L518), so at an exact step multiple the step count can come out one short (Python float semantics: entry 100.0, best 100.8 gives distance_pct 0.007999999999999972 and steps 0, so the LONG target is 100.5, not 100.8). The SL therefore lies in [best - step x entry, best], and "equal to it when d is an exact step multiple" does not always hold (INTERPRETATION). |
| P3-S033 | CONFIRMED | INTERPRETATION. Formula L508 with abs(); guards before (L500-506, L511-516) and after (L521-528; `_modify_co_sl` L570-574) compare only with current_sl, which an above-entry LONG target always beats; direction handling L405-413, L519-528. KNOWN DEFECT conditions: (a) holds (the arming comparison L508-512); (b) holds (by arithmetic the case always yields a stop above entry, LONG; below entry, SHORT); (c) fails (needs a tracked trade; the committed wiring registers none, P3-S012, and no documented option selects CO_PLUS_TGT); (d) not established (ST4, STM L17-20, states `dist` with no sign and "Only advance SL", which the outcome satisfies; only config/system_config.yaml L643 says "toward target"). Label INTERPRETATION is the one the evidence supports. See section D, point 1. |
| P3-S034 | CORRECTED (minor) | Facts confirmed (STM L109, L384-385, L397-402; config/system_config.yaml L645; data/candle_store.py L33, L48, L63, L190, L324; main.py L2967-2968). Correction to the parenthesis: "after a reconnect recompute that found no candles" cannot lead to a synthetic candle setting best_price: the recompute finds no candles only when the token has no history (data/candle_store.py L211-217), and a synthetic candle is made only for a token with history (L284-287), so the next candle for that token is a real one (INTERPRETATION). The registration and recovery cases stand. |
| P3-S035 | CONFIRMED | INTERPRETATION (float semantics: `max(nan, x)` returns nan; `int(nan)` raises ValueError); STM L408-413, L500-518. |
| P3-S036 | CORRECTED (minor) | Step (4): the second test is `direction == "SHORT"` (STM L573), not "another direction"; a direction other than "LONG" or "SHORT" is rounded up (L756-757) and passes neither L571 nor L573, so no advance test applies to it after rounding (FACT; `_compute_target_sl` treats it as SHORT, L525-528). Steps (1)-(3), (5)-(9) confirmed: core/state_store.py L2216-2236; STM L548-560, L563-569, L581-589, L592-600 (`inc()` is inside the try, L595; core/effect_telemetry.py L84-87), L601-615. |
| P3-S037 | CONFIRMED | STM L596-600; OP L4662, L4669-4673; ZA L1084-1091, L1109-1114, L1128, L257, L1130-1137, L1138-1147, L163-167; STM reads `.success` L617 and `.reason` L666, L694, L697. UNKNOWN correctly kept for the broker side. See section D, point 2. |
| P3-S038 | CONFIRMED | main.py L2348, L2385, L2985; STM L583-589; ZA L1128; broker/rate_limiter.py L191, L215, L239; core/exceptions.py L158, L243, L284; STM L601-615. |
| P3-S039 | CONFIRMED | STM L699-725, L664-680, L682-697; ZA L1146. INTERPRETATION and UNKNOWN labelled. |
| P3-S040 | CONFIRMED | STM L617-662 (comment H-6 L636-644); core/state_store.py L2274-2294; ST5 L21-22. Grep tag read by no other non-test code. |
| P3-S041 | CONFIRMED | STM L57, L736-757, L760-763, L570; broker/slippage_engine.py L34-36, L147-158 (ROUND_CEILING), L161-172 (ROUND_FLOOR); core/instrument_cache.py L278-285. The adapter's cache is the same object, proved: main.py L2522 (adapter) and L2989 (STM) both pass `instrument_cache`; `_resolve_tick` ZA L1383-1407. See section D, point 9. |
| P3-S042 | CONFIRMED | INTERPRETATION (decimal semantics: a quiet NaN propagates; 0 x Infinity raises InvalidOperation); STM L740, L755-757, L571-574; ZA L1109-1114. The handlers are P3-S048 (`_drain_modify`) and P3-S047 (reconnect), not P3-S046; trivial cross-reference slip. |
| P3-S043 | CONFIRMED | STM L767-783, L614, L697, L549-558, L581-589, L625, L195; no notifier, `send` or bus call in STM (grep). |
| P3-S044 | CONFIRMED | STM L334-352. |
| P3-S045 | CONFIRMED | STM L789-828, L65; data/candle_store.py L77, L211-217, L358 (deque maxlen 500). |
| P3-S046 | CORRECTED | "the gap minutes are not in the history at all" is wrong for a token with history: the timer thread keeps closing candles during a disconnect and emits a synthetic flat candle for every token in the store's token map that has history (data/candle_store.py L233-251, L281-287, L331-347, L353-359), and main.py L3946 maps every instrument-cache token; the gap minutes are therefore in the history as synthetic candles (as ledger L1-060's title says), and what the history lacks is the gap's real prices (FACT). The rest is confirmed: `registered_at` written (STM L294) but not kept (L265-280); no `is_synthetic` filter; synchronous modify on the live feed's thread (L827-828); an exception ends the loop (L351-352) and leaves `_on_reconnect` (data/live_feed.py L413-414). |
| P3-S047 | CONFIRMED | INTERPRETATION; main.py L2993; STM L351-352, L548, L570, L679 (the terminal path's unwrapped DELETE is a further raiser); data/live_feed.py L338, L411-414. |
| P3-S048 | CONFIRMED | STM L425-492 (L444-458, L465-478, L486-492), L145-147. |
| P3-S049 | CONFIRMED | INTERPRETATION; STM L144-147, L425-478, L563-574, L591-600, L617-630 (no comparison with the value now in memory at L623-624). See section D, point 6. |
| P3-S050 | CONFIRMED | core/state_store.py L215-225, L235-236, L505-543, L564-586; STM store calls only at L173, L283, L316, L548, L646 (grep of `_state_store`). |
| P3-S051 | CONFIRMED | INTERPRETATION; core/state_store.py L2259-2264, L2286-2291, L2300, L2226-2236. |
| P3-S052 | CONFIRMED | STM L50 (`math` never used), L64 (`_MAX_CONSECUTIVE_FAILURES` only in the L98 comment), L46, L772-776, L876-880, L779, L883; main.py L2977. |
| P3-S053 | CONFIRMED | BEM L72-98, L100-102, L45-57 (decorator L45; `_TradeInfo` also holds `trade_id`, L47); orders/price_math.py L159; no thread, executor, start/stop or telemetry text in BEM (grep); OP L577, L622. |
| P3-S054 | CONFIRMED | BEM L128-157, L140; non-LONG handling L192, L203-206, L214-217, L249-252, L275; strategies/schema.py L105-108 (no validator; "trailing_sl" only at L105-108 in that file). |
| P3-S055 | CONFIRMED | OP L2089, L2174-2199; `_FillEntry` (OP L479, plain class) declares `__slots__` L498-503 without `strategy_obj`; non-test `strategy_obj` reads on a fill entry only OP L2177-2183 (git grep; other hits are other objects). INTERPRETATION (slots semantics) labelled. strategies/schema.py L105. See section D, point 3. |
| P3-S056 | CONFIRMED | INTERPRETATION; OP L2189; BEM L209, L214-217, L247-252. Note: `trades.tgt_initial` is NOT NULL (core/schema.sql L133), so from a schema-valid row only the 0 case arises; the `or 0` handles NULL in code. |
| P3-S057 | CONFIRMED | BEM L159-166, L311; OP L2275, L2488-2492, L2517-2526; `tracked_ids` (BEM L182-184) has no non-test caller (grep). |
| P3-S058 | CONFIRMED | BEM L168-180, L188-242: no comparison of `candle.symbol` / `candle.instrument_token` (data/candle_store.py L27-28) with the trade; BEM L68 intent only. See section D, point 7. |
| P3-S059 | CONFIRMED | INTERPRETATION; data/candle_store.py L353-368. KNOWN DEFECT: (c) fails (BEM never constructed or registered); the statement names it. |
| P3-S060 | CONFIRMED | BEM L188-242 (L191-194, L196-207, L209-211, L213-220, L222-235, L237-242). |
| P3-S061 | CONFIRMED | BEM L123-125, L18-19, L52-54, L241, L247-252, L309-320, L14, L203-206, L233; strategies/schema.py L106-108. |
| P3-S062 | CONFIRMED | INTERPRETATION; BEM L128-146, L201-202, L222-235. |
| P3-S063 | CONFIRMED | BEM L254-385 in the order stated; L104-112; orders/price_math.py L27, L30-57, L162-217 (raises L201-206, L214-217). A09 helpers recorded at call sites only. |
| P3-S064 | CONFIRMED | ZA L1090, L1105-1114, L1128, L257, L1130-1137, L1141-1147, L1116-1126; broker/rate_limiter.py L177-246; BEM L89-90, L277-278, L20, L289-295; STM L699-725 for contrast. |
| P3-S065 | CONFIRMED | INTERPRETATION; BEM L287-307, L345-346, L173-175; data/candle_store.py L353-368. |
| P3-S066 | CONFIRMED | BEM L387-419 (SQL L406-412); core/schema.sql L343-346; docstring L390-403 (it names structure_exit_manager.py:74; the mirror set is at orders/structure_exit_manager.py L72-75). |
| P3-S067 | CONFIRMED | INTERPRETATION; BEM L406-412 (no ORDER BY, no `superseded_by`); a failed modify leaves the milestone armed (BEM L309-320, P3-S061). |
| P3-S068 | CONFIRMED | BEM L17, L27; only store call L406; no write, no start/recovery; the only `register_trade` call is OP L2184. |
| P3-S069 | CONFIRMED | INTERPRETATION; follows from P3-S068. |
| P3-S070 | CONFIRMED | SBM L42-67; orders/price_math.py L124; no thread, start/stop or telemetry text (grep). |
| P3-S071 | CONFIRMED | SBM L82-100 (precisely: the LTP is cached when the token maps to a truthy symbol, L88-90); data/live_feed.py L142-147; main.py L2963-2971, L3946; no non-test caller of SBM `set_token_map` (git grep; capital/shadow_engine.py has its own `set_token_map`, also not this one). |
| P3-S072 | CONFIRMED | INTERPRETATION; SBM L85, L88-90, L103, L112-114. |
| P3-S073 | CONFIRMED | SBM L140-158, L138, L9-10; core/schema.sql L343-346; broker/order_state_machine.py L64-74 (STATES), L101-105 (PARTIAL and UNKNOWN_IN_FLIGHT have outgoing transitions; TERMINAL_STATES L76-81). |
| P3-S074 | CONFIRMED | INTERPRETATION; OP L4677-4689; CO L159; SBM L147. |
| P3-S075 | CONFIRMED | SBM L102-131 (L106-107, L110-114, L116-120, L122-131); the only call of `_fire_emergency_exit` is L123 (grep). |
| P3-S076 | CORRECTED | `trades.sl_initial` and `trades.qty_filled` are both NOT NULL (core/schema.sql L132, L129), and the query's `t.qty_filled > 0` (SBM L148) would exclude a NULL anyway; so the TypeError at L110/L111 needs a row the committed schema does not allow (a production schema that differs is UNKNOWN / NOT ESTABLISHED). The rest is confirmed: a database error raises from L140; no handler in `_check_breaches` or `on_tick`; `_last_check_time` is set first (L99). |
| P3-S077 | CONFIRMED | SBM L161-248 in the order stated; core/constants.py L5-10; orders/price_math.py L127-153. |
| P3-S078 | CONFIRMED | ZA L494-506, L560-562, L567-569, L578-584, L587, L593-602, L622 (acquire outside the try), L636-637, L638-661; core/ids.py L104-124; tag "sl_breach_exit" is 14 characters. |
| P3-S079 | CONFIRMED | INTERPRETATION; SBM L112-114, L128, L171, L186, L191, L213-220, L239-242, L7, L16, L18. (A NaN LTP passes L113 but never breaches, L117-120, so it cannot reach L218 either.) |
| P3-S080 | CONFIRMED | SBM L250-288; core/state_store.py L505-543; core/schema.sql L146, L291-300, L316-353 (NOT NULL columns without default all supplied), L320-322, L331. See section D, point 4. |
| P3-S081 | CONFIRMED | INTERPRETATION; SBM L257-283; orders/order_reconciler.py L2884-2891 (guard: `leg = 'EOD' AND order_type = 'MARKET' AND status IN ('PENDING','SUBMITTED','OPEN')`, no product term), whose meaning is A12's. |
| P3-S082 | CONFIRMED | SBM L67, L171, L106-107, L290-295, L20; `reset_fired` / `fired_count` have no non-test caller (grep). |
| P3-S083 | CONFIRMED | INTERPRETATION; SBM L140-158, L171. |
| P3-S084 | CONFIRMED | STM L563-566, L548-558, L570-574, L581-589, L699-725, L664-680, L601-615, L682-697; core/state_store.py L2216-2236. Note: guard (c) applies to "LONG" and "SHORT" only (see P3-S036). |
| P3-S085 | CONFIRMED | OP L2488-2515; STM L679; scripts/eod_cleanup.py L185; orders/order_reconciler.py L4081-4158 (check8 reads `smart_tgt_state` and the CO row and only logs; no write or modify). The grep also shows core/migrations.py L40, L117 (table lists), config/expected_managers.yaml L184-190, core/evidence_artefact_manifest.txt L80 and ops_dashboard logger/label lists; none calls STM. `stop()` (STM L222-223) also clears tracking, at shutdown. |
| P3-S086 | CONFIRMED | BEM L406-412, L264-269, L196-198, L223-235, L313-315; OP L2517-2526. |
| P3-S087 | CONFIRMED | SBM L140-158, L106-107, L116-120, L65, L96-100. |
| P3-S088 | CONFIRMED | INTERPRETATION summary consistent with P3-S084 to P3-S087 as checked; OP L2174-2175, L2204-2208; SBM L140-158. |
| P3-S089 | CONFIRMED | STM L265-280, L141-143, L283, L646, L316, L560, L597; scripts/eod_cleanup.py L185; OP L2488-2506; core/schema.sql L183. |
| P3-S090 | CONFIRMED | STM L173-204, L195; L789-828. |
| P3-S091 | CONFIRMED | INTERPRETATION / UNKNOWN; STM L596-646, L636-644. |
| P3-S092 | CONFIRMED | BEM L96-98, L387-419; no store write. |
| P3-S093 | CONFIRMED | SBM L63-67, L133-159, L250-288; no read of `exit_reason` or the 'EOD' row. |
| P3-S094 | CONFIRMED | core/config_loader.py L1671-1701, L1686, L1687-1691, L2018; config/system_config.yaml L641-646; OP L1746-1750; ops_dashboard/backend/services/capacity.py L127, L303-307; main.py L2986-2987; STM L97-98, L107, L110, L397, L695, L771-773. Search (all non-test files, every form) also finds only section labels in ops_dashboard/backend/services/audit.py L81 and config_view.py L48 (display grouping, no key read). |
| P3-S095 | CONFIRMED | strategies/schema.py L99-101, L105-108, L236-242; comments core/schema.sql L722-723, orders/cnc_gtt.py L11; config/strategies/: 16 files, 13 `smart_tgt_enabled: true`, 3 false (the three named), all 16 at 0.005 / 0.003, no `trailing_sl` key; readers OP L2178, L2190-2192, core/config_auditor.py L217-237, main.py L3429-3441. |
| P3-S096 | CONFIRMED | main.py L2979, L2982; STM L65, L144-147; BEM L78-80; SBM L49-51; orders/price_math.py L27, L124, L159. |
| P3-S097 | CONFIRMED | INTERPRETATION; OP L2204-2208 (no `enabled` term), main.py L2979; every non-test reader of the key: OP L1749 (getattr, notification text) and ops_dashboard/backend/services/capacity.py L304 (display); none in STM, BEM, SBM, main.py or scripts (grep, all forms). Comments config/system_config.yaml L642, core/config_loader.py L1687; core/schema.sql L722-723; OP L2230-2231. See section D, point 5. |
| P3-S098 | CONFIRMED | Thread attribution from the caller chains: main.py L2973-2989, L3976, L1752-1755; data/candle_store.py L113-117; STM L145-147; data/live_feed.py L151, L522, L378-424. |
| P3-S099 | CONFIRMED | STM L444-445, L457-458, L465-466, L224-225, L448-452, L487-492, L217 (the only non-test caller of `_flush_inflight`), L548, L591-600, L645-652, L282-295; core/state_store.py L208, L215-225. |
| P3-S100 | CONFIRMED | INTERPRETATION (list semantics); STM L215, L448-452, L487-492. |
| P3-S101 | CONFIRMED | BEM L134-146, L161-164, L170-171, L183-184, L196-207, L223-235, L313-320, L311, L349-350; SBM L88-90, L96-100, L112, L103, L183-203, L221-237. |
| P3-S102 | CONFIRMED | INTERPRETATION; main.py L2964-2969; data/live_feed.py L602-618. |
| P3-S103 | CONFIRMED | data/candle_store.py L197-201, L353-368; STM L150-151, L171; main.py L2973-2988, L3944, L2993; STM L366-370. |
| P3-S104 | CONFIRMED | Pointer only. |
| P3-S105 | CONFIRMED | Each path checked: STM L173, L186-193, L260-264, L265-295, L316, L372-373, L549-558, L581-589, L601-615, L664-697, L653-662, L469-478, L453-458; OP L2233-2240, L2510-2515; main.py L3976. (The terminal path's unregister DELETE, L679 -> L316, also propagates, as in (c).) |
| P3-S106 | CONFIRMED | BEM L176-180, L414-419, L264-269, L111-112, L295-385; OP L2194-2199, L2521-2526; SBM L82-159 (no handler), L79-80, L196-203, L238-242, L284-288. |
| P3-S107 | CONFIRMED | STM L754-757; ZA L1109-1114, L564-569; BEM L279-294; SBM L212-216; main.py L2522, L2989, L3088; BEM L106-107, SBM L74-75; ZA L1135 (`quantity=None` when qty not given); SBM L111. See section D, point 9. |
| P3-S108 | CONFIRMED | INTERPRETATION (float semantics); BEM L110, L128, L210, L219-235; SBM L78, L85, L113, L117-120. |
| P3-S109 | CONFIRMED | CO L122-135 (L128, L131). |
| P3-S110 | CONFIRMED | CO L91-165 (one placement; L158-159, L164); OP L4662, L4666-4675, L4680; core/state_store.py L2216-2236; STM L548, L560, L596-600; SBM L149-155. |
| P3-S111 | CONFIRMED | CO L98, L111-113, L42. |
| P3-S112 | CONFIRMED | UNKNOWN / NOT ESTABLISHED is the right label: ZA L1131-1137 shows the request only. |
| P3-S113 | CORRECTED (interpretation) | FACT parts confirmed: OP L232 (import), L21 (OP4 text), no other `new_trade_id` in OP; OM L54, L200, L208. The INTERPRETATION overstates: `place()` (OP L871) obtains the id from `self._om.create_trade(...)` (OP L996), whose body assigns `trade_id = new_trade_id()` (OM L175, L208); so OP4's "assigned via core.ids.new_trade_id() inside place()" is right about the function and the outer call, and only omits that OM makes the call. The import is unused in OP (FACT). |
| P3-S114 | CONFIRMED | BEM L281-294; STM imports (L50-59); SBM L32-36; ZA L1111-1112, L1131-1137; orders/price_math.py L208-210 (a SELL limit can round down to 0.0). UNKNOWN for the broker's answer. |
| P3-S115 | CONFIRMED | UNKNOWN / NOT ESTABLISHED; correct. |
| P3-S116 | CONFIRMED | UNKNOWN / NOT ESTABLISHED; correct. |
| P3-S117 | CONFIRMED | UNKNOWN / NOT ESTABLISHED; correct. |
| P3-S118 | CONFIRMED | UNKNOWN / NOT ESTABLISHED; correct. |

## B. MISSED items
STATUS: DONE

Items in P3's scope that the draft does not record (each proved at the baseline; labels as stated).

- P3-M01 (H31, D16; restart and shutdown windows; INTERPRETATION on FACT): `stop()` clears `_tracked` but leaves
  `_enabled` True (STM L222-223), and `unregister_trade` returns False for an untracked id before its DELETE (STM
  L311-313, L316). In `_shutdown`, `smart_tgt.stop()` (main.py L1752-1755) runs before `order_reconciler.stop()`
  (L1761-1764) and `order_monitor.stop()` (L1773-1776); an exit fill that OP's exit-fill handler processes in that
  window (OP L2488-2515) copies the trail count but leaves the trade's `smart_tgt_state` row. At start-up the
  fill-map rehydration (main.py L3955) and `order_monitor.start()` (L3960) come before `smart_tgt.start()` (L3976), so
  an exit fill of a stored CO trade in that window also finds the trade untracked and leaves its row, which `start()`
  then recovers with no status check (P3-S018). The draft names only the failed-DELETE route (P3-S018, P3-S025).
  Reachable only for registered or recovered trades (P3-S012).
- P3-M02 (C11, precision of the trail arithmetic; INTERPRETATION by float semantics): `_compute_target_sl` works in
  binary floats with no tolerance and truncates with `int()` (STM L508, L518, L522, L526), so at an exact step
  multiple the step count can be one short (entry 100.0, best 100.8: steps 0). Section 8.5 records the tick rounding
  and the NaN / infinity cases but not this (see the P3-S032 correction).
- P3-M03 (the next consumer of the stored trail; pointer to A12; FACT): the reconciler's check8 (orders/
  order_reconciler.py L1032-1037, L4081-4158) reads every `smart_tgt_state` row (L4104), takes the CO ENTRY row's id
  (L4123-4128) and compares the broker's open-order trigger with the row's `current_sl` at a 0.01 tolerance
  (L4108-4137), logging CRITICAL "CO_SL_DRIFT_DETECTED" (L4139). The states in which the row lags memory and the broker
  (P3-S040 persist failure, P3-S049 out-of-order success) and the missing row after eod_cleanup step 3 (P3-S029, not
  compared) therefore meet that check. The draft cites check8 only as a read-only comparison (P3-S085, section 12.1)
  and does not record it as the next consumer in the Document 08 chain. Its meaning is A12's.
- P3-M04 (H30; FACT): ST9 says the RLock "guards _tracked and _enabled" (STM L29), but `_enabled` is read without
  `_lock` at L167, L254, L308, L340 and L363 and written under it only in `disable()` (L230-231), which has no caller.
  Low materiality.
- P3-M05 (H33, the reconnect boundary; INTERPRETATION on FACT): `smart_tgt.on_reconnect` runs inside the live feed's
  `_on_reconnect` before its gap check (data/live_feed.py L413-414, then L416-424). The recompute's synchronous
  modifies (two rate-limiter waits and a broker call per trade, P3-S038, P3-S045) delay the "feed gap > 10 min"
  CRITICAL and its `on_critical_failure` call for that attempt, and an exception escaping the chain (P3-S047) leaves
  `_on_reconnect` before L416, so that attempt's gap check does not run. The draft records the exception leaving
  `_on_reconnect` (P3-S046, P3-S047) but not what it skips. The gap alert itself is A05's.

## C. Inherited items and M1 records
STATUS: DONE

Checked against ledger Revision 2 (SHA-256 d24dceb6...9b0cba, MATCH) and, for the M2 pointer, the A05 AUDIT record.

- Allocation: the ledger's L1 items whose receiving-side question names P3 are exactly the 23 the draft answers (21
  primary: L1-004, L1-005, L1-009, L1-010, L1-015, L1-026, L1-030, L1-031, L1-035, L1-040, L1-044, L1-047, L1-053,
  L1-058, L1-059, L1-060, L1-062, L1-068, L1-083, L1-087, L1-094; added side: L1-025 [P5, P6, P3], L1-091 [P1, P3]);
  no L2 item names P3. Table L3: FH-05 (P1, P3) and FH-38 (P3 cited: "CO:123-133 ... C9") as the draft records.
- Fields: for every one of the 23 items the ID, the title, the owner text, the classification, the status and the
  treatment in draft section 10 match Revision 2 word for word (ledger L107-L742 entries); nothing is reclassified,
  and the topics' own IDs are unchanged.
- Answers (A11-side facts): all supported by the code as checked in section A, with these qualifications:
  (i) L1-004: "none of them is a registration condition" is inexact: `_enabled` (STM L254-258) and the duplicate test
  (L260-264) act at registration; what STM lacks is any selection condition (protocol, CO-ness) at registration.
  (ii) L1-009: the OP4 part rests on P3-S113, whose interpretation is corrected (OP4's "inside place()" is right about
  the call chain, OP L996 -> OM L208); the unused import stands.
  (iii) L1-059 and L1-060: the answers are right ("synthetic gap candles carry the previous close"); the conflicting
  sentence is in P3-S046 (corrected), and P3-S034's third case cannot occur (corrected).
  (iv) L1-026, L1-031: add P3-M01 (rows left by an untracked unregistration in the shutdown and start-up windows).
- M1 records: R-07, R-13, R-15, R-24, R-30, R-40, R-42, R-43, R-44, R-52, R-53 (P3 first) and R-09 (added side)
  exist in ledger section 7 with the topic, ID, classification, status and owner text the draft copies; the plan's
  annex allocates them as the brief says (P3 primary count 11). R-07 stays UNKNOWN (multiplicity is A10's); its A11
  facts (STM's CO-row read, BEM's SL-row read, SBM's product subquery: `LIMIT 1`, no ORDER BY) are right.
- M2 pointer A05 HA-03: the quoted text is in A05_AUDIT_2026-11-15.md L1557 ("whether a consumer elsewhere did is its
  owner's (A08, A11, A18)"); the P3 pointer statements are right.
- Open Issues Register entries cited (A04-26, A05-02, A05-14, A05-20, A05-21, A05-22, A05-55, A09-38, A10-17,
  A10-39) appear in ledger table L4 with the subjects the draft gives; they stay with their topics.
- Inherited-item discrepancies: none in IDs, owners, classifications, statuses or treatments.

## D. Writer's open points
STATUS: DONE

1. P3-S032, P3-S033 (`abs()` in the distance; adverse move arms the trail): CONFIRMED. STM L508 is
   `abs(best_price - entry_price) / entry_price`; the guards before it (L500-506) and after it (L511-516, L521-528)
   and in `_modify_co_sl` (L570-574) compare only with `current_sl`; best_price follows the favourable extreme
   (L405-413) but the distance has no sign. For a LONG whose highest high since registration is at least trigger_pct
   below entry, the target is above entry and above every high seen, and is sent. KNOWN DEFECT not supported: (a) and
   (b) hold, (c) fails (no trade reaches the manager on the committed wiring), (d) not established (ST4 states no
   sign). Addition: the float step count can fall one step short (P3-S032 corrected; P3-M02).
2. P3-S037, P3-S112 (variety "regular" against the CO entry id): CONFIRMED. STM L547-560, L596-600 send
   `broker_order_id=co_row["order_id"]` (the ENTRY row with variety 'co', core/state_store.py L2226-2236; OP
   L4662-4675) with `trigger_price` and `symbol` only; ZA L1130-1137 sends `variety="regular"`, `price=None`,
   `quantity=None`. Broker acceptance is UNKNOWN / NOT ESTABLISHED (broker evidence; A04 OA-22).
3. P3-S055 (`strategy_obj` gate never opens): CONFIRMED. `_FillEntry` (OP L479) is a plain class whose `__slots__`
   (L498-503) lack `strategy_obj`, so `getattr(fill_entry, "strategy_obj", None)` is None (INTERPRETATION by slots
   semantics) and OP L2174-2179 is always false; no non-test code sets the attribute (setting would fail anyway).
4. P3-S080, P3-S081 (SBM's row against check9's guard): CONFIRMED as fact. SBM L276-277 inserts leg 'EOD',
   order_type 'MARKET', product 'MIS', variety 'regular', status 'PENDING'; the guard at orders/order_reconciler.py
   L2886-2891 counts rows with `leg = 'EOD' AND order_type = 'MARKET' AND status IN ('PENDING','SUBMITTED','OPEN')`
   and has no product term, so the row matches. What check9 then does is A12's (P3-SQ2 not answered here).
5. P3-S097 (`smart_tgt.enabled` does not gate registration): CONFIRMED. OP L2204-2208 tests the protocol, the manager
   and the config object only; main.py L2979 passes `enabled=True`; the only non-test readers of the key are OP L1749
   (notification text) and ops_dashboard/backend/services/capacity.py L304 (display) (grep of every form across all
   non-test files). P1-M03's correction is applied correctly.
6. P3-S049 (two concurrent modifies of one trade): CONFIRMED. Two executor workers (STM L144-147) can each pop a
   different target (L465-466) and run `_modify_co_sl` at once; the advance test reads `current_sl` before the
   unlocked broker call (L563-574, L591-600), and the success handler overwrites `current_sl` without comparison
   (L623-624); the reconnect path adds a third, synchronous caller (L827-828).
7. P3-S058, P3-S059 (BEM has no instrument filter): CONFIRMED. BEM L168-180 processes every tracked trade for every
   candle, and L188-242 compares neither the candle's symbol nor its token with the trade.
8. P3-S075 (SBM tests `sl_initial`): CONFIRMED. SBM L110 and L117-120 compare the cached LTP with
   `trades.sl_initial` from the query (L142); no read of an SL row's trigger, `smart_tgt_state` or BEM state.
9. P3-S041, P3-S107 (rounding direction against the docstring): CONFIRMED. STM L754-757 round LONG with
   `_round_down_to_tick` (ROUND_FLOOR, broker/slippage_engine.py L161-172) and other directions with
   `_round_up_to_tick` (ROUND_CEILING, L147-158), as L731-732 say; `_modify_co_sl`'s docstring L542-544 says the
   reverse. The adapter then snaps to the nearest tick (ZA L1109-1114, `_resolve_tick` L1383-1407) with the same
   cache object (main.py L2522, L2989), which leaves an on-grid value unchanged (INTERPRETATION).

Scope questions P3-SQ1 to P3-SQ5 (facts only, not answered): the facts cited are right (BEM L394-396; orders/
order_reconciler.py L2884-2891; P3-S032, P3-S033 as corrected for the float point; P3-S071, P3-S072; OP L21, L232),
except that P3-SQ5 relies on P3-S113, whose interpretation is corrected (OP4 is right about the call chain).

## E. Summary counts
STATUS: DONE

- Statements checked: 118 (P3-S001 to P3-S118), every one with a verdict.
- CONFIRMED: 108.
- CORRECTED: 10 (P3-S007, P3-S008, P3-S014, P3-S016, P3-S032, P3-S034, P3-S036, P3-S046, P3-S076, P3-S113); of these
  P3-S046 (gap minutes are in the history as synthetic candles) and P3-S076 (the NULL premise is excluded by the
  schema) correct a stated fact or premise; P3-S113 corrects an interpretation; the other seven are minor or line
  corrections that leave the conclusions standing.
- NOT SUPPORTED: 0.
- OUT OF SCOPE: 0.
- MISSED items: 5 (P3-M01 to P3-M05).
- Labels: no FACT / INTERPRETATION mislabel found; no KNOWN DEFECT proposed by the draft, and none is supported
  (condition (c) fails for every STM trade path and every BEM and SBM path; for P3-S033, (a) and (b) hold, (c) fails
  and (d) is not established).
- Writer's open points: 9 of 9 CONFIRMED (section D).
- Inherited items and M1 records: 23 items, FH-05, FH-38, 12 M1 records and the M2 pointer checked; no discrepancy in
  IDs, owners, classifications, statuses or treatments; one inexact answer phrase (L1-004).
- Check finished: 11-Dec-2026 17:55 IST.
