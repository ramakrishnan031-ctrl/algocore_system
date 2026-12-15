# A11 AUDIT — PART AU7 CHECK (LIFECYCLE, CONCURRENCY, RESTART AND BOUNDARY MAP)

- Part: AU7 (Phase 1 topic A11, position management, protection and trade exits); checker of AUDIT Round 8 (run 14 of 16).
- Draft checked: /home/user/a11_audit_fieldwork/AU7/A11_AU7_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_AUDIT_DRAFT.md,
  SHA-256 at checker start b93f445afe120ff22fed853dce22d9be2f469eb2c2430bd760db6d1ab126061d (MATCH with the pinned value).
- Baseline: legacy clone trading-system-prod-snapshot at 970aabf3c78d777d9d34549e021f7c8e756c7bdb (read-only, static reading only).
- Project records: algocore_system at 5537631d1fcfc732617cc02c9da02064518fbf51 (read-only).
- Checker start: 15-Dec-2026 17:46 IST; first run stopped at 18:06 IST (context compaction; last save Section B through
  the D lines); resumed 15-Dec-2026 18:09 IST with every pin and clone check repeated (all MATCH); finished 18:30 IST.
- Draft SHA-256 at the end: b93f445afe120ff22fed853dce22d9be2f469eb2c2430bd760db6d1ab126061d (unchanged).
- Governing briefs: BRIEF_AUDIT_COMMON.md, BRIEF_AUDIT_CHECK_COMMON.md, BRIEF_AU7.md, BRIEF_AU7_CHECK.md (all pinned, MATCH).

## Section A — Record verdicts (LC-01 to LC-24)
STATUS: DONE (LC-01 to LC-24: one main row each)

Every cited file:line was opened at 970aabf (legacy clone, static reading). "Form note" = a point on citation form
(BRIEF_AU7 section 1) that changes no fact; such notes are collected in Section G, open point 1.

