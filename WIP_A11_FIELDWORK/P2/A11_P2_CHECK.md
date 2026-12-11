# A11 P2 CHECK - PROTECTION FAILURE, RETRIES AND EMERGENCY EXIT

- Draft checked: /home/user/a11_fieldwork/P2/A11_P2_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_DRAFT.md (P2-S001 to P2-S210)
- Draft SHA-256 at the start: 9bdb348787715c30687aaa1c1efa75c1ed2cebfcf605116141e8b37bc5715393 (MATCH with briefs/BRIEF_P2_CHECK.md)
- Ledger used: inputs/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt, SHA-256 d24dceb69e153c580170ecd48fe1c2de38d8b7018cf91f97288daecb8e9b0cba
- Checker start: 11-Dec-2026 13:39 IST
- Baselines: legacy clone 970aabf3c78d777d9d34549e021f7c8e756c7bdb (paths below are relative to it); algocore_system main 1c164c94082b37d2eb473807416bcba953c5b878
- Abbreviations: OP orders/order_placer.py; OM orders/order_manager.py; FEE orders/full_entry_engine.py; LIM orders/order_protocol_limit.py; TRM orders/tgt_retry_manager.py; ZA broker/zerodha_adapter.py

## A. Verdict table

STATUS: IN PROGRESS (continues at P2-S026)

Verdicts: CONFIRMED / CORRECTED (correct fact, label and file:line given) / NOT SUPPORTED / OUT OF SCOPE. Each cited
line was opened at the baseline. "Note" on a CONFIRMED row records a line precision that does not change the fact.

