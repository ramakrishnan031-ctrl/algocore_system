# A11 P2 CHECK - PROTECTION FAILURE, RETRIES AND EMERGENCY EXIT

- Draft checked: /home/user/a11_fieldwork/P2/A11_P2_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_DRAFT.md (P2-S001 to P2-S210)
- Draft SHA-256 at the start: 9bdb348787715c30687aaa1c1efa75c1ed2cebfcf605116141e8b37bc5715393 (MATCH with briefs/BRIEF_P2_CHECK.md)
- Ledger used: inputs/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt, SHA-256 d24dceb69e153c580170ecd48fe1c2de38d8b7018cf91f97288daecb8e9b0cba
- Checker start: 11-Dec-2026 13:39 IST
- Baselines: legacy clone 970aabf3c78d777d9d34549e021f7c8e756c7bdb (paths below are relative to it); algocore_system main 1c164c94082b37d2eb473807416bcba953c5b878
- Abbreviations: OP orders/order_placer.py; OM orders/order_manager.py; FEE orders/full_entry_engine.py; LIM orders/order_protocol_limit.py; TRM orders/tgt_retry_manager.py; ZA broker/zerodha_adapter.py; SS core/state_store.py; MW core/market_windows.py; KS capital/kill_switch.py; CL core/config_loader.py; SYS config/system_config.yaml; ORC orders/order_reconciler.py (as in the draft)

## A. Verdict table