| ID | Verdict | Note (file:line at 970aabf; for CORRECTED the exact change) |
|---|---|---|
| LC-01 | CORRECTED (result unchanged: ISSUE, with a MATCH part; KNOWN DEFECT considered, not given) | Confirmed: OP `_mark_trade_exiting` L3817-3829 (UPDATE without status predicate L3822-3825; WARNING L3826-3829), calls L3894 (already-flat branch) and L3960 (after acceptance, comment L3958-3959); SEM `_mark_exiting` L349-363 (UPDATE L353-356, ERROR and `return False` L358-363); KS L93 `_FLATTEN_LIVE_TRADE_STATUSES = ("OPEN", "PARTIAL", "PENDING_FILL")`, KS `_mark_trade_exiting` L1521-1557 with `AND status IN (...)` at L1540; core/schema.sql L291-299 (trigger on OLD.status CLOSED, CLOSED_MANUAL, FAILED, CANCELLED, GLOB 'REJECTED*'); SYS L634 `structure_exit_enabled: false`; ORC `_check_stuck_exiting` docstring from L1502. KNOWN DEFECT reasoning and "latent"/"not minor" bases hold. Changes: (1) "All three EXITING writers cite one fix (FIX-190)" is wrong: OP cites FIX-190 Bug A (OP L3818, L3958) and KS cites FIX-190 (KS L1522), but SEM's docstring cites no fix; it says "mirror kill_switch.py:956-963" (SEM L350), and the schema comment AU7-IS-004 cites "FIX-179 (v29)" (core/schema.sql L155). (2) Name AU7-IS-003 as a STALE intent source: KS L954-964 at 970aabf is the KS9 persist-first docstring and a store transaction, not an EXITING write; the write it mirrors is now KS L1521-1557 (and the conditional form there postdates the unconditional text SEM copied). (3) Precision: the quoted M-C8 text is KS L1526-1531 (L1532 continues "(every decision is re-derived ...)"). |
| LC-02 | CORRECTED (precision only; result unchanged: ISSUE, with MATCH parts; runtime UNKNOWN / NOT ESTABLISHED; KNOWN DEFECT considered, not given) | Confirmed: OP L1771-1772 (AU7-IS-006), L3045-3046 (AU7-IS-007), L444-449 (AU7-IS-008); locks OP L647, L651, TRM L98, CG L85, CGM L105, STM L123 (RLock) and L142; OM `close_trade` predicate `AND status IN ('OPEN', 'PARTIAL', 'EXITING')` L661; OP ValueError -> WARNING "exit_fill_already_closed" and `return` L2379-2385; SS `mark_trade_closed_gtt` predicate L2433; `git grep` (D-07) of "EXITING" in OP: L3818, L3824, L3828, L3958 only (no reader); fill map L3049-3050 before `track` L3059. Change: "The OCO cancel skips every leg other than SL and TGT (OP L4524-4526)" is exact only for non-CO trades: OP L4520-4523 cancel the ENTRY row of a CO_PLUS_TGT trade with variety 'co' even when COMPLETE, and the terminal-row skip (L4527-4528) applies only in the SL/TGT branch. For the reached LIMIT_TRIPLE path the statement (EOD leg skipped) holds. |
| LC-03 | CONFIRMED | OP L2896-2898 (`place_deferred_exits`), insert L3025, fill map L3049-3050, `track` L3059; TGT retry `place_deferred_tgt_only` L2736, insert L2769, fill map L2785-2786; exit retry L3574-3575, insert L3691; emergency `place_order` L3929, resolver and insert L3964-3965 (inside the try at L3963); CG `modify_gtt` L134 / `place_gtt` L137, cache L140-141, comment L143-144 (AU7-IS-009 quoted exactly), persist L145. KNOWN DEFECT ((a) fails for the stop case; (b) not reached) and "not minor" bases hold. "Depends on: P7-S130" for the GTT-route MATCH part only is an audit-of-facts mark in the same sense as AU5's GT-47 and GT-04 marks, which the AU5 check confirmed as marks (AU5 check F.6); see Section G point 12. Form note: FP-05 and FP-06 are CORRECTED by the AU1 check (line references, a second exception class, added intent sources) but are cited without "as corrected"; nothing LC-03 relies on changes. |
| LC-04 | CORRECTED (form only; result unchanged: ISSUE, latent; KNOWN DEFECT considered, not given) | Confirmed: main.py L1627 (AU7-IS-010), L3958 signal handlers, L3960-3961, L3976-3977 (no try; body-level statements of `_main_locked`); main.py L2187-2190 (try/finally releasing the instance lock only); `__main__` L4285-4293 (CRITICAL, `sys.exit(1)`/`sys.exit(2)`); main.py L2979 `enabled=True`; STM `start()` L161-173 (AU7-IS-011 at L163-164; `get_all_smart_tgt_states()` L173, no try) and casts from L186; TRM `start()` L102-112 (daemon thread "tgt-retry-manager", L110). The INTERPRETATION that the started workers end with the interpreter is supported: MON L508-511, ORC L446-449, signal_processor L314-317, entry_gate L167-170, clock_skew_probe L78-81, token_monitor L103-106 all start `daemon=True` threads; no `atexit` hook in main.py (git grep, D-07). Change: the KNOWN DEFECT consideration omits condition (b); add "(b) not reached ((a) fails)". |
| LC-05 | CORRECTED (result unchanged: ISSUE; protection of the position UNKNOWN / NOT ESTABLISHED; KNOWN DEFECT considered, not given) | Confirmed: core/state_store.py L1050-1054 (AU7-IS-012) and the WHERE clause L1074-1075 (no leg term); MON `rehydrate_from_store` L386-460 (AU7-IS-013 L388-396; no leg filter in the loop L419-460); main.py L3952, L3955, L1765-1770 (entry cancel at shutdown); OP `_on_order_filled` L1774-1786 (`get` L1775-1776; silent `return` L1778-1780, comment L1779); FH-37 leg filter OP L818-820 and docstring L790-794 (cited only). Changes: (1) Basis of the ISSUE: AU7-IS-012 states the purpose of the exit-leg columns and is not an intent source for an ENTRY fill; the record's own KNOWN DEFECT lines say no source states that OP handles a post-restart ENTRY fill and that FH-37's text agrees with the skip. "Intended against actual" as the primary category is therefore not supported. The ISSUE stands on (i) a weakness the code itself demonstrates (OP's own ENTRY fill is discarded with no log at any level, under a comment, L1779, that describes another case) and (ii) a conflict between sources that the code resolves one way: OP's failure-policy text "position is live with NO SL. This is a capital-protection breach" (OP L2852-2853) against FH-37's deliberate ENTRY skip (OP L790-794); primary category failure handling / weakness. (2) Severity: "latent" is supported only for the failed-cancel branch (a broker answer other than the established one); a stop that skips `_shutdown` (for example LC-04's route, or a kill signal outside SIGINT/SIGTERM) needs no non-committed input, configuration, switch, wiring or server answer, so "latent" does not apply to that branch; "not minor" stands. (3) Overlap: the static finding is the same as proposed FP-41 (AU1 check; unresolved; AU1 check L227, basis OP L2852-2853); LC-05 cross-references it and establishes its own facts from the code (open point 3), but if Claude adopts FP-41 the two count one finding twice: scope note H-1. |
| LC-06 | CORRECTED (result unchanged: ISSUE, with a MATCH part; KNOWN DEFECT considered, not given) | Confirmed: main.py L1627-1629 (AU7-IS-010, AU7-IS-015), SEM stop L1739, `smart_tgt.stop()` L1753, `tgt_retry_manager.stop()` L1758, `order_reconciler.stop()` L1762, entry cancel L1768 (inside the try from L1766), `order_monitor.stop()` L1774, `live_feed.disconnect()` L1788, `store.close()` L1828; core/events.py L347-351 (AU7-IS-016 at L348); start order feed L3947, monitor L3960, reconciler L3961, STM L3976, TRM L3977; MON `cancel_all_entry_orders` L530 publishes through `_safe_transition` on the caller's (main) thread (MON L563). Changes: (1) the MATCH part's FACT "the stop order is the reverse of the start order for these workers" is not exact: STM is started before TRM (L3976, L3977) and also stopped before TRM (L1753, L1758), so that pair is stopped in start order; the reverse holds for feed/monitor/reconciler against the two managers. The MATCH part stands for the other pairs only. (2) Form: the KNOWN DEFECT consideration states (a) and (d) only; add "(b) not reached ((a) fails); (c) holds (a fill or an LTP-validation error in the window can arise at the committed configuration)". Form note: RQ-27 (CORRECTED by the AU2 check, line references) is cited plain; the loss of the queue at a restart that LC-06 relies on is unchanged. |
| LC-07 | CONFIRMED | main.py L1628-1629, L1768, L1774, L2348 (`RateLimiter(..., shutdown_event=_shutdown_event)`); broker/rate_limiter.py L236-244 (raise on `shutdown_event.wait` true, only inside the wait loop: a request whose tokens are available is not aborted, as the record's "waits for a token" says); core/exceptions.py L243 (`BrokerRateLimitError(BrokerError)`), L284 (`RateLimitAbortedError(TradingSystemError)`); ZA L622 (acquire) before the try at L638; LIM L392/L408 (SL leg catches and re-raises BrokerError only), L465/L475/L490 (TGT leg catches BrokerError only, SL-only result); OP L2909, L2911, L2921 (AU7-IS-017), L2940, L2944, L3345 (class test); emergency order abort OP L3936-3947 (`except Exception` -> CRITICAL, `return False`); best-effort texts OP L3832-3833 and KS L1599-1601. Depends on P7-S132 SQ2: right (STUDY 19.1 SQ2 names this route). Severity "latent" accepted on the same basis as FP-02 (CONFIRMED by the AU1 check). Form note: FP-01 (CORRECTED by the AU1 check) is cited plain; nothing relied on changes. |
| LC-08 | CONFIRMED | core/logger.py L32-33 (AU7-IS-018), L435-452 (queue handler to file handlers through a QueueListener, plus stdout); `git grep` (D-07) of `addHandler(` and logging.Handler subclasses in non-test *.py: core/logger.py L452 and scripts/alert_watcher.py L479 (the watcher's own log file) only, so no log handler relays a record; ORC L4088-4089 (AU7-IS-019, quoted exactly); alerts/critical.py L65 (AU7-IS-020); scripts/alert_watcher.py L5-7 states that it "Finds .flag sentinel files written by alerts/critical.py, sends each via SMTP email". KNOWN DEFECT "not considered: (a) fails (no mechanism)" is right: on the six rows no notifier call or sentinel write exists. The added fact that the watcher relays by e-mail, not to Telegram, makes AU7-IS-019 wrong on the channel as well (Section I, I-02). Form note: RQ-03, RQ-09, RQ-22, GT-25, SB-16, FP-03 are CORRECTED by their checks and cited plain; the log-only final handlers LC-08 relies on are unchanged by those corrections. |
| LC-09 | CONFIRMED | OP L3900-3910 (LIMIT with a marketable price when `ltp and ltp > 0`, MARKET at 0.0 otherwise), insert L3963-3975 (`leg="EOD"`, `order_type=exit_order_type`), EXITING after the order L3960; ORC L2842-2846 (re-read; acts only on OPEN or PARTIAL), L2878-2882 (CHECK9 CRITICAL), L2884-2885 (AU7-IS-021 quoted exactly), L2886-2891 (guard counts `leg = 'EOD' AND order_type = 'MARKET'`), L2915 (A12's emergency close). KNOWN DEFECT ((a), (b) hold; (c) not established; (d) not reached) holds; "latent" rests on the conjunction of a failed EXITING write or the window with CHECK9's own SL-row condition (a broker open-order answer), which is a server answer other than the established ones. Form note: RQ-21 (CORRECTED by the AU2 check) is cited plain; the 'EOD' leg it supports is unchanged. |
| LC-10 | CORRECTED (form only; result unchanged: ISSUE, latent; KNOWN DEFECT considered, not given) | Confirmed: ORC L4458-4459 (AU7-IS-022 quoted exactly), `mark_needs_tgt_retry` L4461; core/state_store.py L1639-1652 (count 0, `tgt_last_retry_at` = now); TRM `_backoff_for` L244-246 (`base * 2 ** max(0, count)`: 30 s for count 0 at SYS L490 `backoff_base_sec: 30`, AU7-IS-024); OP L2687-2689 (AU7-IS-023), L2690-2695 ("skipped_no_sl"); TRM L345-352 (flag cleared, INFO log); SS L1694-1696 (flagged OPEN/PARTIAL rows only); `git grep` (D-07) of `mark_needs_tgt_retry` in non-test code: OP L2620 and ORC L4461 only. Change: the KNOWN DEFECT consideration states (a) to (c) only; add "(d) not reached ((b) not established)". |
| LC-11 | CORRECTED (result unchanged: ISSUE, with a MATCH part; KNOWN DEFECT considered, not given) | Confirmed: ORC L2355-2356 (AU7-IS-025), CHECK4's cancel L2502-2506 ("G5b will detect no active SL on next cycle"), no TGT flag (`mark_needs_tgt_retry` is called only at OP L2620 and ORC L4461, D-07 git grep); SS L1694-1696; SS L1798-1801 (AU7-IS-026); OP L402-404 (AU7-IS-027); OP L3532-3542 (exit retry's SL-exists branch calls `retry_tgt_for_trade`); OP L450 TTL; OP L1778-1780. Change: the FACT "an A12-placed exit (EOD square-off, G5b SL, MIS auto-square-off) has no fill-map entry, so its fill closes nothing in A11 and the trade stays OPEN or EXITING until A12's CHECK1 writes CLOSED_MANUAL" holds before a restart only. It does not apply the AU4 check's correction of XF-48 (cited plain here): after a restart, A12 rows still non-terminal are rehydrated into OP's fill map by FH-37 (OP L818-832, cited only): the EOD square-off's rows (orders/eod_squareoff.py L1336-1343, leg 'EOD', status 'OPEN'), A12's emergency close row (ORC L3098, leg "EOD") and G5b's recovery SL (ORC L3339-3350, `insert_order(... leg="SL" ...)`), so a later fill of such an order closes the trade through `_handle_exit_fill`, not through CHECK1. Add "(before a restart; after a restart such rows, if still non-terminal, are rehydrated (FH-37, cited only) and a fill closes the trade through OP's exit-fill handler: XF-48 as corrected by the AU4 check)". The dependency on P7-S132 SQ1 for the A12-placed-exit part stays; SQ1 is not answered (the restart fact bears on SQ1's facts and is put to Claude: H-3). |
| LC-12 | CORRECTED (precision; result unchanged: ISSUE, latent, with a MATCH part; KNOWN DEFECT considered, not given) | Confirmed: PM L4 (AU7-IS-028), L27, L46-47; OP L4026-4034 (AU7-IS-029 at L4027); CG `_safe_tick` L229-234; ZA warn-once set L423-425 and `_resolve_tick` L1383-1405 (`tick is None or tick <= 0` keeps a NaN); STM L736-748 (`<= 0` at L740; literal 0.05 and WARNING L746-748), L57 import; broker/slippage_engine.py L35 (AU7-IS-030), L147-157, L161; quote keys OP L4051, L4054, SR L159. Changes: (1) "an infinite tick ... the Decimal division then raises InvalidOperation" names the wrong step: by Decimal semantics a finite value divided by Infinity is 0 with no signal, the quantize gives 0, and the multiplication `0 * Infinity` raises InvalidOperation (PM L56 `(d_price / d_tick).quantize(...) * d_tick`; broker/slippage_engine.py L157 and the same form in `_round_down_to_tick`); checked with AU7_CHECK/tools/decsem.py on literals only; this is also the AU3 check's corrected text of SB-18, which the record cites "as corrected". The outcome (InvalidOperation) stands. (2) Form: the KNOWN DEFECT consideration states (a) to (c); add "(d) not reached". |
| LC-13 | CONFIRMED | `git grep` (D-07) of `isfinite|isnan|isinf` over OP, FEE, LIM, CO, PM and the nine A11 files: no match (exit status 1); OP L4046 (AU7-IS-031), L4058, L3903-3904; PM `marketable_limit_price` L127 onward (`if ltp <= 0` raises ValueError; +inf passes) and L56; CG L243 and the BrokerError at L247-248 when no positive LTP; CGM L696-712 (trade and quote tests, entry-price fallback L712). +inf price: `(Decimal('Infinity') / tick).quantize(1)` raises InvalidOperation (decsem.py), outside the emergency exit's tries, as RQ-18 records. KNOWN DEFECT (a), (b) hold, (c), (d) not established: complete. Form notes: "XF-25 and XF-26 (AU4, as corrected)": only XF-26 is CORRECTED by the AU4 check (XF-25 CONFIRMED); GT-01 (CORRECTED) cited plain; neither changes a fact relied on. |
| LC-14 | CORRECTED (form only; result unchanged: ISSUE, with the unreached modules labelled; KNOWN DEFECT considered, not given) | Confirmed: OP L432-437 (AU7-IS-032; five values), resting-exit query OP L3835-3840 (four values); ORC L108-110 `_TERMINAL_ORDER_STATUSES` (four values, no REJECTED: so OP's "Mirrors order_reconciler._TERMINAL_ORDER_STATUSES" is itself inexact; Section I, I-03); KS L89-92 (AU7-IS-005); core/schema.sql L336-338 (AU7-IS-033), CHECK L343-346; BEM L407-410; SEM L75-76 (never referenced: `grep` shows only the definitions), L372, L609; SBM L150-154. Change: the KNOWN DEFECT consideration states (a) to (c); add "(d) not reached ((b) fails on the reached path, (c) fails on the unreached ones)". |
| LC-15 | CORRECTED (form only; result unchanged: ISSUE, with a MATCH part; KNOWN DEFECT considered, not given) | Confirmed: CGM L4-6 (AU7-IS-034), CG L143-144 (AU7-IS-009); OP L2826-2831 (`qty_filled` parameter), L2683, L3557-3560, L3884-3897 (`determine_close_direction`, fallback to the argument), L2340-2341; CGM L529-534 and L617-621 (recreate with `held`); OP L2690, L3536 (table SL row); ORC L2410-2416 (CHECK4's `qty_filled` rewrite). Change: the KNOWN DEFECT consideration states (a), (c), (d); add "(b) not reached ((a) fails for the OP routes)". Form notes: RQ-17 and GT-10 (CORRECTED by their checks) are cited plain; the sources they support are unchanged. |
| LC-16 | CONFIRMED | OP L421-428 (AU7-IS-035; `"LIMIT_TRIPLE": "MIS"`), L2326-2338 (AU7-IS-036; product from the protocol, "MIS" default, intent from product), L3963-3975 (row product `resolve(fill_entry.intent)`), L3976-3984 (EOD leg with the entry's protocol), L2786-2794 (TGT leg with literal "LIMIT_TRIPLE"); CGM L566-590 (AU7-IS-037 at L569-571; `product="CNC"`, intent `PRODUCT_TO_INTENT.get("CNC", "DELIVERY")`); SYS L155 `delivery_enabled: true`; three strategy files with intent "DELIVERY" (positional_momentum_long.yaml L10-13: intent "DELIVERY", enabled true, protocol "LIMIT_TRIPLE"; positional_sector_rotation.yaml; positional_swing_long.yaml). Owners checked against the index: broker/cost_calculator.py and broker/product_resolver.py are A04's (index L84), capital/fund_manager.py is A09's (index L129); no other topic's record is changed (open point 10). The reach through "an A12 adoption flag" agrees with GT-08 as corrected by the AU5 check (the A12 recovery reach). |
| LC-17 | CORRECTED (precision; result unchanged: MATCH) | Confirmed: ZA L1864-1873 (AU7-IS-039 at L1866; "Used by" L1868-1872); checker's own search (gg.sh, D-07) over the nine A11 files and OP, OM, FEE, LIM, CO for `get_open`, `open_order`, `\.orders\b`, `"orders"`, `'orders'`, `getattr(...order`, `orders(`, `order_history`, `get_orders`, `broker_orders`, `kite.`: only store reads (OP L803, L2698, L4249, L4492; SEM L101, L232, L238), SEM L508 (`getattr(placed, "broker_order_id")`), CGM L264 (GTT payload key) and OP's own `_cancel_broker_orders`; no A11 call of the adapter's open-order list. Change: the list of non-test users of `get_open_orders` is incomplete: main.py L3134 also binds `broker_orders_fn=broker_adapter.get_open_orders` into A12's OrderReconciler, used by CHECK6, CHECK9 and CHECK8 through `self._broker_orders_fn` (ORC L958, L985, L1992-1999), and MON's second-source check reaches the adapter through its cache (MON L122). All are A12's or A04's; the MATCH (no A11 decision rests on the list) stands. |
| LC-18 | CONFIRMED | SYS L634 (AU7-IS-040), main.py L3803-3806 (AU7-IS-041), SYS L504 (AU7-IS-042), main.py L3090-3092 (AU7-IS-043); constructions main.py L2946 (ST), L2973 (STM, `enabled=True` L2979), L3027 (CG; `hydrate_from_store()` L3039), L3061 (OP), L3093-3095 (SR inside a try), L3109 (CGM), L3144 (TRM), SEM L3817 and `start()` L3832 under `if _struct_exit_on:` L3807; `git grep` (D-07) of `BreakevenManager(|SLBreachMonitor(` in non-test *.py: only orders/breakeven_manager.py L65 (docstring). A01 AUDIT L521-522 (S-28 L2927 to L2994; S-29 L2996 to L3155) quoted right. |
| LC-19 | CONFIRMED | core/schema.sql L270-277 (AU7-IS-038 at L275-276) and L291-299; OM L661 (`OPEN, PARTIAL, EXITING`), L674, L676-681 (AU7-IS-044); SS L2433 (`OPEN, PARTIAL`); OP L3823 and SEM L354 raw writes with caught aborts (OP L3826-3829; SEM L358-362). The MATCH rests on every A11 status write being an UPDATE whose terminal case is either excluded by a predicate or caught; the non-terminal gap stays LC-01's. |
| LC-20 | CONFIRMED | core/config_loader.py L1695-1701 (`_fraction`; AU7-IS-045 at L1698-1699); SYS L488-490 (AU7-IS-046); TRM L78-81; STM L107; SEM L125-134; CG L74-76; SR L109; OP L1746-1750; committed values SYS L204-206, L487-490, L635-646 pass each cast or floor unchanged (Python semantics). The key row for `gtt_tgt_limit_offset_pct` (CG L75) is checked in Section B, STUDY section 10 (table 2.6.1). |
| LC-21 | CONFIRMED | SYS L204 and L643 (AU7-IS-047); PM L150-152, L209-212, L249-251 (fractions); STM L508-526 (fractions; recovered rows only); SEM L287, L526-528 (`/ 100.0`, unreached); BEM L248 (`partial_lock_sl_pct / 100.0`, unreached); SYS L635-636 carry no unit. |
| LC-22 | CONFIRMED | BEM L74, SEM L100 (AU7-IS-048 quoted exactly), STM L88; ZA `def` lines L494, L702, L756, L932, L947, L967, L1021, L1084, L1221, L1730, L1808, L1828 all as stated; the adapter calls in the nine A11 files (`_adapter.<method>(`: cancel_order, delete_gtt, get_gtts, get_holdings, get_positions, get_quote, get_quote_raw, get_trades, modify_gtt, modify_order, place_gtt, place_order) all name a defined method. |
| LC-23 | CONFIRMED | scripts/fetch_fno_ban.py L30-31 (AU7-IS-049 quoted exactly); `git grep -i` (D-07) of `fno|banned` over the nine A11 files and OP, OM, FEE, LIM (and CO, which the checker added): no match (exit status 1). |
| LC-24 | CONFIRMED | OM L661, L674, L676-681; OP L2379-2385 (AU7-IS-050 at L2380); SS L2433; CGM L544-556 (AU7-IS-051 at L553-554; duplicate branch writes CLEANED and returns before the release); SS L1810-1818 (CHECK1, `OPEN, PARTIAL, EXITING`). The MATCH (at most one terminal close and one release per trade from these paths) is consistent with the EXITING difference left to section 12 item 3, which concerns a refused close, not a double one (Section G, point 9). |

### A.2 Addenda (Section A rows revised after saving; one row at most per record)

| ID | Verdict | Note |
|---|---|---|
| LC-06 | CORRECTED (supersedes the Section A row's change list by adding change (3); result unchanged: ISSUE, with a MATCH part; KNOWN DEFECT considered, not given) | (3) Field "Depends on": "none" is incomplete. The record's INTERPRETATION that an exit retry queued in the window is left to the next process, "where the exit-retry queue is lost: RQ-27", is for a DELIVERY trade the first case of P7-S130 ("the exit-retry queue is memory only (OP L650), so a DELIVERY trade queued at a stop is found by no A11 code", STUDY L973). The draft itself marks RQ-27 "(depends on P7-S130)" for the same item (2.6.3 restart table), and AU2 (RQ-27) and AU5 (GT-02, GT-08, GT-32) mark the same fact, CONFIRMED by their checks. Add "Depends on: P7-S130 (OPEN FOR RAMA), for the queued-exit-retry clause as it affects a DELIVERY trade only; the ordering ISSUE and the MATCH part depend on none" and list LC-06 in section 10. Nothing is answered; the result does not turn on the open question. (Placed here because the Section A row was saved before open point 12 was worked.) |

## Section B — Disposition verdicts (every slice line), then the E-ID and FH outcome check
STATUS: DONE (108 slice lines; A.2 addendum for LC-06; E-ID and FH check)

Method: every row of draft 2.1 to 2.3 was compared with the slice line, the records (Section A) and the code; the EV-HO
and OIR quotations were checked by AU7_CHECK/tools/quotecheck.py (each quoted fragment searched in EV-HO and the OIR at
5537631; every cited EV-HO and OIR line printed and compared with the row's ID): all B and C quotations were found
verbatim, and every cited EV-HO heading line and OIR heading line is the entry the row names. Part records named by a
pointer were looked up in the part draft and its check (AU7_CHECK/tools/partrec.py).

| Slice line | STUDY or item ID | Verdict | Note |
|---|---|---|---|
| A-001 | P7-S118 point 1 | CONFIRMED | XF-18 CONFIRMED by the AU4 check and depends on P7-S132 SQ3 (AU4 draft, XF-18 "Depends on"); OP L2294-2296 pop, L2314 `get_trade` outside a try (AU4 check row XF-18). XF-18 covers the subject in full; XF-32 and LC-08 are added views. |
| A-002 | P7-S118 point 2 | CONFIRMED | Pointer to RQ-09 as corrected by the AU2 check (OP L3485-3489, L3523, L3536, L3664) covers the subject in full. |
| A-003 | P7-S118 point 3 | CONFIRMED | RQ-18 (CONFIRMED by the AU2 check) covers the step outside the tries; LC-13 adds the +inf cause (CONFIRMED in Section A). Form note: the row carries two disposition words ("CONFIRMED ... EXTENDED by LC-13"); one word is expected: CONFIRMED, with LC-13 as the extending record. |
| A-004 | P7-S118 point 4 | CONFIRMED | CGM L260 ("Returns None if unparseable."), L261-265 reads before the try at L267; GT-25 as corrected by the AU5 check covers the subject. Precision: the callers that catch the escaping exception are ORC L435-439, L684-689 and L704-707 (AU5 check, GT-25); the row names only the first two. |
| A-005 | P7-S118 point 5 | CONFIRMED | LC-07 (CONFIRMED); FP-02 and RQ-29 as corrected; Depends on P7-S132 SQ2 right. |
| A-006 | P7-S118 point 6 | CONFIRMED | LC-08 (CONFIRMED). |
| A-007 | P7-S118 point 7 | CONFIRMED | LC-09 (CONFIRMED); ORC L2886-2891 against OP L3900-3910, L3963-3975. |
| A-008 | P7-S118 point 8 | CONFIRMED | LC-16 (CONFIRMED); OP L425-428, L2328-2338; CGM L572-587. |
| A-009 | P7-S118 point 9 | CONFIRMED | SS L2423-2437 and L2439-2468 write no closure column (`record_gtt_close_financials` sets exit_price, exit_time and the financial columns only); GT-17 CONFIRMED by the AU5 check covers the subject in full. |
| A-010 | P7-S118 point 10 | CONFIRMED | NARROWED is right: the clear needs G5b's SL row to be absent at TRM's first attempt (TRM L244-246, SYS L490; OP L2690-2695; TRM L345-352). LC-10 (CORRECTED, form only). |
| A-011 | P7-S118 point 11 | CORRECTED | CONFIRMED is right for the CHECK4 part (LC-11). The words "with the A12-placed-exit part (CHECK1 CLOSED_MANUAL)" must carry the restart limit that LC-11 lacks (Section A, LC-11): before a restart only; after a restart non-terminal A12 'EOD' and G5b 'SL' rows are rehydrated (FH-37, cited only) and close the trade through OP's exit-fill handler (XF-48 as corrected by the AU4 check). The dependency on P7-S132 SQ1 stays. |
| A-012 | P7-S118 point 12 | CONFIRMED | LC-06 (CORRECTED for the reverse-order precision, which does not touch this point) and SH-27; main.py L1753, L1758, L1762 before L1768, L1774, L1788, L1828. |
| A-013 | P7-S118 point 13 | CONFIRMED | NARROWED is right (core/schema.sql L291-299 blocks every terminal origin); LC-01, RQ-14 as corrected, XF-03. |
| A-014 | P7-S118 point 14 | CONFIRMED | LC-12 (CORRECTED for the Decimal step only). |
| A-015 | P7-S118 point 15 | CONFIRMED | Checker's own `git grep` (D-07) of `isfinite|isnan|isinf` over the same 14 files: exit status 1. LC-13. |
| A-016 | P7-S118 point 16 | CONFIRMED | SYS L642 and CL L1687 comments quoted by FP-10 (CONFIRMED); OP L2202-2209 gate tests CO_PLUS_TGT, the manager and the config object, not `enabled`; main.py L2979 `enabled=True`; SB-01 CONFIRMED. |
| A-017 | P7-S118 point 17 | CONFIRMED | LC-14 (CORRECTED, form only). |
| A-018 | P7-S118 point 18 | CONFIRMED | NARROWED is right: the order "broker first" holds on all five routes, and the "unknown order" consequence is narrowed on the GTT route by the adoption prepass (CGM L159-253). LC-03. |
| B-002 L1-002 | A01 C14 | CONFIRMED | Quotes found at EV-HO L219-224; main.py L3922 `candle_store.start()`, L3947, L3956-3958, L3960-3961, L3976-3977 right; LC-04. |
| B-003 L1-003 | A01 C15 | CONFIRMED | EV-HO L232 onward; STM L173, L186-190; TRM L102-112; main.py L3807. |
| B-012 L1-012 | A02 K-12 | CONFIRMED | EV-HO L355 onward; LC-20 line references verified (Section A). |
| B-013 L1-013 | A02 K-21 | CONFIRMED | EV-HO L368 onward; LC-21. |
| B-054 L1-054 | A04 CG-12 | CONFIRMED | EV-HO L922 onward (EV-HO's own truncation kept); OP L4026-4034, CG L229-234, STM L740-748, STM L57. |
| B-063 L1-063 | A05 FB-01 | CONFIRMED | EV-HO L1042 onward; LC-23. |
| B-064 L1-064 | A05 FB-02 | CONFIRMED | EV-HO L1055 onward; LC-23. |
| B-065 L1-065 | A05 FB-07 | CONFIRMED | EV-HO L1068 onward; stays UNKNOWN / NOT ESTABLISHED as A05 records it; LC-23. |
| B-066 L1-066 | A05 FB-14 | CONFIRMED | EV-HO L1081 onward; LC-23. |
| B-067 L1-067 | A05 XC-04 | CONFIRMED | EV-HO L1094 onward; SR L159, OP L4051, L4054; STM L746-748; PM L27. |
| B-085 L1-085 | A09 PD-14 | CONFIRMED | EV-HO L1331 onward (status OPEN QUESTION, OIR A09-41 quoted unchanged); LC-13. |
| B-110 R-01 | A02 T-07 | CONFIRMED | EV-HO L1690 heading and owner text found; LC-21. |
| B-112 R-03 | A03 H-09 | CONFIRMED | EV-HO L1712; LC-19, LC-01. |
| B-114 R-05 | A03 R-01 | CONFIRMED | EV-HO L1734; OP L3823, SEM raw writes (L352-356, L397-402, L483-499), SBM L257-283; LC-01, LC-19, LC-14. |
| B-115 R-06 | A03 R-09 | CONFIRMED | EV-HO L1745; OP L435-437, L3835-3840, BEM L409, SEM L75-76, L372, L609, SBM L147, L153, L266 verified; LC-14. |
| B-117 R-08 | A04 CL-17 | CONFIRMED | EV-HO L1770; LC-22. |
| B-120 R-11 | A04 RD-07 | CONFIRMED | EV-HO L1812; the checker's own search in every form (Section A, LC-17; Section G point 11) finds no A11 call; LC-17 (CORRECTED for the caller list only). |
| B-121 R-12 | A04 MO-25 | CONFIRMED | EV-HO L1823; CGM L185, L326, L500-501 lower-case comparisons verified; LC-14. |
| B-123 R-14 | A05 IN-09 | CONFIRMED | EV-HO L1845; stays UNKNOWN / NOT ESTABLISHED; LC-12, RQ-07. |
| B-126 R-17 | A01 S-28 | CONFIRMED | EV-HO L1887 ("Owner text: A01 (call site); A05, A11"); main.py L2946, L2973; LC-18. |
| B-127 R-18 | A01 S-29 | CONFIRMED | EV-HO L1898; main.py L3027, L3061, L3095, L3109, L3144; LC-18. |
| B-129 R-20 | A02 K-47 | CONFIRMED | EV-HO L1920; main.py L3021, L3029-3030 (L3030 passes `sl_limit_offset_pct` as CG's `gtt_tgt_limit_offset_pct`, comment L3024-3025), L3084. |
| B-135 R-26 | A03 H-28 | CONFIRMED | EV-HO L1986; LC-19. |
| B-144 R-35 | A03 R-25 | CONFIRMED | EV-HO L2085; OP L3826-3829, SEM L358-362. |
| B-145 R-36 | A03 R-42 | CONFIRMED | EV-HO L2096; CGM L558-559, SR L266, L275, L292 verified; GT-16, SH-20, LC-15. |
| B-148 R-39 | A04 CS-18 | CONFIRMED | EV-HO L2132; LC-22. |
| B-163 R-54 | A10 AX-10 | CONFIRMED | EV-HO L2315-2319 ("Owner text: MATCH: the rebuild does what its docstring states ..."); A10's MATCH stays A10's; LC-05 (CORRECTED for its basis; the pointer holds). |
| B-166 M2 A05 | CA-10 | CONFIRMED | EV-HO L2353; main.py L1739, L1753, L1758, L1774, L1788; pointer to LC-06 in the D-42 (2) form. |
| B-169 M2 A09 | PD-03 | CONFIRMED | EV-HO L2380; `git grep` (D-07) of `round_to_tick(` in the nine A11 files: BEM L280, SEM L529, CG L115-116 only; pointer to LC-12. |
| C-01 A03-03 | OIR L766 | CONFIRMED | OIR heading and owner field (OIR L775) verified; pointer to GT-27 (CONFIRMED; L1-016 UNKNOWN), GT-06 and GT-22 (both CORRECTED by the AU5 check, cited plain; the subject, more than one ACTIVE row, is unchanged by the corrections). |
| C-02 A03-17 | OIR L976 | CONFIRMED | LC-14; XF-35 as corrected. |
| C-03 A03-22 | OIR L1051 | CONFIRMED | OIR L1060 owner field "A11 (`ShadowTracker`)" verified; SH-34 (CONFIRMED) and SH-31 (CORRECTED for result form) cover the tracker's EOD learning. |
| C-04 A03-30 | OIR L1171 | CONFIRMED | LC-01; RQ-14, XF-03. |
| C-05 A03-31 | OIR L1186 | CONFIRMED | XF-04 (CONFIRMED): SEM L396-402 CANCELLED write without predicate, unreached. |
| C-06 A03-33 | OIR L1216 | CONFIRMED | RQ-34 (MATCH, CONFIRMED) and RQ-15 cover P-36's A11 side. |
| C-07 A03-34 | OIR L1231 | CONFIRMED | LC-14; RQ-15. |
| C-08 A03-36 | OIR L1261 | CONFIRMED | Pointer to SH-28; the AU6 check gives SH-28 NOT SUPPORTED with RESULT CHANGES TO MATCH on A11's side (AU6 check L54), which the C-09 row states and this row should state too (form note). |
| C-09 A03-37 | OIR L1276 | CONFIRMED | SH-28 with the AU6 check's MATCH applied, as written. |
| C-10 A03-38 | OIR L1291 | CONFIRMED | SH-16 (CONFIRMED); LC-08. |
| C-11 A04-17 | OIR L1787 | CONFIRMED | RQ-20 (CORRECTED by the AU2 check; OP L3901-3910, L3929-3937 pass no market protection) covers the A11 side. |
| C-12 A04-19 | OIR L1817 | CONFIRMED | LC-17. |
| C-13 A04-20 | OIR L1832 | CONFIRMED | GT-09 and GT-25 (both CORRECTED, cited plain; subjects unchanged); LC-13. |
| C-14 A04-26 | OIR L1922 | CONFIRMED | SB-11 (CONFIRMED) and SB-02 as corrected (MATCH with a recorded conflict). |
| C-15 A05-02 | OIR L2179 | CONFIRMED | LC-12; RQ-07. |
| C-16 A05-12 | OIR L2329 | CONFIRMED | OIR owner field: "A11 (the shadow tracker's use of `bid` and `ask`)"; SH-09 (CORRECTED for intent sources, cited plain) covers it. |
| C-17 A05-13 | OIR L2344 | CONFIRMED | Same owner text as C-16 (OIR, A05-13 owner row); SH-09. |
| C-18 A05-14 | OIR L2359 | CORRECTED | The OIR owner field names two A11 sides: "A11 (the shadow tracker's use of `bid` and `ask`)" (LF-12) and "A11 (the volume-dependent trail, switched off)" (CA-01). The row points to SB-20 only; add SH-09 (AU6) for the shadow tracker's side, as C-16 and C-17 do. |
| C-19 A05-20 | OIR L2449 | CONFIRMED | SB-20 (CORRECTED, narrowed ISSUE part; cited plain). |
| C-20 A05-21 | OIR L2464 | CONFIRMED | SB-07 (CORRECTED for condition (d)) and XF-16 (CONFIRMED). |
| C-21 A05-22 | OIR L2479 | CONFIRMED | SB-07. |
| C-22 A05-55 | OIR L2944 | CONFIRMED | SB-03 (CORRECTED, result unchanged; cited plain) and SB-04 as corrected; LC-18. |
| C-23 A06-08 | OIR L3120 | CONFIRMED | No A11 code on the A06-to-A07 line; "none needed (no A11 side found)" is a "not applicable" disposition with its evidence (2.6.5 A06 row), as plan REV1 section 4.3 allows. |
| C-24 A08-22 | OIR L4617 | CONFIRMED | SEM L70 import of `_strong_close`, SYS L638 `break_strong_close_frac: 0.6`; XF-44 (CONFIRMED). |
| C-25 A08-31 | OIR L4752 | CONFIRMED | XF-17 (CONFIRMED). |
| C-b1 | A09-10 | CORRECTED | "reference only" is right. Attribution: the quoted words "(false match; not an A11 handoff)" are the slice's (manifest section C), not EV-HO's; EV-HO L2598-2600 reads "FALSE MATCH: "A11" is the item label of ChatGPT's guide ... Not an A11 handoff." |
| C-b2 | A10-34 | CORRECTED | "reference only" is right; the quoted "(reference only)" is the slice's wording; EV-HO L2601-2603 ends "Reference only (AL-03 is not on A10's A11 row)". |
| C-b3 | A10-37 | CORRECTED | As C-b2; EV-HO L2604-2605 "Reference only." |
| C-b4 | A10-40 | CORRECTED | As C-b2; EV-HO L2606-2607 "Reference only." |
| D-U-01 | A11-U-01 | CONFIRMED | SYS L634, L504, L642, L487, L155 verified; stays UNKNOWN / NOT ESTABLISHED. |
| D-U-02 | A11-U-02 | CONFIRMED | Three DELIVERY strategy files verified (Section A, LC-16); STM L173; stays UNKNOWN. |
| D-U-03 | A11-U-03 | CONFIRMED | OP L3823, L3960; TRM L244-246; SS L1647-1652; stays UNKNOWN. |
| D-U-04 | A11-U-04 | CONFIRMED | OM L661, SS L2433, SS L1818; stays UNKNOWN. |
| D-U-05 | A11-U-05 | CONFIRMED | Stays UNKNOWN; LC-09 to LC-11. |
| D-U-06 | A11-U-06 | CONFIRMED | Stays UNKNOWN; LC-15, LC-03, LC-05. |
| D-U-07 | A11-U-07 | CONFIRMED | broker/rate_limiter.py L236-244; stays UNKNOWN; "none (no defect shown by the code alone)" right. |
| D-U-08 | A11-U-08 | CONFIRMED | Stays UNKNOWN; LC-03 to LC-07. |
| D-U-09 | A11-U-09 | CONFIRMED | Stays UNKNOWN; LC-08, LC-07, GT-25. |
| D-U-10 | A11-U-10 | CONFIRMED | Stays UNKNOWN; LC-12, LC-13. |
| D-U-11 | A11-U-11 | CONFIRMED | core/schema.sql L152-160, L291-299, L343-346 verified; stays UNKNOWN. |
| D-U-14 | A11-U-14 | CONFIRMED | Stays UNKNOWN; LC-22 and the parts' records named. |
| D-U-17 | A11-U-17 | CONFIRMED | core/schema.sql L316 (`order_id TEXT PRIMARY KEY`), L370-377 (plain indexes on trade_id, status, leg); no UNIQUE on the orders table (checked L315-383); stays UNKNOWN. |
| D-U-18 | A11-U-18 | CONFIRMED | Stays UNKNOWN; no test or legacy runtime claim used as evidence. H34 list: P7-S116 (1) to (11) mapped to D-U-01 to D-U-11 and P7-S117 carried as its text reads (EV-P7 L1767-1769); note that P7-S117's own list omits P3-S112 and P4-S135, which the STUDY section 17 map and the manifest's part-level H34 note name (Section I, I-04; a STUDY observation, not the draft's error). |
| FH-37 | A10's fill-map rehydration | CONFIRMED | Draft 2.5. OP `rehydrate_fill_map` L773 to L839 (`return rehydrated`); docstring L786-794 ("ENTRY legs are intentionally skipped"); leg filter L818-820 (`leg not in (_LEG_SL, _LEG_TGT, _LEG_EOD)`); stored protocol L830; called at main.py L3955 after MON `rehydrate_from_store` at L3952 (comment L3953-3954); rows selected by status only, core/state_store.py L1074-1075. Outcome "cited only (D-49, D-52 D1)" right; citing records LC-05, LC-03, LC-16 cite only the one fact (which legs are rebuilt, with which protocol) and do not re-audit A10's side. |
| STUDY 9.1 | Inputs and reachability | CONFIRMED | Constructions main.py L2946, L2973 (`enabled=True` L2979), L3027, L3061, L3093 (SR in a try), L3109, L3144; SEM only under `if _struct_exit_on:` L3807 (`_struct_exit_on` read at L3427); SYS L142 `force_intraday_only: false`, L155 `delivery_enabled: true`, L487 `tgt_retry.enabled: true`, L504 `shadow_tracker.enabled: false`, L634 `structure_exit_enabled: false`; STM's registration gate OP L2204-2208 tests CO_PLUS_TGT, the manager and the config object; BEM and SBM have no constructor call (Section A, LC-18). Reached / constructed-dormant / not reached split agrees with main.py and SYS (open point 8). |
| STUDY 9.2 | States and transitions | CONFIRMED | Writers re-proved: OM `close_trade` L640-672 (predicate L661); SS `mark_trade_closed_gtt` from L2423 (predicate L2433); OP L3823 and SEM L354 (no predicate); capital/kill_switch.py (KS) `_mark_trade_exiting` L1521-1545 (A13; predicate L1540); SS `revert_exiting_to_open` L1510-1532 (A12; "only if it is still EXITING"); SS `mark_trade_manually_closed` L1794-1822 (A12 CHECK1); flags SS L1639-1699; maps OP L647 (`_fill_map_lock`), L650-651 (queue and its lock), CG L85, STM L123 (RLock). The named part records exist and are on subject (XF-03, XF-22, XF-50, XF-58, RQ-04, RQ-14, GT-22, SH-03, SB-14, SB-15; several are CORRECTED by their checks and cited plain, a form note only). |
| STUDY 9.3 | Races, duplicate actions, sequencing | CONFIRMED | Part records named exist and concern the pairs stated (SB-08, SB-30, RQ-24, GT-05, GT-06, GT-22, GT-27, SH-03, SH-04, XF-29, XF-30, XF-56); A12's reconciler as pointers in 2.6.5. |
| STUDY 9.4 | Idempotency | CONFIRMED | Deduplications re-proved: OM L661 and SS L2433 compare-and-swaps; first placement per ENTRY by the fill-map pop (FP-21: OP L2098-2100); one GTT per trade per process by the CG cache (CG L123-124, L140-141). "No checked idempotency key" is a lead (P7-S035): CG passes a `tag` (CG L137) that no A11 code checks. FP-21, FP-22, RQ-24, SH-16, SH-24 on subject. |
| STUDY 9.5 | The consolidated handoff to A12 | CONFIRMED | 2.6.5 A12 row's call sites re-proved (ORC L833, L845, L866, L888-889, L911-912, L955, L987, L1003, L1012, L1037, L1231, L2506, L4436, L4461; scripts/eod_cleanup.py L185); A12's logic cited by call site only. The restart limit of LC-11's A12-placed-exit part (Section A, LC-11) applies to item (3) of that row as well (Section F, 2.6.5 note). |
| STUDY 9.6 | Sources of truth | CONFIRMED | LC-15 (CORRECTED, form only), LC-16 (CONFIRMED), GT-17 (CONFIRMED by the AU5 check). |
| STUDY 9.7 | Precision, ticks, quote keys, non-finite values | CONFIRMED | LC-12 (CORRECTED for the Decimal step only), LC-13 (CONFIRMED); B-054, B-067, B-085 rows checked above. |
| STUDY section 10 | Configuration consumed (table 2.6.1) | CORRECTED | All cited lines re-proved (CL L346, L350, L351, L357-363, L1585, L1588-1592, L1687, L1690-1691, L1697-1700, L1937, L2037; main.py L2945, L2954-2956, L2982, L2986, L3021, L3029-3031, L3084, L3150-3153, L3426-3427, L3829-3830; OP L450, L469, L571, L593, L624, L1746-1750, L2178; CG L33, L74-76; TRM L66-68, L78-81, L246; STM L107, L110; SEM L125-134; SR L109; ORC L335, L663, L1524; PM L27, L124; SYS L155, L157-162, L204-206, L469, L474, L487-490, L504-506, L634-646, L712-718). Changes: (1) row 13's stale-source cell says core/config_auditor.py L217-237 "warns on co-enablement (no other code enforces it ...)": wrong. The finding is `Severity.BLOCK` (core/config_auditor.py L231-237, BLOCK at L232) and main.py L3436-3443 enforces it: when `structure_exit_enabled is True` and an enabled strategy has `trailing_sl_enabled` true, `_main_locked` logs CRITICAL "q4c_structure_exit_trailing_sl_contradiction", closes the store and returns 3 before SEM is built (comment L3428-3435), as SB-30 (CONFIRMED by the AU3 check: "only the BEM and structure-exit pair has a guard, a start-up refusal") records. Not reached at the committed values (SYS L634 false). (2) Row 4 names main.py L3024-3026 and L3104-3106 as stale or contradictory sources but omits CG's own texts, which are stale against SYS L155 `delivery_enabled: true`: CG L111-112 "any call before the flip is an alarm (delivery_enabled=false today)" and CG L71-72 "dormant tripwire until the 4-Aug flip" (cited by AU5 as AU5-IS-002 under GT-33); the brief requires every stale source to be named. (3) Row 24 (values with no key) lists TRM's `market_hours_guard` but not that TRM's market window is the module constants `DEFAULT_MARKET_OPEN` 09:15 and `DEFAULT_MARKET_CLOSE` 15:30 (core/market_windows.py L25-26, used at TRM L287-288) and not the configured `trading_hours` (SYS L27 onward); add RQ-02 (AU2; CONFIRMED by the AU2 check) to its records. Completeness: no further key is read on an A11 path; OP's `rate_limit_backoff` (main.py L3073; OP L627) is read only in OP `place()` (OP L1316, A10's entry side); no environment variable is read in the nine A11 files (gg.sh, D-07, `os.environ|getenv`: no match). Committed values are given as FACT about the file and production values as UNKNOWN / NOT ESTABLISHED (table preamble); no row carries a result. |
| STUDY section 11 | Threads, locks, dispatch (table 2.6.2) | CONFIRMED | EV L290-296 (one-worker executor per asynchronous subscription, prefix `ev_<Event>`), L317-319, L321-336, L338-345, L354-365; OP L693, L697, L700; ST L194-195; SR L113-114 (`async_dispatch=True`); OM L144; MON L508-511 ("order-monitor", daemon); LF L142-147 ("live-feed-consumer"), L211-232 (weak references), L594-618 (one try per callback, CRITICAL), L644-653 ("live-feed-consumer-restarted"), L246-248 and L410-414 (reconnect callback, called from `_on_reconnect` L378); main.py L2193, L2964-2971, L2992-2994, L3088 (OP's instrument cache, which the retry registration needs, OP L3398); OP L3386-3395 (queue write under the lock), L3398-3409 (flag read and written after the with-block, outside any lock), L3431, L3438-3489; CG L123-124, L134, L137, L140-141; data/candle_store.py L113-116; STM L144-151, L170-171; TRM L98, L109-110, L129-138, L262-267, L309-320; ORC L337, L428-451, L640-654, L665-689, L691-707; CGM L105. Row 2's facts are established from the code (open point 4); no row carries a result. |
| STUDY section 12 | Restart, start-up and shutdown order (table 2.6.3) | CONFIRMED | Start-up order re-proved: main.py L2964-2971, L2973-2994, L3027-3039 (comment L3037-3038), L3046-3050, L3061, L3093, L3109, L3144, L3807, L3866, L3878-3880, L3889-3893, L3894-3899, L3922, L3947, L3952, L3955, L3956-3958 (handlers L1570-1579, event set L1573), L3960, L3961, L3974-3977, L4249, L4252; ORC L428, L435-439, L442, L446-451. Shutdown re-proved: L1599, L1627-1629, L1739, L1753, L1758, L1762, L1766-1768, L1774, L1788, L1792, L1828. Restart rows: OP L650; CGM L94, L100, L104; ORC L1524. Form note: the restart row "GTT of a DELIVERY trade" cites GT-32 and GT-23 without the P7-S130 mark that the row above gives RQ-27 (both are P7-S130-dependent in AU5's list, CONFIRMED by the AU5 check); a table row carries no Depends field, so nothing changes. |
| STUDY section 13 | Escaping exceptions and final handlers (table 2.6.4) | CONFIRMED | core/exceptions.py L30, L158, L166, L180, L243, L261, L284, L393 re-proved (classes and bases as stated; L411 is InstrumentNotFoundError, the end of the range cited in 2.6.5); main.py L4285-4293 (`__main__`: TradingSystemError, then Exception); MON L623-630, L1343-1349; LF L605-618; TRM L129-138, L309-320; CGM L258-275 (reads L261-265 before the try at L267; except TypeError, ValueError, AttributeError L274); ORC L435-439, L652-654, L683-689, L704-707; CGM L108-110 (docstring "for logging/tests", L109), L436-445 (ERROR L441 and WARNING alert L442-443 through `_alert`, CGM L742-748, the notifier). Each final handler's caught classes are named (open point 13). |
| STUDY section 14 | Boundary map (table 2.6.5) | CONFIRMED | Index lines re-read at 5537631: L57 (A01), L66 (A02), L75 (A03), L84 (A04), L93 (A05), L102 (A06), L111 (A07), L120 (A08), L129 (A09), L138 (A10), L147 (A11's nine files), L156 (A12), L165 (A13), L174 (A14), L183 (A15), L192 (A16), L201 (A17), L210 (A20), L219 (A18), L228 (A19): each is that topic's "Paths" line; L282 lists file counts per topic with no A11 entry (A11 owns no script). A-side lines re-proved: OP L479, L517, L535, L2406-2407, L2944, L3780, L3886-3889; CGM L720-728; TRM L273-276; FEE L151-153; main.py L2628, L3034, L3114, L3148, L3974-3975. See Section F for the A12 row's restart limit. |
| P7-S001..P7-S133 | 135 statements (133 + P7-M01, P7-M02) | CONFIRMED (with a note) | The evidence file holds 135 distinct statement IDs (P7-S001 to P7-S133, P7-M01, P7-M02; checker's count). The writer's reading across four runs cannot be re-proved from the draft; the checker read the statements the records and dispositions cite and STUDY section 19 in full (STUDY L963-1002). Statements found wrong or one-line off: O-03 (Section F) and I-04 (Section I). |
| EV-HO | EV-HO and EV-INV | CONFIRMED | All B and C quotations found verbatim in EV-HO or the OIR (quotecheck.py); the reference-only attribution notes are on C-b1 to C-b4 above; FH-37's EV-INV row is cited in 2.5; no EV-HO entry changed. |
| P7-S129 | P7-S129, P7-S130, P7-S132 OPEN FOR RAMA | CONFIRMED (with a note) | Preserved: no answer, owner topic or relabelling (draft section 10; STUDY L967-976 wording checked). The draft's own list (LC-03 on P7-S130, GTT-route MATCH part; LC-07 on SQ2; LC-11 on SQ1, A12-placed-exit part) is right for those three, and the parts' pointer lists equal the lists as the checks correct them (AU1 FP-02; AU2 RQ-27 and RQ-29 with RQ-06 removed; AU4 XF-18, XF-32, XF-48 with XF-09 dropped; AU5 GT-03 and eight P7-S130 records). One further mark is due: LC-06's clause that an exit retry queued in the shutdown window is "left to the next process (where the exit-retry queue is lost: RQ-27)" is, for a DELIVERY trade, the first case of P7-S130 (STUDY L973), for which AU2 marks RQ-27 and AU5 marks GT-02, GT-08 and GT-32; see A.2 Addenda, LC-06, and Section G point 12. |
| P7-S131 | Answered (STUDY 19.2) | CONFIRMED | STUDY L980: answered by the approved index; carried unchanged; no AU7 record rests on it. |
| P7-S119 | P7-S119 to P7-S128 allocation notes | CONFIRMED (with a note) | STUDY L984-1002: carried unchanged with P4-S191, P4-S193, P5-S121 (F-17). "No AU7 record depends on them" holds in the sense that no LC result turns on a note; LC-10 and LC-11 meet the subjects of P7-S119 (A12's recovery adoption is a pointer) and P7-S120 (A12's recovery SL against a queued retry, consolidated in P7) and treat A12's code as pointers, consistent with both notes, which stand. |

### B.2 Addenda (Section B rows revised after saving; one row at most per line)

| Slice line | STUDY or item ID | Verdict | Note |
|---|---|---|---|
| STUDY section 13 | Escaping exceptions and final handlers (table 2.6.4) | CORRECTED (supersedes the main row's CONFIRMED) | (1) Row 7 says "a broker-gather deferral alerts WARNING inside CGM itself (CGM L441-445)" for the routes `adopt_orphan_gtts` and `reconcile`: true for `reconcile()` (CGM `_gather` L436-445; return at L122-125) but not for the adoption prepass, whose own broker read logs ERROR and returns `["adopt_deferred:broker_unavailable"]` with no alert (CGM L173-177); its result is also discarded at ORC L705. Facts established from the code; proposed GT-51 (AU5 check; unresolved) is on the same subject and is not relied on. (2) Row 12 cites `__main__` as main.py L4286-4293; the block starts at L4285 (`if __name__ == "__main__":`), as the STUDY cites it (Section F, O-03). No table row result is involved. |

The E-ID and FH outcome check:
- E-IDs: slice section E is empty; draft 2.4 says "None allocated (slice section E is empty)": CONFIRMED.
- FH rows: the slice's only FH row is FH-37; draft 2.5 gives it "cited only (D-49, D-52 D1)" with the citing records
  LC-05, LC-03 and LC-16: CONFIRMED. FH-36 and FH-38 are not AU7's slice rows; the draft cites them only (2.6.5 A09 and
  A10 rows, LC-16), which is right.
- Slice lines with a disposition row: A 18, B 29, C 29, D 14, F 1, G 14, H 3 = 108 (every line once).

## Section C — Proposed new records and missed items
STATUS: DONE (1 proposed record; 6 missed items recorded as corrections)

Completeness search (cross-part subjects only, as BRIEF_AU7 section 1 limits AU7): EXITING writers and readers
(gg.sh `EXITING` over the nine A11 files, OP, OM, SS, capital/kill_switch.py, ORC); every trades-status compare-and-swap
on a close path (OM L661, SS L2433, SS L1818, SS L1510-1532); the product scope of A13's EXITING writer
(capital/kill_switch.py L1748-1760); the thread registrations of 2.6.2; the start-up and shutdown order of 2.6.3; the
restart rehydration (FH-37 rows); configuration reads (2.6.1). One subject no record covers is proposed below; the
other gaps are corrections to existing rows.

##### proposed LC-25 — The GTT close's compare-and-swap excludes EXITING, so a GTT fire on an EXITING delivery trade is treated as a duplicate: the gtt_state row is cleaned and nothing closes, costs or releases the trade on the A11 side (ISSUE; reach at the committed configuration NOT ESTABLISHED; KNOWN DEFECT considered, not given)
- **Area and flow:** STUDY 9.2 and 9.4 (states, idempotency), cross-part: AU5 (CGM `_finalize_gtt_exit`, the GTT close)
  against AU2 and AU4 (OP's EXITING write and OM's close) and A12 (CHECK1, the stuck-EXITING check; pointers); draft
  section 12 item 3 (open point) and LC-24 (MATCH).
- **Issue category (and categories examined):** consistency across components (primary); intended against actual; flow
  and state; failure handling.
- **Intended behaviour and source:** AU7C-IS-001 (CGM L553-554, comment in the refused branch): "already finalised by
  another observer (or already terminal) — just ensure the gtt_state row is cleaned so it stops being reconciled.";
  AU7C-IS-002 (core/state_store.py L2424-2428, `mark_trade_closed_gtt` docstring): "Returns True iff THIS call
  transitioned the row — a duplicate observer (postback + reconcile, 3.5e) gets False and MUST NOT double-release
  capital." (both HISTORICAL). The same fix family's other closes accept EXITING: OM L661 and SS L1818 (AU7-IS-044
  context, LC-19, LC-24).
- **Actual code path (970aabf):** CGM `_finalize_gtt_exit` L544-556: `if not self._store.mark_trade_closed_gtt(...)`
  (L552) -> `set_gtt_state_status(r["gtt_id"], "CLEANED", ...)` (L555) and `return f"gtt_exit_dup:{symbol}"` (L556),
  before the trade read, the costs, the release and PositionClosed (L558 onward); SS `mark_trade_closed_gtt`
  L2423-2437, predicate `AND status IN ('OPEN', 'PARTIAL')` (L2433). EXITING writers: OP `_mark_trade_exiting`
  L3817-3829 (calls L3894, L3960; no predicate); SEM L349-363 (not built); A13's flatten L1521-1557, which skips a
  trade whose ENTRY row's product is CNC (capital/kill_switch.py L1748-1760: "HARD_KILL flattens intraday only").
- **Actual behaviour and effective value:** FACT: for a trade whose status is EXITING, the GTT close's update matches no
  row, so CGM takes the duplicate branch: the `gtt_state` row becomes CLEANED and the call returns with no
  `trades` close, no cost record, no release and no PositionClosed; the trade stays EXITING. INTERPRETATION: the row
  is then outside the ACTIVE-row delivery exclusion that A12 applies (ORC L866), and the trade is ended only by A12
  (CHECK1's CLOSED_MANUAL, SS L1818, or the stuck-EXITING check after 30 minutes, ORC L955, L1524; pointers), so a
  system-owned GTT exit is recorded as a manual close. Reach: at the committed configuration no established route
  marks a delivery trade EXITING while its GTT is ACTIVE: A13's flatten skips CNC (above), SEM is not built (SYS
  L634), and OP's emergency exit would have to run for a trade that already holds an ACTIVE GTT (for example a failed
  `modify_gtt` of a cached GTT, CG L123-137); whether that arises is NOT ESTABLISHED. Occurrence UNKNOWN / NOT
  ESTABLISHED.
- **Evidence and reasoning:** draft section 12 item 3 (facts re-proved here, with the A13 route removed: see Section F,
  item 12.3); GT-22 (quotes the predicate only), GT-17 (closure axes on GTT closes), LC-01, LC-19, LC-24. The branch's
  own comment (AU7C-IS-001) states that a refusal means another observer finalised the trade or the trade is terminal;
  an EXITING trade is neither, so the code's outcome differs from its stated premise (BRIEF_AUDIT_COMMON section 5:
  intended against actual).
- **Result and classification:** ISSUE (consistency across components: the GTT close's live set differs from OM's
  and CHECK1's; intended against actual on the refused branch). KNOWN DEFECT considered, not given: (a) holds (the
  compare-and-swap gate and the duplicate branch); (b) holds (for an EXITING row the update matches nothing by SQL
  semantics, every time); (c) not established (no source says CGM handles an EXITING trade, and no established
  committed route produces the case); (d) not reached.
- **Severity or impact:** no severity word: the reach is not established, so "latent" is not supported on the
  evidence; where the case occurs it concerns the capital release, the costs and the closure record of a closed
  position (not minor).
- **Owner:** A11 (CGM's close; AU5's subject); A03 (the predicate as written, as consumed); A12 (CHECK1 and the
  stuck-EXITING check, pointers); A13 (its flatten's CNC scope, call and consequence only).
- **Cross-reference:** draft section 12 item 3; LC-24 (MATCH stands: a refused close is not a double close); LC-01;
  GT-22, GT-17 (AU5); D-U-04 (A11-U-04) unchanged.
- **Depends on:** none (P7-S130's facts are the memory-only queue, the adoption prepass and A12's overnight check;
  P7-S132 SQ1 concerns exits that A12 places).
- **Rama:** Rama's intent would be needed on whether a GTT fire on a trade already marked EXITING was meant to close it
  as a GTT exit.

Missed items recorded as corrections (no new record needed):
1. LC-11 and A-011: the restart limit of the A12-placed-exit part (Section A, LC-11; Section B, A-011).
2. Table 2.6.1 row 13: the config auditor's co-enablement finding is a BLOCK enforced at main.py L3436-3443, not a
   warning (Section B, STUDY section 10).
3. Table 2.6.1 row 4: CG L71-72 and L111-112 are stale delivery-flag texts not named (Section B, STUDY section 10).
4. Table 2.6.1 row 24: TRM's module-constant market window and RQ-02 (Section B, STUDY section 10).
5. Section 12 item 3: A13's flatten does not mark a CNC trade EXITING (Section F, item 12.3).
6. LC-06's P7-S130 part-mark (A.2 Addenda).

## Section D — Intent-source re-search (level 2)
STATUS: DONE (10 families re-searched; 13 sources added; 7 corrections to cited sources)

Every legacy text below is HISTORICAL. Searches in the legacy clone ran through AU7_CHECK/tools/gg.sh (git grep with the
four D-07 exclusions); searches in algocore_system named their files.

| Family (Document 04 section 5.1) | How searched (checker) | What found | Sources added |
|---|---|---|---|
| Configuration by key (YAML, schema comments, loaders) | each 2.6.1 key re-read in SYS, CL and core/config_auditor.py group A (L187-237), and the construction guards that consume group A in main.py (L3428-3464) | the draft's key comments confirmed; the co-enablement rule is a BLOCK enforced at start-up (Section B, STUDY section 10) | AU7C-IS-005 |
| Environment variables (names only) | `os.environ|getenv\(` over the nine A11 files and OP, OM, FEE, LIM, CO | no match | none |
| Strategy files | `intent`, `order_protocol`, `trailing_sl_enabled`, `smart_tgt_*`, `tgt_risk_reward` in config/strategies/ (first run, LC-16) | values as FACT about the files; no lifecycle intent | none |
| Documents and legacy technical records | docs/ for `_finalize_gtt_exit|mark_trade_closed_gtt|gtt_exit_dup` and `MAIN15|[Rr]everse-order shutdown|shutdown order`; the five existing technical records for EXITING, rehydration and the A11 managers; record 03 L117 and L284 read | MAIN15's step list (a legacy module specification) states the stop order the code follows for STM, ORC, MON and the feed; docs/05_incident_response.md names `_finalize_gtt_exit` as the only delivery close; record 03 as O-04 states | AU7C-IS-003, AU7C-IS-004 |
| Comments and docstrings | read at every cited site and at the new sites (CGM L544-556; SS L2423-2428; CG L71-72, L111-112; capital/kill_switch.py L1742-1760; OP L786-794, L2852-2853, L400-404; orders/eod_squareoff.py L11-13, L37; scripts/alert_watcher.py L5-7) | the refused GTT close's stated premise; stale delivery-flag texts in CG; A13's CNC exclusion; OP's failure policy against FH-37's ENTRY skip; the EOD fill-flow text against OP's "does not currently populate _fill_map" | AU7C-IS-001, -002, -006 to -011 |
| Function and variable names | `_finalize_gtt_exit`, `mark_trade_closed_gtt` ("idempotency gate"), `_FLATTEN_LIVE_TRADE_STATUSES`, `_ltp_callback_registered`, `_tick_dispatcher`, `cancel_all_entry_orders` | consistent with the comments; none states an intent the comments contradict | none |
| Log and alert texts | "gtt_exit_dup:" (CGM L556), "q4c_structure_exit_trailing_sl_contradiction" (main.py L3441), "HARD_KILL flattens intraday only" (capital/kill_switch.py L1753), "GTT reconcile deferred" (CGM L442), the LF CRITICAL text (LF L613-617, message from L614) | no text states that a log line raises an alert (LC-08 stands) | none |
| Tests (stated expectations only; never run) | `gtt_exit_dup|mark_trade_closed_gtt` and EXITING with GTT over tests/; shutdown-order test names | the duplicate branch's only stated case is a CLOSED trade observed again; no test of an EXITING trade's GTT close; the one shutdown-order test is A01's (webhook before signal processor, tests/unit/test_e4_event_loop_safety.py L339) | AU7C-IS-012 |
| Earlier approved records and registers | A01 AUDIT (C14, C15, C20, IC-55, IC-58: L298, L301, L385-386, L391); A03 AUDIT and RTR for `mark_trade_closed_gtt`, L2433 and EXITING; the Decision Register for EXITING, shutdown order and GTT | A01 C20 already cites MAIN15 (the draft cites C20 in section 12 item 9, but no LC record cites MAIN15's step list); A03 P-05 (A03 AUDIT L1632-1642: flag writes move `updated_at`, which the stuck-EXITING reader treats as entry into EXITING) is A03's record on RQ-04's subject, no AU7 change; no approved record names the GTT close's EXITING exclusion | AU7C-IS-013 (A01 C20 as the approved record of the MAIN15 order) |
| Rama's recorded intent | Decision Register (EXITING, shutdown, restart, GTT terms); the OIR answers of C-01 to C-25 (first run, quotecheck) | no Rama statement on these subjects; every C entry's answer field as quoted | none |

Added sources (HISTORICAL; AU7C-IS-nnn):

| ID | File:lines | Quoted words | Records affected |
|---|---|---|---|
| AU7C-IS-001 | orders/cnc_gtt_monitor.py L553-554 | "already finalised by another observer (or already terminal) — just ensure the gtt_state row is cleaned so it stops being reconciled." | proposed LC-25 (the draft cites the same words as AU7-IS-051 for LC-24) |
| AU7C-IS-002 | core/state_store.py L2424-2428 | "Returns True iff THIS call transitioned the row — a duplicate observer (postback + reconcile, 3.5e) gets False and MUST NOT double-release capital." | proposed LC-25; LC-24 |
| AU7C-IS-003 | docs/05_incident_response.md L171-172 | "`_finalize_gtt_exit` is the ONLY path that closes a delivery trade **and** releases its reservation" | proposed LC-25; LC-16 (context: OP's exit-fill close of a DELIVERY trade is a second path, contrary to this text) |
| AU7C-IS-004 | docs/web_claude/01_module_instructions/module_34_main.txt L299-317 (MAIN15) | "Clean shutdown order (reverse of start):" ... "5. smart_tgt.stop()" "6. order_reconciler.stop()" "7. order_monitor.stop()" "8. live_feed.disconnect()" ... "11. store.close()" | LC-06 (its MATCH part: the code stops STM, ORC, MON and the feed in MAIN15's order, L1753, L1762, L1774, L1788, so the order itself is as this specification states; LC-06's ISSUE rests on the weakness the code demonstrates, not on "intended against actual"; KNOWN DEFECT (d) fails for the order); LC-04 (context) |
| AU7C-IS-005 | main.py L3428-3435 | "structure_exit makes StructureExitManager the SINGLE SL owner; a strategy that also trails its SL (trailing_sl_enabled) would race it on one leg. ... re-run it here WITH the loaded strategies and fail-fast BEFORE any structure-exit / zone infra is built." | table 2.6.1 row 13 (Section B); SB-30 (consistent) |
| AU7C-IS-006 | orders/cnc_gtt.py L71-72 and L111-112 | "dormant tripwire until the 4-Aug flip"; "any call before the flip is an alarm (delivery_enabled=false today)." (STALE against SYS L155 `delivery_enabled: true`; AU5 cites them as AU5-IS-002) | table 2.6.1 row 4 (Section B) |
| AU7C-IS-007 | capital/kill_switch.py L1742-1743, L1749-1760 | "a delivery (CNC) trade SURVIVES a HARD_KILL"; "HARD_KILL flattens intraday only" | draft section 12 item 3 (Section F); proposed LC-25 (reach) |
| AU7C-IS-008 | orders/order_placer.py L2852-2853 | "position is live with NO SL. This is a capital-protection breach" | LC-05 (basis of its ISSUE, Section A); the AU1 check cites the same lines for proposed FP-41 (unresolved) |
| AU7C-IS-009 | orders/order_placer.py L786-794 (`rehydrate_fill_map` docstring; A10's, FH-37 cited only) | "ENTRY legs are intentionally skipped: their reservation_id is gone post-restart and capital state is reconstructed by fund_manager.rehydrate_from_open_trades." | LC-05 (the conflicting source of its ISSUE) |
| AU7C-IS-010 | orders/eod_squareoff.py L11-13 and L37 (A12's file) | "Publishes PositionClosed via order_monitor fill flow (not directly)."; "Does NOT call fund_manager on exit fills (order_monitor's flow)" (contradicts AU7-IS-027, OP L403-404, before a restart; agrees with it after a restart, when FH-37 rehydrates the EOD rows; the AU4 check names the same lines as AU4C-IS-003) | LC-11 (A12-placed-exit part and its restart limit, Section A) |
| AU7C-IS-011 | scripts/alert_watcher.py L5-8, quoted words L7-8 (A14's) | "Finds .flag sentinel files written by alerts/critical.py, sends each via SMTP email" | LC-08 (with AU7-IS-019; Section I, I-02) |
| AU7C-IS-012 | tests/unit/test_cnc_gtt_monitor.py L145-157 (stated expectation only; never run) | "simulate a duplicate observer: row flipped back to ACTIVE while trade is CLOSED"; "NO double release (3.5e)" | proposed LC-25 (the branch's tested case is a CLOSED trade, not an EXITING one); LC-24 |
| AU7C-IS-013 | A01_AUDIT_2026-11-05.md L391 (C20) and L298 (IC-55) | "Shutdown order against startup order | NARROWED to a documentation mismatch"; "IC-55. Shutdown order: "reverse of start", processor first (MAIN15) against webhook first (SPEC X.1, H-16) against BLOCKER #5 start order." | LC-06 (A01's record of the same order text; not changed) |

Corrections to cited sources:
1. AU7-IS-003 (KS L954-964, cited by LC-01 as the write SEM mirrors) is STALE: at 970aabf those lines are KS9's
   persist-first docstring and a store transaction; the EXITING write is KS L1521-1557 (Section A, LC-01).
2. AU7-IS-001: the quoted M-C8 text is KS L1526-1531 (L1532 continues) (Section A, LC-01).
3. AU7-IS-019 (ORC L4088-4089) is mischaracterised as a relay to Telegram: the watcher reads sentinel files and sends
   e-mail (AU7C-IS-011; Section I, I-02); the draft's O-02 notes the sentinel files but not the channel.
4. AU7-IS-032 (OP L432-437, "Mirrors order_reconciler._TERMINAL_ORDER_STATUSES") is itself inexact: OP's set has
   REJECTED, ORC L108-110 does not (Section A, LC-14; Section I, I-03); name it as a contradictory source.
5. AU7-IS-027 (OP L403-404, "eod_squareoff does not currently populate _fill_map") is right for the live map before a
   restart only; FH-37 rehydrates non-terminal EOD rows after a restart (OP L818-832), and AU7C-IS-010 states the EOD
   fill flow closes the trade (Section A, LC-11).
6. Table 2.6.1 row 13 mischaracterises core/config_auditor.py L217-237 as a warning (Section B, STUDY section 10).
7. AU7-IS-054: section 1.3 cites docs/SYSTEM_MAP.md L1075-1076, section 9 L1075-1077; the quoted words run to L1077
   (form only).

## Section E — Inherited and added-side items check
STATUS: DONE (29 primary items, 2 added sides; the 29 OIR entries are checked one row each in Section B, C-01 to C-b4)

Quotations: every quoted fragment of draft 2.3 was found verbatim in EV-HO (quotecheck.py; EV-HO line printed for
each row). Original records sampled at 5537631: A01 AUDIT L385-386 (C14 and C15: ISSUE; FACT; INTERPRETATION; owner
A01, with A12, A04, A05, A06, A07, A11, A15 for what can raise in C15) agree with EV-HO's text; EV-HO's AGREED status
and Group B treatment are the reconciled entries EV-HO quotes. No item is answered, re-asked, closed, re-owned or
reclassified in the draft (open point 15).

| Item | Original topic and ID | Quoted fields unchanged | A11 side as the draft gives it | Records | Verdict |
|---|---|---|---|---|---|
| B-002 L1-002 | A01 C14 | yes (EV-HO L219-224) | right: feed L3947, monitor L3960, reconciler L3961 before STM L3976 and TRM L3977; handlers L3958 | LC-04; 2.6.3 | CONFIRMED |
| B-003 L1-003 | A01 C15 | yes (EV-HO L232 onward) | right: STM `start()` unguarded store read and casts (STM L173, L186-190); TRM L102-112 | LC-04; SB-13 | CONFIRMED |
| B-012 L1-012 | A02 K-12 | yes (EV-HO L355 onward) | right (floors and casts re-proved, LC-20) | LC-20; SB-40, XF-15 | CONFIRMED |
| B-013 L1-013 | A02 K-21 | yes (EV-HO L368 onward) | right (LC-21) | LC-21 | CONFIRMED |
| B-054 L1-054 | A04 CG-12 | yes (EV-HO L922 onward; EV-HO's truncation kept) | right (OP L4026-4034, CG L229-234, STM L740-748, STM L57) | LC-12 | CONFIRMED |
| B-063 L1-063 | A05 FB-01 | yes (EV-HO L1042) | right (no A11 reader; LC-23's search) | LC-23 | CONFIRMED |
| B-064 L1-064 | A05 FB-02 | yes (EV-HO L1055) | right | LC-23 | CONFIRMED |
| B-065 L1-065 | A05 FB-07 | yes (EV-HO L1068) | right; stays UNKNOWN / NOT ESTABLISHED as A05 records it | LC-23 | CONFIRMED |
| B-066 L1-066 | A05 FB-14 | yes (EV-HO L1081) | right | LC-23 | CONFIRMED |
| B-067 L1-067 | A05 XC-04 | yes (EV-HO L1094) | right (SR L159; OP L4051, L4054; STM L746-748; PM L27) | LC-12 | CONFIRMED |
| B-085 L1-085 | A09 PD-14 | yes (EV-HO L1331; OIR A09-41 quoted unchanged) | right (LC-13) | LC-13 | CONFIRMED |
| B-110 R-01 | A02 T-07 | yes (EV-HO L1690) | right (as B-013) | LC-21 | CONFIRMED |
| B-112 R-03 | A03 H-09 | yes (EV-HO L1712) | right: no A11 file (the nine and OP's A11 rows) inserts, replaces or deletes a trades row (gg.sh, D-07: no match); every A11 status write is an UPDATE | LC-19, LC-01 | CONFIRMED |
| B-114 R-05 | A03 R-01 | yes (EV-HO L1734) | right (OP L3823; SEM L352-356, L397-402, L483-499; SBM L257-283) | LC-01, LC-19, LC-14 | CONFIRMED |
| B-115 R-06 | A03 R-09 | yes (EV-HO L1745) | right (sets re-proved, LC-14) | LC-14 | CONFIRMED |
| B-117 R-08 | A04 CL-17 | yes (EV-HO L1770) | right (LC-22) | LC-22 | CONFIRMED |
| B-120 R-11 | A04 RD-07 | yes (EV-HO L1812) | right: no A11 call in any form (Section A, LC-17; open point 11) | LC-17 | CONFIRMED |
| B-121 R-12 | A04 MO-25 | yes (EV-HO L1823) | right (CGM L185, L326, L500-501) | LC-14 | CONFIRMED |
| B-123 R-14 | A05 IN-09 | yes (EV-HO L1845) | right; stays UNKNOWN / NOT ESTABLISHED | LC-12; RQ-07 | CONFIRMED |
| B-126 R-17 | A01 S-28 | yes (EV-HO L1887) | right (main.py L2946, L2973; A01 AUDIT L521 range L2927 to L2994) | LC-18 | CONFIRMED |
| B-127 R-18 | A01 S-29 | yes (EV-HO L1898) | right (main.py L3027, L3061, L3095, L3109, L3144; A01 AUDIT L522 range L2996 to L3155) | LC-18 | CONFIRMED |
| B-129 R-20 | A02 K-47 | yes (EV-HO L1920) | right (main.py L3021, L3029-3030, L3084; L3030 passes `sl_limit_offset_pct` as CG's TGT offset) | LC-20, LC-21; FP-25, GT-34, GT-48, RQ-41 | CONFIRMED |
| B-135 R-26 | A03 H-28 | yes (EV-HO L1986) | right (as B-112) | LC-19 | CONFIRMED |
| B-144 R-35 | A03 R-25 | yes (EV-HO L2085) | right (OP L3826-3829; SEM L358-362) | LC-19; LC-01 | CONFIRMED |
| B-145 R-36 | A03 R-42 | yes (EV-HO L2096) | right (CGM L558-559; SR L266, L275, L292) | LC-15; GT-16, SH-20 | CONFIRMED |
| B-148 R-39 | A04 CS-18 | yes (EV-HO L2132) | right (LC-22) | LC-22 | CONFIRMED |
| B-163 R-54 | A10 AX-10 | yes (EV-HO L2315-2319) | right: A10's MATCH stays A10's; LC-05 is the A11 receiving side (LC-05 CORRECTED for its basis; the pointer holds) | LC-05; FH-37 | CONFIRMED |
| B-166 M2 A05 CA-10 | A05 CA-10 (M2 pointer) | yes (EV-HO L2353) | right (main.py L1739, L1753, L1758 before L1774, L1788); D-42 (2) pointer form | LC-06 | CONFIRMED |
| B-169 M2 A09 PD-03 | A09 PD-03 (M2 pointer) | yes (EV-HO L2380) | right (`round_to_tick(` in the nine files: BEM L280, SEM L529, CG L115-116 only) | LC-12 | CONFIRMED |
| B-028 L1-028 (added side) | A03 R-02; AU4 primary, "also: AU7" (manifest L240) | yes (EV-HO L569) | marked "disposition in AU4" (right; AU4 draft L269, CONFIRMED by the AU4 check L151); AU7's side: the cross-part EXITING view | LC-01; LC-19 | CONFIRMED |
| B-125 R-16 (added side) | A10 AL-10; AU4 primary, "also: AU7" (manifest L337) | yes (EV-HO L1873) | marked "disposition in AU4" (right; AU4 draft L293, CONFIRMED by the AU4 check L175); stays UNKNOWN / NOT ESTABLISHED; AU7's side: 2.6.2 row 1 | 2.6.2; D-U-07 | CONFIRMED |

## Section F — The writer's sections 5 to 12, item by item; recomputed totals
STATUS: DONE

### F.5 Section 5 (handoffs; 15 rows)

| Row | Verdict | Note |
|---|---|---|
| A01 | CONFIRMED | C14, C15, S-28, S-29, C20 cited, not changed (A01 AUDIT L385-386, L391, L521-522). |
| A02 | CONFIRMED | Keys and definitions stay A02's; 2.6.1 corrections (Section B) do not touch the handoff. |
| A03 | CONFIRMED | H-09, H-28, R-01, R-09, R-25, R-42 and the ten OIR entries; trigger and store methods stay A03's. Proposed LC-25 adds A03's predicate as consumed (SS L2433). |
| A04 | CONFIRMED | LC-17's caller list correction (main.py L3134 binds `get_open_orders` into A12's reconciler) is A12's and A04's, not an A11 handoff. |
| A05 | CONFIRMED | IN-09 stays UNKNOWN; the callback isolation (LF L605-618) as relied on. |
| A06, A07 | CONFIRMED | main.py L3974-3975. |
| A08 | CONFIRMED | SEM L70; XF-44, XF-17. |
| A09 | CONFIRMED | FH-36 cited only; release arithmetic A09's. |
| A10 | CONFIRMED | FH-37 cited only (2.5). |
| A12 | CORRECTED | Add LC-11's restart limit (A12 'EOD' and G5b 'SL' rows rehydrated by FH-37 close through OP's handler after a restart; Section A, LC-11) and, if adopted, proposed LC-25 (CHECK1 and the stuck-EXITING check end an EXITING delivery trade whose GTT close was refused). A12's decisions stay A12's. |
| A13 | CONFIRMED (with a note) | A13's flatten excludes CNC trades (capital/kill_switch.py L1748-1760), which narrows section 12 item 3 (F.12); the kill switch stays A13's. |
| A14 | CONFIRMED (with a note) | The watcher sends e-mail, not Telegram (AU7C-IS-011; I-02). |
| A15 | CONFIRMED | Pointers only. |
| A16, A17, A19, A20 | CONFIRMED | Index L192, L201, L228, L210; no crossing relied on. |
| A18 | CONFIRMED | Index L219; nothing relied on. |

### F.6 Section 6 (totals), recomputed

| Measure | Draft | Checker's recount | Verdict |
|---|---|---|---|
| Records | 24 (ISSUE 16, UNKNOWN 0, MATCH 8) | 24; no result changes (Section A); proposed LC-25 not counted (ISSUE if adopted) | CONFIRMED |
| ISSUE with MATCH parts | LC-01, LC-02, LC-03, LC-06, LC-08, LC-11, LC-12, LC-15 | same; LC-05's basis corrected (Section A) | CONFIRMED |
| KNOWN DEFECT given / contested | 0 / 0 | 0 / 0 | CONFIRMED |
| KNOWN DEFECT considered, not given | 15 (LC-01 to LC-07, LC-09 to LC-16) | 15; the condition lists of LC-04, LC-06, LC-10, LC-12, LC-14, LC-15 are completed by Section A (form); proposed LC-25 would add 1 | CONFIRMED (with the form corrections) |
| KNOWN DEFECT not considered ((a) fails) | 1 (LC-08) | 1; no MATCH row shows a mechanism that should have been considered (Section G point 6) | CONFIRMED |
| Severity "latent" | 12 records | 12, but LC-05's "latent" holds only for its failed-cancel branch (Section A, LC-05); "minor" given to none | CORRECTED (LC-05 basis) |
| Slice A | 18 (CONFIRMED 15, NARROWED 3) | 18; checker verdicts CONFIRMED 17, CORRECTED 1 (A-011, words) | CONFIRMED (counts) |
| Slice B | 29 + 2 added sides | 29 + 2; all CONFIRMED | CONFIRMED |
| Slice C | 29 (25 + 4 reference only) | 29; checker verdicts CONFIRMED 24, CORRECTED 5 (C-18; C-b1 to C-b4 attribution) | CONFIRMED (counts) |
| Slice D | 14 | 14; all CONFIRMED | CONFIRMED |
| Slice E, F, G, H | 0, 1, 14, 3 | 0, 1, 14, 3; G: CONFIRMED 12, CORRECTED 2 (STUDY section 10; STUDY section 13 by B.2 addendum) | CONFIRMED (counts) |
| All slice lines | 108 | 108 (A 18, B 29, C 29, D 14, F 1, G 14, H 3) | CONFIRMED |
| Records depending on OPEN FOR RAMA items | 3 (LC-03, LC-07, LC-11) | 4 with LC-06 (P7-S130, queued-exit-retry clause; A.2 Addenda) | CORRECTED |
| Intent sources | 54 | 54 cited; 13 added by the checker (AU7C-IS-001 to AU7C-IS-013) | CONFIRMED (count) |
| Rama questions / observations / scope items | 8 / 4 / 9 | 8 / 4 / 9 (Section F rows below) | CONFIRMED |
| Consolidated tables | 2.6.1 24; 2.6.2 10; 2.6.3 17 + 8 + 11; 2.6.4 14; 2.6.5 19 | same counts | CONFIRMED |

### F.7 Section 7 (could not establish; 13 items)

All 13 CONFIRMED: each is a runtime fact or an absent intent source, kept UNKNOWN / NOT ESTABLISHED, and none states that
a path did or did not run in production. Item 11's static side re-proved (core/schema.sql L316, L370-377: no UNIQUE
on the orders table). Addition (for proposed LC-25): whether any committed route marks a delivery trade EXITING while
its GTT is ACTIVE is not established statically (A13's flatten skips CNC; SEM unbuilt; OP's emergency exit on such a
trade needs a prior failure on a trade already holding a GTT).

### F.8 Section 8 (draft Rama questions; Q-01 to Q-08)

All 8 CONFIRMED: plain wording, each tied to its record, none asked or raised, none decides another topic's record.
Q-08 asks intent only and leaves the cost and release logic with A04 and A09. Proposed LC-25 carries its own draft
question in its Rama field (not added to the writer's list).

### F.9 Section 9 (intent sources AU7-IS-001 to AU7-IS-054)

CONFIRMED except the corrections listed in Section D (AU7-IS-001 line precision; AU7-IS-003 STALE; AU7-IS-019
mischaracterised channel; AU7-IS-027 true before a restart only; AU7-IS-032 itself inexact; AU7-IS-054 line range).
Each cited source was opened with its record in Section A.

### F.10 Section 10 (OPEN FOR RAMA dependencies)

CORRECTED: the three LC rows are right; add LC-06 (P7-S130, for the queued-exit-retry clause as it affects a DELIVERY
trade only; A.2 Addenda). The parts' pointer lists equal the lists as the checks correct them (Section B, P7-S129;
Section G point 12). Nothing is answered, relabelled or given an owner.

### F.11 Section 11 (records observations O-01 to O-04)

| Item | Verdict | Note |
|---|---|---|
| O-01 | CONFIRMED | AU4 check L253 and L512 drop XF-09 from P7-S132; AU7 follows the corrected list. |
| O-02 | CONFIRMED (with an addition) | ORC L4088-4089 against alerts/critical.py L65 right; the watcher also sends by SMTP e-mail, not to Telegram (scripts/alert_watcher.py L7-8; AU7C-IS-011; I-02). |
| O-03 | CORRECTED | First half NOT SUPPORTED: `if __name__ == "__main__":` is main.py L4285 (main.py has 4293 lines), so the STUDY's "L4285-4293" (EV-P7 L1093, L1096, L1195) is exact, not a one-line difference; the draft itself cites L4286-4293 in 2.6.4 row 12 and O-03, which is the inexact form. Second half CONFIRMED: CGM's first unguarded read `g.get("condition")` is L261; EV-P7 L1190 cites `cond.get` and `len` at L262-265, which is right for those two reads and omits L261. |
| O-04 | CONFIRMED | Record 03 L284: the teardown omits the STM, TRM and ORC stops (main.py L1753, L1758, L1762); `:1776` for the ENTRY cancel (L1768 at 970aabf) and `:1836` for `store.close()` (L1828); record 03 L117 gives the start as `main.py:3957`–`3999` while the steps run from L3922 (candle store) to L3977 (TRM start). No record changed. |

### F.12 Section 12 (scope notes and open points 1 to 9)

| Item | Verdict | Note |
|---|---|---|
| 1 | CONFIRMED (with a note) | No proposal is relied on as a disposition (Section G point 3). LC-05 and proposed FP-41 state the same static finding: if Claude adopts both, one finding is counted twice (Section H, H-1). |
| 2 | CONFIRMED | AU2 check F.6 (RQ-06 removed); AU4 check L253, L512 (XF-09 removed). |
| 3 | CORRECTED | Facts re-proved: SS L2430-2435 (`OPEN, PARTIAL`), OM L659-661 and SS L1818 (with EXITING), CGM L549-556 (refused branch: CLEANED, `gtt_exit_dup`, return), ORC L955, L1524. Change: "A13's flatten, KS L1521-1545" is not a route for a delivery trade: the flatten skips a trade whose ENTRY product is CNC before any EXITING write (capital/kill_switch.py L1748-1760). Treatment: BRIEF_AU7 section 1 asks for an LC record for a cross-part subject that no part record covers; the subject is cross-part (AU5's close against AU2's and AU4's EXITING and close predicates) and the draft says no part record names it, so a record is the expected form: proposed LC-25 (Section C). LC-24's MATCH is consistent with these facts (a refused close is not a double close; Section G point 9). |
| 4 | CONFIRMED (with a note) | As O-02: the relay channel is e-mail (A14's). |
| 5 | CONFIRMED (with a note) | ORC L437 and L687 call `reconcile()` as statements (result discarded); ORC L705 discards `adopt_orphan_gtts()` as well; CGM L109 "for logging/tests"; CGM L122-125 returns "deferred:broker_unavailable" after `_gather` alerts WARNING "GTT reconcile deferred" through the notifier (CGM L441-443, L742-748). Note: the adoption prepass does not use `_gather`: its own broker read logs ERROR "cnc_gtt_adoption: get_gtts failed" and returns ["adopt_deferred:broker_unavailable"] with no alert (CGM L173-177), so "the deferral ... alerts WARNING inside CGM" holds for `reconcile()` only (see B.2 Addenda, STUDY section 13). Recorded as facts, no result; GT-51 stays a proposal. |
| 6 | CONFIRMED | BEM constructed nowhere (LC-18). |
| 7 | CONFIRMED | FH-37 cited only (2.5). |
| 8 | CONFIRMED | EV-P7 L2071-2106 (P7-S133) carried by GT-25, LC-07, LC-13, LC-16 as written. |
| 9 | CONFIRMED (with a note) | A01 AUDIT L298 (IC-55), L391 (C20). Add that MAIN15's step list (AU7C-IS-004) itself places `smart_tgt.stop()` and `order_reconciler.stop()` before `order_monitor.stop()` and `live_feed.disconnect()`, so the order LC-06 examines is the specified one (Section D). |

## Section G — Open points of BRIEF_AU7_CHECK section 2
STATUS: DONE (17 points)

| # | Open point | Verdict | Evidence |
|---|---|---|---|
| 1 | Cross-part form of LC-01 to LC-16 | Holds, with form notes | Each record's "Area and flow" names two or more parts, or a part and another topic: LC-01 (AU2, AU4, A13, A03), LC-02 (AU2 to AU5, A12, A13), LC-03 (AU1, AU2, AU5), LC-04 (AU3, AU2, A01), LC-05 (AU1, A10's FH-37, A04; also the A11 side of B-163), LC-06 (AU1, AU2, AU3, AU6, A12, A04, A05), LC-07 (AU1, AU2, A01, A04, A13), LC-08 (AU2, AU4, AU5, AU6, A14, A15), LC-09 (AU2, A12), LC-10 (AU2, A12), LC-11 (AU2, AU4, A12), LC-12 (AU2, AU3, AU4, AU5, A04, A05), LC-13 (AU1, AU2, AU4, AU5, AU6, A09), LC-14 (AU2, AU3, AU4, A03, A12, A13), LC-15 (AU1, AU2, AU4, AU5, A12), LC-16 (AU2, AU4, AU5, A04, A09). No LC record restates a part record as its own finding; LC-05's static finding coincides with proposed FP-41 but is established from the code (H-1). Citation with the checks' verdicts: several part records CORRECTED by their checks are cited plain (FP-01, FP-03, FP-05, FP-06, RQ-03, RQ-09 in LC-08, RQ-17, RQ-21, RQ-22, RQ-27, GT-01, GT-10, GT-25 in LC-08, SB-16; Section A form notes), XF-25 is cited "as corrected" though CONFIRMED (LC-13), and XF-48 is cited plain in LC-11 where the AU4 check's correction (post-restart rehydration of A12 rows) changes a fact LC-11 states (Section A, LC-11: a material citation error). |
| 2 | Pointer dispositions cover in full | Holds except two | Checked row by row in Section B: every pointer's part record covers the subject, except C-18 (A05-14 names a second A11 side, the shadow tracker's bid/ask use, which needs SH-09 beside SB-20) and C-08 (the pointer to SH-28 should carry the AU6 check's result change to MATCH, as C-09 does). A-011's CONFIRMED words need LC-11's restart limit. |
| 3 | Reliance on unresolved proposals | None relied on; facts established | LC-05 against FP-16 (UNKNOWN, CORRECTED by the AU1 check) and proposed FP-41: LC-05's facts re-proved (OP L1774-1786, L818-820; MON L386-460; core/state_store.py L1074-1075; main.py L3952, L3955); it cross-references FP-41 and does not cite it as a disposition. 2.6.2 row 2 against proposed SH-57: facts only, re-proved (point 4). 2.6.4 row 7 and section 12 item 5 against proposed GT-51: facts only, re-proved (ORC L437, L687, L705; CGM L109, L122-125, L173-177, L436-445), with the precision in B.2 Addenda. Proposed SB-44, SB-45, XF-60 named as overlaps only. |
| 4 | Thread facts: OP's exit-retry callback and the dispatcher calling ST.on_tick | Same thread (facts only) | Both are registered on the one LiveFeedManager that main.py builds and passes to OP (`live_feed=live_feed` in the OP constructor, main.py L3080; OP's instrument cache set at main.py L3088, which the registration needs, OP L3398): `_tick_dispatcher` at main.py L2971 (calls `candle_store.on_tick` then `shadow_tracker.on_tick`, L2964-2969, no try) and `self._on_ltp_tick_for_retry` at OP L3408 (first queued exit retry; flag `_ltp_callback_registered` read and set at L3407-3409 after the queue's with-block ends at L3395, so outside any lock). LF `_consume_ticks` (from L526) calls every live callback in list order on its own thread, each in its own try with a CRITICAL log (LF L592-618); the thread is "live-feed-consumer" (LF L142-147) or, after a health restart, "live-feed-consumer-restarted" (LF L648-653), the same list in both. So OP's callback and ST's `on_tick` run on the same consumer thread, the dispatcher first within a batch (registered at construction, before any retry). LF's duplicate test compares `weak_cb() is fn` (LF L218-221); for a bound method each access yields a new object, so the test does not stop a second registration of OP's method; OP's flag is what prevents it. No result is given (proposed SH-57 stays unresolved). |
| 5 | ORC's use of CGM's reconcile return; alert on broker-gather failure | Both call sites discard; alert only on reconcile's gather | ORC L437 (`self._cnc_gtt_monitor.reconcile()`, start) and L687 (`reconcile(in_hours=True)`) are expression statements: the returned list (CGM L108-109, "for logging/tests") is discarded; ORC L705 discards the prepass's list too. CGM `_gather` logs ERROR and alerts WARNING "GTT reconcile deferred" on a broker failure (CGM L436-445), and `reconcile` returns with "deferred:broker_unavailable" (L122-125). The adoption prepass's broker failure logs ERROR only, with no alert (CGM L173-177). ORC call sites only (A12's file). |
| 6 | KNOWN DEFECT (none given, none contested; 15 considered; LC-08 not considered) | Holds; condition lists completed | Section A: (a) to (d) checked for each; the lists of LC-04 ((b) missing), LC-06 ((b), (c) missing), LC-10 ((d) missing), LC-12 ((d) missing), LC-14 ((d) missing) and LC-15 ((b) missing) are completed without changing "not given". LC-08: "(a) fails (no mechanism)" right (no notifier call or sentinel write on its six rows). No MATCH row (LC-17 to LC-24) shows a mechanism that fails for certain where its sources say it handles the case; the GTT close's EXITING refusal, which LC-24's paths contain, is a separate subject (proposed LC-25: (a), (b) hold; (c) not established; not given). |
| 7 | Severity bases | Hold except LC-05 | "latent" in LC-01, LC-04, LC-07, LC-09, LC-10, LC-11, LC-12, LC-13, LC-14, LC-15, LC-16 rests on an input, wiring, switch or server answer other than the committed or established ones (each checked in Section A against SYS and main.py). LC-05's "latent" holds only for the failed entry cancel at shutdown (a broker answer other than the established one); a stop that skips `_shutdown` (LC-04's route, or a kill signal other than SIGINT/SIGTERM, main.py L1575-1579) needs no such input, so "latent" does not apply there. Every "not minor" names protection, alerting, recovery or capital as its basis; "minor" is used nowhere. |
| 8 | Reachability statements | Hold | Every record and table row states reach; the statements agree with main.py (constructions L2946 to L3155, SEM under L3807, BEM and SBM never built) and SYS (L142, L155, L487, L504, L634, L642). Proposed LC-25 states its reach as not established. |
| 9 | Section 12 item 3 (open point) | Facts right except the A13 route; a record is the expected form; LC-24 consistent | SS L2433, OM L661, SS L1818, CGM L549-556 confirmed; A13's flatten skips CNC trades before any EXITING write (capital/kill_switch.py L1748-1760), so only OP's emergency exit (OP L3817-3829) or the unbuilt SEM could mark a delivery trade EXITING. By BRIEF_AU7 section 1 a cross-part subject that no part record covers takes an LC record: proposed LC-25. LC-24's MATCH (at most one close and one release per trade) is consistent: a refused close is not a double close. |
| 10 | LC-16 | CONFIRMED | Facts on both paths (OP L421-428, L2326-2338, L3963-3984, L2786-2794; CGM L566-590); result ISSUE (a conflict between sources that the code resolves one way) holds; owners A04 (broker/cost_calculator.py, broker/product_resolver.py; index L84) and A09 (capital/fund_manager.py; index L129) for the cost and release logic, cited as pointers; no record of theirs changed. AU7C-IS-003 adds a further source that names `_finalize_gtt_exit` the only delivery close (Section D). |
| 11 | R-11 (LC-17): any A11 call of the adapter's open-order list | No A11 call; MATCH holds | Checker's own search in every form (Section A, LC-17): no A11 file or A11 row of OP calls `get_open_orders` or reads a broker order list; non-test users are A12's reconciler (main.py L3134 binding; ORC L958, L985, L1992-1999) and A04's monitor (MON L122), which the draft's caller list omits (precision). |
| 12 | OPEN FOR RAMA dependencies | Three right; one more due | From STUDY L971-976: LC-03 (P7-S130, the adoption prepass, GTT-route MATCH part), LC-07 (P7-S132 SQ2) and LC-11 (P7-S132 SQ1, A12-placed-exit part) are right. LC-06's queued-exit-retry clause is P7-S130's first case for a DELIVERY trade (A.2 Addenda). Not dependent: LC-05 (an ENTRY fill after a restart is not P7-S130's queue or prepass), LC-08 (its subject is the absence of an alert, not the loss of redelivery of SQ3), LC-10 (A12's recovery adoption is the allocation note P7-S119's subject, not P7-S130's adoption prepass), LC-13 (an infinite LTP is not SQ2's rate-limit route), LC-16 (its reaches are the fill-path GTT refusal, the A12 recovery flag and a restart, not the exit-retry reach that AU5 marks), proposed LC-25 (none). Table rows carry no Depends field; the 2.6.3 restart row marks RQ-27 but not GT-32 and GT-23 (form note). Section 10's pointer lists equal the lists as the checks correct them. Nothing answered or assigned. |
| 13 | Consolidated tables | Lines right; three content corrections | Every row's file:lines re-proved (Section B, STUDY sections 10 to 14). Corrections: 2.6.1 row 13 (BLOCK guard, main.py L3436-3443), row 4 (stale CG texts), row 24 (RQ-02); 2.6.4 row 7 (the prepass's ERROR-only deferral) and row 12 (L4285). 2.6.1 has a row for every key an A11 path reads (OP's `rate_limit_backoff` is read on A10's entry side only, OP L1316); committed values FACT, production UNKNOWN; 2.6.3 matches main.py; 2.6.4 names each final handler's caught classes (core/exceptions.py L30 to L393); 2.6.5 cites the index Paths lines (L57 to L228; L282); no row carries a result (the only result word is GT-33's own, cited). |
| 14 | UNKNOWN items and H34 | Hold | All 14 stay UNKNOWN / NOT ESTABLISHED; static sides right (Section B, D lines); H34: P7-S116 (1) to (11) and P7-S117 as their texts read (I-04 for the STUDY's own omission). |
| 15 | Inherited items and OIR entries | Hold, with five C-row corrections | Section E (B items and added sides: quotes verbatim, nothing answered, re-asked, closed, re-owned or reclassified); Section B (C-18 second A11 side; C-b1 to C-b4 attribution of the quoted "reference only" words to the slice, not EV-HO). |
| 16 | Focused questions (1.4) | Mapped; mappings hold, with two notes | Q7 (1) to (4), Q8 and Q1's A10/A11 bullets (direction L62 onward: Q1 bullets 1 and 5; Q7 four bullets; Q8 bullets 1 to 3) each map to records that answer them. Notes: Q7 (1) and (4) rely on LC-11, whose A12-placed-exit part needs the restart limit; Q8's stale-source bullet relies on 2.6.1, which misses CG's stale texts and mischaracterises the auditor (Section B). Proposed LC-25 would add to Q7 (2) and (3). Q8's third bullet (D-07) is met by the draft's section 1.1 method, though not mapped in 1.4. |
| 17 | O-01 to O-04; section 12 items 1 to 9 | Section F.11, F.12 | O-01, O-02 (with the e-mail addition), O-04 CONFIRMED; O-03 CORRECTED (the `__main__` block does start at L4285; the STUDY is exact). For O-04: record 03 L284's teardown omits the STM, TRM and ORC stops and gives `:1776` and `:1836` where main.py has L1768 and L1828; record 03 L117 gives `main.py:3957`–`3999` for steps at L3922 to L3977. Section 12: items 1, 2, 4 to 9 CONFIRMED (notes on 1, 4, 5, 9); item 3 CORRECTED. |

## Section H — Summary counts, clone checks at the end, scope notes for Claude
STATUS: DONE

### H.1 Summary counts

| Measure | Count | Detail |
|---|---|---|
| Records checked | 24 | LC-01 to LC-24, one main row each in Section A |
| CONFIRMED | 13 | LC-03, LC-07, LC-08, LC-09, LC-13, LC-16, LC-18, LC-19, LC-20, LC-21, LC-22, LC-23, LC-24 |
| CORRECTED | 11 | LC-01, LC-02, LC-04, LC-05, LC-06 (with the A.2 addendum), LC-10, LC-11, LC-12, LC-14, LC-15, LC-17 |
| NOT SUPPORTED / OUT OF SCOPE | 0 / 0 | none |
| Results that change | 0 | no RESULT CHANGES TO; LC-05's ISSUE basis and LC-11's A12-placed-exit facts are the material corrections |
| KNOWN DEFECT verdicts | none given, none contested | 15 considered and not given, confirmed (condition lists completed in LC-04, LC-06, LC-10, LC-12, LC-14, LC-15); LC-08 "(a) fails" confirmed; no MATCH row needed a consideration; proposed LC-25 considered, not given |
| Severity corrections | 1 | LC-05: "latent" holds for the failed entry-cancel branch only |
| Depends-on corrections | 1 | LC-06 (P7-S130 part-mark; A.2 Addenda) |
| Slice lines | 108 | CONFIRMED 100; CORRECTED 8 (A-011; C-18; C-b1, C-b2, C-b3, C-b4; STUDY section 10; STUDY section 13 by B.2 addendum) |
| E-IDs / FH rows | 0 / 1 | "none allocated" and FH-37 "cited only (D-49, D-52 D1)" CONFIRMED |
| Proposed new records | 1 | proposed LC-25 (GTT close's compare-and-swap excludes EXITING) |
| Missed items recorded as corrections | 6 | Section C list |
| Intent sources added | 13 | AU7C-IS-001 to AU7C-IS-013; 7 corrections to cited sources (Section D) |
| Writer's sections 5 to 12 | | handoffs 15 rows: CONFIRMED 14, CORRECTED 1 (A12); totals: CORRECTED 2 rows (severity, OPEN FOR RAMA count); section 7: 13 CONFIRMED + 1 addition; section 8: 8 CONFIRMED; section 9: CONFIRMED with 6 source corrections; section 10: CORRECTED (LC-06); section 11: O-01, O-02, O-04 CONFIRMED, O-03 CORRECTED; section 12: 8 CONFIRMED, item 3 CORRECTED |
| Open points of the checker brief | 17 | Section G, one verdict each |
| Records observations | 6 | I-01 to I-06 |

### H.2 Clone checks at the end (15-Dec-2026 18:29 IST)

- algocore_system HEAD 5537631d1fcfc732617cc02c9da02064518fbf51 (expected; MATCH); `git --no-optional-locks status --short`: nothing.
- Legacy clone HEAD 970aabf3c78d777d9d34549e021f7c8e756c7bdb (expected; MATCH); `git --no-optional-locks status --short`: nothing.
- Legacy clone write protection: `find ... ! -type l -perm /222 -print -quit`: no output.
- AU7 draft SHA-256 at the end: b93f445afe120ff22fed853dce22d9be2f469eb2c2430bd760db6d1ab126061d (unchanged).

### H.3 Scope notes and open points for Claude (nothing decided here)

| # | Item | Evidence |
|---|---|---|
| H-1 | LC-05 and proposed FP-41 (AU1 check; unresolved) state the same static finding: an ENTRY leg working at a stop is re-tracked by the monitor but not rebuilt in OP's fill map, so its post-restart fill returns at OP's dispatcher with no first protection and no log line, against OP's failure-policy text. If Claude adopts both, one finding is counted twice. | OP L1774-1786, L818-820, L786-794, L2852-2853; MON L386-460; core/state_store.py L1074-1075; AU1 check L35 (FP-16), L227 |
| H-2 | Proposed LC-25 (the GTT close's compare-and-swap excludes EXITING; the refused branch cleans the `gtt_state` row and closes nothing) lies on AU5's subject (CGM's close) and AU2's and AU4's (the EXITING write and OM's close); GT-22 quotes the predicate only. Its reach at the committed configuration is not established. Claude decides whether and where it is recorded. | CGM L544-556; core/state_store.py L2423-2437; OM L661; SS L1818; capital/kill_switch.py L1748-1760; OP L3817-3829 |
| H-3 | A restart fact bears on the statement of P7-S132 SQ1 (OPEN FOR RAMA): after a restart, non-terminal A12 'EOD' and G5b 'SL' rows are rebuilt into OP's fill map by FH-37 and close the trade through OP's exit-fill handler, not through CHECK1 (I-05). SQ1 is not answered or re-worded; LC-11 and A-011 are corrected to carry the restart limit, in line with XF-48 as corrected by the AU4 check. | OP L818-832 (FH-37, cited only); orders/eod_squareoff.py L1336-1343; ORC L3098, L3339-3350; AU7C-IS-010 |
| H-4 | LC-06's P7-S130 part-mark (A.2 Addenda) follows the marks AU2 (RQ-27) and AU5 (GT-02, GT-08, GT-32) give the same fact (a DELIVERY trade's queued exit retry lost at a stop); Claude may prefer one consistent rule for such clause-level marks across the seven parts. | STUDY L973; AU2 draft section 10; AU5 draft section 10; AU2 check F.6; AU5 check F.6 |
| H-5 | The factual premise of proposed GT-51 (AU5 check; unresolved), that the adoption prepass defers on a broker failure with an ERROR log and no alert while `reconcile()`'s gather alerts, is borne out by the code at 970aabf; the draft's 2.6.4 row 7 states the alert for both routes (B.2 Addenda). GT-51 stays a proposal. | CGM L173-177, L436-445; ORC L705 |
| H-6 | The MAIN15 module specification (AU7C-IS-004) states the stop order that `_shutdown` runs for STM, ORC, MON and the feed; LC-06's ordering ISSUE therefore rests on the weakness the code demonstrates (follow-up work produced in the window is not handed on), not on a difference from intended order; A01's C20 already records the "reverse of start" texts as a documentation mismatch. | docs/web_claude/01_module_instructions/module_34_main.txt L299-317; main.py L1753, L1762, L1774, L1788; A01 AUDIT L298, L391 |
| H-7 | Checker erratum (not a verdict change): the Section A row for LC-08 cites "scripts/alert_watcher.py L5-7" for the watcher's statement; the Purpose block runs L5-8 and the quoted words are at L7-8 (as AU7C-IS-011 and I-02 give them). | scripts/alert_watcher.py L5-8 |
| H-8 | Deviations (PROGRESS_LOG.md): first run, one recursive grep in the legacy clone without the four --exclude flags (restricted to *.py; no excluded file read) and 14 records checked between two saves; first run stopped on a context compaction after its last save (no unsaved work). This resume: one recursive grep over the algocore_system topic-records folder was attempted and refused by the permission system before it ran (no output read); afterwards only named files were searched. | AU7_CHECK/PROGRESS_LOG.md |

## Section I — Records observations (not counted; nothing changed)
STATUS: DONE (I-01 to I-06)

No STUDY statement, part record, other topic's record or technical record is changed by these notes.

| ID | Where | Observation |
|---|---|---|
| I-01 | orders/structure_exit_manager.py L350 (SEM `_mark_exiting` docstring, legacy text) | It says the write mirrors "kill_switch.py:956-963"; at 970aabf those lines of capital/kill_switch.py are KS9's persist-first docstring and a store transaction, and the EXITING write is L1521-1557, now conditional (L1540). A stale legacy cross-reference, which the draft cites as AU7-IS-003 without naming it stale (Section A, LC-01; Section D correction 1). |
| I-02 | orders/order_reconciler.py L4088-4089 (A12's file) | The comment says the alert watcher relays CRITICAL log lines to Telegram; scripts/alert_watcher.py L7-8 says the watcher finds `.flag` sentinel files written by alerts/critical.py and sends each by SMTP e-mail, so the comment is wrong on the source (sentinel files, not log lines; the draft's O-02) and on the channel (e-mail, not Telegram). For A12 and A14; used by LC-08 only for the in-process fact. |
| I-03 | orders/order_placer.py L432-437 (A10's file, A11 row) | The comment "Mirrors order_reconciler._TERMINAL_ORDER_STATUSES" is inexact: OP's set has five values including REJECTED, ORC L108-110 has four without it (Section A, LC-14). |
| I-04 | EV-P7 P7-S117 (L1767-1769) | Its list of the parts' H34 statements (P1-S158; P2-S206, P2-S207; P3-S115 to P3-S118; P4-S185; P5-S117; P6-S137) omits P3-S112 and P4-S135, which the STUDY's H34 coverage row (STUDY L130) and the manifest's part-level H34 note (manifest L436) name. The draft carries P7-S117 as its text reads (right); the omission is the STUDY's. |
| I-05 | STUDY 19.1, P7-S132 SQ1 (STUDY L975) and P7-S046 | "exits that A12 places ... close an A11 trade only through CHECK1 as CLOSED_MANUAL (P7-S046; OP L1775-1780)" holds before a restart only: after a restart, A12's still non-terminal 'EOD' rows (orders/eod_squareoff.py L1336-1343; ORC L3098) and G5b's 'SL' row (ORC L3339-3350) are rebuilt into OP's fill map by FH-37 (OP L818-832, cited only), and their fill closes the trade through OP's exit-fill handler, as the AU4 check's correction of XF-48 records. A fact bearing on an OPEN FOR RAMA item's statement; the item is not answered or re-worded here (Section H, H-3). |
| I-06 | Draft O-03 against EV-P7 L1093, L1096, L1195 | The draft's O-03 says the STUDY's "L4285-4293" for `__main__` is one line off; `if __name__ == "__main__":` is main.py L4285 (the file has 4293 lines), so the STUDY is exact and the draft's own L4286 (2.6.4 row 12, O-03) is the inexact form (Section F, O-03). |