| Statement | Verdict | Note |
|---|---|---|
| P2-S001 | CONFIRMED | TRM L50-394, L53-69: class, keyword-only signature and defaults as stated. |
| P2-S002 | CONFIRMED | TRM L78-83, L90-91, L96-98; L76 handle() only creates or returns an in-memory counter under a module lock (core/effect_telemetry.py L102-114); no store, broker or network call in L70-98. |
| P2-S003 | CONFIRMED | main.py L2193, L3143-3155; L2233, L2243, L2628, L3061; the three omitted parameters keep TRM L66-68. |
| P2-S004 | CONFIRMED | main.py L2241, L2645 (the constructor at L3154 runs after the refresh); self._mode only in TRM L153, L206, L338, L368; docstring L31-32. |
| P2-S005 | CONFIRMED | main.py L3974-3977; L1599, L1613, L1756-1760 (inside `if tgt_retry_manager is not None`); L4252-4277 with L4265; L4074-4082 with L4080. |
| P2-S006 | CONFIRMED | TRM L103-120. |
| P2-S007 | CONFIRMED | TRM L129-138; `except Exception` only (L134). |
| P2-S008 | CONFIRMED | TRM L122-127. |
| P2-S009 | CONFIRMED | INTERPRETATION is the right label. Precision: the stop event is not tested inside a cycle (TRM L301-322), so the thread finishes every remaining candidate of that cycle before the loop test at L131. |
| P2-S010 | CONFIRMED | TRM L260-267; git grep (non-test .py, D-07 exclusions): the only `.run_once(` call on this class is TRM L133 (regime/runner.py L82 is another class's own method). |
| P2-S011 | CONFIRMED | TRM L273-278. |
| P2-S012 | CONFIRMED | KS L510-526 (L519-522); A13 contract cited at the call only. |
| P2-S013 | CONFIRMED | TRM L29-30 against KS L515; INTERPRETATION correct; no classification made. |
| P2-S014 | CONFIRMED | TRM L282, L287-290, L41-45; core/time_authority.py L58-59, L94-99. |
| P2-S015 | CONFIRMED | MW L263-266, L25-26. now.time() is naive but its wall clock is IST. |
| P2-S016 | CONFIRMED | MW L132-141, L93-106, L75-91; main.py L2317-2329. Note: the special-session lookup is the call at MW L140 (L139 is `t = now.time()`); the helper L75-91 cited beside it holds the logic. |
| P2-S017 | CONFIRMED | (a) to (d) hold from TRM L287-290 and MW L132-141, L263-266; SYS L103-104; CL L92-93. Note: the commented example spans SYS L116-122 (the key at L117 carries no value). |
| P2-S018 | CONFIRMED | TRM L287-293, L136-138. |
| P2-S019 | CONFIRMED | INTERPRETATION; TRM L248-258, L306; SS L1695-1696 (the flag must also still be set). Runtime part correctly UNKNOWN. |
| P2-S020 | CONFIRMED | grep: OP's only MarketWindows use is L1076-1077 (is_past_eod_entry_cutoff(now_ist())) in A10's place path; none in LIM or FEE. |
| P2-S021 | CONFIRMED | SS L1687-1699. |
| P2-S022 | CONFIRMED | TRM L292-299, L136-137, L160-162, L222-231. The ERROR log carries the error text only (no traceback). |
| P2-S023 | CONFIRMED | TRM L301-306, L282. |
| P2-S024 | CONFIRMED | SS L1639-1656; OP L2614-2629 (mark at L2620, WARNING L2625-2629); ORC L4458-4463 (call L4461). git grep: these two are the only non-test callers. TRM writes only L330, L348, L356, L358. |
| P2-S025 | CONFIRMED | TRM L244-258; L257 is outside the try (L253-256). |
| P2-S026 | CONFIRMED | SS L67, L70-74, L1650 with L1654; for bump_tgt_retry the parameters are at SS L1680 (L1679 is the closing quotes). core/schema.sql L200. The only other non-test mention, core/migrations.py L49-51, is a table rebuild that copies existing values and gives the new column its DEFAULT (NULL); it writes no new value. |
| P2-S027 | CORRECTED | The schedule is right (SS L1649-1650, L1673-1680; TRM L244-258, L356-358; attempts due 30, 60, 120, 240 and 480 s after the previous stamp; the fifth counted attempt gives up). The cited loader line is wrong: CL L1938 is `poll_interval_sec: int = 30`; the "30/60/120/240/480" text is at CL L1934 (docstring) and CL L1940 (comment). TRM L26-27 and SYS L490 are right. Label FACT stands. |
| P2-S028 | CONFIRMED | TRM L312-322; core/effect_telemetry.py L84-87. |
| P2-S029 | CONFIRMED | TRM L273-307; no protocol, product, quantity, position or order-state test in TRM. |
| P2-S030 | CONFIRMED | TRM L329-344. |
| P2-S031 | CONFIRMED | TRM L346-353. |
| P2-S032 | CONFIRMED | TRM L355-383. |
| P2-S033 | CONFIRMED | SS L1658-1666, L1695, L1649; TRM L356-374. |
| P2-S034 | CONFIRMED | SS L1661-1666 (SQL at L1663), L1671-1685. |
| P2-S035 | CONFIRMED | OP L2679-2685; SS L1663. "Hard-kill path writes EXITING" is A13's flatten (KS L1521), not OP's helper (OP L3780-3815 writes nothing); as a summary of other threads' writers it stands. |
| P2-S036 | CONFIRMED | SS L1468-1508 (predicate L1503-1504; docstring L1470-1471); ORC L1500, L1527. |
| P2-S037 | CONFIRMED | INTERPRETATION; runtime UNKNOWN stated. |
| P2-S038 | CONFIRMED | SS L1695-1696; TRM L301-322. On a later day the row's updated_at moves only when the candidate is due and an outcome write runs (TRM L306). |
| P2-S039 | CONFIRMED | INTERPRETATION; TRM L260-324 has no timeout. |
| P2-S040 | CONFIRMED | TRM L309-322 (try covers L312-313 only), L264-267, L134-135. |
| P2-S041 | CONFIRMED | INTERPRETATION. bump_tgt_retry's UPDATE and SELECT are one transaction (SS L1671-1685), so a raise rolls the increment back as well. |
| P2-S042 | CONFIRMED | TRM L164-214. |
| P2-S043 | CONFIRMED | TRM L142-162, L263, L276, L290, L299. |
| P2-S044 | CORRECTED | _notify and the four notifications are as stated (TRM L385-394; L151, L204, L336, L366). Not all are "inside the cycle": "placed" (L336) and "gave up" (L366) are sent inside _run_once_locked under _cycle_lock; "crash-looping" (L204) and "recovered" (L151) are sent from _loop's _record_cycle_failure / _record_cycle_success (TRM L135, L137) after run_once has returned and released the lock (L266-267). All four run on the manager thread. FACT. |
| P2-S045 | CONFIRMED | TRM L216-240; scripts/healthcheck_server.py L99-104, L120 (a provider exception is stored as ok False, L103-104). |
| P2-S046 | CONFIRMED | INTERPRETATION. |
| P2-S047 | CONFIRMED | OP L2660-2677; git grep: callers TRM L313 and OP L3541 only. |
| P2-S048 | CONFIRMED | OP L2678-2679; SS L1701-1729; needs_tgt_retry and tgt_retry_count are not read in OP L2680-2823. |
| P2-S049 | CONFIRMED | OP L2680-2700. |
| P2-S050 | CONFIRMED | SS L1750-1770; OP L2690. |
| P2-S051 | CONFIRMED | SS L1731-1748, L1764-1765; OP L435-437, L2698-2700; OM L377. |
| P2-S052 | CONFIRMED | OP L2678-2823: no kill-switch, market-hours or protocol test; OP's own lock is _fill_map_lock at L2785 only. |
| P2-S053 | CONFIRMED | OP L2703-2709, L430; core/constants.py L5-10. |
| P2-S054 | CONFIRMED | OP L2713-2724, L2733-2734; OP L4153-4178 (L4166-4178); OP L571, L616; main.py L3061-3087 passes no rr_ratio. FH-36 cited only. |
| P2-S055 | CONFIRMED | OP L2726-2733. |
| P2-S056 | CONFIRMED | OP L2736-2740, L604; main.py L3040-3045, L3062. |
| P2-S057 | CONFIRMED | FEE L213-236 (call L232-236), L65; main.py L3018-3022. The "out of scope" text is FEE L229-230. place_deferred_tgt_only also has no DELIVERY gate, unlike place_deferred_exits (FEE L151-177). |
| P2-S058 | CONFIRMED | LIM L549-550, L135-137, L557. |
| P2-S059 | CONFIRMED | LIM L252-268. |
| P2-S060 | CORRECTED | Call, inputs and use are right (LIM L559-577). Wrong line for the direction contract: orders/price_math.py L321 is a blank line; clamp_exit_into_band (def L284) documents "direction: "LONG"/"SHORT" (or "BUY"/"SELL")" at L326 and applies _is_long(direction) at L333 (_is_long L79-81). FACT. |
| P2-S061 | CONFIRMED | LIM L559, L579-588. |
| P2-S062 | CONFIRMED | INTERPRETATION; runtime UNKNOWN stated. |
| P2-S063 | CONFIRMED | LIM L579-622; ZA L504. |
| P2-S064 | CORRECTED | Fields, defaults and the "NEVER raises" texts are right (LIM L121-128; L118, L544). The range is not: TgtOnlyResult spans LIM L112-128 (decorator L112, class L113, last field L126-128); L129-133 are blank lines and the next "Helpers" banner. The ledger's FH-11 range "LIM:113-133" carries the same over-extension (section C). FACT. |
| P2-S065 | CONFIRMED | LIM L579-599; ZA L540, L621-622, L638; broker/rate_limiter.py L236-244; core/exceptions.py L284. Note: the limiter's acquire also raises BrokerRateLimitError on a capacity or wait timeout (broker/rate_limiter.py L190-199, L214-223), outside the adapter's try; that one is a BrokerError (core/exceptions.py L243), so LIM catches it and returns placed=False (see P2-M05). |
| P2-S066 | CONFIRMED | LIM L527-622; OP L2683. |
| P2-S067 | CONFIRMED | OP L2741-2748. |
| P2-S068 | CONFIRMED | OP L2752-2756; main.py L3070, L2349. |
| P2-S069 | CONFIRMED | OP L2757; broker/product_resolver.py L95-125 onward; SYS L157-162. |
| P2-S070 | CONFIRMED | INTERPRETATION; OP L2736-2769, L2698-2700. |
| P2-S071 | CONFIRMED | OP L2758-2779; OM L339-391 (L377, L387); OrderInsertSpec is a frozen dataclass with no validation (OM L66-83). |
| P2-S072 | CONFIRMED | OP L2784-2813; broker/order_monitor.py L289-293. |
| P2-S073 | CONFIRMED | OP L2815-2823; no trades write in OP L2678-2823 (insert_orders_atomic writes orders only, OM L361-391). |
| P2-S074 | CONFIRMED | OP L2792, L2708-2709. |
| P2-S075 | CONFIRMED | OP L2660-2823; LIM L527-622. The ratio is the stored one or, when absent, the 2.0 fallback (OP L4166-4178). |

## B. MISSED items

STATUS: IN PROGRESS

## C. Inherited items and M1 records

STATUS: IN PROGRESS

## D. Writer's open points

STATUS: IN PROGRESS

## E. Summary counts

STATUS: IN PROGRESS