STATUS: DONE (P2-S001 to P2-S210, every statement has a verdict)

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
| P2-S026 | CORRECTED | Label only; the facts are right: SS L67, L70-74, L1650 with L1654; for bump_tgt_retry the parameters are at SS L1680 (L1679 is the closing quotes); core/schema.sql L200. The only other non-test mention, core/migrations.py L49-51, is a table rebuild that copies existing values and gives the new column its DEFAULT (NULL); it writes no new value. The clause on a naive stored value (TypeError at TRM L257) is a hypothetical resting on Python datetime semantics: INTERPRETATION under the A01 AUDIT 1.6 convention, as the draft itself labels P2-S092 and P2-S200; the rest is FACT. |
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
| P2-S057 | CONFIRMED | FEE L213-236 (call L232-236), L65; main.py L3018-3022. The "out of scope" text is FEE L229-230. place_deferred_tgt_only also has no DELIVERY gate, unlike place_deferred_exits (FEE L151-177): P2-M02. |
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
| P2-S076 | CONFIRMED | OP L450 (module constant); comment L444-449, quoted text at L446-448. Only OP and tests name it (git grep); it is no configuration key. |
| P2-S077 | CONFIRMED | OP L453 (@dataclass), L454 (class), docstring L455-462 (quoted text L460-461), fields L463-472 (MAX_RETRIES L469, enqueued_at L472); L473-474 blank, L475-477 the "Internal fill-map entry" banner. Open point 9, section D. |
| P2-S078 | CONFIRMED | OP L650-653; main.py L3080. The feed is built at main.py L2927-2938 (the closing parenthesis is L2938, not L2937). The map is named only in OP (git grep), so nothing persists or rehydrates it. |
| P2-S079 | CONFIRMED | git grep: _pending_exit_retry at OP L650, L3387, L3445, L3450, L3466, L3471, L3485, L3595; its lock at L651, L3386, L3444, L3594; all other hits are docs and tests. |
| P2-S080 | CONFIRMED | OP L3330-3359; core/exceptions.py L47-49. |
| P2-S081 | CONFIRMED | OP L2909-2919 (test L2911, call L2912-2918, return L2919) and L3590; _add_to_exit_retry is called only at OP L2912 (git grep). |
| P2-S082 | CONFIRMED | INTERPRETATION, with UNKNOWN / NOT ESTABLISHED for the broker side, as labelled. OP L2921-2944 (log_exception L2922, CRITICAL L2923-2938, emergency exit L2940-2943, hard kill L2944). |
| P2-S083 | CONFIRMED | OP L3377-3384, L3386-3395. |
| P2-S084 | CONFIRMED | OP L3398-3429. |
| P2-S085 | CONFIRMED | core/instrument_cache.py L223-236 (raise at L231-235 when the lookup gives None; it never returns None). KNOWN DEFECT rule (A01 AUDIT 1.6) for the dead else branch: (a) holds (L3419-3423), (b) holds, (c) not established (whether a symbol absent from the cache can be queued is UNKNOWN, A05/A10), (d) fails (the handler L3424-3429 leaves the state the else branch would have left: entry queued, nothing subscribed; only the log event differs). FACT is the supported label. Open point 5, section D. |
| P2-S086 | CONFIRMED | OP L3444-3453 (mapping under the lock opened at L3444); no handler in L3431-3489; data/live_feed.py L602-618 (the CRITICAL call spans L613-618). KNOWN DEFECT rule (S086-S087): (a) holds (the `if row is not None` check at OP L3452 is a mechanism for a symbol with no row); (b) holds (get_by_symbol raises instead, so the check can never skip the entry and nothing in the method catches); (d) holds (no pending exit retry fires and the TTL never drops, against the FIX-061 docstring OP L458-461 and the H-3 comment L444-449); (c) not established (as P2-S085). KNOWN DEFECT is not supported; the labels as written are. |
| P2-S087 | CONFIRMED | INTERPRETATION with UNKNOWN / NOT ESTABLISHED, as labelled. OP L3450-3453; the only TTL test is L3511-3520, reached only through L3488-3489. KNOWN DEFECT test: P2-S086 note. |
| P2-S088 | CONFIRMED | OP L2909-2912, L3398, L3401-3402; main.py L3080, L2927-2938, L3947, L3088, L2439-2449. Note: in paper mode connect() returns before it starts the consumer thread (data/live_feed.py L138-140), so a queued entry never fires there. |
| P2-S089 | CONFIRMED | data/live_feed.py L173-197 (comment L178-179, increment L180), L324-353 (re-subscribe L352-353); grep of OP: no unsubscribe and no unregister_callback. |
| P2-S090 | CONFIRMED | OP L3386-3395, L3407-3409; the flag appears at L653, L3407, L3409 only (grep). |
| P2-S091 | CONFIRMED | data/live_feed.py L211-232 (lock L218, identity test L220-222, WeakMethod L225-227), L234-244 (test L242). |
| P2-S092 | CONFIRMED | INTERPRETATION (Python bound-method semantics are INTERPRETATION under the A01 AUDIT 1.6 convention). A05's record: A05_RECONCILED_TOPIC_RECORD_2026-11-17.md L313 (TG3: LF-13 to LF-15, the identity test cannot match a bound method). |
| P2-S093 | CORRECTED | Correct fact (INTERPRETATION; whether a double registration occurred is UNKNOWN / NOT ESTABLISHED): the consumer would call the method twice per batch, one call after the other (data/live_feed.py L602-606), and the first call runs its collected retries before it returns (OP L3488-3489). An entry whose retry fails again with an LTP-validation error at retry_count < 3 is put back in the map at once (OP L3590-3595), so the second call, on the same batch, maps and fires it again (L3448-3489). One batch can therefore fire such an entry twice, using two of its three attempts; the draft's "at most once" holds only for entries that are not re-queued. |
| P2-S094 | CONFIRMED | data/live_feed.py L526-545 (docstring: one consumer thread), L576-590 (filter: token present, last_price neither None nor 0.0), L593-606; OP L3438-3439, L3444-3446. A dead consumer is restarted by the health check (data/live_feed.py L626-664), still one consumer at a time. |
| P2-S095 | CONFIRMED | OP L3441-3489 (mapping L3448-3453, tick loop L3455-3460, collection L3464-3486, INFO L3475-3483, delete L3485, append L3486, retries L3488-3489). |
| P2-S096 | CONFIRMED | OP L3558-3586, L3449-3460. |
| P2-S097 | CONFIRMED | OP L3431-3489 has no try; data/live_feed.py L605-618. Open point 6, section D. |
| P2-S098 | CONFIRMED | INTERPRETATION with UNKNOWN / NOT ESTABLISHED, as labelled; data/live_feed.py L526-529, L602-606. The hard kill, when fired, also runs on this thread (OP L3626, L3647, L3702). |
| P2-S099 | CONFIRMED | OP L3510-3520, L3394, L3594-3595. Open point 6, section D. |
| P2-S100 | CONFIRMED | OP L3523-3530; SS L1701-1729. |
| P2-S101 | CONFIRMED | OP L3532-3542 (comment L3532-3535, test L3536, INFO L3537-3540, call L3541, return L3542); SS L1750-1770 (excludes CANCELLED, COMPLETE, FAILED, EXPIRED, REJECTED). The flag's only writers are OP L2620 and ORC L4461 (grep). |
| P2-S102 | CONFIRMED | INTERPRETATION. No try around OP L3541; retry_tgt_for_trade sets no needs_tgt_retry (writers OP L2620, ORC L4461 only). |
| P2-S103 | CORRECTED | Line references: FEE selects LIM for LIMIT_TRIPLE at FEE L179-180 (L178 is blank) and calls place_exits at L205-211; the DELIVERY gate is FEE L151-177 with its comment L146-150 (ledger Revision 2, FH-08, which corrects the Revision 1 range the draft uses). Label FACT unchanged; the rest is right: OP L3544, L3548-3556, L3560, L3564-3572, L3574-3586; the same price is the verify target at L3765. |
| P2-S104 | CONFIRMED | OP L3587-3606 (re-add of the same object L3594-3595; WARNING L3597-3605). |
| P2-S105 | CONFIRMED | OP L3607-3627 (reason built from MAX_RETRIES, L3624), L3629-3648. |
| P2-S106 | CONFIRMED | OP L3544, L3592, L3510-3520, L3455-3489. A fire that finds an SL standing (L3536-3542) returns before the count and uses no attempt. |
| P2-S107 | CONFIRMED | OP L3496-3497, L1802-1804, L141-145, L146-160; grep of OP: "soft_kill" only at L1324, L1803, L3497, all comments or docstrings. |
| P2-S108 | CONFIRMED | HISTORICAL; the quoted words are at OP L152-155, inside the cited L151-155. |
| P2-S109 | CONFIRMED | OP L3650-3654; FEE L151-177 (is_gtt=True at L175); ExitLegsResult.is_gtt defaults False (LIM L108). |
| P2-S110 | CONFIRMED | OP L3656-3662; main.py L3070 (resolver built at main.py L2349). |
| P2-S111 | CONFIRMED | OP L3664-3691; broker/product_resolver.py L95-125 (raises ValueError or ProductNotSupportedError). |
| P2-S112 | CONFIRMED | OP L3692-3703. |
| P2-S113 | CONFIRMED | grep: OP L2961 is the only tgt_placed test in OP; LIM L73-110 (docstring L75-87), L433-446, L463, L490, L502; FEE L205-211. Precision: "not placed" is a BrokerError from the TGT placement (LIM L465-490) or an empty broker id (L492-502); any other exception from the TGT placement propagates with the SL live (P2-M04). Open point 1, section D. |
| P2-S114 | CORRECTED | Label only; the facts are right: OP L3679 and L3686 (TGT broker id and price None); OM L361-391 (the SL row is executed first; the TGT row's parameters, evaluated at L387, fail before its execute); SS L505-541 (BEGIN IMMEDIATE L531, ROLLBACK L534-541, re-raise L541); OP L3692-3703. The clause "for None this comparison raises TypeError in Python 3" is language semantics: INTERPRETATION under the A01 AUDIT 1.6 convention, as the draft itself labels P2-S092 and P2-S200; the rest is FACT. KNOWN DEFECT test: P2-S115 note. |
| P2-S115 | CONFIRMED | INTERPRETATION, occurrence UNKNOWN / NOT ESTABLISHED, as labelled; OP L2955-2975; LIM L79-86. KNOWN DEFECT rule (A01 AUDIT 1.6): (a) fails: the exit-retry path has no handler, check or branch for an SL-only result (no tgt_placed test in OP L3650-3777); FIX-190's mechanism is in LIM (L428-446) and P1's caller (OP L2955-2975), and the path omits it, which the A01 AUDIT treats as a requirement the path omits, not a failing mechanism (C10e). (Taking OM L387's comparison as the mechanism instead, (c) fails: OrderInsertSpec.price is typed float, OM L81.) (b) holds for the consequence (certain for a None price); (c) holds (LIM L79-86, L428-432, L447-450: made for a rejected or unplaceable TGT, which needs only broker or market conditions); (d) holds on the sources that name the case (LIM L79-86, L428-432; OP L2955-2960). KNOWN DEFECT is not supported. Open point 1, section D. |
| P2-S116 | CONFIRMED | OP L3705-3756, L3771-3776. |
| P2-S117 | CONFIRMED | OP L3763-3769, L4213-4224, L4225-4229, L3771-3776. |
| P2-S118 | CONFIRMED | HISTORICAL; OP L3758-3762. |
| P2-S119 | CONFIRMED | OP L3780-3815; main.py L3069. |
| P2-S120 | CONFIRMED | git grep: the 13 calls listed, none outside OP in non-test code; enclosing methods OP L2554, L2825, L3128, L3491; literal at OP L3804-3808. |
| P2-S121 | CONFIRMED | KS L690-754 (lock L721, persist L725-727, state L729-733, publish and CRITICAL L745-751, _run_cancel L753-754; docstring L694, L700-705, L715-717); OP L3803-3815. |
| P2-S122 | CONFIRMED | KS L93 (A13; pointer only). |
| P2-S123 | CONFIRMED | OP L3622-3626, L3643-3647, L3698-3702; both emergency-exit calls run inside the handler of the try at L3574, which does not cover its own handler. |
| P2-S124 | CONFIRMED | INTERPRETATION, runtime UNKNOWN / NOT ESTABLISHED, as labelled; KS L93; OP L3894, L3960. |
| P2-S125 | CONFIRMED | grep of OP: is_active only at L1050 and L1335 (entry paths; L39 is the module docstring); ZA "kill" at L1422, L2361 (and L1237 without case), all comments; TRM L273-278. |
| P2-S126 | CONFIRMED | INTERPRETATION, runtime UNKNOWN / NOT ESTABLISHED, as labelled; no kill-switch test on these paths (P2-S125). |
| P2-S127 | CONFIRMED | OP L3817-3829 (docstring L3818-3819, UPDATE L3821-3825, handler L3826-3829). |
| P2-S128 | CONFIRMED | core/schema.sql L291-300 (trigger), L288-291 (IF NOT EXISTS, re-applied at boot). The IntegrityError class rests on the schema comment L287, an intent source (sqlite3 behaviour is INTERPRETATION under the A01 AUDIT 1.6 convention); the outcome does not depend on the class, since OP L3826 catches any Exception. |
| P2-S129 | CORRECTED | Minor: the structure-exit manager's method is named _mark_exiting (orders/structure_exit_manager.py L349, docstring "Mark the trade EXITING"), not _mark_trade_exiting; only the kill switch has a method of the same name (KS L1521). The rest is right: OP's method is called only at OP L3894 and L3960 (git grep). Label FACT unchanged. |
| P2-S130 | CONFIRMED | INTERPRETATION, runtime UNKNOWN / NOT ESTABLISHED, as labelled; OP L3886-3895, L3929-3960; SS L1468-1508. |
| P2-S131 | CONFIRMED | OP L3831-3858. |
| P2-S132 | CONFIRMED | OP L3837-3838 against L435-437 and SS L1764-1765. |
| P2-S133 | CONFIRMED | git grep: in OP only L3879; KS and the structure-exit manager have their own _cancel_trade_resting_exits (KS L1598; orders/structure_exit_manager.py L365), which do not call OP's. OP L3879-3888. |
| P2-S134 | CONFIRMED | OP L3860-3868; callers L2940 (inside the handler that starts at L2909), L3622, L3643; next lines L2944, L3626, L3647. |
| P2-S135 | CONFIRMED | OP L3873-4024 (the try at L3963, comment L3962). |
| P2-S136 | CONFIRMED | OP L3860-4024. Precision: the only OP lock is _fill_map_lock (L3976); the store writes it calls (L3960, L3965) each take a database write lock for their own transaction (SS L531), and the adapter's internal locks are A04's. |
| P2-S137 | CONFIRMED | broker/position_helpers.py L27-68; ZA L1221-1295 (acquire L1266, try L1268-1271, "net" L1277, rows L1278-1288). The parsing at ZA L1277-1288 runs after the adapter's try, so a malformed payload can raise there (P2-S141). |
| P2-S138 | CONFIRMED | OP L3886-3888, L3896, L3935; ZA L578-587 (force_intraday coercion L578-584, resolve L587). |
| P2-S139 | CONFIRMED | INTERPRETATION, occurrence UNKNOWN / NOT ESTABLISHED, A10 pointer, as labelled; position_helpers L39-41 (no product or exchange test). |
| P2-S140 | CORRECTED | (1) position_helpers L43 is `except Exception:`, not a bare except. (2) Besides RateLimitAbortedError, the acquire outside the adapter's try (ZA L1266) raises BrokerRateLimitError on a capacity or wait timeout (broker/rate_limiter.py L190-199, L214-223; P2-M05). (3) Errors from parsing a malformed payload after the try (ZA L1277-1288: a "net" value that is not iterable, a row that is not a dict, a non-numeric quantity or average price) also reach L43 and give the fallback. Each is caught by L43, so the draft's outcome (fallback with no log in OP) stands. Label FACT unchanged; the rest is right (L43-45, L62-63; OP L3886-3888, L3912-3924; ZA L1224-1227). |
| P2-S141 | CORRECTED | Correct fact (open point 7): only some malformed payloads read as flat. Flat (net 0, position_helpers L68; skip at OP L3889-3895): a payload that is not a dict or has no "net" key (ZA L1277), an empty "net" list, and rows with no quantity (int(0), filtered at ZA L1287) or no matching tradingsymbol. Fallback instead (helper returns None at position_helpers L43-45; the order is placed): a "net" value that is None or not iterable, a row that is not a dict, or a non-numeric quantity or average price, which raise at ZA L1277-1288. The first half (fallback when the read fails; docstring L15-17) is right. Label INTERPRETATION, occurrence UNKNOWN / NOT ESTABLISHED, unchanged. |
| P2-S142 | CONFIRMED | OP L3889-3895, L3879. |
| P2-S143 | CONFIRMED | OP L4036-4064; ZA L1808-1826 (paper L1816-1817, acquire L1818, translation L1819-1824, return L1826). |
| P2-S144 | CONFIRMED | OP L4026-4034; price_math L27; core/instrument_cache.py L278-285; main.py L3088, OP L702-704. |
| P2-S145 | CONFIRMED | OP L3903-3910, L593, L624; main.py L3084; price_math L124, L127-153, L30-57 (L46-47, L48-57); docstring Raises L141-142. |
| P2-S146 | CONFIRMED | OP L3903-3906 (no try), callers L2940, L3622, L3643 (none in a try); position_helpers L63-67; OP L3875; core/config_loader.py L374-380. A non-finite LTP also passes L3903 (OP L4057-4058 returns +inf) and fails inside the helper's rounding (P2-S199, P2-S200), escaping the same way. Open point 3, section D. |
| P2-S147 | CONFIRMED | price_math L149-150, L56 (floor on the tick grid); ZA L2106-2109 via L555-562; OP L3938-3947, L3908-3910, L3903. KNOWN DEFECT rule (A01 AUDIT 1.6): (a) fails: OP has no check for a computed price of zero (the comment at OP L3898-3900 gives MARKET only for no positive LTP), and the adapter's refusal is a working check; (b) holds (arithmetic under the code's ROUND_FLOOR, certain whenever LTP x (1 - buffer) is below one tick, i.e. an LTP of one tick); (c) not established (whether an instrument trading at one tick can be traded under the committed set-up is A10's and A05's); (d) holds (price_math L120-123: emergency exits "must FILL"). KNOWN DEFECT is not supported; FACT as written. Open point 4, section D. |
| P2-S148 | CONFIRMED | OP L4026-4034, L3903-3907; main.py L3084; ZA L567-569, L1383-1407, L1449-1450; main.py L3018-3022 (offset at L3021). |
| P2-S149 | CORRECTED | Correct fact (label INTERPRETATION unchanged): on the committed wiring OP and the adapter hold the same InstrumentCache object (main.py L2441, set on the single adapter at L2522 and on OP at L3088; the adapter is built once at L2383; no non-test caller of InstrumentCache.reload) and fall back alike (OP L4026-4034; ZA L1383-1407), so the draft's example (one side on 0.05, the other on the instrument's tick) cannot arise. The two ticks differ only for a NaN tick_size, which OP replaces with 0.05 (L4032) and the adapter keeps (ZA L1397, `tick <= 0` is False for NaN), the A05 IN-03 class (ledger L1-062, P3's). Whether a NaN tick ever loaded is UNKNOWN / NOT ESTABLISHED. |
| P2-S150 | CONFIRMED | OP L3927-3947, L662; main.py L3081; ZA L504-505, L531-534, L560-562, L2091-2109, L587, L593-602, L622, L655-661. The list says "include": it does not name BrokerRateLimitError from the acquire at ZA L622 (P2-M05). That None "omits the field" is the adapter's own comment on kiteconnect (ZA L531-534, L650-652), a library outside the admitted repository. |
| P2-S151 | CONFIRMED | INTERPRETATION, runtime UNKNOWN / NOT ESTABLISHED, as labelled; OP L3938-3947 (no EXITING write on failure); KS L93. |
| P2-S152 | CONFIRMED | OP L3908-3910, L3929-3937; ZA L505, L653. That a None market_protection "omits the field on the wire" is the adapter's own comment on kiteconnect (ZA L531-534, L650-652), a library outside the admitted repository; the draft keeps the broker side UNKNOWN / NOT ESTABLISHED. |
| P2-S153 | CONFIRMED | OP L3949-3956, L3958-3960. |
| P2-S154 | CONFIRMED | OP L3962-3999; OM L289-337 (transaction L309, 'PENDING' L324, price to NULL L333). |
| P2-S155 | CONFIRMED | OP L410, L3982, L415-419; _FillEntry defaults L514-518, docstring L488-492; the call L3977-3985 sets none of the defaulted fields. |
| P2-S156 | CONFIRMED | OP L3909, L3992; broker/order_monitor.py L271-276, L284-285 (fallback L316 onward), L289-293; OP L3996. |
| P2-S157 | CONFIRMED | OP L4001-4024 (call L4010-4022); alerts/delivery.py L74-89. |
| P2-S158 | CONFIRMED | OP L3867-3868, L3860-4024. |
| P2-S159 | CONFIRMED | OP L4576-4635 (docstring "Never raises" L4587; adapter lookup L4590-4595; no-adapter L4596-4605; loop L4607-4609; raised L4610-4620; rejected L4622-4630; ok L4631-4635). |
| P2-S160 | CONFIRMED | main.py L3014-3022, L3040-3045; orders/order_protocol_co.py L83; LIM L159; FEE L64-65; OP L662; main.py L3081. |
| P2-S161 | CONFIRMED | ZA L1021-1082 (docstring L1027-1029, paper L1043-1056, acquire L1058, try L1060-1074). The acquire at L1058 can also raise BrokerRateLimitError (P2-M05), likewise caught at OP L4610. |
| P2-S162 | CONFIRMED | OP L2752-2756, L2776-2779, L3698-3702, L3855-3858; the helper returns None (L4580). |
| P2-S163 | CONFIRMED | OP L2741-2744; LIM L601-606, L616-622; OP L3846-3849, L4440; OP L3698-3701 (no filter), L4607-4609. Open point 8, section D. |
| P2-S164 | CONFIRMED | INTERPRETATION, SDK and broker side UNKNOWN / NOT ESTABLISHED, as labelled; ZA L1043-1056, L1058-1074; OP L4622-4630. |
| P2-S165 | CONFIRMED | OP L4576-4635; OP L2784-2804, L3705-3756. |
| P2-S166 | CONFIRMED | INTERPRETATION, occurrence UNKNOWN / NOT ESTABLISHED, as labelled. |
| P2-S167 | CONFIRMED | INTERPRETATION, occurrence UNKNOWN / NOT ESTABLISHED, as labelled; OP L3879-3888. |
| P2-S168 | CONFIRMED | OP L4609; ZA L1024, L504; "variety" does not occur in LIM (grep count 0); OP L3673, L3684, L3835-3840. |
| P2-S169 | CONFIRMED | grep of OP: calls at L2608, L2753, L2776, L3038, L3267, L3698, L3856, L4442. Pointer for P1 (not P2's scope): the call at OP L3267 passes only the id list, while the helper's reason parameter has no default (OP L4576-4580), so that call itself would raise TypeError inside the handler, before the hard kill at L3268. |
| P2-S170 | CONFIRMED | TRM L102-120 (thread L109-111), L129-138, L313; OP L3441-3489, L3541, L3622, L3643, L3698; OP L2940 (P1, pointer). |
| P2-S171 | CONFIRMED | References as cited. Precision on (c): with a double registration a re-queued entry can run twice on one batch (P2-S093, corrected); one queueing still starts one retry. |
| P2-S172 | CONFIRMED | OP L3361-3429, L3536-3586, L3860-4024, L3407-3409; TRM L313; OP L3541. |
| P2-S173 | CONFIRMED | INTERPRETATION, occurrence UNKNOWN / NOT ESTABLISHED, as labelled; OP L2620; ORC L4458-4463 (mark at L4461); OP L3532-3535, L2697-2700, L2769. |
| P2-S174 | CONFIRMED | INTERPRETATION, occurrence UNKNOWN / NOT ESTABLISHED, as labelled; SS L1750-1770. |
| P2-S175 | CONFIRMED | INTERPRETATION, runtime UNKNOWN / NOT ESTABLISHED, as labelled; OP L3886, L3960; KS L93; position_helpers L4-7; OP L3622-3626, L3643-3647. |
| P2-S176 | CONFIRMED | OP L2736, L2769, L2784-2804; TRM L330 (and L348, L356-358 for the other outcomes); OP L3574-3586, L3690-3691, L3705-3756, L3763; P2-S135. |
| P2-S177 | CONFIRMED | OP L650-653; the map is named only in OP (git grep); no restore code. |
| P2-S178 | CONFIRMED | INTERPRETATION, runtime UNKNOWN / NOT ESTABLISHED, A12 pointers, as labelled; ORC L4406 onward. |
| P2-S179 | CONFIRMED | grep: _TERMINAL_ORDER_STATUSES read at OP L2699 and L4261 (the latter outside P2's ranges); SS L1764-1765; OP L3838. |
| P2-S180 | CONFIRMED | grep: the maps are read only at OP L2299 and L2328; OP L425-428 ("LIMIT_TRIPLE" -> "MIS"); OP L2786-2794, L3705-3756, L3977-3985. |
| P2-S181 | CONFIRMED | INTERPRETATION with UNKNOWN / NOT ESTABLISHED, as labelled; OP L2792, L2708-2709; ORC L4458-4463; CL L1931-1932. |
| P2-S182 | CONFIRMED | grep of OP: uses at L1747-1749, L2176-2236, L2488-2491; constructor L575-577, L620-622. |
| P2-S183 | CONFIRMED | CL L2010, L1936; main.py L3143, L3150-3153. |
| P2-S184 | CONFIRMED | (a) to (k) checked: CL L1937-1940, L1942-1961, L346, L351, L357-363, L374-380; TRM L61-68; main.py L3143-3155, L3084, L3021, L2250, L2349, L3061-3087 (no rr_ratio); SYS L487-490, L204, L206, L157-162, L103-104; OP L571, L593, L624, L3905, L450, L469; price_math L27, L124. Precision on (f): the commented example under special_sessions spans SYS L116-122 (L122 is its last line). |
| P2-S185 | CONFIRMED | UNKNOWN / NOT ESTABLISHED is the right label. |
| P2-S186 | CONFIRMED | main.py L3084, L3021; OP L593. |
| P2-S187 | CONFIRMED | TRM L109-111; data/live_feed.py L602-618 (quoted words L604); main.py L4080. The list of exceptions that leave the callback omits the exit retry's own store reads (P2-M01). |
| P2-S188 | CONFIRMED | INTERPRETATION, occurrence UNKNOWN / NOT ESTABLISHED, as labelled; OP L3455-3489, L3510-3520 (no timer anywhere in OP for the map). Open point 6, section D. |
| P2-S189 | CONFIRMED | OP L3407-3409; data/live_feed.py L225-227, L593-606; OP L3444-3446. |
| P2-S190 | CONFIRMED | TRM L98, L262-267; OP L651, L647; SS L506-541; data/live_feed.py L218, L593-596. Precision: P2's calls also take the feed's lock in subscribe (data/live_feed.py L181-183, from OP L3404) and the order monitor's lock in track (broker/order_monitor.py L289, from OP L2795, L3717, L3738, L3986); the adapter's internal locks are A04's. Neither is held across a broker call by OP. |
| P2-S191 | CONFIRMED | INTERPRETATION, as labelled. |
| P2-S192 | CONFIRMED | main.py L3977; OP L650-653, L3387, L3485, L3595 (grep), L773. |
| P2-S193 | CORRECTED | (c) is incomplete: the exit retry's store reads, get_trade_for_tgt_retry (OP L3523) and get_sl_order_for_trade (OP L3536), are outside any try; an exception there also escapes to the feed (data/live_feed.py L605-618) after the entry was deleted from the map (OP L3485), with no attempt, no emergency exit and no hard kill (P2-M01). The rest of (a) to (e) is right as cited. Label FACT unchanged. |
| P2-S194 | CONFIRMED | INTERPRETATION with UNKNOWN / NOT ESTABLISHED, as labelled. |
| P2-S195 | CONFIRMED | price_math L113-116; ZA L567-569, L1449-1450, L675; LIM L616-622; OP L2748, L2766, L2795-2804. |
| P2-S196 | CONFIRMED | price_math L116; OP L2713-2724, L2733-2734, L3565-3586; LIM L559-577 and price_math L335-339 (a band clamp refuses a price of 0 or less). Pointer: on the exit retry with no band, a TGT of 0 or less reaches the adapter's ValueError (ZA L2106-2109) after the SL was placed (LIM L465-490 catches only BrokerError), which is P2-M04's case rather than an SL-only result. |
| P2-S197 | CONFIRMED | OP L3974, L4018; ZA L567-569; OM L333. |
| P2-S198 | CONFIRMED | OP L2683-2685, L3560; position_helpers L41, L63; OP L3889; ZA L2097-2100. |
| P2-S199 | CONFIRMED | OP L4057-4058, L3903-3906; price_math L48-57. |
| P2-S200 | CONFIRMED | INTERPRETATION is the right label (language rules); occurrence UNKNOWN / NOT ESTABLISHED. |
| P2-S201 | CONFIRMED | OP L236 (import), L3394, L3510-3520; core/time_authority.py L58-59, L94-99. |
| P2-S202 | CONFIRMED | LIM L560; OP L2715, L2720, L3565, L3570. |
| P2-S203 | CORRECTED | Wrong line, as at P2-S060: orders/price_math.py L321 is a blank docstring line; clamp_exit_into_band (def L284) states the direction contract at L326 ("LONG"/"SHORT" (or "BUY"/"SELL")) and applies _is_long(direction) at L333. The rest is right: price_math L100-116, L79-81; OP L4153-4178, L571; LIM L564-577. Label FACT unchanged. |
| P2-S204 | CONFIRMED | OP L2706-2734, L3559-3586. |
| P2-S205 | CONFIRMED | core/exceptions.py L158, L243, L261, L284. Precision: on the exit retry a BrokerError on the TGT leg (a 429 included) is caught inside LIM (L475-490) and becomes the SL-only result of P2-S113 to P2-S115, not an exception at OP L3587; the limiter's own BrokerRateLimitError is P2-M05. |
| P2-S206 | CONFIRMED | UNKNOWN / NOT ESTABLISHED is the right label; each item points to the statement where it arises. |
| P2-S207 | CONFIRMED | HISTORICAL; OP L3870-3872, L151-155 (quoted words L152-155), L3758-3762. |
| P2-S208 | CORRECTED | Point 18 repeats the over-general reading corrected at P2-S141: only a non-dict payload, a missing or empty "net" list and rows lacking a quantity or the matching tradingsymbol read as flat; other malformed payloads raise at ZA L1277-1288 and give the fallback. Point 12 carries P2-S114's label (its TypeError step is INTERPRETATION). The other 27 points match their statements and lines. Label FACT (an index) unchanged. |
| P2-S209 | CORRECTED | (j): FEE's DELIVERY gate is FEE L151-177 with its comment L146-150 (ledger Revision 2, FH-08), not L150-175. The rest is right: main.py L3143-3155, L3014-3045, L3061-3088, L2250, L3977, L4080, L4252-4277; SS L506-541, L1468-1508, L1639-1770; core/schema.sql L291-300; OM L289-391; the ZA ranges in (d); R-10 is A04 RD-05, allocated to P4 (ledger L1171; part plan L404); data/live_feed.py L211-244, L593-618; core/instrument_cache.py L223-236, L278-285; OP L1076-1077, L4436-4446; ORC L1500, L4406-4470; KS L93, L510-526, L690-754. |
| P2-S210 | CONFIRMED | SS L1658-1685; OP L3817-3829, L2769, L3690-3691, L3965-3975, L2784-2804, L3705-3756, L3976-3995, L3386-3395. Precision for P7's map: P2's calls also reach trades.exits_verified and exits_verify_detail through _finalize_cnc_gtt (OP L3653 -> L2546-2553) and _verify_exits_placed (OP L3763; docstring L4225-4229), whose bodies are P5's and P1's (OM L272-284). |

## B. MISSED items

STATUS: DONE (five items, P2-M01 to P2-M05; each is in P2's scope and absent from the draft)

- P2-M01 [FACT; occurrence UNKNOWN / NOT ESTABLISHED] (FH-24) The exit retry's two store reads are outside any try:
  get_trade_for_tgt_retry (OP L3523; SS L1701-1729) and get_sl_order_for_trade (OP L3536; SS L1750-1770). Both run
  through StateStore.fetch_one (SS L564-574), which catches nothing. An exception from either leaves
  _retry_limit_triple_exits before retry_count is incremented (OP L3544) and before any placement, re-queue, emergency
  exit or hard kill; it then leaves _on_ltp_tick_for_retry (no handler, OP L3431-3489) and is logged CRITICAL by the
  feed (data/live_feed.py L605-618). The entry was already deleted from the map (OP L3485), so it is not retried, and
  the batch's remaining collected entries (OP L3486-3489), also deleted, are not attempted. Nothing is written to the
  store. The draft gives the reads without this path (P2-S100, P2-S101) and lists the escapes from the mapping loop,
  OP L3541 and OP L3664 but not these two (P2-S187, P2-S193 (c), corrected in section A). Whether such a read error
  occurs at runtime is UNKNOWN / NOT ESTABLISHED. KNOWN DEFECT rule: (a) fails (no handler for the case on the path:
  an omission, C10e); not supported.
- P2-M02 [FACT; INTERPRETATION; reachability UNKNOWN / NOT ESTABLISHED] (FH-19; the gate itself is FH-08, P5) The
  TGT-only route bypasses FEE's DELIVERY gate. FEE.place_deferred_exits sends intent DELIVERY to the GTT placer when
  one is wired (FEE L151-177), and its comment calls that "the SINGLE centralized gate — all order_placer call sites
  (full / partial / retry) flow through here" (FEE L146-150). FEE.place_deferred_tgt_only (FEE L213-236), called by
  retry_tgt_for_trade (OP L2736-2740), goes straight to LIM.place_tgt_only (FEE L232-236) with no intent test. The
  intent comes from the ENTRY order's product (OP L2708-2709, map from core/constants.py L5-10: CNC and NRML ->
  DELIVERY), so for such a trade the retried TGT would be a day LIMIT order (LIM L527-622) for which the adapter
  resolves DELIVERY to "CNC" (ZA L587; SYS L157-162) and which passes the delivery lock at the committed
  delivery_enabled true and force_intraday_only false (ZA L579-584, L593; SYS L142, L155; main.py L2406, L2410), not a
  leg of the GTT. Reachability: retry_tgt_for_trade needs a non-terminal SL row first (guard 1, OP L2687-2695), and the
  GTT path writes no day-leg order rows (_finalize_cnc_gtt docstring, OP L2532-2537), so a DELIVERY trade reaches the
  placement only if another writer gives it an SL row and the needs_tgt_retry flag (for example the reconciler's
  recovery adoption, ORC L4458-4463, whose SL comes from G5b: A12's). Whether that happens is UNKNOWN / NOT ESTABLISHED
  (the subject of SQ-1). Whether "retry" in the FEE comment means only the exit retry, which does pass the gate (OP
  L3574-3586), is INTERPRETATION. The draft says the TGT-only chain has no protocol test (P2-S057, P2-S181) but not that
  it has no DELIVERY gate. KNOWN DEFECT rule: (a) fails (a requirement the route omits, C10e); not supported.
- P2-M03 [FACT; INTERPRETATION] (FH-22 to FH-24) In paper mode the exit-retry queue is never serviced. main.py builds
  the feed with paper_mode=is_paper (main.py L2934); connect() returns before it starts the consumer thread in paper
  mode (data/live_feed.py L136-140), and the consumer health check returns while no consumer thread exists (L635-636),
  so no registered callback, _on_ltp_tick_for_retry included (registered at OP L3408), is ever called. An entry queued
  in paper mode would stay in the map with no attempt, stale drop, escalation or further log. The adapter's own paper
  order branch (ZA L608-619; _paper_place_order ZA L2139-2200) contains no raise, so it gives OP no LTP-validation
  error to queue; whether another paper-mode path can queue one (for example the GTT placer behind the DELIVERY gate,
  P5's) was not examined. The draft records paper-mode behaviour for the manager (P2-S004), the emergency exit's quote
  (P2-S143) and the cancel (P2-S161, P2-S164), but not for the exit retry (P2-S083 to P2-S106).
- P2-M04 [FACT; INTERPRETATION; occurrence UNKNOWN / NOT ESTABLISHED] (FH-24, FH-28, FH-29; LIM's leg handling is P1's,
  FH-10) On the exit retry, an exception other than BrokerError from the TGT placement leaves LIM.place_exits with the
  SL already live: LIM catches only BrokerError around the TGT place_order (LIM L465-490), after the SL was placed (LIM
  L381-414). Two such exceptions can arise: the adapter's ValueError for a LIMIT price of 0 or less (ZA L2106-2109,
  raised before the paper branch and the limiter, ZA L555-562), because the exit retry computes the TGT with no
  positivity test (OP L3563-3586; compare retry_tgt_for_trade OP L2723, L2733-2734) and LIM's band clamp, which turns
  such a price into an SL-only result, runs only when a band is available (LIM L319-356, L452-463; price_math
  L335-339); and RateLimitAbortedError from the acquire outside the adapter's try (ZA L622; broker/rate_limiter.py
  L236-244) when the shutdown event is set while the TGT leg waits for a token. Neither is an LTP-validation error (OP
  L3341-3359), so OP takes the non-LTP branch: CRITICAL, _emergency_market_exit and the hard kill (OP L3587,
  L3629-3648). The live SL has no orders row (rows are written only at OP L3690-3691, after a normal return) and no
  fill-map entry, so the emergency exit's resting-exit cancel, which reads only the orders table (OP L3831-3858), does
  not cancel it, although its comment gives the purpose as stopping resting SL/TGT that "survive as orphans that later
  re-fire into a naked position" (OP L3877-3879); the closing order is then placed (OP L3927-3947). Whether the hard
  kill's own cancellation reaches that SL is A13's. The draft gives the non-LTP branch (P2-S105) and the band clamp's
  refusal (P2-S196) but not this path with a live, unrecorded SL. KNOWN DEFECT rule for the resting-exit cancel: (a)
  holds (it is the mechanism for resting legs before an emergency flatten, OP L3832-3833, L3877-3879); (b) holds (an SL
  with no orders row is never selected); (c) not established (the case needs a TGT of 0 or less with no band, or a
  shutdown abort between the legs); (d) fails (its docstring calls the cancel "Best-effort", L3833). Not supported.
- P2-M05 [FACT; occurrence UNKNOWN / NOT ESTABLISHED] (FH-17, FH-20, FH-24, FH-29; the adapter and limiter are A04's)
  The rate limiter's acquire also raises BrokerRateLimitError, for a request above the bucket's capacity or when
  max_wait_sec passes without a token (broker/rate_limiter.py L181-184, L190-199, L214-223). It is a BrokerError
  (core/exceptions.py L243) raised locally, before any broker call, from the acquires outside the adapter's try that
  P2's paths reach: place_order ZA L622, cancel_order ZA L1058, get_positions ZA L1266, get_quote_raw ZA L1818. The
  draft names only RateLimitAbortedError from these acquires (P2-S065, P2-S140, P2-S150, P2-S161) and treats
  BrokerRateLimitError only as a broker-429 class (P2-S205). On P2's paths: the TGT-only placement catches it and
  returns placed=False, outcome "failed" (LIM L579-599; OP L2741-2744); on the exit retry the SL leg's handler re-raises
  it (LIM L392-408) and, its text holding neither keyword, the classifier rejects it (OP L3345-3357), so the non-LTP
  branch runs (OP L3629-3648), while a TGT-leg one is caught (LIM L475-490) and gives the SL-only result of P2-S113 to
  P2-S115; the emergency exit's place_order treats it as a failed order and returns False (OP L3938-3947); a cancel logs
  "cancel_raised" (OP L4610-4620); the positions read gives the fallback side and qty (position_helpers L43-45,
  L62-63); the LTP read gives None and the MARKET branch (OP L4059-4064, L3908-3910). Whether the limiter waits past
  max_wait_sec at runtime is UNKNOWN / NOT ESTABLISHED.

## C. Inherited items and M1 records

STATUS: DONE (16 L1/L2 items, 6 M1 records, 1 M2 pointer; one field discrepancy, L1-090; line references are Revision 1's)

### C.1 Basis and completeness
- Ledger Revision 2 (header). P2's allocation: part plan Revision 1, P2 section (L152-165), annex 2 (L386-396) and
  annex 3 (L399-418), with Revision 2's corrected L3 ranges (ledger L14-17).
- L1/L2: Revision 2 gives P2 a bracket on 16 items (receiving-side questions at ledger L91, L126, L161, L224, L399,
  L672, L714, L756, L763, L777, L784, L799, L806, L813, L848, L855): the 11 primary items of the part plan (L164-165)
  and five added-side items ([P4, P2] L1-011, L1-045; [P5, P2] L1-084; [P1, P2] L1-097, L1-099). The draft lists
  exactly these 16 (draft section 11.1, 11.2): none missing, none extra.
- M1: annex 3 gives P2 four primary records, R-09, R-21, R-28, R-29 ("P2 4", L413), and two added sides, R-38 ("P6
  (P2)") and R-49 ("P5 (P1, P2 cite the carve-out calls)"); M2: A04 OA-07 to P2 (L417). The draft lists exactly these
  (section 11.3, 11.4).
- Each item's ID and topic exist in Revision 2 as the draft states them. Owner, classification, status and treatment
  were compared field by field (whitespace-normalised) with the draft's copies; where Revision 2 was checked against the
  register it cites (algocore_system doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/AUDIT_FINDINGS_REGISTER_2026-11-06.md,
  split on unescaped pipes), the register agrees with Revision 2: GA-02 (AFR L1748) and OA-16 (AFR L780).
- The draft reclassifies nothing: no statement carries ISSUE, MATCH or KNOWN DEFECT (provisional) (draft L6-11,
  L1162-1163, L1279-1280).

### C.2 Item by item (Revision 2 line, with the draft's "ledger" line in brackets)
| Item | Rev 2 (draft) | ID, topic | Owner / classification / status / treatment against Revision 2 | A11-side facts: statements and section A verdicts |
|---|---|---|---|---|
| L1-001 A01 C11 | L86 (L74) | exists, A01 | unchanged | P2-S011 to P2-S019, P2-S184 (f): CONFIRMED |
| L1-006 A01 B-36 | L121 (L109) | exists, A01 | unchanged | P2-S014, P2-S020, P2-S201: CONFIRMED |
| L1-020 A03 P-05 | L219 (L207) | exists, A03 | unchanged | P2-S030 to P2-S037: CONFIRMED |
| L1-090 A09 GA-02 | L709 (L697) | exists, A09 | owner unchanged; classification, status and treatment NOT Revision 2's: C.3 (1) | P2-S034, P2-S035, P2-S038, P2-S039, P2-S127, P2-S153: CONFIRMED |
| L1-096 A10 AL-09 | L751 (L739) | exists, A10 | unchanged | P2-S032, P2-S033, P2-S104 to P2-S108, P2-S119 to P2-S124, P2-S134, P2-S146, P2-S150, P2-S151, P2-S188: CONFIRMED. Related OIR A10-40: Rev 2 L1090 (draft L1078), cited only |
| L1-100 A10 AX-09 | L779 (L767) | exists, A10 | unchanged (MATCH; n/a; n/a) | P2-S079, P2-S090, P2-S092, P2-S190: CONFIRMED |
| L2-01 A05 IN-07 | L794 (L782) | exists, A05 | unchanged | P2-S085 to P2-S087: CONFIRMED; KNOWN DEFECT not supported (section A, section D point 5) |
| L2-02 A04 PR-10 | L801 (L789) | exists, A04 | unchanged | P2-S137 to P2-S139: CONFIRMED |
| L2-03 A04 PR-11 | L808 (L796) | exists, A04 | unchanged | P2-S140 CORRECTED (`except Exception`; BrokerRateLimitError; parse errors after the adapter's try); P2-S141 CORRECTED (which payloads read as flat); P2-S142 CONFIRMED |
| L2-08 A05 LF-13 | L843 (L831) | exists, A05 | unchanged | P2-S090 to P2-S092, P2-S189: CONFIRMED; P2-S093 CORRECTED (an entry re-queued by the first registration can fire twice in one batch) |
| L2-09 A05 LF-17 | L850 (L838) | exists, A05 | unchanged | P2-S084, P2-S088, P2-S089: CONFIRMED |
| L1-011 A02 K-07 [P4, P2] | L156 (L144) | exists, A02 | unchanged | P2-S145, P2-S148, P2-S184 (g) (h), P2-S186: CONFIRMED |
| L1-045 A04 CS-10 [P4, P2] | L394 (L382) | exists, A04 | unchanged | P2-S144, P2-S145, P2-S148: CONFIRMED; P2-S149 CORRECTED (one shared InstrumentCache; OP and the adapter differ only for a NaN tick) |
| L1-084 A09 PD-05 [P5, P2] | L667 (L655) | exists, A09 | unchanged (the "(…)" in its classification is the ledger's own, L669) | P2-S145 to P2-S147, P2-S197: CONFIRMED; KNOWN DEFECT not supported at P2-S147 |
| L1-097 A10 AL-15 [P1, P2] | L758 (L746) | exists, A10 | unchanged (MATCH; n/a; n/a) | P2-S011 to P2-S013, P2-S125, P2-S126, P2-S172: CONFIRMED |
| L1-099 A10 AL-20 [P1, P2] | L772 (L760) | exists, A10 | unchanged (MATCH; n/a; n/a) | P2-S061, P2-S062, P2-S067, P2-S073, P2-S102, P2-S117, P2-S195, P2-S202, P2-S204: CONFIRMED; P2-S060 and P2-S203 CORRECTED (price_math L321 is blank; the contract is at L326 and L333) |
| M1 R-09 A04 OA-16 | L1167 (L1155) | exists, A04 (record L2283; AFR L780) | "ISSUE; FACT; INTERPRETATION; OPEN QUESTION / AGREED" and owner text unchanged (the AFR row agrees); P2 first (P3, P4), as annex 3 | P2-S150, P2-S152: CONFIRMED ("omits the field" rests on the adapter's comment on kiteconnect, ZA L531-534, L650-652). Related OIR A04-17: Rev 2 L1005 (draft L993), cited only, as M3 provides (Rev 2 L1110-1112) |
| M1 R-21 A02 K-59 | L1217 (L1205) | exists, A02 | "MATCH (AUDIT table; not in AFR)", "`tgt_retry` (L486; 4)", owner "A11": unchanged | P2-S001 to P2-S003, P2-S183, P2-S184 (a) to (d): CONFIRMED; P2-S027 CORRECTED (CL L1934 and L1940, not L1938) |
| M1 R-28 A03 P-36 | L1245 (L1233) | exists, A03 | unchanged | P2-S021, P2-S048 to P2-S051, P2-S100, P2-S101, P2-S179: CONFIRMED (P2-S100 and P2-S101 omit the reads' exception path: P2-M01). Related OIR A03-33 Rev 2 L980 (draft L968) and A03-34 Rev 2 L985 (draft L973): cited only, as M3 provides |
| M1 R-29 A03 P-37 | L1249 (L1237) | exists, A03 | unchanged | P2-S024, P2-S030 to P2-S034: CONFIRMED |
| M1 R-38 A04 RD-34 (P6 first) | L1285 (L1273) | exists, A04 | unchanged | P2-S143: CONFIRMED |
| M1 R-49 A09 PD-19 (P5 first) | L1329 (L1317) | exists, A09 | classification and status unchanged; owner text quoted with the draft's own "(…)" for Revision 2's "(the GTT helper's "Raises" is complete, unlike PD-04's and PD-05's)": C.3 (3) | P2-S054, P2-S195, P2-S202, P2-S204: CONFIRMED; P2-S103 CORRECTED (FEE L179-180; DELIVERY gate L151-177, Rev 2 FH-08); P2-S203 CORRECTED (price_math L326, L333) |
| M2 A04 OA-07 | L1105-1106 (draft "M2, L1092-1094") | in M2 (Rev 2 L1104-1109); P2's pointer (annex 3 L417) | quoted words match Rev 2 L1105-1106 | P2-S065, P2-S105, P2-S150, P2-S161, P2-S205: CONFIRMED; P2-S193 CORRECTED; the limiter's own BrokerRateLimitError is P2-M05 |

### C.3 Discrepancies
1. L1-090 (draft L1180-1185): the draft's classification, status and treatment are not Revision 2's. Revision 2
   (L711-712): Classification "UNKNOWN / NOT ESTABLISHED, with MATCH parts. FACT; HISTORICAL; INTERPRETATION. UNKNOWN
   parts (a) to (f): no source states which P&L, which day key, w…"; Status "UNKNOWN / NOT ESTABLISHED (no
   treatment)"; Treatment "None (UNKNOWN / NOT ESTABLISHED items receive no treatment)". The register agrees (AFR
   L1748). The draft's three values are three other cells of that AFR row (the evidence cell "FACT (re-read): …", the
   discussion cell "07-Dec-2026, A09 issue discussion batch 1 …" and the cell "not established. (AUDIT line 3395)"):
   the Revision 1 field shift that Revision 2 corrects (ledger L9-13). The owner text matches. The three fields must be
   replaced by Revision 2's; no A11-side statement rests on them (the six statements cite only the code).
2. Line references: every "ledger Lnnn" in the draft (section 11; the OIR entries; FH-35 "L909-912" and FH-36
   "L913-916" at draft L974 and L1140; M2 "L1092-1094" at draft L1262) is a Revision 1 line number, 12 below Revision 2's (for
   example L1-001 L74 against L86, R-09 L1155 against L1167, FH-36 L913-916 against L925-928). Section 11's STATUS says
   the fields were copied from "Revision 1" (draft L1161). Apart from L1-090, the copied fields are the same in
   Revision 2; the line numbers should be Revision 2's.
3. R-49 (draft L1255-1258): the owner text replaces a parenthesis with "(…)", while section 11's STATUS says a "…" is
   the ledger's own truncation (draft L1161-1162). Minor; no field changes.

### C.4 L3 rows as P2 uses them (Revision 2, section 4)
- FH-08: Revision 2 corrects the DELIVERY branch to FEE L151-177 with its comment L146-150; the draft still gives
  FEE L150-175 and the routing at FEE L178-179 (actual L179-180) at P2-S103 and P2-S209 (j) (draft L516, L1381):
  corrected in section A.
- FH-11: Revision 2 keeps "TgtOnlyResult LIM:113-133"; the dataclass is LIM L112-128 (decorator L112, class L113,
  fields L121-128; L129-133 are blank lines and the "Helpers" banner). The draft follows the ledger (P2-S064,
  corrected; draft L240). The over-extension is the ledger's own.
- FH-21: OP L453-472 (decorator L453, class L454, fields L463-472) as Revision 2 corrects it (ledger L16-17); the
  draft uses this range (P2-S077; draft L377). Open point 9.
- FH-24: Revision 2 gives OP:3491-3778; the body ends at L3776 (L3777 blank, L3778 a separator comment). The draft's
  L3491-3777 is equivalent.
- FH-35 (Rev 2 L921-924) and FH-36 (Rev 2 L925-928): quoted right; line numbers Revision 1's (C.3 (2)). The FH-36
  calls the draft cites (LIM L560; OP L2715, L2720, L3565, L3570) are the row's (calc_tgt_price OP L2715, L3565;
  _resolve_fill_rr OP L2720, L3570) and annex 2's P2 list (LIM L560; OP L3565, L2715).
- FH-12, FH-14 (caller OP L3763), FH-17 (calls OP L2753, L2776, L3698, L3856), FH-18 to FH-20, FH-22, FH-23 and FH-25
  to FH-29: the draft's ranges match Revision 2.

## D. Writer's open points

STATUS: DONE (points 1 to 9 and the facts cited for SQ-1 and SQ-2)

- D1. Point 1 (P2-S113 to P2-S115; exit-retry SL-only result -> insert raises -> cancel and hard kill): CONFIRMED, each
  step at the baseline; the TypeError step is INTERPRETATION (P2-S114, label corrected in section A). (1) LIM.place_exits
  returns _partial_sl_only() (LIM L433-446: tgt_broker_order_id None, tgt_price None, tgt_placed False) at L463 (TGT
  unplaceable), L490 (BrokerError on the TGT) and L502 (empty TGT id). (2) FEE returns it unchanged (FEE L205-211).
  (3) The exit retry tests is_gtt only (OP L3650-3654); OP's only tgt_placed test is P1's L2961. (4) It builds two
  OrderInsertSpec rows (OP L3666-3688), the TGT one with broker_order_id None (L3679) and price None (L3686);
  OrderInsertSpec is a frozen dataclass with no validation, price typed float (OM L66-83, L81). (5) insert_orders_atomic
  opens the store transaction (OM L361) and executes the SL row first; building the TGT row's parameters evaluates
  `spec.price if spec.price > 0 else None` (OM L387), which for None raises TypeError in Python 3 (INTERPRETATION).
  (6) The store rolls back and re-raises (SS L531, L536, L541), so the SL row is not kept. (7) OP catches it (OP L3692):
  CRITICAL "exit_retry_persist_failed", a cancel of [SL id, None] (L3698-3701) and the hard kill (L3702); no emergency
  exit on this path. (8) P1's first-placement path instead keeps the SL and owes the TGT to the manager (OP L2955-2975).
  The live SL is cancelled, leaving the position to the hard kill (A13's). KNOWN DEFECT rule: (a) fails (no SL-only
  branch on the exit retry: a requirement the path omits, C10e); (b), (c), (d) hold; not supported. The labels as
  written (INTERPRETATION, occurrence UNKNOWN / NOT ESTABLISHED, at P2-S115) stand. A TGT-leg BrokerRateLimitError also
  leads here (P2-M05).
- D2. Point 2 (P2-S011 to P2-S013; TRM's kill guard): CONFIRMED. TRM L272-278 calls self._kill_switch.is_active() with
  no intent, inside `try ... except Exception: pass` ("fail-open", L277-278). KS.is_active defaults to "entry" (KS
  L510), which is True for SOFT_KILL or HARD_KILL (L519-520); "exit" would be True only for HARD_KILL (L521-522;
  docstring L514-516). So the cycle is skipped under SOFT_KILL as well as HARD_KILL, and a read error lets the cycle
  run. The module docstring's reason, "a flatten is in progress" (TRM L29-30), fits HARD_KILL only (P2-S013,
  INTERPRETATION, right). KNOWN DEFECT rule: (a) holds (the guard is the mechanism for an active kill); (b) fails (it
  does what it is coded to do in every state); (c) holds (a soft kill can be set, for example by the feed's failed
  consumer restart, data/live_feed.py L659-663); (d) fails (TRM L272, "never place TGTs while a kill/flatten is in
  progress", covers a soft kill); not supported.
- D3. Point 3 (P2-S146; marketable_limit_price outside any try): CONFIRMED. The call (OP L3904-3906) has no try in
  _emergency_market_exit (L3860-4024), and each of its three callers calls it outside any try, with the hard kill after
  it: L2940 (inside P1's except handler opened at L2909; hard kill L2944), L3622 (L3626) and L3643 (L3647). A raise
  leaves the emergency exit before the order and the caller before the hard kill; on the exit retry it then reaches
  the feed (P2-S187) and drops the batch's remaining entries (D6). The helper's three ValueError conditions (price_math
  L141-153) are not met from this call site on the committed wiring: ltp > 0 is tested (OP L3903); the side is "SELL"
  or "BUY" (position_helpers L63-67; fallback OP L3875); the buffer is validated to [0, 0.10) (CL L374-380; committed
  0.01, SYS L206; wired main.py L3084). A non-finite LTP does pass L3903 (_fetch_ltp's float() result is only tested
  for > 0, OP L4057-4058) and fails inside round_to_tick's Decimal arithmetic (price_math L48-56; the exception class
  is INTERPRETATION, P2-S199, P2-S200), escaping the same way.
- D4. Point 4 (P2-S147; a SELL near one tick priced 0.0): CONFIRMED. With tick 0.05 and the committed buffer 0.01, an
  LTP of 0.05 gives round_to_tick(0.0495, 0.05, "down") (price_math L149-150): 0.0495 / 0.05 = 0.99, ROUND_FLOOR to 0,
  times 0.05 = 0.0 (L48-56; FACT under the code's explicit rounding). OP sends a LIMIT at 0.0 (OP L3904-3907); the
  adapter raises ValueError for a LIMIT price of 0 or less (ZA L2106-2109) in _validate_place_order (ZA L560), before
  the tick snap and the limiter; OP treats it as a failed order, CRITICAL and False (OP L3938-3947). MARKET is chosen
  only when no positive LTP is read (OP L3903, L3908-3910); nothing retries or falls back after the refusal, and the
  callers fire the hard kill regardless of the result (OP L2944, L3626, L3647). For these values only an LTP of 0.05
  gives 0.0 (0.10 gives 0.05); a BUY exit rounds up and never gives 0. KNOWN DEFECT rule: (a) fails (OP has no check of
  the computed price; the adapter's refusal works as designed), (b) holds, (c) not established (whether a one-tick
  instrument can be traded under the committed set-up is A05's and A10's), (d) holds (price_math L119-123: emergency
  exits "must FILL"); not supported.
- D5. Point 5 (P2-S085 to P2-S087; get_by_symbol raises and blocks every pending exit retry): CONFIRMED.
  InstrumentCache.get_by_symbol raises InstrumentNotFoundError for a symbol not in the cache and never returns None
  (core/instrument_cache.py L223-236, raise L231-235). An entry for such a symbol is still queued: _add_to_exit_retry
  adds it before subscribing (OP L3386-3395) and its subscribe handler only logs (L3398-3429). On every batch the tick
  handler maps every pending entry's symbol under the lock before reading any tick (OP L3444-3453); the unknown one
  raises (the `if row is not None` at L3452 can never skip it) out of the handler, which has no try (L3431-3489), to
  the feed's catch (data/live_feed.py L605-618). No entry fires; the unknown entry is never removed (the only removers,
  L3485 and the TTL test L3511-3520, are reached only after the mapping loop), so the same raise recurs on every batch
  for the life of the process. The cache is loaded once (main.py L2441) and has no non-test reload caller (git grep),
  so the symbol cannot appear later. KNOWN DEFECT rule as in section A (P2-S085, P2-S086): (c) not established (whether
  a traded symbol can be absent from the cache is A05's and A10's); not supported.
- D6. Point 6 (P2-S097, P2-S099, P2-S188; stale drop only on a tick; collected entries lost): CONFIRMED, both parts.
  (a) The TTL test (OP L3510-3520) is inside _retry_limit_triple_exits, whose only non-test caller is OP L3489 in the
  tick handler, which the feed's consumer calls per batch (data/live_feed.py L602-606); an entry fires only for a tick
  with LTP > 0 for its symbol (OP L3455-3460). Nothing else reads the map on a timer (every access: OP L650, L3387,
  L3445-3485, L3595), so an entry whose symbol gets no such tick is never tested or dropped (in paper mode no batch is
  dispatched at all: P2-M03). (b) Entries are deleted as they are collected (OP L3485-3486) and run after the lock is
  released, with no try (L3488-3489); an exception from one run (D3; P2-M01; OP L3541, L3664) ends the loop, and the
  remaining collected entries, already deleted, are never attempted and leave no trace beyond the feed's CRITICAL line.
  An exception in the mapping loop (D5) comes before any deletion and loses nothing (the entries stay, unfired).
  P2-S188's INTERPRETATION label is right.
- D7. Point 7 (P2-S141, P2-S142; empty or malformed positions payload reads as flat): CORRECTED in part (P2-S141,
  section A). The read-failure half is right: a raise gives None (position_helpers L43-45) and the fallback side and
  qty (L62-63), so the order is placed. The "malformed reads as flat" half is too general. Flat (net 0 -> (None, 0),
  L68): a payload that is not a dict or has no "net" key (ZA L1277 gives []), an empty "net" list, rows whose quantity
  is missing or 0 (filtered at ZA L1287), and rows for other tradingsymbols (position_helpers L39-41). Fallback, the
  order placed: a "net" value that is None or not iterable, a row that is not a dict, a non-numeric quantity or
  average_price, which raise in ZA L1278-1288, after the adapter's try (L1268-1271), and reach the helper's
  `except Exception` (L43). P2-S142 is CONFIRMED: on a flat reading OP logs CRITICAL "emergency_exit_skipped_already_flat",
  marks the trade EXITING and returns True with no order (OP L3889-3895), after the resting-exit cancel has run (L3879).
  Occurrence UNKNOWN / NOT ESTABLISHED, as labelled.
- D8. Point 8 (P2-S163, P2-S164; a None id can reach the adapter's cancel): CONFIRMED. P2's four calls of
  _cancel_broker_orders: OP L2753 and L2776 pass the TGT id of a placed=True result, never empty (LIM L601-606,
  L616-622); L3856 passes ids filtered by `if r["order_id"]` (L3846-3849); L3698-3701 passes [legs.sl_broker_order_id,
  legs.tgt_broker_order_id], where the TGT id is None for the SL-only result (D1). A10's call at OP L4442 is filtered
  (L4440). The helper passes each id as given (OP L4607-4609); ZA cancel_order has no id check: paper mode reports
  success for any id (ZA L1043-1056), live acquires a token (L1058) and calls the SDK inside its try (L1060-1074), a
  failure giving success False and OP's "cancel_rejected" CRITICAL (OP L4622-4630). The SDK's and the broker's handling
  of None are UNKNOWN / NOT ESTABLISHED, as P2-S164 labels them.
- D9. Point 9 (FH-21, _ExitRetryParams at OP L453-472): CONFIRMED. OP L453 `@dataclass`, L454 the class, L455-462 the
  docstring, L463-472 the fields (MAX_RETRIES L469, enqueued_at L472); L473-474 blank; L475-477 the next banner.
  Revision 2 corrects FH-21 to the same range (ledger L16-17); the part plan's "L454 to L477" (part plan L156) is
  superseded by it.
- SQ-1 (facts only; the scope question is not answered): right. ORC L4458-4463 sets needs_tgt_retry (L4461, in a try
  that only logs a WARNING, L4460-4463) with no protocol test; nor is there one earlier in _recovery_adopt_filled (ORC
  L4406-4457: the product is read at L4417 and only passed on, L4431, L4455). OP derives the intent from the ENTRY
  product (OP L2708-2709) and writes the retried TGT's fill-map entry as "LIMIT_TRIPLE" (OP L2792). P2-S057, P2-S074
  and P2-S181 are CONFIRMED. Facts bearing on it that the draft does not cite: guard 1 needs a non-terminal SL row (OP
  L2687-2695), the GTT path writes none (OP L2532-2537), the ORC comment says the SL "comes from G5b THIS cycle" (ORC
  L4458-4459), and the TGT-only route has no DELIVERY gate (P2-M02).
- SQ-2 (facts only): right. The H-3 comment names "a G5b recovery SL placed while this retry waited for a tick" (OP
  L3532-3535); the SL check is get_sl_order_for_trade (OP L3536), a SELECT on the orders table only (SS L1750-1770).
  P2-S174 is CONFIRMED.

## E. Summary counts

STATUS: DONE

- Statements checked: 210 (P2-S001 to P2-S210, one row each, no gap or duplicate).
- CONFIRMED 194; CORRECTED 16; NOT SUPPORTED 0; OUT OF SCOPE 0.
- CORRECTED by kind: line or range only 6 (P2-S027, P2-S060, P2-S064, P2-S103, P2-S203, P2-S209); fact 8 (P2-S044,
  P2-S093, P2-S129, P2-S140, P2-S141, P2-S149, P2-S193, P2-S208, the last also carrying P2-S114's label); label only 2
  (P2-S026, P2-S114: a language-semantics clause in a FACT statement is INTERPRETATION, as the draft itself labels
  P2-S092 and P2-S200).
- Labels: no runtime claim needed UNKNOWN / NOT ESTABLISHED in place of FACT; no INTERPRETATION was labelled FACT apart
  from the two clauses above. The draft's own counts (FACT 170, INTERPRETATION 35, HISTORICAL 3, UNKNOWN / NOT
  ESTABLISHED 2; draft L9-11) are right as tagged. No statement carries KNOWN DEFECT (provisional); the rule (A01 AUDIT
  1.6) was applied to P2-S085 to P2-S087, P2-S113 to P2-S115, P2-S147, open point 2 and P2-M01, P2-M02, P2-M04: none
  supported; no ISSUE or MATCH classification made.
- MISSED items: 5 (P2-M01 to P2-M05).
- Inherited items: 16 L1/L2 items, 6 M1 records and the M2 pointer checked against Revision 2. Field discrepancy: 1
  (L1-090: classification, status and treatment are the Revision 1 shifted values; C.3 (1)). Every "ledger" line number
  in the draft is Revision 1's (C.3 (2)); one owner text elided by the draft (R-49, C.3 (3)). L3 ranges: FH-08 at
  P2-S103 and P2-S209 (Revision 1's FEE L150-175; Revision 2 L151-177); FH-11's ledger range over-extends (LIM L112-128);
  FH-21 confirmed (OP L453-472).
- Writer's open points: 9; CONFIRMED 8 (points 1, 2, 3, 4, 5, 6, 8, 9; point 1 with P2-S114's label correction),
  CORRECTED in part 1 (point 7, at P2-S141). SQ-1 and SQ-2: the cited facts are right.
- Pointer outside P2's scope (not counted): P1's call at OP L3267 passes no reason to _cancel_broker_orders, whose
  reason parameter has no default (OP L4576-4580), so that call would raise TypeError (language semantics: INTERPRETATION) before the hard kill at OP L3268
  (section A, P2-S169 note).
- The draft was not edited: SHA-256 at the end of the check 9bdb348787715c30687aaa1c1efa75c1ed2cebfcf605116141e8b37bc5715393,
  the same as at the start.
