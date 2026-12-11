# A11 P1 CHECK — HANDOFF RECEIPT AND FIRST PROTECTION (checker's verdicts)

- Draft checked: /home/user/a11_fieldwork/P1/A11_P1_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_DRAFT.md (P1-S001 to P1-S164)
- Draft SHA-256 at the checker's start: b44a1652eaf81de63e09fd03ee72b3ed5a81c3917f1b9b7b825bb645587ca06b (MATCH with
  briefs/BRIEF_P1_CHECK.md)
- Ledger used: inputs/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt, SHA-256
  d24dceb69e153c580170ecd48fe1c2de38d8b7018cf91f97288daecb8e9b0cba
- Checker start: 11-Dec-2026 13:39 IST
- Baselines: legacy clone at 970aabf3c78d777d9d34549e021f7c8e756c7bdb; algocore_system main at
  1c164c94082b37d2eb473807416bcba953c5b878
- Briefs governing: BRIEF_COMMON.md, BRIEF_CHECK_COMMON.md, BRIEF_P1.md (writer), BRIEF_P1_CHECK.md
- The draft was not edited. No ISSUE / MATCH classification is made here.

## A. Verdict table (statement | verdict | note)

Conventions used in this check. Line numbers are at the baseline (legacy clone 970aabf; every cited working-tree file
was hash-equal to its baseline blob). OP, OM, FEE, CO, LIM as in the draft; "monitor" = broker/order_monitor.py;
"adapter" = broker/zerodha_adapter.py; "pm" = orders/price_math.py. Label rule applied (A01_AUDIT_2026-11-05.md section 1.6, in algocore_system
doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A01_SYSTEM_ORCHESTRATION_STARTUP_RUNTIME_AND_SHUTDOWN/:
classifications L44, KNOWN DEFECT rule L45-50): what the code text shows (a call, a signature, a `raise` statement, which `except` clauses exist on a path)
is accepted as FACT; a consequence that rests only on the interpreter's semantics (for example a call that cannot bind
its arguments raising TypeError, or `float(None)` raising) is INTERPRETATION, and is corrected where the draft labels it
FACT. A minor range imprecision that changes no fact (for example main.py "L3061-3086", where the arguments end at
L3086 and the closing parenthesis is L3087) is not counted as a correction.

| Statement | Verdict | Note |
|---|---|---|
| P1-S001 | CONFIRMED | OP L693, L697, L700 (comment L691-692); core/events.py subscribe L268-298 (`else` L297-298), publish L300-345 (loop L325-336, raise L338-345). |
| P1-S002 | CORRECTED | FACT, two corrections. (1) `_poll_loop` is monitor L594-600 and its `_poll_cycle()` call is at L600; the status dispatch (L776-783) is in `_process_order`, which `_poll_cycle` (L602-631) calls at L620 inside a `try` whose `except` logs "order_monitor.process_order_failed" (L623-631). (2) Not all three events are published on the polling thread: OrderStatusChanged is also published from `cancel_all_entry_orders` (monitor L530-566; `_safe_transition(..., "CANCELLED")` at L564, ENTRY filter L551), which main.py `_shutdown` calls at main.py L1768, on the main thread after `_shutdown_event.wait()` (main.py L4249) and before `order_monitor.stop()` (main.py L1774), so while the poll thread is still running. The other cited lines (L508-513, L992-994, L999-1012, L1033-1051, L1064, L1334-1349, adapter L2394) are right. |
| P1-S003 | CONFIRMED | monitor L765, L989-990, L1038-1050 (callers L780, L930, L968, L783; comment L1049), L1319-1326; core/events.py L82-107, L111-133, L196-223. |
| P1-S004 | CONFIRMED | OP L1767-1786, L2089-2240, pop L2098-2100 untested, L2105-2114, L2117-2122, L2138-2144, L2156-2171. |
| P1-S005 | CONFIRMED | OP L1788-1912; pop L1809-1811; L1813-1815; L1817-1829; L1848-1853; L1866-1872; L1880-1896; L1898-1912. |
| P1-S006 | CONFIRMED | OP L1938-1940, L1942-1946, L1948-1959, L1963-2015, L2025-2036, L2039-2044, L2056-2062, L2070-2086, L2087. |
| P1-S007 | CONFIRMED | monitor L1033-1051 then L1064; OP L1810-1811, L1945-1946; the five direct transitions L564 (filter L551), L840 (filter L828-829), L1113, L1123, L1198; OP comment L2017-2022; labels right. Note: the L564 transition runs on the main thread (see P1-S002, P1-M01). |
| P1-S008 | CONFIRMED | All six rows (sites, tests, arguments, conversions, reason strings) and the `fill_entry` sources (L1776/L1784, L1811, L1944) verified. |
| P1-S009 | CONFIRMED | OP L1939; reason built at OP L1887/L1895 and L2077/L2085. |
| P1-S010 | CORRECTED | FACT, one line: route (b)'s price is published at monitor L1045 (`avg_fill_price=entry.avg_fill_price`); L1044 is `filled_qty`. The rest (monitor L990, OP L1615, L1833, L1886, L1894, monitor L1324-1326, OP L2024, L2076, L2084, no `> 0` test) is right. |
| P1-S011 | CONFIRMED | monitor L989, L1033; OP L2023; logs OP L1835-1845, L2025-2036. |
| P1-S012 | CONFIRMED | OP L1589-1607, L1609-1620, L961, L572, L617; main.py L3061-3087 passes no `default_order_protocol`; FEE L67 is the engine's own; no other assignment found (git grep with the D-07 exclusions). INTERPRETATION correctly labelled. |
| P1-S013 | CONFIRMED | No `else` after the three `elif`s; `_FillEntry` validates only `leg` (OP L520-524); intent at OP L1603. |
| P1-S014 | CONFIRMED | OP L1831, L2073, L2102, L1591; `get_trade` only at OP L2181, L2210. |
| P1-S015 | CORRECTED | FACT: UNKNOWN_IN_FLIGHT cannot be the trade's status at the protective call. place() writes it only on its timeout path (OP L1449) and then re-raises (OP L1465) before the ENTRY fill-map row is built (OP L1588-1607), so a fill for that trade finds no row and the handlers return (P1-S017 (i)). At the call the earlier status is PENDING (OP L1064-1070) or, if that update failed, PENDING_FILL (OM L236). The UPDATE (OM L410-421; the transaction opens at L409), the swallowed exception and the INTERPRETATION are right. |
| P1-S016 | CONFIRMED | OP L1848-1863, L2039-2053, L2117-2135; comments L1863, L2129-2135; no kill-switch read in the handlers. |
| P1-S017 | CONFIRMED | (i) to (v) verified, including docstrings L1806-1807, L1935-1936. |
| P1-S018 | CONFIRMED | OP L1775-1776, L2099-2100; monitor L992-994. The only Live OrderFilled publisher is monitor L1000 (the shutdown path of P1-M01 publishes OrderStatusChanged only), so the INTERPRETATION holds; UNKNOWN correctly kept. |
| P1-S019 | CONFIRMED | No status read, orders/broker read, price, qty, kill-switch, sl/tgt or position check in OP L1788-1896, L1914-2086, L2089-2171. |
| P1-S020 | CONFIRMED | OP L2833, L3135 (`-> None`); six bare expression statements. |
| P1-S021 | CORRECTED | FACT, scope of "whatever the protective outcome": the alert block (OP L1898-1912) follows the protective call with no `finally`; when the protective method raises (the exceptions listed in P1-S148), the handler is left before L1898 and no PARTIAL FILL alert is sent. "Whatever the outcome" holds only when the protective method returns (on every returned route, including SL-only, emergency exit and hard kill). The body also begins "{symbol}: {qty_filled}/{fill_entry.qty} qty filled @ {avg_price:.2f}" (OP L1902-1903). |
| P1-S022 | CONFIRMED | No `try` around the six calls; core/events.py L325-345; registrations OP L2173-2240. |
| P1-S023 | CORRECTED | FACT, one exception to the thread claim: a route (c) event published by the shutdown cancel (monitor L564, from `cancel_all_entry_orders` called at main.py L1768) runs the handler and any protective call on the main thread, while the poll thread is still running until `order_monitor.stop()` (main.py L1774). Otherwise right (core/events.py L325-327); UNKNOWN duration correctly kept. See P1-M01. |
| P1-S024 | CONFIRMED | OP L1742-1763, L1588-1621, L844-869, L866-867; INTERPRETATION correctly labelled (entry protocols return no SL/TGT id, P1-S139). Not wrong but incomplete: the body's last line is "Smart TGT monitoring: ACTIVE (FIXED mode)" or "... disabled" (OP L860-863, L868), from `smart_on` = manager wired and config wired and `smart_tgt.enabled` (OP L1746-1750); see P1-M03. |
| P1-S025 | CONFIRMED | OP L2156-2171, L2173-2199, L2201-2240; routes (b), (c) make none. |
| P1-S026 | CONFIRMED | OP L2174-2179, `__slots__` L498-503 without strategy_obj, L479-536; uses only at OP L2177, L2178, L2183; main.py passes no `breakeven_manager`; OP L577, L622. |
| P1-S027 | CONFIRMED | OP L2180-2199; keywords match orders/breakeven_manager.py L116-126. |
| P1-S028 | CONFIRMED | OP L2204-2208; main.py L3071, L3072, L2973-2988; ValueError OP L597-603. |
| P1-S029 | CORRECTED | Label only. "(L2213; a NULL column would raise TypeError)" is interpreter semantics (`float(None)`), INTERPRETATION, not FACT. All lines verified: OP L2209-2240, L2211-2212, L2213, L2214-2221, L2222-2232, L2230-2231; smart_tgt_manager.py L237-248, L251, L260-262. |
| P1-S030 | CONFIRMED | OP L121-124 (OP-NS2), L2194-2199, L2233-2240, comment L2202-2203. |
| P1-S031 | CONFIRMED | OP L2825-2833; reads at L2873-2880, L2899-2906, L3050-3057, L3122; no DB or broker read before L2908. |
| P1-S032 | CONFIRMED | OP L2863-2868; no other check before L2908. |
| P1-S033 | CONFIRMED | OP L2872-2879, L4153-4178, L571, L2880-2894, L2903, L3123, L2902, L3122, L1005. |
| P1-S034 | CONFIRMED | pm L100-116 has no `raise`; OP L4153-4178 none; OP L514-518, L964; INTERPRETATION labelled. |
| P1-S035 | CONFIRMED | OP L2896-2908; literal "LIMIT_TRIPLE". |
| P1-S036 | CONFIRMED | OP L2909-2945; core/exceptions.py L158, L166, L180; adapter L2090-2115; pm L199-216. |
| P1-S037 | CONFIRMED | LIM L381-426, L392, L465-475; adapter L2106-2109 (the validation, adapter L560-562, runs before any broker call; the Live token acquire L622 is outside the adapter's `try` at L638); LIM L319-323; pm L335-339; SHORT target from 0.0 is negative (pm L113-116). Labels right. |
| P1-S038 | CONFIRMED | OP L2947-2953; FEE L165-177. |
| P1-S039 | CONFIRMED | OP L2961-2975. |
| P1-S040 | CONFIRMED | OP L2979-2992; main.py L3070. |
| P1-S041 | CONFIRMED | OP L2994-3025; OM L339-392 ('PENDING' L377; NULL for not > 0, L387-388). |
| P1-S042 | CONFIRMED | OP L3026-3043; INTERPRETATION labelled. |
| P1-S043 | CONFIRMED | OP L3045-3089; defaults OP L514-518. |
| P1-S044 | CONFIRMED | OP L3090-3102; no pop; place()'s cleanup pop at OP L1695. |
| P1-S045 | CONFIRMED | OP L3104-3126; no `_notifier`/`send` in OP L2825-3328. |
| P1-S046 | CONFIRMED | Order of writes verified. |
| P1-S047 | CONFIRMED | OP L3049-3058, L3070-3079. |
| P1-S048 | CONFIRMED | OP L3128-3136, L3157-3162. |
| P1-S049 | CONFIRMED | OP L3166-3188, L3197, L3325; CO L123-133. |
| P1-S050 | CONFIRMED | OP L3190-3201; FEE L133 default; FEE L199-204. |
| P1-S051 | CONFIRMED | OP L3202-3220. |
| P1-S052 | CONFIRMED | No `is_gtt`/`tgt_placed` test in OP L3190-3326; FEE L151, L165-177; INTERPRETATION labelled. |
| P1-S053 | CONFIRMED | OP L3223-3233. |
| P1-S054 | CONFIRMED | OP L3235-3253. |
| P1-S055 | CORRECTED | Label. The facts are right: one-argument call at OP L3267 inside the `except` of OP L3254-3269; `_cancel_broker_orders(self, broker_order_ids, reason)` with no default and no decorator (OP L4576-4580); hard kill at L3268; route reachable only with `order_protocol` "CO_PLUS_TGT". KNOWN DEFECT test (A01 AUDIT section 1.6): (a) holds (a persist-failure handler that cancels and hard-kills, OP L3254-3269); (b) holds (a call that cannot bind its required `reason` fails for certain whenever executed); (c) FAILS: the case cannot arise under the documented set-up, because CO_PLUS_TGT reaches a fill only through `default_order_protocol="CO_PLUS_TGT"`, which main.py (L3061-3087) does not pass and no documented option, flag or configuration key sets (P1-S012; the strategy files' `order_protocol` is read by no placement code), and the only callers of `_place_co_tgt_exit` are OP L1890, L2080, L2165; (d) holds (the log's "cancelling leg", OP L3259, the docstring's "Never raises", OP L4587, and no source supports the outcome). Supported label: FACT (the call, the signature, the reachability) and INTERPRETATION (the TypeError at binding, so no cancel, the hard kill at L3268 skipped and the exception leaving through the handler to `EventBus.publish`, is Python semantics); latent on the committed wiring (compare A01's C7c, downgraded when (c) failed). |
| P1-S056 | CONFIRMED | OP L3271-3306 (`_fill_map` L3277-3286, track L3287-3296, except L3297-3306). |
| P1-S057 | CONFIRMED | OP L3308-3326. |
| P1-S058 | CONFIRMED | OP L3780-3815 (reason/triggered_by L3803-3809; no kill switch L3795-3801; wrapped call L3802-3815); CO calls L3219, L3229, L3268, L3305; main.py L3069. |
| P1-S059 | CONFIRMED | FEE L121-134, L34, L142-144; callers OP L2897, L3191, L3575. |
| P1-S060 | CONFIRMED | FEE L146-177 (comment L146-150, code L151-177), L151-164, L165-177; main.py L3027-3046, L3031; FEE has no `try`. |
| P1-S061 | CONFIRMED | FEE L179-187, L189-196, L199-204, L205-211; OP L2898, L3192. |
| P1-S062 | CONFIRMED | FEE L121-211; main.py L3014-3022; FEE L56-70; comment L146-150. |
| P1-S063 | CONFIRMED | CO L169-179, L193; FEE L34. |
| P1-S064 | CONFIRMED | CO L196-197, L61-62; core/ids.py L39, L55-57, L104-124. |
| P1-S065 | CONFIRMED | CO L193-208; adapter L494-505 (variety default L504), L494-545, L2090-2115. |
| P1-S066 | CONFIRMED | CO L209-235; OP L3202. |
| P1-S067 | CONFIRMED | CO L237-255, L187; LIM L88-109 (defaults L96, L102-103, L108). |
| P1-S068 | CONFIRMED | CO L169-255; CO L123-133. |
| P1-S069 | CONFIRMED | LIM L270-283; OP L2897-2908 via FEE L206-211. |
| P1-S070 | CONFIRMED | LIM L301-302, L135-137. |
| P1-S071 | CONFIRMED | LIM L319-323. |
| P1-S072 | CONFIRMED | LIM L324-345, L350-351. |
| P1-S073 | CONFIRMED | LIM L346-367 (L352, L353-355, L356-367). |
| P1-S074 | CORRECTED | FACT, one line and one precision. The side check is the test `if entry_fill and entry_fill > 0:` at pm L358 (comments L356-357; L355 is blank). The band edges are tick-snapped (pm L343-345, L349-351) but a price already inside the band is returned unchanged, not snapped (pm L341-353; `was_clamped` only when the move exceeds half a tick, L354). The other facts (L335-339, L256, L27, L331-332; LIM passes no tick or margin) are right. |
| P1-S075 | CONFIRMED | LIM L374-391, L157; pm L162-166, L27, L159, L199-216 (raises L201-206, L214-217); main.py L3018-3022. |
| P1-S076 | CONFIRMED | LIM L381-426 (except L392-408, empty id L410-414, INFO L416-426). |
| P1-S077 | CONFIRMED | LIM L433-446, L452-463, L475-490, L492-502. |
| P1-S078 | CONFIRMED | LIM L465-525. |
| P1-S079 | CONFIRMED | LIM L270-525, L382-391, L466-474, L410, L492. |
| P1-S080 | CONFIRMED | LIM L295-298, L32-35, L475-502, L80-86; OP L2850-2861. Intent sources correctly marked. |
| P1-S081 | CORRECTED | FACT/INTERPRETATION, lines and one condition. The skipped side check is pm L358 (comments L356-357), not L355-357. The LONG target is clamped down only when it exceeds the snapped upper edge (pm L342-347), and a target below the snapped lower edge is raised (pm L348-353); so "clamped down to the upper band limit when band data exists" holds only when the target `|sl| x rr` exceeds `upper x (1 - 0.02)` (typical with the committed `tgt_risk_reward` 1.5 and a stop inside the band, but conditional). The rest (LIM L325, L333, L344, L347, L458; LIM L375-379; OP L2872-2879, L2907; pm L113-116; the SHORT outcomes) is right. |
| P1-S082 | CONFIRMED | LIM L73-109, L514-525, L433-446; CO L246-255; FEE L165-177; OP L2951, L2961, L2996-3089, L3124-3125, L3239-3296; LIM L78. |
| P1-S083 | CONFIRMED | LIM L252-268; adapter L209-222, L1796-1797; INTERPRETATION labelled. |
| P1-S084 | CONFIRMED | Only caller OP L2962 (git grep); OP L2554-2557, L2947-2975. |
| P1-S085 | CONFIRMED | OP L2567-2577, L2966-2968; core/logger.py L33, L431-452; scripts/alert_watcher.py L479, L5-9; alerts/critical.py L10; no other non-test reader of the tags. |
| P1-S086 | CONFIRMED | OP L2578-2583, L2561-2562; main.py L3070. |
| P1-S087 | CONFIRMED | OP L2584-2600; OM L360-391; core/schema.sql L316; OM L382. |
| P1-S088 | CONFIRMED | OP L2601-2612. |
| P1-S089 | CONFIRMED | OP L2614-2629; core/state_store.py L1639-1656, L1687-1699; core/schema.sql L198; orders/order_reconciler.py L4461. |
| P1-S090 | CONFIRMED | OP L2631-2658. |
| P1-S091 | CONFIRMED | OP L2961-2975; INTERPRETATION labelled. |
| P1-S092 | CONFIRMED | OP L4213-4224, L3120-3126, L3322-3326, L3763, L4225-4234. |
| P1-S093 | CONFIRMED | OP L4248-4255; OM L763-769. |
| P1-S094 | CONFIRMED | OP L4257-4262, L435-437; OM L377; core/schema.sql L343-346. |
| P1-S095 | CONFIRMED | OP L4270-4298 (L4286 `float(o.get("trigger_price") or o.get("price") or 0.0)`). |
| P1-S096 | CONFIRMED | OP L4300-4324; `tgt_ok` unread. |
| P1-S097 | CORRECTED | FACT and INTERPRETATION, two precisions. (1) `_exit_price_mismatch` is called by `_explained_by_clamp` (OP L4211) as well as by `_verify_exits_placed` (OP L4287-4288, L4313-4314); the draft lists L4211 but says "both are called only from `_verify_exits_placed`". (2) INTERPRETATION: a stored NULL is read as 0.0 only for the TGT price (OP L4312) or for an SL row whose trigger and price are both NULL; an SL row with a NULL trigger is read as its stop-limit `price` (OP L4286), which normally differs from the intended trigger by the offset and is then reported as a mismatch, not clamp-explained. The functions (OP L4182-4211) and the literals (OP L4192) are right. |
| P1-S098 | CONFIRMED | OP L4326-4385; main.py L3078. |
| P1-S099 | CONFIRMED | OM L272-287; callers OP L2547, L2970, L4348 only; core/schema.sql L238-239. |
| P1-S100 | CORRECTED | INTERPRETATION, narrowed. For the rows just inserted, a stored NULL price cannot arise (the adapter accepted the order only after rejecting price or trigger <= 0, adapter L2106-2115, and the rows store the same `legs` values that were sent, OP L2996-3018) and a clamped price cannot differ from the clamp price passed (the check receives `legs.sl_trigger_price` / `legs.tgt_price`, OP L3124-3125, the very values stored, OP L3005-3006, L3016). Those two detections therefore come only from another non-terminal row of the same leg read first in `placed_at` order (OP L4285, L4311). The rest (no lock against other writers; pre-snap prices; adapter L141-153, L560-569, L1409-1463; OP L4231-4232) is right. |
| P1-S101 | CONFIRMED | HISTORICAL correct: docs/SYSTEM_MAP.md L1407; docs/incident/2026-09-03_naked_position_ANANTRAJ.md L177-200; UNKNOWN kept. |
| P1-S102 | CORRECTED | FACT, one omission: besides the scheduling query, the report and the pre-flight check, the retry flag is read by `get_trade_for_tgt_retry` (core/state_store.py L1701-1729; `t.needs_tgt_retry` selected at L1718; P2's retry path). The other facts (LIM L410, L492; OP L2558-2559, L2546-2552, L3817-3829; reports/daily_trade_review.py L489-491, L550; scripts/preflight/checks/state.py L140-152; core/schema.sql L358-361) are right. |
| P1-S103 | CONFIRMED | OP L4576-4589. |
| P1-S104 | CONFIRMED | OP L4590-4605, L4568-4574, L662; FEE L64-65; CO L83; LIM L159; main.py L3014-3022, L3081. |
| P1-S105 | CONFIRMED | OP L4607-4635, L2593, L3003, L3014, L3244; adapter L1021-1025, L504. |
| P1-S106 | CONFIRMED | adapter L1021-1029, L1058, L1060-1074; broker/rate_limiter.py L236-244; INTERPRETATION labelled. |
| P1-S107 | CONFIRMED | OP L4576-4635. |
| P1-S108 | CORRECTED | Label of the third row only: "TypeError before any cancel; hard kill at OP L3268 not reached" is INTERPRETATION (Python binding semantics), see P1-S055; sites, ids, reasons and the first two rows are FACT and right (OP L2608-2611, L3020-3022, L3038-3042, L3250, L3267-3268). |
| P1-S109 | CONFIRMED | No cancel on OP L2909-2945, L2578-2583, L2979-2992, L3223-3233, L2653-2658, L3090-3102, L3297-3306; OP L3879 is P2's. |
| P1-S110 | CONFIRMED | Callers of `_cancel_broker_orders`: OP L2608, L2753, L2776, L3038, L3267, L3698, L3856, L4442; `_cancel_oco_siblings` OP L4531 (variety). |
| P1-S111 | CONFIRMED | OP L645-647 (dict L646, `threading.Lock` L647); pops L2098-2100, L1810-1811, L1943-1944; rows L3049-3058, L3070-3079, L2632-2642, L3277-3286; defaults L514-518. The other per-trade dicts in OP L604-689 (`_pending_exit_retry` L650, `_timeout_recovery_queue`) hold retry and recovery state, not exit rows. |
| P1-S112 | CONFIRMED | OP L3059-3068, L3080-3089, L2643-2652, L3287-3296; monitor L990; OP L1785-1786, L1817-1829, L1948-1959. |
| P1-S113 | CONFIRMED | trades table core/schema.sql L117-255 has no column naming a protective order (`closure_source`, `exit_mechanism` L249-250 are not order ids). |
| P1-S114 | CONFIRMED | OP L1005, L1014, L3016, L3246, L2878, L3172; only OP reader of `tgt_risk_reward_applied` L2721 (L4160 is a docstring); core/schema.sql L227-232. |
| P1-S115 | CORRECTED | FACT, one word: `_pending_exit_retry` is written by `_add_to_exit_retry` (OP L3387) and also re-written by `_retry_limit_triple_exits` after a repeated LTP error (OP L3594-3595) and deleted in `_on_ltp_tick_for_retry` (OP L3485), all P2's; not "only by `_add_to_exit_retry`". The point made (no exit-retry entry on a successful first placement) holds. |
| P1-S116 | CORRECTED | FACT and INTERPRETATION, one route: on the CO persist-failure route (OP L3254-3269) no cancel is attempted, because the one-argument call at OP L3267 cannot bind (INTERPRETATION, P1-S055); "a cancel attempted" holds for OP L2601-2612 and L3026-3043 only. The rest is right (`try` at OP L3048; ranges verified). |
| P1-S117 | CONFIRMED | OP L773-839: leg filter L818-820, docstring L790-794, rows L824-832 (keyed by broker order id, L815, L824); handlers return at L1778-1780, L1813-1815, L1945-1946. |
| P1-S118 | CONFIRMED | OP L432-437, L4261, L2699; orders/order_reconciler.py L108-110; core/schema.sql L336-338, L343-346. |
| P1-S119 | CONFIRMED | OP L408-409, L415-419, L425-428, L2639-2640, L3055-3056, L3076-3077, L3283-3284, L2299, L2328-2338; core/constants.py L5-10. |
| P1-S120 | CORRECTED | FACT: OP also reads the config object's `enabled`, through `getattr(self._smart_tgt_config, "enabled", False)` at OP L1749 in place()'s ORDER PLACED alert (`smart_on`, OP L1746-1750, giving "Smart TGT monitoring: ACTIVE (FIXED mode)" or "... disabled", OP L860-863, L868; recorded by A10 AS-11 part (iii)). `trigger_pct` and `step_pct` (OP L2230-2231) are the only reads in P1's code, not the only `_smart_tgt_config` reads in OP. The rest (OP L620, L621; main.py L2973-2988, L3071-3072) is right. |
| P1-S121 | CONFIRMED | OP L577, L622; main.py L3061-3087 passes none. |
| P1-S122 | CONFIRMED | OP L593, L624, L3905; pm L124; main.py L3084. Note: main.py also passes the same key to the kill switch (main.py L2250; A13's); P1's methods do not read it. |
| P1-S123 | CORRECTED | FACT, the `system.smart_tgt.enabled` row: "no reader in OP or main.py" is wrong. OP L1749 reads it (getattr, default False) for the ORDER PLACED alert's smart-target line (OP L1746-1750); ops_dashboard/backend/services/capacity.py L127 and L304 read it for a display row. No reader applies it to the registration gate (OP L2204-2208), and main.py passes the literal `enabled=True` (main.py L2979). The other rows are right (main.py L3021, L3030, L3031, L3084; core/config_loader.py L346, L351, L357-363, L374-380, L1687-1701, L2037; config/system_config.yaml L155, L204, L206, L642-644; LIM L157; pm L124, L159, L205-206). |
| P1-S124 | CORRECTED | FACT: "no code reads the key" is wrong (OP L1749 for the alert text; ops_dashboard capacity.py L127, L304 for display; see P1-S123). What holds: OrderPlacer's registration gate does not test it (OP L2204-2208). The two intent texts (core/config_loader.py L1687; config/system_config.yaml L642) are quoted correctly. |
| P1-S125 | CONFIRMED | OP L571, L616, L572, L617, L4153-4178, L4192, L2593, L3003, L3014, L3244; pm L27, L256; core/ids.py L104-124; UNKNOWN kept. |
| P1-S126 | CORRECTED | FACT, the thread clause: a route (c) event published by the shutdown cancel (monitor L564 via main.py L1768) runs P1's code on the main thread, concurrently with the poll thread (stopped later, main.py L1774); see P1-S023, P1-M01. The rest is right: no thread, timer, scheduler or callback in OP L2554-2658, L2825-3326, L4182-4385, L4576-4635, FEE L121-211, CO L169-255, LIM L252-525 (L2616 is a comment); OP L2912-2918, L3361-3429. |
| P1-S127 | CONFIRMED | Every `_fill_map` write in OP is under `_fill_map_lock` (L813, L1589, L1629, L1654, L1693, L1810, L1943, L2099, L2295, L2633, L2785, L3049, L3070, L3277, L3707, L3728, L3976); OM L282, L361; core/state_store.py L1644; adapter L622, L1058. |
| P1-S128 | CONFIRMED | INTERPRETATION correctly labelled; LIM L256, L382-391, L466-474; CO L200-208; UNKNOWN kept. |
| P1-S129 | CONFIRMED | core/schema.sql L193-197 (text at L197), L198; OP L646. |
| P1-S130 | CONFIRMED | No pre-placement existence check; tag P1-S064; LIM L382, L466; OP L3025, L3253, L2600; INTERPRETATION and UNKNOWN correctly labelled. |
| P1-S131 | CORRECTED | Label of two cells only. The FACT table carries two consequences that rest on interpreter semantics: "TypeError on the CO route (P1-S055)" (insert row) and "only from operand types ... leaves ... (EventDispatchError)" (recalculation row); both are INTERPRETATION (the draft itself so labels them at P1-S034, P1-S022). Every source line and handler is right, including core/exceptions.py L158, L166, L180, L203, L215, L228, L243, L261, L301 (all BrokerError subclasses, InvalidTransitionError at L301 included), L284 (RateLimitAbortedError, a TradingSystemError); rate_limiter L236-244; adapter L622 outside the `try` at L638; OP L3341-3342, L3344-3359. |
| P1-S132 | CORRECTED | FACT: "snapped only when the clamp runs" is wrong. The clamp snaps the band edges (pm L343-345, L349-351); a stop already inside the band is returned unchanged, unsnapped (pm L341-353); only a stop moved to an edge carries the edge's 0.05 snap. The rest is right: pm L113-116, L208-213; adapter L560-569, L1383-1463; OP comment L928-931 ("the sole snap point"). |
| P1-S133 | CONFIRMED | adapter L2097-2100; core/events.py L111-133, L196-223; INTERPRETATION labelled. |
| P1-S134 | CONFIRMED | adapter L2106-2115; pm L335-339; LIM L323. |
| P1-S135 | CONFIRMED | pm L188-190; LIM L375-379; adapter L2106-2109; R-15 cited, not re-audited; labels right. |
| P1-S136 | CORRECTED | FACT, the count: on P1's first-placement path the rule also appears in FEE's DELIVERY branch (FEE L152; P5's), and elsewhere in OP at L1574, L2705, L3665, L3875 and L4656 (A10's and P2's). "Six places" holds only for P1's OP methods (L2585, L2995, L3236, L3273) plus LIM L135-137 and CO L61-62. pm L79-82 and the INTERPRETATION are right. |
| P1-S137 | CONFIRMED | Thirteen calls (OP L2579, L2611, L2944, L2988, L3042, L3101, L3219, L3229, L3268, L3305; P2's L3626, L3647, L3702); only L2944 follows `_emergency_market_exit` (L2940-2943); docstring OP L3788-3793. |
| P1-S138 | CORRECTED | FACT, one range: the clamp's side check is pm L358-373 (comments L356-357), outside the cited "pm L331-357"; the cited facts span pm L331-373. The call sites (OP L2872-2879, L3166-3173, L2877, L3171; LIM L324-327, L346-349) and the P2 calls (LIM L560; OP L2715, L3565; `_resolve_fill_rr` at L2720, L3570) are right and match ledger FH-36. (OP L4389, `_compute_tgt`, is place()'s own target, not an FH-36 carve-out call.) |
| P1-S139 | CONFIRMED | OP L1345; FEE L114; LIM L239-248; CO L156-165, L134-142. |
| P1-S140 | CONFIRMED | OP L1623-1650 (condition L1624-1628), L1652-1675 (condition L1653); `_persist_entry_orders` OP L4637-4706, SL spec `if` L4680, TGT spec `if` L4692, comment L4677-4679; matches ledger Rev2 FH-38. |
| P1-S141 | CONFIRMED | CO L123-133, L134-135, L137-142. |
| P1-S142 | CONFIRMED | OP L1589-1607, L1609-1620, L1676-1731, L1742-1763. Note: place() facts outside FH-38's range (ledger L3: OP L1563-1731), such as OP L961, L964, L1005, L1014, L1064-1070, L1449 and the alert L1742-1763, are cited as A10's where used (P1-S012, P1-S015, P1-S024, P1-S033, P1-S034, P1-S114). |
| P1-S143 | CONFIRMED | OP L2204-2208, L2209-2240; main.py L3071-3072; smart_tgt_manager.py L237. Note: "`smart_tgt.enabled` plays no part" holds for the registration; the key is read for the ORDER PLACED alert's smart-target line (P1-S123 and P1-S124 corrected; P1-M03). |
| P1-S144 | CORRECTED | Label. The KNOWN DEFECT (provisional) label it repeats is not supported (condition (c) fails; P1-S055), and "raises TypeError ... the TGT placed at the broker is not cancelled, the hard kill at OP L3268 is skipped, and the exception leaves ..." is INTERPRETATION (Python binding semantics), not FACT. The cancel facts (P1-S104 to P1-S107; OP L4531 with a variety, P4's) are right. |
| P1-S145 | CORRECTED | FACT and INTERPRETATION, two points. (1) The INTERPRETATION "after the fill, an alert only when the after-check finds a mismatch or a P2/A13 path alerts" omits route (b)'s PARTIAL FILL alert, which follows every route (b) protective call that returns (OP L1898-1912; P1-S021 as corrected). (2) The answer omits the ORDER PLACED body's smart-target line: "Smart TGT monitoring: ACTIVE (FIXED mode)" whenever a manager, a config and `smart_tgt.enabled` are set (OP L1746-1750, L860-863, L868), as they are at the committed wiring (main.py L3071-3072; config/system_config.yaml L642), while the registration it announces is never reached for a LIMIT_TRIPLE trade (P1-S028); A10 AS-11 part (iii) records the text (A10_AUDIT_2026-12-09.md L1325-1326); the A11-side fact is the unreached registration (P1-M03). The rest (P1-S024, P1-S098, P1-S100, P1-S139, P1-S140) is right. |
| P1-S146 | CONFIRMED | Labels right. "Clamped down into the band" is conditional as corrected at P1-S081; in that case the TGT mismatch is clamp-explained (`tgt_clamp_price` = `legs.tgt_price`, OP L3125, L4313-4321), `verified = 1`, no alert (OP L4326-4356). |
| P1-S147 | CONFIRMED | OP L2853, L3150 name `kill_switch.hard_kill` in docstrings; the other mentions in OP L2554-3330 are comments or docstrings naming hard_kill (L2861, L2921, L2939, L3155) and the helper calls; no kill-switch read; adapter L494-692 has no kill-switch test; INTERPRETATION labelled. |
| P1-S148 | CORRECTED | Label of one clause: "certainly when executed, the TypeError at OP L3267" is INTERPRETATION (Python semantics; P1-S055), not FACT. The other exception sources are right (OP L2872-2894 before the `try` at L2896; L2994; L2962 outside any `try` -> L2584; L3166-3188; L3235; the wrapped after-check parts L4248-4255, L4346-4353, L4370-4385). |
| P1-S149 | CONFIRMED | monitor L999-1012, L1014-1020, L1037-1051, L1064, L623-631; INTERPRETATION right. Incomplete for route (c), whose publish sits inside `_safe_transition`'s `try` (monitor L1311-1342; except L1343-1349): see P1-M02. |
| P1-S150 | CONFIRMED | Sequence verified; the quote read is on the LIMIT_TRIPLE route only (CO makes none). |
| P1-S151 | CONFIRMED | LIM L324-367, L433-463; OP L2996-3018, L3049-3089, L3120-3126; FH-36 P2 calls LIM L560, OP L2715, L3565. |
| P1-S152 | CONFIRMED | LIM L375-379 (no tick passed; untested result); config cap core/config_loader.py L357-363; adapter L2106-2109. |
| P1-S153 | CONFIRMED | OP L2872, L3166; no `calc_sl_price` or `calc_gtt_limit_price` in OP, LIM, CO, FEE or OM (grep, no match). |
| P1-S154 | CORRECTED | FACT: "`smart_tgt.enabled` is read by no code" is wrong (OP L1749 for the alert line; ops_dashboard/backend/services/capacity.py L127, L304 for display); it is not read by the registration gate (OP L2204-2208). The rest is right (OP L2230-2231; core/config_loader.py L1688-1689, L1693-1701; config/system_config.yaml L643-644). |
| P1-S155 | CONFIRMED | OP L577, L622, L2174-2179, L498-503; main.py L3061-3087. |
| P1-S156 | CONFIRMED | Index consistent with the statements. |
| P1-S157 | CONFIRMED | core/events.py L298 (registration order), L318-319 (async submit) before L325-336 (sync loop); OM L143-144; main.py L3046-3050 before L3061; orders/slippage_recorder.py L113; main.py L3095. |
| P1-S158 | CONFIRMED | Each item correctly UNKNOWN / NOT ESTABLISHED. (Whether a route (c) placement ever ran at shutdown, P1-M01, would join the list.) |
| P1-S159 | CORRECTED | (h): the KNOWN DEFECT (provisional) label is not supported (P1-S055; condition (c) fails). (j): `smart_tgt.enabled` is read (OP L1749, alert text; ops_dashboard display), only not by the registration gate. The other points stand as descriptive OPEN QUESTION items, subject to the corrections at P1-S021, P1-S081, P1-S097 and P1-S100. |
| P1-S160 | CORRECTED | FACT, one missing pointer: A05 (instruments). The SmartTgt registration call reads `self._instrument_cache.get_by_symbol(symbol).instrument_token` (OP L2215-2221; cache wired by `set_instrument_cache`, OP L702-704, main.py L3088; P1-S029), and the token-0 case is A05's (ledger L1-094 owner text "A05 (token 0, IN-02 unchanged)"). The other rows are right (PlacedOrder: decorator adapter L140, class L141-153). |
| P1-S161 | CONFIRMED | Pointers consistent with the plan's part allocation. |
| P1-S162 | CONFIRMED | Ledger Rev2 L1-090 question (L714) as stated; OM L282-287 (`updated_at` L286); core/state_store.py L1644-1654 (L1651, L1654); calls OP L2547, L2970, L4348, L2620. |
| P1-S163 | CONFIRMED | OPEN QUESTION (scope) properly framed; nothing requires expanding P1. |
| P1-S164 | CORRECTED | Item (4) is superseded: ledger Rev2 (its revision note (1), the pipe-safe re-read) gives L1-093 Classification "ISSUE (minor), with a MATCH part. FACT; HISTORICAL; INTERPRETATION. MATCH part: the alert's timing and title (sent at successful dispatch, "ORDER PLA…", Status "OPEN QUESTION" and Treatment "A10 batch 6, item 4, T3: treatment OPEN (Open Issues Register A10-31); its finalised Phase 2 consideration carried forw…", matching AFR L1874 and A10_AUDIT_2026-12-09.md L1326 (section C). Items (1), (2), (3) and (6) are right, and (1) to (3) now match ledger Rev2's corrected L3 ranges; item (5): see P1-S055 (label not supported). |

STATUS: DONE (164 statements, P1-S001 to P1-S164, each with one verdict)

## B. MISSED items

Facts inside P1's scope that the draft does not state (or states only in part). Each is proved at the baseline.

- P1-M01 (A1, H30, H31; affects P1-S002, P1-S007, P1-S023, P1-S126). The shutdown publisher of route (c). FACT:
  `OrderMonitor.cancel_all_entry_orders` (broker/order_monitor.py L530-566) cancels each tracked ENTRY leg (filter
  L551, `cancel_order` L554) and on success calls `_safe_transition(entry.internal_order_id, "CANCELLED",
  entry=entry)` (L564), which publishes OrderStatusChanged with `qty_filled=entry.filled_qty` (L1319-1342). main.py's
  `_shutdown` calls it at main.py L1768 (comment L1765-1766, FIX-129: "Cancel pending ENTRY orders before stopping the
  monitor. SL/TGT/EOD legs are preserved — exit protection remains active at the broker."), on the main thread after
  `_shutdown_event.wait()` returns (main.py L4249-4252), after `smart_tgt.stop()`, `tgt_retry_manager.stop()` and
  `order_reconciler.stop()` (main.py L1753, L1758, L1762) and before `order_monitor.stop()` (main.py L1774). The rate
  limiter holds the same event (main.py L2348), and an acquire that has to wait raises RateLimitAbortedError once the
  event is set (broker/rate_limiter.py L235-244). INTERPRETATION: for an ENTRY leg with `filled_qty > 0` at shutdown,
  OP's route (c) (P1-S006) runs the first protective placement on the main thread while the poll thread is still
  running; a rate-limit wait during its SL or TGT placement would raise RateLimitAbortedError and take OP's generic
  route (CRITICAL, emergency exit, hard kill; P1-S131), and an SL-only result would set a retry flag after the TGT
  retry manager has stopped. UNKNOWN / NOT ESTABLISHED: whether a partially filled ENTRY was pending at any shutdown.
- P1-M02 (A1, H32; L1-098's "where such an exception goes"; affects P1-S149). Route (c)'s exception path. FACT:
  `_safe_transition` publishes OrderStatusChanged inside a `try` (broker/order_monitor.py L1311-1342; comment L1309-1310:
  a failure "is logged but does not reverse the transition (OSM is authoritative)") whose `except Exception` logs ERROR
  "order_monitor.status_changed_publish_failed" with internal_order_id, to_state and error, and does not re-raise
  (L1343-1349); every route (c) publisher (L564, L840, L1064, L1113, L1123, L1198) goes through it. OP's route (c) pops
  the row before the protective call (OP L1943-1944) and wraps nothing (P1-S022). INTERPRETATION: an exception leaving
  a route (c) protective call (P1-S148) becomes EventDispatchError in `EventBus.publish` and ends in that ERROR log; the
  transition stands, the event is not re-published for that order, and no second protective attempt follows. P1-S149
  gives the consequence for OrderFilled and OrderPartiallyTerminated only; P1-S002 cites L1343-1349 for the log, not
  for this consequence.
- P1-M03 (A2, H29; L1-093's question; affects P1-S024, P1-S120, P1-S123, P1-S124, P1-S145, P1-S154, P1-S159 (j)).
  The reader of `smart_tgt.enabled` and the smart-target line of the ORDER PLACED alert. FACT: place()'s alert
  computes `smart_on = self._smart_tgt_manager is not None and self._smart_tgt_config is not None and
  getattr(self._smart_tgt_config, "enabled", False)` (OP L1746-1750) and `_format_order_placed_body` ends the body with
  "Smart TGT monitoring: ACTIVE (FIXED mode)" if `smart_on`, else "Smart TGT monitoring: disabled" (OP L860-863,
  L868). At the committed wiring both objects are passed (main.py L3071-3072) and `enabled` is true
  (config/system_config.yaml L642), so the line reads ACTIVE for every placed entry, while OP's registration gate
  requires `order_protocol == "CO_PLUS_TGT"` (OP L2204-2208), which no entry has on the committed wiring (P1-S012,
  P1-S028). ops_dashboard/backend/services/capacity.py L127, L304 also reads the key, for a display row. A10 records
  the alert text as AS-11 part (iii) (A10_AUDIT_2026-12-09.md L1319, L1325-1326). INTERPRETATION (A11 side): the
  smart-target monitoring that the alert announces corresponds to no SmartTgtManager registration for any trade on the
  committed wiring; the text is A10's, the unreached registration is A11's side of L1-093.
- P1-M04 (H29, B6; affects P1-S123, P1-S125, P1-S033). The strategy ratio that `_resolve_fill_rr` returns at the
  first placement. FACT: the three non-test `place()` calls (signals/signal_processor.py L1446, L2251, L2553) pass
  `tgt_risk_reward=getattr(strategy_obj, "tgt_risk_reward", None)` (L1459, L2265, L2560); place() takes it (OP L887)
  into the ENTRY row as `tgt_risk_reward or 0.0` (OP L1606), and the first placement passes the row's value to
  `_resolve_fill_rr` (OP L2877-2878, L3171-3172). The strategy schema defaults the field to 2.0 and rejects v <= 0
  (strategies/schema.py L95, L229-234); every committed strategy file sets `tgt_risk_reward: 1.5` (16 of 16,
  config/strategies/*.yaml). The draft's key table (P1-S123) omits this key and P1-S125 describes only the fallback.
  INTERPRETATION: on the committed configuration the ratio used for the fill-time target is 1.5 and the 2.0 fallback
  needs a strategy object without the attribute. Production values: UNKNOWN / NOT ESTABLISHED. (The key and the
  strategy files are A07's and A02's; recorded here at P1's read only.)

STATUS: DONE (4 MISSED items)

## C. Inherited items and M1 records

Compared: the draft's section 10 (fields copied, it says, from ledger Revision 1) against ledger Revision 2
(inputs/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt, table L1 L716-777 and section 7 L1191, L1329, L1341,
L1345), and, for every item, the register lines the ledger cites in algocore_system at 1c164c9
(doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/AUDIT_FINDINGS_REGISTER_2026-11-06.md, "AFR";
A10_AUDIT_2026-12-09.md; A09_AUDIT_2026-12-06.md; OPEN_ISSUES_REGISTER_2026-11-05.md, "OIR"). AFR cells were split
with escaped pipes respected (the Rev2 method).

| Item | ID exists, topic | Owner | Classification | Status | Treatment | A11-side facts in the draft |
|---|---|---|---|---|---|---|
| L1-091 A10 AS-01 | Yes: A10 AUDIT L1175 (record), Owner L1185; AFR L1864; topic A10 | as Rev2 | as Rev2 (= AFR L1864) | as Rev2, "OPEN QUESTION" (= AFR) | as Rev2, A10 batch 4 item 1, OIR A10-17 (= AFR) | P1-S143 right (note: the key is read for the alert line, P1-M03). |
| L1-092 A10 AS-09 | Yes: A10 AUDIT L1289, Owner L1301; AFR L1872; A10 | as Rev2 | as Rev2 (= AFR L1872) | as Rev2, "OPEN QUESTION" | as Rev2, batch 6 item 3, OIR A10-30 | P1-S144: facts right; its KNOWN DEFECT wording and the TypeError-as-FACT corrected (P1-S055). |
| L1-093 A10 AS-11 | Yes: A10 AUDIT L1319, Owner L1329; AFR L1874; A10 | as Rev2 (= A10 AUDIT L1329) | DISCREPANCY: the draft gives "TGT: Rs <tgt_price> (tick)", "Smart TGT monitoring (…) (AUDIT line 1324)" (Rev1's shifted field); Rev2 and AFR L1874 (Classification column; A10 AUDIT L1326) give "ISSUE (minor), with a MATCH part. FACT; HISTORICAL; INTERPRETATION. MATCH part: the alert's timing and title (sent at successful dispatch, "ORDER PLA…" | DISCREPANCY: the draft gives "minor, basis above. (AUDIT line 1328)" (that is AFR's Severity column); Rev2 and AFR L1874 (Status column) give "OPEN QUESTION" | DISCREPANCY: the draft gives the classification text; Rev2 and AFR L1874 (treatment column) give "A10 batch 6, item 4, T3: treatment OPEN (Open Issues Register A10-31); its finalised Phase 2 consideration carried forw…" (OIR L5945: A10-31, Treatment OPEN QUESTION (T3)) | P1-S145 corrected: the PARTIAL FILL alert omitted from its INTERPRETATION; the smart-target line of the alert, whose announced registration is never reached, not stated (P1-M03). |
| L1-095 A10 AL-08 | Yes: A10 AUDIT L1767, Owner L1780; AFR L1886; A10 | as Rev2 | as Rev2 (= AFR L1886) | as Rev2, "OPEN QUESTION" | as Rev2, batch 8 item 2, OIR A10-37 | P1-S146 right; the clamp-down case is conditional (P1-S081 corrected). |
| L1-097 A10 AL-15 | Yes: A10 AUDIT L1824 (MATCH row); not in AFR (MATCH); A10 | as Rev2 | MATCH, as Rev2 | n/a (MATCH) | n/a (MATCH) | P1-S147 right. |
| L1-098 A10 AL-18 | Yes: A10 AUDIT L1827 (MATCH row); A10 | as Rev2 | MATCH, as Rev2 | n/a (MATCH) | n/a (MATCH) | P1-S148 (one clause relabelled INTERPRETATION), P1-S149 (route (c) consequence missing, P1-M02), P1-S150 right. |
| L1-099 A10 AL-20 | Yes: A10 AUDIT L1829 (MATCH row); A10 | as Rev2 | MATCH, as Rev2 | n/a (MATCH) | n/a (MATCH) | P1-S151 right. |
| M1 R-15 A09 PD-04 | Yes: A09 AUDIT L947 (record); AFR L1662; A09 | as Rev2 L1193 | as Rev2 L1191 (= AFR L1662, "ISSUE (minor, latent)...") | "OPEN QUESTION" (= AFR) | not quoted in the draft; AFR L1662: A09 batch 2, group PD-A, T3 (OIR A09-37); unchanged | P1-S152 right. |
| M1 R-49 A09 PD-19 | Yes: A09 AUDIT table L1156; not in AFR; A09 | as Rev2 L1331 | MATCH, as Rev2 L1329 | n/a | n/a | P1-S153 right (no `calc_sl_price` / `calc_gtt_limit_price` in P1's files). |
| M1 R-52 A10 AX-04 | Yes: A10 AUDIT table L2095; not in AFR; A10 | as Rev2 L1343 | MATCH, as Rev2 L1341 | n/a | n/a | P1-S154 corrected: `smart_tgt.enabled` is read (OP L1749; ops_dashboard display), only not by the gate; R-52's own owner text assigns the `enabled` half to AL-06 (ii) and AS-11 (iii), consistent with P1-M03. |
| M1 R-53 A10 AX-07 | Yes: A10 AUDIT table L2098; not in AFR; A10 | as Rev2 L1347 | MATCH, as Rev2 L1345 | n/a | n/a | P1-S155 right. |

Result: every ID exists at the cited line and belongs to the stated topic; no owner, classification, status or treatment
was changed by the writer. The one inherited-item discrepancy is L1-093 (A10 AS-11): the draft's Classification,
Status and Treatment are Revision 1's shifted fields; Revision 2 and the register give the values above, and section 10
must carry those (Owner is right). The plan's answering order quoted in 10.2 (R-15, R-52, R-53: P3 first; R-49: P5
first) matches annex 3 of the plan. The draft's section 10 preamble says "Revision 1"; with Revision 2 the only change
for P1's items is L1-093.

STATUS: DONE

## D. The writer's open points

The six notes of P1-S164 (section 12.3 of the draft).

1. FH-08's DELIVERY range. CONFIRMED. At the baseline the branch is FEE L146-177: comment L146-150, code L151-177
   (`if intent == "DELIVERY" and self._cnc_gtt is not None:` at L151; the ExitLegsResult return closes at L177). Ledger
   Revision 2 (revision note (2)) now gives FEE:151-177 with the comment FEE:146-150, superseding the plan's "L150 to
   L175"; nothing further is open.
2. FH-03's route (c) exit-leg skip. CONFIRMED. The skip is OP L1948-1959 (docstring OP L1931-1933); the zero-fill path
   starts at OP L1961 (comments L1961-1962, test L1963) and runs to L2015. Ledger Revision 2 gives the same
   (OP:1948-1959); the old "OP:1955-1966" is superseded.
3. FH-38's `_persist_entry_orders` range. CONFIRMED. The method spans OP L4637-4706; OP L4677-4701 are its SL and TGT
   blocks (comment L4677-4679, `if result.sl_broker_order_id:` L4680, `if result.tgt_broker_order_id:` L4692), as
   ledger Revision 2 and D-52 describe them; unchanged.
4. Ledger L1-093's fields. CONFIRMED as a Revision 1 defect, and resolved by Revision 2: the Revision 1 builder split
   the AFR row on the escaped pipes of its code-path cell ("Fill: Rs <entry_price> \| Qty \| ..."), shifting the
   fields. The correct values (Revision 2 = AFR L1874; A10_AUDIT_2026-12-09.md L1326; OIR A10-31): Classification
   "ISSUE (minor), with a MATCH part. FACT; HISTORICAL; INTERPRETATION. MATCH part: ..."; Status "OPEN QUESTION";
   Treatment "A10 batch 6, item 4, T3: treatment OPEN (Open Issues Register A10-31); ...". The draft's section 10 copy
   must be replaced by these (section C); the Owner it gives is right.
5. P1-S055's label. NOT SUPPORTED as KNOWN DEFECT (provisional). Under A01_AUDIT_2026-11-05.md section 1.6: (a) holds
   (the persist-failure handler, OP L3254-3269, implements cancel then hard kill); (b) holds (a call that cannot bind
   the required `reason`, OP L3267 against L4576-4580, fails for certain whenever executed, before any cancel, inside an
   `except` with no enclosing `try`, so L3268 is skipped); (c) FAILS: the case cannot arise under the documented
   set-up, because a CO_PLUS_TGT fill needs `default_order_protocol="CO_PLUS_TGT"`, which main.py (L3061-3087) does not
   pass and no documented option, flag or configuration key sets (the strategy files' `order_protocol` is read by no
   placement code, A10 AS-01; the only callers are OP L1890, L2080, L2165); (d) holds (the CRITICAL text "cancelling
   leg", OP L3259, and the docstring's "Never raises", OP L4587; no source supports the outcome). Supported label: FACT
   (the one-argument call, the two-parameter signature, the route's reachability) and INTERPRETATION (the TypeError and
   its consequences, Python semantics), latent on the committed wiring; the same applies at P1-S108 (third row),
   P1-S144, P1-S148 and P1-S159 (h). Precedent: A01's C7c, where (a), (b) and (d) held and (c) failed because no
   documented option reaches the case, recorded ISSUE / FACT (A01_AUDIT_2026-11-05.md L370, L2617).
6. `emergency_exit_buffer_pct` in FH-35. CONFIRMED. OrderPlacer stores it (OP L593, L624) and reads it only in
   `_emergency_market_exit` (OP L3905; P2's), which P1's generic route calls (OP L2940-2943); P1's own methods do not
   read it. main.py also passes the same key to the kill switch (main.py L2250; A13's).

STATUS: DONE

## E. Summary counts

- Statements checked: 164 (P1-S001 to P1-S164), each with one verdict.
- CONFIRMED: 134. CORRECTED: 30. NOT SUPPORTED: 0. OUT OF SCOPE: 0.
- CORRECTED, by kind (a statement can fall under two kinds):
  - label only (an interpretation labelled FACT, or the KNOWN DEFECT label): 6, P1-S029, P1-S055, P1-S108, P1-S131,
    P1-S144, P1-S148;
  - a line number or range: P1-S002, P1-S010, P1-S074, P1-S081, P1-S138;
  - a fact or its scope: P1-S002, P1-S015, P1-S021, P1-S023, P1-S074, P1-S081, P1-S097, P1-S100, P1-S102, P1-S115,
    P1-S116, P1-S120, P1-S123, P1-S124, P1-S126, P1-S132, P1-S136, P1-S145, P1-S154, P1-S159, P1-S160, P1-S164.
- The corrections that change a substantive answer: the `smart_tgt.enabled` key is read (OP L1749, the ORDER PLACED
  alert; ops_dashboard display), not "read by no code" (P1-S120, P1-S123, P1-S124, P1-S154, P1-S159; P1-M03); route
  (c) can also run on the main thread at shutdown (P1-S002, P1-S023, P1-S126; P1-M01); UNKNOWN_IN_FLIGHT is not a
  possible status at the protective call (P1-S015); the PARTIAL FILL alert is skipped when the protective call raises
  (P1-S021); and P1-S055's KNOWN DEFECT (provisional) label fails condition (c).
- Labels: no runtime claim was found stated as FACT; every runtime question is UNKNOWN / NOT ESTABLISHED (P1-S007,
  P1-S018, P1-S023, P1-S037, P1-S081, P1-S085, P1-S100, P1-S102, P1-S125, P1-S128, P1-S130, P1-S135, P1-S158).
  Interpretations labelled FACT were found at P1-S029, P1-S055, P1-S108, P1-S131, P1-S144 and P1-S148 (all resting on
  interpreter semantics), and corrected.
- KNOWN DEFECT rule: applied to P1-S055 (and its repetitions P1-S108, P1-S144, P1-S148, P1-S159 (h), P1-S164 (5)):
  (a) holds, (b) holds, (c) fails, (d) holds; supported label FACT and INTERPRETATION, latent. No other statement
  carries the label; no other certain-failure mechanism was found that meets all four conditions (the breakeven
  gate's `strategy_obj` condition, P1-S026, can never hold, but that registration is A10's AL-06 (L1-094, P3's
  question), no manager is wired and condition (c) fails there as well).
- MISSED items: 4 (P1-M01 to P1-M04).
- Inherited items and M1 records: 11 checked (7 L1 items, 4 M1 records); 1 discrepancy, L1-093 (A10 AS-11):
  Classification, Status and Treatment copied from Revision 1's shifted fields (section C).
- The writer's open points: 6; points 1, 2, 3, 4 and 6 CONFIRMED (4 resolved by ledger Revision 2); point 5 NOT
  SUPPORTED as KNOWN DEFECT (section D).

STATUS: DONE
